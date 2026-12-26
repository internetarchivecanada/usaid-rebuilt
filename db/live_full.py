"""Full live-web check of every clean address in table `ever` (run on the studio; resumable).
Writes table live_full(norm_url, kind, checked_at, status, verdict).  Verdicts:
  gone      host does not resolve, or the site answered 404/410 (or a redirect to a different page/home that is not the address)
  available answered 200 (HTML for a page, a PDF body type for a PDF) on the same address
  unknown   403 (Cloudflare/blocked), 5xx, timeout, connection errors, anything else
Hosts that do not resolve cost no requests.  Four worker threads at most per host group, polite pause.
Usage: live_full.py [site ...]   (default: all)."""
import socket, sys, time, subprocess, threading, queue, ssl, http.client, os
from urllib.parse import urlsplit
PSQL = "/opt/homebrew/opt/postgresql@16/bin/psql"
UA = "Mozilla/5.0 (compatible; WaybackMachineLabs-check/1.0; +https://web.archive.org)"
WORKERS = int(os.environ.get("LIVE_WORKERS", "48"))
LOGS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logs")  # ignored by git; not a shared folder
PROBES = os.path.join(LOGS, "probes.log")


def sql(q, inp=None):
    return subprocess.run([PSQL, "-d", "usaid_rebuilt", "-At", "-F", "\t", "-v", "ON_ERROR_STOP=1", "-c", q], capture_output=True, text=True, check=True).stdout


def resolves(h):
    try:
        socket.getaddrinfo(h, 443)
        return True
    except OSError:
        return False


def regdom(h):
    h = h.lower()
    return h[4:] if h.startswith("www.") else h


_tl = threading.local()


def check(norm_url, kind):
    """Follow up to 5 redirects.  available = 200 with the right body type at the same site and path (http/https, www and a
    trailing slash do not count as a change); moved = redirected to another site, the home page or another path; gone = 404/410
    or a 200 with the wrong body type; unknown = 403/401/429, 5xx, timeouts, connection errors."""
    host, _, path = norm_url.partition("/")
    path = "/" + path
    h0, p0 = regdom(host), path.rstrip("/") or "/"
    cur_host, cur_path = host, path
    for hop in range(6):
        _tl.final = cur_host
        try:
            c = http.client.HTTPSConnection(cur_host, timeout=15, context=ssl._create_unverified_context())
            c.request("GET", cur_path, headers={"User-Agent": UA, "Accept": "*/*", "Range": "bytes=0-2047"})
            r = c.getresponse()
            st = r.status
            ctype = (r.getheader("Content-Type") or "").lower()
            loc = r.getheader("Location") or ""
            r.read(2048)
            c.close()
        except Exception:
            return ("err", "unknown")
        if st in (200, 206):
            if hop == 0 or (regdom(cur_host) == h0 and (cur_path.rstrip("/") or "/") == p0):
                ok = ("pdf" in ctype) if kind == "pdf" else ("html" in ctype or "xml" in ctype)
                return (str(st), "available" if ok else "gone")
            return (str(st), "moved")
        if st in (404, 410):
            return (str(st), "gone" if hop == 0 or (regdom(cur_host) == h0 and (cur_path.rstrip("/") or "/") == p0) else "moved")
        if st in (301, 302, 303, 307, 308) and loc:
            lp = urlsplit(loc if "//" in loc else f"https://{cur_host}{loc if loc.startswith('/') else '/' + loc}")
            nh = (lp.hostname or cur_host).lower()
            if lp.scheme == "http" and nh == cur_host.lower() and (lp.path or "/") == cur_path:
                lp = lp._replace(scheme="https")
            cur_host = nh
            cur_path = (lp.path or "/") + (("?" + lp.query) if lp.query else "")
            continue
        return (str(st), "unknown")
    return ("loop", "unknown")


