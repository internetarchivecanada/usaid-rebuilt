"""Load the pages and PDFs of the sites that do not use the shared tsr code (run on the studio)."""
import json, os, re, sys, hashlib, sqlite3, subprocess, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from urllib.parse import urlsplit
PSQL = "/opt/homebrew/opt/postgresql@16/bin/psql"; DB = "usaid_rebuilt"; S = "/opt/services"

def norm(u):
    p = urlsplit(u.split("#")[0])
    host = (p.hostname or "").lower()
    path = p.path or "/"
    if path != "/" and path.endswith("/"):
        path = path[:-1]
    return host + path + (("?" + p.query) if p.query else "")

def clean(s):
    return re.sub(r"[\t\r\n\\]+", " ", s or "").strip()

def sha1_of(p):
    try:
        h = hashlib.sha1(usedforsecurity=False)
        with open(p, "rb") as f:
            for b in iter(lambda: f.read(1 << 20), b""):
                h.update(b)
        return h.hexdigest()
    except OSError:
        return ""

def insert(site, rows, source):
    """rows: (kind, url, ts, bytes, sha1, title)"""
    seen, out = set(), []
    for kind, url, ts, size, sha, title in rows:
        k = norm(url)
        if (kind, k) in seen:
            continue
        seen.add((kind, k))
        out.append((site, kind, url, k, ts or "", size if size not in (None, "") else "", sha or "", clean(title), source))
    with tempfile.NamedTemporaryFile("w", suffix=".tsv", delete=False) as f:
        for r in out:
            f.write("\t".join(str(v) for v in r) + "\n")
        name = f.name
    sql = ("create temp table st (site text, kind text, url text, norm_url text, wb_ts text, bytes text, sha1 text, title text, source text);"
           f"\\copy st from '{name}' with (format text);"
           "insert into assets (site,kind,url,norm_url,wb_ts,bytes,sha1,title,source) "
           "select site,kind,url,norm_url,nullif(wb_ts,''),nullif(bytes,'')::bigint,nullif(sha1,''),nullif(title,''),source from st on conflict do nothing;")
    subprocess.run([PSQL, "-d", DB, "-q", "-v", "ON_ERROR_STOP=1"], input=sql.encode(), check=True)
    os.unlink(name)
    print(site, "pages", sum(1 for r in out if r[1] == "page"), "pdfs", sum(1 for r in out if r[1] == "pdf"), flush=True)

def copydb(site):
    db = sqlite3.connect(f"file:/Volumes/8tb-ext/data/{site}/copy.db?mode=ro", uri=True)
    rows = []
    for kind, url, ts, got, size, sha in db.execute("select kind,url,ts,got_ts,size,sha1 from q where status='done' and kind in ('page','pdf')"):
        rows.append((kind, url, got or ts, size, sha if kind == "pdf" else "", ""))
    insert(site, rows, "copy.db")

def ftf():
    rows = []
    for l in open(f"{S}/feedthefuture/data/manifest.jsonl"):
        r = json.loads(l)
        if r["g"] == "page":
            rows.append(("page", r["url"], r["ts"], r.get("bytes"), "", ""))
        elif r.get("mime") == "application/pdf":
            rows.append(("pdf", r["url"], r["ts"], r.get("bytes"), r.get("sha1"), ""))
    insert("feedthefuture", rows, "manifest.jsonl")

def pmi():
    rows = []
    for l in open(f"{S}/pmi/data/manifest.jsonl"):
        r = json.loads(l)
        if r["kind"] == "page":
            rows.append(("page", r["url"], r["ts"], r.get("size"), "", ""))
        elif r["kind"] == "pdf":
            rows.append(("pdf", r["url"], r["ts"], r.get("size"), sha1_of(f"{S}/pmi/data/raw/{r['path']}"), ""))
    insert("pmi", rows, "manifest.jsonl+file")

def ndg():
    m = json.load(open(f"{S}/neglecteddiseases/data/manifest.json"))
    rows = []
    for r in m.values():
        if r["mime"] == "text/html":
            rows.append(("page", r["url"], r["ts"], None, "", ""))
        elif r["mime"] == "application/pdf":
            rows.append(("pdf", r["url"], r["ts"], None, sha1_of(f"{S}/neglecteddiseases/data/raw/{r['path']}"), ""))
    insert("neglecteddiseases", rows, "manifest.json+file")

def blog():
    m = json.load(open(f"{S}/usaid-blog/data/posts-index.json"))
    rows = [("page", r["url"], r.get("last_good"), None, "", r.get("db_title")) for r in m.values() if r.get("raw")]
    insert("usaid-blog", rows, "posts-index.json")

def stories():
    m = json.load(open(f"{S}/usaid-stories/data/stories.json"))["stories"]
    caps = dict(l.split() for l in open(f"{S}/usaid-stories/data/captures.tsv") if l.strip())
    rows = [("page", r["original"], caps.get(r["slug"]), None, "", r.get("title")) for r in m]
    insert("usaid-stories", rows, "stories.json")

def dec():
    db = sqlite3.connect(f"file:{S}/dec/data/dec.db?mode=ro", uri=True)
    rows = [("pdf", u, ts, n, "", t) for u, ts, n, t in db.execute("select pdf_url,pdf_ts,pdf_len,title from docs where pdf_url is not null and pdf_url<>'' and pdf_ts is not null and pdf_ts<>''")]
    insert("dec", rows, "dec.db docs (library documents; sizes as saved)")

def ecd():
    db = sqlite3.connect(f"file:{S}/ecd/data/ecd.db?mode=ro", uri=True)
    rows = [("pdf", u, ts, n, "", t) for u, ts, n, t, e in db.execute("select file_url,file_ts,file_len,title,file_ext from records where file_url is not null and file_url<>''") if (e or "").lower() == "pdf" or u.lower().endswith(".pdf")]
    insert("ecd", rows, "ecd.db records")

JOBS = dict(www=lambda: copydb("usaid-www"), archives=lambda: copydb("usaid-archives"), ftf=ftf, pmi=pmi, ndg=ndg, blog=blog, stories=stories, dec=dec, ecd=ecd)
if __name__ == "__main__":
    for j in sys.argv[1:]:
        JOBS[j]()
