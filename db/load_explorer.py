"""Copy the page and PDF addresses of the Website Explorer (database usaid, table urls) into usaid_rebuilt (run on the studio)."""
import base64, os, re, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from urllib.parse import urlsplit
PSQL = "/opt/homebrew/opt/postgresql@16/bin/psql"

def norm(u):
    p = urlsplit(u.split("#")[0])
    host = (p.hostname or "").lower()
    path = p.path or "/"
    if path != "/" and path.endswith("/"):
        path = path[:-1]
    return host + path + (("?" + p.query) if p.query else "")

def hexd(d):
    try:
        return base64.b32decode(d + "=" * (-len(d) % 8)).hex()
    except Exception:
        return ""

q = ("copy (select url, kind, coalesce(last200, first200), length, digest, coalesce(title,'') from urls "
     "where kind in ('page','pdf') and (n200 > 0 or last200 is not null or first200 is not null)) to stdout with (format text)")
src = subprocess.Popen([PSQL, "-d", "usaid", "-Atc", q], stdout=subprocess.PIPE, text=True)
out = tempfile.NamedTemporaryFile("w", suffix=".tsv", delete=False)
seen, n = set(), 0
for line in src.stdout:
    parts = line.rstrip("\n").split("\t")
    if len(parts) != 6:
        continue
    url, kind, ts, length, dig, title = parts
    k = norm(url)
    if (kind, k) in seen:
        continue
    seen.add((kind, k))
    out.write("\t".join(["usaid", kind, url, k, "" if ts == "\\N" else ts, "" if length == "\\N" else length, hexd(dig) if kind == "pdf" and dig != "\\N" else "", title.replace("\\", " ")[:300], "explorer urls (address list)"]) + "\n")
    n += 1
out.close()
print("rows", n, flush=True)
sql = ("create temp table st (site text, kind text, url text, norm_url text, wb_ts text, bytes text, sha1 text, title text, source text);"
       f"\\copy st from '{out.name}' with (format text);"
       "insert into assets (site,kind,url,norm_url,wb_ts,bytes,sha1,title,source) "
       "select site,kind,url,norm_url,nullif(wb_ts,''),nullif(bytes,'')::bigint,nullif(sha1,''),nullif(title,''),source from st on conflict do nothing;"
       "update sites set holds_copies=false, note='Address list from the Wayback Machine capture index; the Explorer shows thumbnails and links to Wayback captures' where site='usaid';")
subprocess.run([PSQL, "-d", "usaid_rebuilt", "-q", "-v", "ON_ERROR_STOP=1"], input=sql.encode(), check=True)
os.unlink(out.name)
print("done")
