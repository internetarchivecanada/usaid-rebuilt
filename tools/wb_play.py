"""Does the Wayback Machine serve it now?  For every clean address in `ever` that no rebuild holds, request the capture
(https://web.archive.org/web/<last 200 timestamp>id_/<address>, redirects followed) and record the result in wb_play.
available = final 200 (a PDF must start with %PDF-); not_available = 404/403 or an empty/odd body; unknown = timeouts, 429, 5xx.
Held addresses were copied from the Wayback Machine by the rebuilds and count as available.  Resumable.  Run on the studio."""
import http.client, ssl, subprocess, sys, threading, queue, time, os, tempfile
from urllib.parse import urlsplit, quote
PSQL = "/opt/homebrew/opt/postgresql@16/bin/psql"
WORKERS = int(os.environ.get("WB_WORKERS", "24"))
UA = "WaybackMachineLabs-check/1.0 (Internet Archive)"


def sql(q, stdin=None):
    return subprocess.run([PSQL, "-d", "usaid_rebuilt", "-At", "-F", "\t", "-v", "ON_ERROR_STOP=1"] + (["-c", q] if stdin is None else []),
                          input=stdin, capture_output=True, text=True, check=True).stdout


def fetch(url, ts, kind):
    ts = (ts or "20250101000000").ljust(14, "0")[:14]
    path = f"/web/{ts}id_/{url}"
    host = "web.archive.org"
    for hop in range(6):
        try:
            c = http.client.HTTPSConnection(host, timeout=45, context=ssl.create_default_context())
            c.request("GET", quote(path, safe="/:?=&%@~+,;()$!*'#[]"), headers={"User-Agent": UA})
            r = c.getresponse()
            st, loc = r.status, r.getheader("Location") or ""
            body = r.read(1024)
            c.close()
        except Exception:
            return ("err", "unknown")
        if st in (301, 302, 303, 307, 308) and loc:
            lp = urlsplit(loc)
            host = lp.hostname or host
            path = (lp.path or "/") + (("?" + lp.query) if lp.query else "")
            continue
        if st in (200, 206):
            if kind == "pdf":
                return (str(st), "available" if body.startswith(b"%PDF-") else "not_available")
            return (str(st), "available" if body.strip() else "not_available")
        if st in (404, 403, 410):
            return (str(st), "not_available")
        return (str(st), "unknown")
    return ("loop", "unknown")


def main():
    sql("create table if not exists wb_play (norm_url text, kind text, status text, verdict text, primary key (norm_url, kind))")
    rows = [r.split("\t") for r in sql(
        "select distinct on (e.norm_url, e.kind) e.norm_url, e.kind, e.url, coalesce(e.last200,'') from ever e "
        "where e.site<>'usaid' and not e.has_query and not e.trap and not exists (select 1 from assets a where a.site=e.site and a.kind=e.kind and a.norm_url=e.norm_url and a.site<>'usaid') "
        "and not exists (select 1 from wb_play w where w.norm_url=e.norm_url and w.kind=e.kind) order by e.norm_url, e.kind, e.last200 desc").splitlines()]
    print("to test:", len(rows), flush=True)
    q = queue.Queue()
    for r in rows:
        q.put(r)
    out, lock, done = [], threading.Lock(), [0]

    def flush():
        with lock:
            batch, out[:] = list(out), []
        if not batch:
            return
        f = tempfile.NamedTemporaryFile("w", suffix=".tsv", delete=False)
        for u, k, st, v in batch:
            f.write(f"{u.replace(chr(92), chr(92) * 2)}\t{k}\t{st}\t{v}\n")
        f.close()
        script = (f"create temp table t (norm_url text, kind text, status text, verdict text);\n\\copy t from '{f.name}'\n"
                  "insert into wb_play select * from t on conflict do nothing;\n")
        sql(None, stdin=script)
        os.unlink(f.name)

    def worker():
        while True:
            try:
                nu, k, url, ts = q.get_nowait()
            except queue.Empty:
                return
            st, v = fetch(url, ts, k)
            with lock:
                out.append((nu, k, st, v))
                done[0] += 1
            time.sleep(0.02)

    ts_ = [threading.Thread(target=worker) for _ in range(WORKERS)]
    for t in ts_:
        t.start()
    while any(t.is_alive() for t in ts_):
        time.sleep(30)
        flush()
        print("done", done[0], "of", len(rows), flush=True)
    flush()
    print(sql("select verdict, count(*) from wb_play group by 1"))


if __name__ == "__main__":
    main()
