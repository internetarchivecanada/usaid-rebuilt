"""Live-web check: for each host the rebuilt sites copied from, see whether the name still resolves and whether a sample
of its page and PDF addresses still answers with the same address. Results go to host_live and live (database usaid_rebuilt).
Run on the studio; one request at a time per host."""
import socket, ssl, subprocess, sys, urllib.request, urllib.parse, concurrent.futures as cf, datetime, collections
PSQL = "/opt/homebrew/opt/postgresql@16/bin/psql"; DB = "usaid_rebuilt"
UA = {"User-Agent": "WaybackMachineLabs-sitecheck/1.0"}
ctx = ssl.create_default_context(); ctx.check_hostname = False; ctx.verify_mode = ssl.CERT_NONE
class NoRedir(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k): return None
op = urllib.request.build_opener(NoRedir, urllib.request.HTTPSHandler(context=ctx))
N = int(sys.argv[1]) if len(sys.argv) > 1 else 25

def q(sql):
    r = subprocess.run([PSQL, "-d", DB, "-At", "-F", "\t", "-c", sql], capture_output=True, text=True, check=True)
    return [l.split("\t") for l in r.stdout.splitlines() if l]

def lit(v):
    """v as an SQL string literal. Host names and addresses are harvested text."""
    return "'" + str(v).replace("\x00", "").replace("'", "''") + "'"

def key(u):
    p = urllib.parse.urlsplit(u)
    h = (p.hostname or "").lower()
    h = h[4:] if h.startswith("www.") else h
    path = p.path or "/"
    if path != "/" and path.endswith("/"): path = path[:-1]
    return h + path + (("?" + p.query) if p.query else "")

def fetch(u):
    """-> (status, final_url). status: HTTP code, or dns / tls / timeout / error."""
    cur = u
    for _ in range(6):
        try:
            r = op.open(urllib.request.Request(cur, headers=UA), timeout=20)
            r.read(2000)
            return str(r.status), cur
        except urllib.error.HTTPError as e:
            if e.code in (301, 302, 303, 307, 308) and e.headers.get("location"):
                cur = urllib.parse.urljoin(cur, e.headers["location"]); continue
            return str(e.code), cur
        except socket.gaierror:
            return "dns", cur
        except (socket.timeout, TimeoutError):
            return "timeout", cur
        except urllib.error.URLError as e:
            return ("dns" if isinstance(e.reason, socket.gaierror) else "timeout" if isinstance(e.reason, (socket.timeout, TimeoutError)) else "error"), cur
        except Exception:
            return "error", cur
    return "loop", cur

def verdict(orig, status, final):
    if status == "dns": return "gone"
    if status in ("404", "410"): return "gone"
    if status == "200":
        return "available" if key(orig) == key(final) else "gone"   # answered at a different address: not this page
    if status in ("403", "429", "502", "503", "504", "525", "timeout", "tls", "error", "loop"): return "unknown"
    return "gone" if status.startswith("4") else "unknown"

def work(host):
    rows = q(f"select id, url, kind from assets where site in (select site from sites where holds_copies) and split_part(norm_url,'/',1) = {lit(host)} order by md5(id::text) limit 4000")
    out = []
    pages = [r for r in rows if r[2] == "page"][:N]; pdfs = [r for r in rows if r[2] == "pdf"][:N]
    home_status, home_final = fetch("https://" + host + "/")
    for aid, url, kind in pages + pdfs:
        u = url.replace("http://", "https://", 1)
        if home_status == "dns":
            st, fin = "dns", u
        else:
            st, fin = fetch(u)
        out.append((aid, st, fin, verdict(url, st, fin)))
    return host, home_status, home_final, out

if __name__ == "__main__":
    q("create table if not exists host_live (host text primary key, checked_at timestamptz, home_status text, home_final text)")
    hosts = [r[0] for r in q("select distinct split_part(norm_url,'/',1) from assets where site in (select site from sites where holds_copies)")]
    now = datetime.datetime.now(datetime.timezone.utc).isoformat()
    with cf.ThreadPoolExecutor(8) as ex:
        for host, hs, hf, out in ex.map(work, hosts):
            sql = [f"insert into host_live values ({lit(host)}, {lit(now)}, {lit(hs)}, {lit(hf)}) on conflict (host) do update set checked_at=excluded.checked_at, home_status=excluded.home_status, home_final=excluded.home_final;"]
            for aid, st, fin, v in out:
                sql.append(f"insert into live values ({int(aid)}, {lit(now)}, {lit(st)}, {lit(fin)}, {lit(v)}) on conflict (asset_id) do update set checked_at=excluded.checked_at,status=excluded.status,final_url=excluded.final_url,verdict=excluded.verdict;")
            subprocess.run([PSQL, "-d", DB, "-q", "-v", "ON_ERROR_STOP=1"], input="\n".join(sql).encode(), check=True)
            print(host, hs, collections.Counter(o[3] for o in out), flush=True)
