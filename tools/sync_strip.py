"""Copy shared/rebuilt_strip.py (the "USAID, Rebuilt" bar) into every rebuild's repo, so all of them show the same bar.

    python3 tools/sync_strip.py          # copy into the sibling checkouts next to this repo
    python3 tools/sync_strip.py check    # only say which copies differ

The sibling repos are expected next to this one (../dec, ../ecd, ...). After a copy, commit and deploy each repo
that changed. usaid-www has an untracked copy in /opt/services/usaid-www/app/ on the studio (its repo does not carry the
app): copy the file there by hand and restart com.wbmstudio.usaid-www. The static sites (the usaid-three-sites ones, usaid-blog,
usaid-stories) need a rebuild after the copy; the pmi, feedthefuture and neglecteddiseases builds read the copy on the studio.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "shared", "rebuilt_strip.py")
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
# repo directory -> where its copy lives
COPIES = {
    "usaid": "app/rebuilt_strip.py",
    "usaid-archives": "app/rebuilt_strip.py",
    "usaid-ddl": "app/rebuilt_strip.py",
    "dec": "app/rebuilt_strip.py",
    "ecd": "app/rebuilt_strip.py",
    "usaid-dashboards": "app/rebuilt_strip.py",
    "neglecteddiseases": "ndg/rebuilt_strip.py",
    "feedthefuture": "ftf/rebuilt_strip.py",
    "pmi": "pmi/rebuilt_strip.py",
    "usaid-blog": "tools/rebuilt_strip.py",
    "usaid-stories": "tools/rebuilt_strip.py",
    "usaid-three-sites": "tsr/rebuilt_strip.py",
}

if __name__ == "__main__":
    check = sys.argv[1:] == ["check"]
    want = open(SRC, "rb").read()
    differ = 0
    for repo, rel in COPIES.items():
        dst = os.path.join(ROOT, repo, rel)
        if not os.path.isdir(os.path.dirname(dst)):
            print(f"missing   {repo}: no {os.path.dirname(rel)}/ next to this repo")
            differ += 1
            continue
        same = os.path.exists(dst) and open(dst, "rb").read() == want
        if same:
            print(f"same      {repo}/{rel}")
        elif check:
            print(f"DIFFERS   {repo}/{rel}")
            differ += 1
        else:
            shutil.copyfile(SRC, dst)
            print(f"copied    {repo}/{rel}")
    sys.exit(1 if check and differ else 0)
