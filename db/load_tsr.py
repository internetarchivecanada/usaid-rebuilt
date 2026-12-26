"""Load the pages and PDFs of the sites built with the shared tsr code into usaid_rebuilt (run on the studio)."""
import json, os, re, sys, hashlib, subprocess, tempfile
from urllib.parse import urlsplit
ROOT = os.path.expanduser("~/tmp/usaid-three-sites/data")
PSQL = "/opt/homebrew/opt/postgresql@16/bin/psql"
DB = "usaid_rebuilt"

def norm(u):
    p = urlsplit(u)
    host = (p.hostname or "").lower()
    path = p.path or "/"
    if path != "/" and path.endswith("/"):
        path = path[:-1]
    return host + path + (("?" + p.query) if p.query else "")

def clean(s):
    return re.sub(r"[\t\r\n\\]+", " ", s or "").strip()

def load(site):
    m = json.load(open(f"{ROOT}/{site}/manifest.json"))
    rows, seen = [], set()
    for r in m["pages"].values():
        k = norm(r["url"].split("#")[0])
        if ("page", k) in seen:
            continue
        seen.add(("page", k))
        rows.append((site, "page", r["url"], k, r.get("ts"), r.get("bytes"), "", clean(r.get("title")), "manifest"))
    for r in m["files"].values():
        if not (r["path"].lower().endswith(".pdf") or r.get("mime", "") == "application/pdf"):
            continue
        k = norm(r["url"])
        if ("pdf", k) in seen:
            continue
        p = f"{ROOT}/{site}/raw/files/{r['path']}"
        try:
            h = hashlib.sha1(open(p, "rb").read(), usedforsecurity=False).hexdigest()
        except OSError:
            continue
        seen.add(("pdf", k))
        rows.append((site, "pdf", r["url"], k, r.get("ts"), r.get("bytes"), h, "", "manifest+file"))
    with tempfile.NamedTemporaryFile("w", suffix=".tsv", delete=False) as f:
        for row in rows:
            f.write("\t".join("" if v is None else str(v) for v in row) + "\n")
        name = f.name
    sql = ("create temp table st (site text, kind text, url text, norm_url text, wb_ts text, bytes bigint, sha1 text, title text, source text);"
           f"\\copy st from '{name}' with (format text);"
           "insert into assets (site,kind,url,norm_url,wb_ts,bytes,sha1,title,source) "
           "select site,kind,url,norm_url,wb_ts,bytes,nullif(sha1,''),nullif(title,''),source from st on conflict do nothing;")
    subprocess.run([PSQL, "-d", DB, "-q", "-v", "ON_ERROR_STOP=1"], input=sql.encode(), check=True)
    os.unlink(name)
    return sum(1 for r in rows if r[1] == "page"), sum(1 for r in rows if r[1] == "pdf")

if __name__ == "__main__":
    for s in sys.argv[1:]:
        print(s, *load(s), flush=True)
