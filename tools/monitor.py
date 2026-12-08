#!/usr/bin/env python3
"""Nightly health check of all 63 USAID rebuilds.

For every site in shared/rebuilt_strip.py it fetches, from the public address:
  1. the front page      /<site>/            must answer 200 and carry the bar with the 63-site menu (it lists "Senegal"),
  2. its own links       up to 3 internal links found on the front page (one per distinct first path part),
                         each must answer 200,
  3. the About page      /<site>/about/      must answer 200 (a few sites have none; the baseline remembers that).
It also measures the front page: bytes and number of internal links.

A site is flagged when, compared with the stored baseline (the last run that had no flags):
  - the front page, a followed link or the About page changed from 200 to anything else,
  - the bar is missing, or is an older one without the 63-site menu,
  - the front page lost more than 40% of its internal links or bytes.

Output: a JSON report (--out), one line per site on stdout, and exit status 1 when any site is flagged.
The baseline (--baseline) is rewritten only by a run with no flags, so a bad night never becomes the new normal.

    python3 tools/monitor.py --base https://wayback-labs.sf.archive.org --out /tmp/monitor.json \
        --baseline ~/tmp/usaid-monitor/baseline.json

Needs only the Python standard library. Checks are one at a time with a short pause, about 63 x 6 requests.
"""
import argparse
import html.parser
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "shared"))
import rebuilt_strip  # noqa: E402

UA = "usaid-rebuilt-monitor/1 (nightly health check of our own sites)"
DROP = 0.40


class Links(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            for k, v in attrs:
                if k == "href" and v:
                    self.hrefs.append(v)


def get(url, timeout=40):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b""
    except Exception as e:  # timeouts, resets, DNS: report as 0
        return 0, str(e).encode()[:200]


def internal_links(site, base, body):
    p = Links()
    p.feed(body.decode("utf-8", "replace"))
    root = f"/{site}/"
    seen, picked, total = set(), [], 0
    for h in p.hrefs:
        u = urllib.parse.urljoin(f"{base}{root}", h.split("#")[0])
        pu = urllib.parse.urlparse(u)
        if pu.netloc != urllib.parse.urlparse(base).netloc or not pu.path.startswith(root):
            continue
        if pu.path in (root, f"{root}about/") or pu.path.rsplit(".", 1)[-1] in ("css", "js", "jpg", "png", "svg", "ico"):
            continue
        total += 1
        part = pu.path[len(root):].split("/")[0]
        if part not in seen and len(picked) < 3:
            seen.add(part)
            picked.append(u)
    return total, picked


def check(site, base, pause):
    r = {"site": site, "flags": []}
    code, body = get(f"{base}/{site}/")
    r["front"] = code
    r["bytes"] = len(body)
    if code != 200:
        r["flags"].append(f"front page answered {code}")
        return r
    text = body.decode("utf-8", "replace")
    r["bar"] = 'id="ur-strip"' in text and "Senegal" in text  # Senegal is in the menu from bar version 10 on
    r["links"], picks = internal_links(site, base, body)
    r["followed"] = {}
    for u in picks:
        time.sleep(pause)
        c, _ = get(u)
        r["followed"][u] = c
    time.sleep(pause)
    r["about"], _ = get(f"{base}/{site}/about/")
    return r


def compare(r, old):
    if r["front"] == 200:
        if not r.get("bar"):
            r["flags"].append("the shared bar (menu with Senegal) is missing")
        for u, c in r.get("followed", {}).items():
            if c != 200:
                r["flags"].append(f"link {u} answered {c}")
        if old:
            if old.get("about") == 200 and r["about"] != 200:
                r["flags"].append(f"About page was 200, now {r['about']}")
            for k, what in (("links", "internal links"), ("bytes", "page size")):
                if old.get(k) and r[k] < old[k] * (1 - DROP):
                    r["flags"].append(f"front page {what} fell from {old[k]} to {r[k]}")
    return r


def send_mail(to, subject, body):
    """Hand a plain message to the local sendmail. Returns True when sendmail accepted it."""
    msg = f"To: {to}\nFrom: usaid-monitor@wbm-studio170.local\nSubject: {subject}\n\n{body}\n"
    try:
        subprocess.run(["/usr/sbin/sendmail", "-t", "-i"], input=msg.encode(), check=True, timeout=60)
        return True
    except Exception as e:
        print("could not send mail:", e, file=sys.stderr)
        return False


def send_ntfy(topic_file, title, body):
    """Push a notification through ntfy.sh. The topic (a long random string) is read from a file on the studio."""
    try:
        topic = open(topic_file).read().strip()
        req = urllib.request.Request(f"https://ntfy.sh/{topic}", data=body.encode(),
                                     headers={"Title": title, "User-Agent": UA, "Priority": "high", "Tags": "warning"})
        urllib.request.urlopen(req, timeout=30).read()
        return True
    except Exception as e:
        print("could not send ntfy:", e, file=sys.stderr)
        return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="https://wayback-labs.sf.archive.org")
    ap.add_argument("--out", required=True)
    ap.add_argument("--baseline", required=True)
    ap.add_argument("--pause", type=float, default=0.3)
    ap.add_argument("--mail-to", help="send a message here when any site is flagged")
    ap.add_argument("--ntfy-file", help="file holding the ntfy.sh topic; push there when any site is flagged")
    ap.add_argument("--test-mail", action="store_true", help="send one test message to --mail-to and stop")
    a = ap.parse_args()
    if a.test_mail and a.ntfy_file:
        sys.exit(0 if send_ntfy(a.ntfy_file, "USAID, Rebuilt monitor: test",
                                "Test of the nightly monitor's alert. If you see this, alerts reach you.") else 1)
    if a.test_mail:
        ok = send_mail(a.mail_to, "USAID, Rebuilt monitor: test message",
                       "This is a test of the nightly monitor's alert. If you can read it, alerts reach you.")
        sys.exit(0 if ok else 1)
    try:
        baseline = json.load(open(a.baseline))
    except Exception:
        baseline = {}
    rows = []
    for site in rebuilt_strip.SITES:
        r = compare(check(site, a.base, a.pause), baseline.get(site))
        rows.append(r)
        print(("FLAG " if r["flags"] else "ok   ") + site + ("  " + "; ".join(r["flags"]) if r["flags"] else ""), flush=True)
        time.sleep(a.pause)
    flagged = [r for r in rows if r["flags"]]
    report = {"checked": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "sites": len(rows), "flagged": len(flagged), "rows": rows}
    json.dump(report, open(a.out, "w"), indent=1)
    if not flagged:
        os.makedirs(os.path.dirname(os.path.abspath(a.baseline)), exist_ok=True)
        json.dump({r["site"]: {k: r.get(k) for k in ("front", "about", "links", "bytes")} for r in rows}, open(a.baseline, "w"))
    print(f"{len(rows)} sites, {len(flagged)} flagged")
    if flagged and a.ntfy_file:
        send_ntfy(a.ntfy_file, f"USAID, Rebuilt: {len(flagged)} of {len(rows)} sites flagged",
                  "\n".join(f"{r['site']}: " + "; ".join(r["flags"]) for r in flagged)[:3500])
    if flagged and a.mail_to:
        lines = [f"{r['site']}: " + "; ".join(r["flags"]) for r in flagged]
        send_mail(a.mail_to, f"USAID, Rebuilt: {len(flagged)} of {len(rows)} sites flagged",
                  "The nightly check found:\n\n" + "\n".join(lines) + f"\n\nFull report: {os.path.abspath(a.out)} on the studio.")
    sys.exit(1 if flagged else 0)


if __name__ == "__main__":
    main()
