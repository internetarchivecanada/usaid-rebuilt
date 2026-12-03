# Security and accessibility checks

**Status: not passing.** 3 of 3 checks have open items. Each one below has a recommended fix. Make the fixes, then re-run the explorer-checks skill. This file is replaced on every run.

| | |
|---|---|
| Explorer | https://github.com/internetarchivecanada/usaid-rebuilt |
| Commit | `668c98fcd3` on `explorer-checks` |
| Date | 2026-12-03 |
| Pages checked | `public/`, `public/about.html`, `public/search/`, `public/404.html` |
| Served from | repository root, served locally |
| Live site (headers) | https://wayback-labs.sf.archive.org/usaid-rebuilt/ |
| Standard | WCAG 2.2 Level AA |
| Security references | OWASP Top 10:2025 and ASVS 5.0.0 |
| Tools | axe-core 4.14.1, html5lib, ruff, bandit, pip-audit, headless Chromium |
| Reviewed by | Claude (claude-fable-5-2) via the explorer-checks skill |
| Skill version | 2026.11.30.1 |

## Summary

| Check | Result | Must fix | Needs review | Advisory |
|---|---|---:|---:|---:|
| Code validity | **Not passing** | 20 | 0 | 0 |
| Code security | **Not passing** | 1 | 0 | 2 |
| Accessibility (WCAG 2.2 AA) | **Not passing** | 2 | 0 | 0 |

## What a pass means

Each check combines automated tools with a review of the code and pages against a written checklist. A pass means neither found anything open on the date and commit above. The standards are met as far as those checks can establish: it is a self-assessment, not third-party certification. Automated testing finds a minority of accessibility barriers. Testing with people who use assistive technology is still worth doing, and a change to the explorer needs a re-run.

## Code validity

### `V-997685` Link to a file that is not in the repository: /usaid-www/search

- **Must fix** · found by explorer-checks
- **Where:** `public/search/index.html:101`

**Recommended fix:** Point the link at a file that exists, or add the file. If it is generated at build time, say so in the README and re-run with the build output present.

### `V-31a3bf` Link to a file that is not in the repository: /usaid-archives/search

- **Must fix** · found by explorer-checks
- **Where:** `public/search/index.html:101`

**Recommended fix:** Point the link at a file that exists, or add the file. If it is generated at build time, say so in the README and re-run with the build output present.

### `V-c3c84d` Link to a file that is not in the repository: /neglecteddiseases/search/

- **Must fix** · found by explorer-checks
- **Where:** `public/search/index.html:101`

**Recommended fix:** Point the link at a file that exists, or add the file. If it is generated at build time, say so in the README and re-run with the build output present.

### `V-b63fc6` Link to a file that is not in the repository: /dec/search

- **Must fix** · found by explorer-checks
- **Where:** `public/search/index.html:101`

**Recommended fix:** Point the link at a file that exists, or add the file. If it is generated at build time, say so in the README and re-run with the build output present.

### `V-778fb6` Link to a file that is not in the repository: /ecd/search

- **Must fix** · found by explorer-checks
- **Where:** `public/search/index.html:101`

**Recommended fix:** Point the link at a file that exists, or add the file. If it is generated at build time, say so in the README and re-run with the build output present.

### `V-e15d00` Link to a file that is not in the repository: /usaid-ddl/datasets

- **Must fix** · found by explorer-checks
- **Where:** `public/search/index.html:101`

**Recommended fix:** Point the link at a file that exists, or add the file. If it is generated at build time, say so in the README and re-run with the build output present.

### `V-75f31c` Link to a file that is not in the repository: /usaid-results/countries

- **Must fix** · found by explorer-checks
- **Where:** `public/search/index.html:101`

**Recommended fix:** Point the link at a file that exists, or add the file. If it is generated at build time, say so in the README and re-run with the build output present.

### `V-33ee19` Link to a file that is not in the repository: /usaid-roadmaps/

- **Must fix** · found by explorer-checks
- **Where:** `public/search/index.html:101`

