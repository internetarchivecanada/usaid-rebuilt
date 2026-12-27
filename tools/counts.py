"""Recount the PDF figures shown on the hub and write tools/counts.json, which build.py reads.

    python3 tools/counts.py               # recount; keeps the number of sites the figures cover
    python3 tools/counts.py --sites 236   # after the PDFs of newly added sites have been loaded

The figures come from the studio's `usaid` database (ssh studioj). "Searchable" means a PDF has at least one word of
extracted or OCR'd text. Gone and unsure are of the searchable ones."""
import argparse, datetime, json, os, subprocess

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "counts.json")
QUERY = """select json_build_object(
  'total', count(*),
  'library', (select count(*) from pdf_facet),
  'searchable', count(*) filter (where t.words > 0),
  'gone', count(*) filter (where t.words > 0 and l.verdict = 'gone'),
  'unsure', count(*) filter (where t.words > 0 and l.verdict = 'unknown'),
  'checked_first', min(l.checked) filter (where t.words > 0),
  'checked_last', max(l.checked) filter (where t.words > 0))
from pdf_live l left join pdf_text t using (url_id)"""


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--sites", type=int, help="how many rebuilt sites' PDFs are now loaded")
    a = ap.parse_args()
    old = json.load(open(PATH, encoding="utf-8")) if os.path.exists(PATH) else {}
    sites = a.sites or old.get("sites")
    if not sites:
        ap.error("no earlier counts.json: pass --sites")
    out = subprocess.run(["ssh", "studioj", "/opt/homebrew/opt/postgresql@16/bin/psql -d usaid -At -v ON_ERROR_STOP=1"],
                         input=QUERY, capture_output=True, text=True, check=True).stdout
    new = {"sites": sites, "counted": datetime.date.today().isoformat(), **json.loads(out)}
    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(new, f, indent=1)
        f.write("\n")
    for k, v in new.items():
        print(f"{k:14s} {old.get(k, '—')!s:>12} -> {v}")


if __name__ == "__main__":
    main()