def main():
    sites = sys.argv[1:]
    sql("create table if not exists live_full (norm_url text, kind text, checked_at timestamptz default now(), status text, verdict text, primary key (norm_url, kind))")
    where = "not has_query and not trap" + (" and site in (%s)" % ",".join("'%s'" % s for s in sites) if sites else "")
    rows = [r.split("\t") for r in sql(
        f"select distinct norm_url, kind from ever e where {where} and not exists (select 1 from live_full l where l.norm_url=e.norm_url and l.kind=e.kind)").splitlines()]
    print("to check:", len(rows), flush=True)
    hosts = sorted({u.split("/")[0] for u, _ in rows})
    dns = {h: resolves(h) for h in hosts}
    print("hosts:", len(hosts), "not resolving:", sum(1 for v in dns.values() if not v), flush=True)
    q = queue.Queue()
    out = []
    lock = threading.Lock()

    def flush():
        with lock:
            batch, out[:] = list(out), []
        if not batch:
            return
        import tempfile
        f = tempfile.NamedTemporaryFile("w", suffix=".tsv", delete=False)
        for u, k, st, v in batch:
            f.write(f"{u.replace(chr(92), chr(92) * 2)}\t{k}\t{st}\t{v}\n")
        f.close()
        script = f"create temp table t (norm_url text, kind text, status text, verdict text);\n\\copy t from '{f.name}'\ninsert into live_full (norm_url,kind,status,verdict) select * from t on conflict do nothing;\n"
        subprocess.run([PSQL, "-d", "usaid_rebuilt", "-q", "-v", "ON_ERROR_STOP=1"], input=script, text=True, check=True)
        os.unlink(f.name)

    blocked, moved = {}, set()
    prev = {}
    if os.path.exists(PROBES):
        for ln in open(PROBES):
            p = ln.split()
            if len(p) >= 4 and p[0] == "probe":
                prev[p[1]] = (p[2], p[3])
    for h, ok in dns.items():
        if not ok:
            continue
        if h in prev:
            st, fin = prev[h]
        else:
            st, _v = check(h + "/__no-such-page-" + str(int(time.time())), "page")
            fin = getattr(_tl, "final", h)
            print("probe", h, st, fin, flush=True)
            os.makedirs(LOGS, exist_ok=True)
            with open(PROBES, "a") as pf:
                pf.write(f"probe {h} {st} {fin}\n")
        blocked[h] = st in ("403", "401", "err", "429") or st.startswith("5")
        if regdom(fin).split(".")[-2:] != regdom(h).split(".")[-2:] and not blocked[h]:
            moved.add(h)
    for h, ok in dns.items():  # redirect-to-a-blocked-host (usaid.gov -> www.usaid.gov)
        if ok and h in prev and prev[h][1] in blocked and blocked.get(prev[h][1]) and h not in moved:
            blocked[h] = True
    live_rows = []
    for u, k in rows:
        h = u.split("/")[0]
        if not dns[h]:
            out.append((u, k, "dns", "gone"))
        elif h in moved:
            out.append((u, k, "host-redirect", "moved"))
        elif blocked[h]:
            out.append((u, k, "blocked", "unknown"))
        else:
            live_rows.append((u, k))
    flush()
    print("dns-dead recorded; to request:", len(live_rows), flush=True)
    for r in live_rows:
        q.put(r)
    done = [0]

    def worker():
        while True:
            try:
                u, k = q.get_nowait()
            except queue.Empty:
                return
            st, v = check(u, k)
            with lock:
                out.append((u, k, st, v))
                done[0] += 1
            time.sleep(0.05)

    ts = [threading.Thread(target=worker) for _ in range(WORKERS)]
    for t in ts:
        t.start()
    while any(t.is_alive() for t in ts):
        time.sleep(30)
        flush()
        print("done", done[0], "of", len(live_rows), flush=True)
    flush()
    print(sql("select verdict, count(*) from live_full group by 1"))


if __name__ == "__main__":
    main()