**Recommended fix:** Point the link at a file that exists, or add the file. If it is generated at build time, say so in the README and re-run with the build output present.

### `V-0e280d` Link to a file that is not in the repository: /usaid-idea/indicators

- **Must fix** · found by explorer-checks
- **Where:** `public/search/index.html:101`

**Recommended fix:** Point the link at a file that exists, or add the file. If it is generated at build time, say so in the README and re-run with the build output present.

### `V-e97397` Link to a file that is not in the repository: /usaid/search

- **Must fix** · found by explorer-checks
- **Where:** `public/search/index.html:101`

**Recommended fix:** Point the link at a file that exists, or add the file. If it is generated at build time, say so in the README and re-run with the build output present.

### `V-dee988` Link to a file that is not in the repository: /usaid-www/search

- **Must fix** · found by explorer-checks
- **Where:** `public/search/index.html:95`

**Recommended fix:** Point the link at a file that exists, or add the file. If it is generated at build time, say so in the README and re-run with the build output present.

### `V-33729c` Link to a file that is not in the repository: /usaid-archives/search

- **Must fix** · found by explorer-checks
- **Where:** `public/search/index.html:95`

**Recommended fix:** Point the link at a file that exists, or add the file. If it is generated at build time, say so in the README and re-run with the build output present.

### `V-31183a` Link to a file that is not in the repository: /neglecteddiseases/search/

- **Must fix** · found by explorer-checks
- **Where:** `public/search/index.html:95`

**Recommended fix:** Point the link at a file that exists, or add the file. If it is generated at build time, say so in the README and re-run with the build output present.

### `V-da0366` Link to a file that is not in the repository: /dec/search

- **Must fix** · found by explorer-checks
- **Where:** `public/search/index.html:95`

**Recommended fix:** Point the link at a file that exists, or add the file. If it is generated at build time, say so in the README and re-run with the build output present.

### `V-e30e4e` Link to a file that is not in the repository: /ecd/search

- **Must fix** · found by explorer-checks
- **Where:** `public/search/index.html:95`

**Recommended fix:** Point the link at a file that exists, or add the file. If it is generated at build time, say so in the README and re-run with the build output present.

### `V-76da3c` Link to a file that is not in the repository: /usaid-ddl/datasets

- **Must fix** · found by explorer-checks
- **Where:** `public/search/index.html:95`

**Recommended fix:** Point the link at a file that exists, or add the file. If it is generated at build time, say so in the README and re-run with the build output present.

### `V-01edb5` Link to a file that is not in the repository: /usaid-results/countries

- **Must fix** · found by explorer-checks
- **Where:** `public/search/index.html:95`

**Recommended fix:** Point the link at a file that exists, or add the file. If it is generated at build time, say so in the README and re-run with the build output present.

### `V-fabdb5` Link to a file that is not in the repository: /usaid-roadmaps/

- **Must fix** · found by explorer-checks
- **Where:** `public/search/index.html:95`

**Recommended fix:** Point the link at a file that exists, or add the file. If it is generated at build time, say so in the README and re-run with the build output present.

### `V-6f3f2f` Link to a file that is not in the repository: /usaid-idea/indicators

- **Must fix** · found by explorer-checks
- **Where:** `public/search/index.html:95`

**Recommended fix:** Point the link at a file that exists, or add the file. If it is generated at build time, say so in the README and re-run with the build output present.

### `V-bd7848` Link to a file that is not in the repository: /usaid/search

- **Must fix** · found by explorer-checks
- **Where:** `public/search/index.html:95`

**Recommended fix:** Point the link at a file that exists, or add the file. If it is generated at build time, say so in the README and re-run with the build output present.

## Code security

### `S-1cb936` The search page uses the links each rebuild sends back as they come

- **Must fix** · found by review · OWASP A05 · V1
- **Where:** `tools/search.js (section(): x.url and r.more become href)`

```text
Each rebuild's /search.json answer, and the NeglectedDiseases search index, supply the address of every result. search.js sets them as href without looking at them. They come from our own sites on the same host, so nothing is wrong today, but a 'javascript:' or off-site address in an answer would be followed as given. Text is safe: every title and note goes in as textContent.
```

