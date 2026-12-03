# Security and accessibility checks

**Status: passing.** All three checks passed on 2026-12-03 at commit `61607ba4f9`. Nothing is open. Advisory items below are optional.

| | |
|---|---|
| Explorer | https://github.com/internetarchivecanada/usaid-rebuilt |
| Commit | `61607ba4f9` on `explorer-checks` |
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
| Code validity | Pass | 0 | 0 | 0 |
| Code security | Pass | 0 | 0 | 2 |
| Accessibility (WCAG 2.2 AA) | Pass | 0 | 0 | 0 |

## Standards met

Checked December 3, 2026 at commit `61607ba4f9`, on the pages listed above:

- **WCAG 2.2 Level AA**: every Level A and AA success criterion, by automated tests and a manual review of each criterion (checklists under each check below).
- **WCAG 2.1 Level AA** and **WCAG 2.0 Level AA**, which WCAG 2.2 includes. 4.1.1 Parsing, dropped from 2.2 but still in 2.0 and 2.1, is covered by the code validity check (no HTML parse errors, no duplicate ids).
- These are the web content requirements of **Section 508** (US federal; WCAG 2.0 AA) and **EN 301 549** clause 9 (WCAG 2.1 AA).
- Security was checked against the OWASP Top 10:2025 risks and ASVS 5.0.0 chapters that apply to an explorer; each finding and checklist item names its category. That is not an ASVS verification at any level.

## What a pass means

Each check combines automated tools with a review of the code and pages against a written checklist. A pass means neither found anything open on the date and commit above. The standards are met as far as those checks can establish: it is a self-assessment, not third-party certification. Automated testing finds a minority of accessibility barriers. Testing with people who use assistive technology is still worth doing, and a change to the explorer needs a re-run.

## Code validity

No open items.

## Code security

No open items.

<details><summary>Manual checklist (6 pass, 0 fail, 4 n/a)</summary>

| Item | Result | Note |
|---|---|---|
| No secrets (A07 · V13) | pass | Build scripts, one browser script, static HTML, JPEG covers and a Caddy 404 handler; no keys, tokens or passwords. gitleaks-style scan in the automated run found none. |
| Untrusted data is escaped (A05 · V1) | pass | tools/build.py writes every title and description through html.escape(). tools/search.js builds results with createElement, textContent and setAttribute only; the NeglectedDiseases excerpt is reduced to text with DOMParser before use. No innerHTML, no eval. |
| URLs from data are safe (A05 · V1) | pass | Every literal href is a relative in-site path, an https address or a mailto. Addresses that arrive in a rebuild's search answer are used only if sitePath() in tools/search.js accepts them: a path starting with one slash. Tried by hand: '//host/x', 'javascript:…', 'https://…', '/\host' and non-string |
| Harvested data is validated (A08 · V2) | n/a | Nothing is harvested at build time. At run time a malformed answer makes that rebuild show under 'Could not be searched just now' (checked by pointing the page at a site that returns 404). |
| Third-party code is pinned (A08 · V3) | pass | No script or stylesheet from another host. The search page imports /neglecteddiseases/pagefind/pagefind.js, which is our own rebuild on the same host. |
| No mixed content (A04 · V12) | pass | Every absolute URL is https. |
| Dependencies are pinned and maintained (A03 · V15) | n/a | The build uses only the Python standard library; make_cover.py uses Pillow, run by hand once, not served. |
| Dependencies have no known vulnerabilities (A03 · V15) | n/a | No requirements file and no served dependencies. |
| Third parties a visitor's browser contacts (V3) | pass | The pages themselves contact only wayback-labs.sf.archive.org. On the live site the studio adds its own page-view counter at apollo.archive.org (an Internet Archive host) to every tile; it is not in this repository. |
| What Pages publishes (A01 · V13) | n/a | Not on GitHub Pages; the repository is public and the studio serves public/ only. |

</details>

## Accessibility (WCAG 2.2 AA)

No open items.

<details><summary>Manual checklist (24 pass, 0 fail, 3 n/a)</summary>

