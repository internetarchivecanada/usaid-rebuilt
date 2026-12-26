"""Build table `ever` in usaid_rebuilt: every unique page and PDF address the Wayback Machine index lists with at least one
200 capture, per site (run on the studio).  Sources: the Explorer's table usaid.urls for *.usaid.gov hosts, the saved CDX
index files for the other domains.  Query-string addresses are kept but flagged (has_query) so reports can leave them out.
Columns: site, kind (page|pdf), norm_url, url, last200, has_query."""
import glob, os, re, subprocess, sys, tempfile
from urllib.parse import urlsplit
PSQL = "/opt/homebrew/opt/postgresql@16/bin/psql"
CDX_DIRS = [os.path.expanduser(p) for p in (
    "~/tmp/usaid-five/index", "~/tmp/usaid-gaps13/index", "~/tmp/usaid-base/index",
    "/Volumes/8tb-ext/data/usaid-small-gov/inventory")]


def psql(sql, db="usaid_rebuilt", out=False):
    r = subprocess.run([PSQL, "-d", db, "-At", "-F", "\t", "-v", "ON_ERROR_STOP=1", "-c", sql], capture_output=True, text=True, check=True)
    return r.stdout


def norm(u):
    p = urlsplit(u)
    host = (p.hostname or "").lower()
    path = p.path or "/"
    if path != "/" and path.endswith("/"):
        path = path[:-1]
    return host + path + (("?" + p.query) if p.query else "")


def esc(t):
    return t[:-1].replace("\\", "\\\\").replace("\r", " ") + "\n"


def site_domains():
    rows = [r.split("\t") for r in psql("select site, domains from sites where site<>'usaid'").splitlines()]
    out = {}
    for site, dom in rows:
        out[site] = re.findall(r"[a-z0-9.-]+\.[a-z]{2,}", dom.lower())
    out["usaid-ddl"] = ["data.usaid.gov"]
    out["usaid-www"] = ["www.usaid.gov", "usaid.gov"]
    out["workwithusaid"] = ["workwithusaid.gov", "workwithusaid.org"]
    return out


def main():
    doms = site_domains()
    psql("drop table if exists ever; create table ever (site text, kind text, norm_url text, url text, last200 text, has_query boolean, primary key (site, kind, norm_url))")
    tmp = tempfile.NamedTemporaryFile("w", suffix=".tsv", delete=False)
    seen = set()
    # 1. other domains from CDX files
    files = {}
    for d in CDX_DIRS:
        for f in glob.glob(d + "/*.cdx.tsv"):
            files[os.path.basename(f)[:-8]] = f
    for site, ds in doms.items():
        for d in ds:
            if d.endswith("usaid.gov"):
                continue
            f = files.get(d)
            if not f:
                print("NO INDEX FILE", site, d, file=sys.stderr)
                continue
            for line in open(f, errors="replace"):
                p = line.rstrip("\n").split("\t")
                if len(p) < 7 or p[4] != "200":
                    continue
                mime = p[3].lower()
                kind = "pdf" if mime == "application/pdf" else ("page" if mime in ("text/html", "application/xhtml+xml") else None)
                if not kind:
                    continue
                u = p[2]
                if not (urlsplit(u).hostname or "").lower().endswith(d):
                    continue
                k = norm(u)
                if (site, kind, k) in seen:
                    continue
                seen.add((site, kind, k))
                tmp.write(esc(f"{site}\t{kind}\t{k}\t{u}\t{p[1]}\t{'t' if '?' in k else 'f'}\n"))
    # 2. usaid.gov hosts from the Explorer table
    for site, ds in doms.items():
        for d in [x for x in ds if x.endswith("usaid.gov")]:
            key = ",".join(reversed([x for x in d.split(".") if x != "www"]))
            q = f"select kind, url, coalesce(last200,'') from urls where n200>0 and kind in ('page','pdf') and host='{key}'"
            for line in psql(q, db="usaid").splitlines():
                kind, u, ts = line.split("\t")
                k = norm(u)
                if (site, kind, k) in seen:
                    continue
                seen.add((site, kind, k))
                tmp.write(esc(f"{site}\t{kind}\t{k}\t{u}\t{ts}\t{'t' if '?' in k else 'f'}\n"))
    tmp.close()
    psql(f"\\copy ever from '{tmp.name}' with (format text)") if False else subprocess.run(
        [PSQL, "-d", "usaid_rebuilt", "-q", "-v", "ON_ERROR_STOP=1", "-c", f"\\copy ever from '{tmp.name}' with (format text)"], check=True)
    os.unlink(tmp.name)
    print(psql("select site, kind, count(*), count(*) filter (where not has_query) from ever group by 1,2 order by 1,2"))


if __name__ == "__main__":
    main()