**Recommended fix:** In tools/search.js keep a result only if its address is a path on this site (starts with '/' and not '//'); fall back to the rebuild's own search page for 'more'. Rebuild with tools/build.py.

<details><summary>Manual checklist (5 pass, 1 fail, 4 n/a)</summary>

| Item | Result | Note |
|---|---|---|
| No secrets (A07 · V13) | pass | Build scripts, one browser script, static HTML, JPEG covers and a Caddy 404 handler; no keys, tokens or passwords. gitleaks-style scan in the automated run found none. |
| Untrusted data is escaped (A05 · V1) | pass | tools/build.py writes every title and description through html.escape(). tools/search.js builds results with createElement, textContent and setAttribute only; the NeglectedDiseases excerpt is reduced to text with DOMParser before use. No innerHTML, no eval. |
| URLs from data are safe (A05 · V1) | fail | See the finding 'The search page uses the links each rebuild sends back as they come'. |
| Harvested data is validated (A08 · V2) | n/a | Nothing is harvested at build time. At run time a malformed answer makes that rebuild show under 'Could not be searched just now' (checked by pointing the page at a site that returns 404). |
| Third-party code is pinned (A08 · V3) | pass | No script or stylesheet from another host. The search page imports /neglecteddiseases/pagefind/pagefind.js, which is our own rebuild on the same host. |
| No mixed content (A04 · V12) | pass | Every absolute URL is https. |
| Dependencies are pinned and maintained (A03 · V15) | n/a | The build uses only the Python standard library; make_cover.py uses Pillow, run by hand once, not served. |
| Dependencies have no known vulnerabilities (A03 · V15) | n/a | No requirements file and no served dependencies. |
| Third parties a visitor's browser contacts (V3) | pass | The pages themselves contact only wayback-labs.sf.archive.org. On the live site the studio adds its own page-view counter at apollo.archive.org (an Internet Archive host) to every tile; it is not in this repository. |
| What Pages publishes (A01 · V13) | n/a | Not on GitHub Pages; the repository is public and the studio serves public/ only. |

</details>

## Accessibility (WCAG 2.2 AA)

### `A-6f1714` The bar's menu button shows no focus ring on NeglectedDiseases pages

- **Must fix** · found by review · WCAG 2.4.7, 1.4.11
- **Where:** `shared/rebuilt_strip.py (CSS, the two :focus-visible rules); seen on https://wayback-labs.sf.archive.org/neglecteddiseases/`

```text
Tabbing to 'All rebuilt sites' there gives a computed outline of 'solid 0px rgb(255, 255, 255)'. That site's own style.css has ':focus {outline: 0 solid #fff !important}', which beats the bar's rule. The bar's links there get that site's ring instead, 2px rgb(94, 158, 214): about 2.9:1 on the white menu panel, under the 3:1 a focus ring needs. On the other nine rebuilds every one of the bar's 14 stops shows the bar's own 2px ring (tabbed through on four kinds of page).
```

**Recommended fix:** In shared/rebuilt_strip.py make both focus rules win on any host page: '#ur-strip a:focus-visible,#ur-strip summary:focus-visible{outline:2px solid #ffd166 !important;outline-offset:2px !important}' and '#ur-strip .ur-panel a:focus-visible{outline-color:#0b4f8a !important}'. Then run tools/sync_strip.py and redeploy the rebuilds.

### `A-d21083` With the bar's menu left open, the next page links a keyboard user reaches are hidden under it

- **Must fix** · found by review · WCAG 2.4.11
- **Where:** `shared/rebuilt_strip.py (the details menu); seen on /dec/doc/PA00JWVF, /usaid-results/country/KEN and /usaid/sites`

```text
Opened the menu with Enter, tabbed on past its last link: of the first six page links focused, 4 were wholly under the open panel on the document library (Search, Browse, About), 3 on Dollars to Results, 2 on the Website Explorer. Escape does not close the menu; only going back to the button does.
```