| Item | Result | Note |
|---|---|---|
| 1.1.1 Non-text content | pass | Logo alt 'Internet Archive'; card covers alt='' because the heading below names the same rebuild. The search page adds no images. |
| 1.3.1 Info and relationships | pass | Search page: one h1, an h2 per rebuild with matches, results in an ordered list, the box has a visible <label for=q>. Bar: a nav landmark named 'USAID, Rebuilt', lists under plain-text group names. |
| 1.3.2 Meaningful sequence | pass | Results are placed in the page's fixed order whatever order the answers arrive in; the bar is first in the DOM on every rebuild (after the skip link where a site has one). |
| 1.4.1 Use of color | pass | Links are underlined on the hub; in the bar the current site is marked in words, '(this site)'. |
| 1.4.3 Contrast (minimum) | pass | axe-core: no contrast violation on the four hub pages, on the search page with results (light and dark, 1280 and 320 px), or inside the version 3 bar on six kinds of page with the menu closed and open. Bar text: white on #a8431c 6.0:1, tagline #fff3ea 5.5:1. Where the open menu overlaps the page axe |
| 1.4.11 Non-text contrast | pass | Hub: 3 px accent ring. Bar (version 3, a rust band #a8431c): its ring is white on the band (6.0:1) and #7a2f12 on the white menu (9.4:1), and shows on every host page including NeglectedDiseases, where the site's own rule used to win (measured there: 'solid 2px rgb(255, 255, 255)' on the button, 'so |
| 1.4.4 Resize text / 1.4.12 Text spacing | pass | Nothing clips at 320 px, which is narrower than 200% zoom of a 1280 px window; the bar wraps to two rows (80 px at 375 px wide) instead of clipping. |
| 1.4.10 Reflow | pass | No sideways scroll at 320 px on index, about, search (empty and with nine result sections) or 404. The bar itself stays inside the screen on all six kinds of page; where a rebuild's own page scrolls sideways (Dollars to Results country page, Explorer site list) the bar is not the cause. |
| 2.1.1 Keyboard | pass | Search: Tab to the box, Enter submits. Bar: 14 stops reached by Tab; Enter and Space open the menu, Enter closes it, Escape closes it from inside. |
| 2.1.2 No keyboard trap | pass | Focus leaves the open menu with Tab in both directions; the menu closes behind it. |
| 2.4.1 Bypass blocks | pass | Hub pages have a skip link to #main. The bar adds three stops ahead of each rebuild's content; the Explorer's skip link comes before it. Rebuilds without a skip link of their own are noted for their owners, not counted here. |
| 2.4.3 Focus order | pass | Skip link, logo, title, nav, then the search box; on the search page the box takes focus on load, which suits a page whose one job is that box. |
| 2.4.4 Link purpose | pass | Each result link is the result's title; 'See all of them in <site>' and 'Search inside its documents' name their target. |
| 2.4.6 Headings and labels | pass | Result headings are the rebuilds' names with the count; the box is labelled 'Search all ten rebuilt sites at once'. |
| 2.4.7 Focus visible | pass | Hub pages: 3 px outline on links, box and button. Bar version 3: tabbed through with a real keyboard on a local copy of four kinds of page (NeglectedDiseases with that site's own styles, a captured usaid.gov page, the document library, the Explorer): 14 stops, none without a ring. |
| 2.4.11 Focus not obscured | pass | Hub pages have nothing sticky. Bar: the menu now closes when focus leaves it, so of the first six page links reached after the bar none is under it on the document library, Dollars to Results or the Explorer (was 4, 3 and 2). Escape closes it and returns focus to its button; a click outside closes i |
| 2.5.8 Target size | pass | axe-core target-size: no violation on the search results or in the bar; the bar's links and button are at least 24 px tall (the version 3 bar is 49 px tall). |
| 1.4.13 Content on hover or focus | n/a | The menu opens on activation, not on hover or focus. |
| 2.2.2 Pause, stop, hide | n/a | Results arrive once per search; nothing moves or repeats. |
| 3.1.1 Language of page | pass | lang='en' on every hub page. |
| 3.2.2 On input | pass | Typing does nothing by itself; the search runs on submit, as a plain GET with its own address. |
| 3.3.2 Labels or instructions | pass | Visible label and an example in the placeholder; the label does not rely on the placeholder. |
| 4.1.2 Name, role, value | pass | Native form controls and a native details/summary, whose open state the browser exposes; the script only sets that same 'open' property. Current nav item has aria-current='page', the current site in the bar aria-current='true'. |
| 4.1.3 Status messages | pass | The line under the box is role='status' and reports progress and the outcome ('Matches in 9 of 10 rebuilt sites'). |
| Media (1.2.x, 1.4.2) | n/a | No audio or video. |
| Rest of WCAG 2.2 A and AA | pass | Titles name each page and the search words (2.4.2); the nav is in the same order on every page (3.2.3); Feedback and About stay in the same place (3.2.6); errors: an empty search is simply not sent (3.3.1 n/a). |
| How the bar was checked | pass | The bar (shared/rebuilt_strip.py, version 3) is shown by the other rebuilds, not by the hub's own pages. It was checked on a local server running each rebuild's app with it, plus live NeglectedDiseases pages with the bar swapped in: axe-core with the menu closed and open, light and dark, 1280 and 32 |

</details>

## Advisory (2)

Optional. These items never block a pass.

| Id | Check | Item | Where | Reference | Suggestion |
|---|---|---|---|---|---|
| `S-2146b5` | security | No content-security-policy header | `https://wayback-labs.sf.archive.org/usaid-rebuilt/` | A02:2025 · ASVS V3 | Set it; it limits the damage of any XSS that gets through; a <meta http-equiv> CSP works on static hosts. |
| `S-bcd479` | security | Page contacts a third party: wayback-labs.sf.archive.org | `/public/404.html` | ASVS V3 | Every visitor's IP address and the page they are on go to this host. Serve the file from the explorer itself (fonts and libraries can be vendored), or keep it and say so in the review. |

<!-- explorer-checks:state {"passing": true, "date": "2026-12-03", "commit": "61607ba4f9de3300dc8406461c4e5265d7d8578a", "open": [], "titles": {}} -->