**Recommended fix:** Add a few lines of script to the bar in shared/rebuilt_strip.py: close the menu when focus leaves it, when Escape is pressed (focus returns to the button), and on a click outside it. The menu still opens and closes without script.

<details><summary>Manual checklist (20 pass, 3 fail, 3 n/a)</summary>

| Item | Result | Note |
|---|---|---|
| 1.1.1 Non-text content | pass | Logo alt 'Internet Archive'; card covers alt='' because the heading below names the same rebuild. The search page adds no images. |
| 1.3.1 Info and relationships | pass | Search page: one h1, an h2 per rebuild with matches, results in an ordered list, the box has a visible <label for=q>. Bar: a nav landmark named 'USAID, Rebuilt', lists under plain-text group names. |
| 1.3.2 Meaningful sequence | pass | Results are placed in the page's fixed order whatever order the answers arrive in; the bar is first in the DOM on every rebuild (after the skip link where a site has one). |
| 1.4.1 Use of color | pass | Links are underlined on the hub; in the bar the current site is marked in words, '(this site)'. |
| 1.4.3 Contrast (minimum) | pass | axe-core: no contrast violation on the four hub pages, on the search page with results (light and dark, 1280 and 320 px), or inside the bar on six kinds of page with the menu closed and open. At 320 px axe could not decide three menu links because the open panel overlaps the page; measured instead:  |
| 1.4.11 Non-text contrast | fail | Hub: 3 px accent ring passes. Bar: its own ring passes (#ffd166 on #14213d; #0b4f8a on the white panel), but on NeglectedDiseases the site's ring is used and is under 3:1 on the panel. See the focus-ring finding. |
| 1.4.4 Resize text / 1.4.12 Text spacing | pass | Nothing clips at 320 px, which is narrower than 200% zoom of a 1280 px window; the bar wraps to two rows (64 px) instead of clipping. |
| 1.4.10 Reflow | pass | No sideways scroll at 320 px on index, about, search (empty and with nine result sections) or 404. The bar itself stays inside the screen on all six kinds of page; where a rebuild's own page scrolls sideways (Dollars to Results country page, Explorer site list) the bar is not the cause. |
| 2.1.1 Keyboard | pass | Search: Tab to the box, Enter submits. Bar: 14 stops reached by Tab on four kinds of page; Enter on the button opens and closes the menu. |
| 2.1.2 No keyboard trap | pass | Focus leaves the open menu with Tab in both directions. |
| 2.4.1 Bypass blocks | pass | Hub pages have a skip link to #main. The bar adds three stops ahead of each rebuild's content; the Explorer's skip link comes before it. Rebuilds without a skip link of their own are noted for their owners, not counted here. |
| 2.4.3 Focus order | pass | Skip link, logo, title, nav, then the search box; on the search page the box takes focus on load, which suits a page whose one job is that box. |
| 2.4.4 Link purpose | pass | Each result link is the result's title; 'See all of them in <site>' and 'Search inside its documents' name their target. |
| 2.4.6 Headings and labels | pass | Result headings are the rebuilds' names with the count; the box is labelled 'Search all ten rebuilt sites at once'. |
| 2.4.7 Focus visible | fail | Hub pages pass (3 px outline on links, box and button). Bar: passes on nine rebuilds, fails on NeglectedDiseases. See the focus-ring finding. |
| 2.4.11 Focus not obscured | fail | Hub pages have nothing sticky. Bar: the open menu covers the page links that follow it. See the finding. |
| 2.5.8 Target size | pass | axe-core target-size: no violation on the search results or in the bar; the bar's links and button are at least 24 px tall (measured 27 px). |
| 1.4.13 Content on hover or focus | n/a | The menu opens on activation, not on hover or focus. |
| 2.2.2 Pause, stop, hide | n/a | Results arrive once per search; nothing moves or repeats. |
| 3.1.1 Language of page | pass | lang='en' on every hub page. |
| 3.2.2 On input | pass | Typing does nothing by itself; the search runs on submit, as a plain GET with its own address. |
| 3.3.2 Labels or instructions | pass | Visible label and an example in the placeholder; the label does not rely on the placeholder. |
| 4.1.2 Name, role, value | pass | Native form controls and a native details/summary; current nav item has aria-current='page', the current site in the bar aria-current='true'. |
| 4.1.3 Status messages | pass | The line under the box is role='status' and reports progress and the outcome ('Matches in 9 of 10 rebuilt sites'). |
| Media (1.2.x, 1.4.2) | n/a | No audio or video. |
| Rest of WCAG 2.2 A and AA | pass | Titles name each page and the search words (2.4.2); the nav is in the same order on every page (3.2.3); Feedback and About stay in the same place (3.2.6); errors: an empty search is simply not sent (3.3.1 n/a). |

</details>

## Advisory (2)

Optional. These items never block a pass.

| Id | Check | Item | Where | Reference | Suggestion |
|---|---|---|---|---|---|
| `S-2146b5` | security | No content-security-policy header | `https://wayback-labs.sf.archive.org/usaid-rebuilt/` | A02:2025 · ASVS V3 | Set it; it limits the damage of any XSS that gets through; a <meta http-equiv> CSP works on static hosts. |
| `S-bcd479` | security | Page contacts a third party: wayback-labs.sf.archive.org | `/public/404.html` | ASVS V3 | Every visitor's IP address and the page they are on go to this host. Serve the file from the explorer itself (fonts and libraries can be vendored), or keep it and say so in the review. |

<!-- explorer-checks:state {"passing": false, "date": "2026-12-03", "commit": "668c98fcd3f65d198ed658bbcc7ed10e8a9e540c", "open": ["A-6f1714", "A-d21083", "S-1cb936", "V-01edb5", "V-0e280d", "V-31183a", "V-31a3bf", "V-33729c", "V-33ee19", "V-6f3f2f", "V-75f31c", "V-76da3c", "V-778fb6", "V-997685", "V-b63fc6", "V-bd7848", "V-c3c84d", "V-da0366", "V-dee988", "V-e15d00", "V-e30e4e", "V-e97397", "V-fabdb5"], "titles": {"V-dee988": "Link to a file that is not in the repository: /usaid-www/search", "V-33729c": "Link to a file that is not in the repository: /usaid-archives/search", "V-31183a": "Link to a file that is not in the repository: /neglecteddiseases/search/", "V-da0366": "Link to a file that is not in the repository: /dec/search", "V-e30e4e": "Link to a file that is not in the repository: /ecd/search", "V-76da3c": "Link to a file that is not in the repository: /usaid-ddl/datasets", "V-01edb5": "Link to a file that is not in the repository: /usaid-results/countries", "V-fabdb5": "Link to a file that is not in the repository: /usaid-roadmaps/", "V-6f3f2f": "Link to a file that is not in the repository: /usaid-idea/indicators", "V-bd7848": "Link to a file that is not in the repository: /usaid/search", "V-997685": "Link to a file that is not in the repository: /usaid-www/search", "V-31a3bf": "Link to a file that is not in the repository: /usaid-archives/search", "V-c3c84d": "Link to a file that is not in the repository: /neglecteddiseases/search/", "V-b63fc6": "Link to a file that is not in the repository: /dec/search", "V-778fb6": "Link to a file that is not in the repository: /ecd/search", "V-e15d00": "Link to a file that is not in the repository: /usaid-ddl/datasets", "V-75f31c": "Link to a file that is not in the repository: /usaid-results/countries", "V-33ee19": "Link to a file that is not in the repository: /usaid-roadmaps/", "V-0e280d": "Link to a file that is not in the repository: /usaid-idea/indicators", "V-e97397": "Link to a file that is not in the repository: /usaid/search", "A-6f1714": "The bar's menu button shows no focus ring on NeglectedDiseases pages", "A-d21083": "With the bar's menu left open, the next page links a keyboard user reaches are hidden under it", "S-1cb936": "The search page uses the links each rebuild sends back as they come"}} -->
