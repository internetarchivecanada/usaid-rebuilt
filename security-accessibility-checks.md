# Security and accessibility checks

**Status: passing.** All three checks passed on 2026-11-30 at commit `49eddbffc3`. Nothing is open. Advisory items below are optional.

> The checkout had uncommitted changes when this ran, so it describes a working tree, not a commit.

| | |
|---|---|
| Explorer | https://github.com/internetarchivecanada/usaid-rebuilt |
| Commit | `49eddbffc3` on `explorer-checks` |
| Date | 2026-11-30 |
| Pages checked | `public/`, `public/about.html`, `public/404.html` |
| Served from | repository root, served locally |
| Live site (headers) | https://wayback-labs.sf.archive.org/usaid-rebuilt/ |
| Standard | WCAG 2.2 Level AA |
| Security references | OWASP Top 10:2025 and ASVS 5.0.0 |
| Tools | axe-core 4.14.1, html5lib, ruff, bandit, pip-audit, headless Chromium |
| Reviewed by | Claude (claude-opus-5-5) via the explorer-checks skill |
| Skill version | 2026.11.30.1 |

## Summary

| Check | Result | Must fix | Needs review | Advisory |
|---|---|---:|---:|---:|
| Code validity | Pass | 0 | 0 | 0 |
| Code security | Pass | 0 | 0 | 2 |
| Accessibility (WCAG 2.2 AA) | Pass | 0 | 0 | 0 |

## Standards met

Checked November 30, 2026 at commit `49eddbffc3`, on the pages listed above:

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

<details><summary>Manual checklist (5 pass, 0 fail, 5 n/a)</summary>

| Item | Result | Note |
|---|---|---|
| No secrets (A07 · V13) | pass | Repository holds a build script, a cover script, static HTML, JPEG covers and a Caddy 404 handler; no keys, tokens or passwords. |
| Untrusted data is escaped (A05 · V1) | pass | No JavaScript in the pages. tools/build.py writes every title and description through html.escape(); all values are literals in GROUPS. |
| URLs from data are safe (A05 · V1) | pass | Every href is a literal in build.py: relative in-site paths, https://wayback-labs.sf.archive.org/<name>/, archive.org, web.archive.org and a mailto. |
| Harvested data is validated (A08 · V2) | n/a | Nothing is harvested; the page text is written by hand in build.py. |
| Third-party code is pinned (A08 · V3) | n/a | The pages load no scripts or stylesheets from elsewhere. |
| No mixed content (A04 · V12) | pass | Every absolute URL is https. |
| Dependencies are pinned and maintained (A03 · V15) | n/a | The build uses only the Python standard library; make_cover.py uses Pillow, run by hand once to make the tile cover, not served. |
| Dependencies have no known vulnerabilities (A03 · V15) | n/a | No requirements file and no served dependencies. |
| Third parties a visitor's browser contacts (V3) | pass | The pages themselves contact only wayback-labs.sf.archive.org (the 404 page loads the logo by full address from the same host). On the live site the studio adds Internet Archive analytics to every service: Umami on the same host and Matomo at apollo.archive.org, an Internet Archive host, with cookie |
| What Pages publishes (A01 · V13) | n/a | Not on GitHub Pages; the repository is public and served from public/ only. |

</details>

## Accessibility (WCAG 2.2 AA)

No open items.

<details><summary>Manual checklist (20 pass, 0 fail, 6 n/a)</summary>

| Item | Result | Note |
|---|---|---|
| 1.1.1 Non-text content | pass | Logo alt 'Internet Archive'. Card covers have alt='' because the card heading right below names the same rebuild; the covers repeat the title in a picture. |
| 1.3.1 Info and relationships | pass | One h1, an h2 per group, an h3 per card; cards are list items in a ul; header, nav, main and footer landmarks. |
| 1.3.2 Meaningful sequence | pass | DOM order is image, badge, heading, description, 'Open'; reads sensibly without CSS. |
| 1.4.1 Use of color | pass | Links in text are underlined; the 'Under construction' badge is a word, not a colour. |
| 1.4.11 Non-text contrast | pass | Focus ring is 3 px in the accent colour #a8431c on #fbfaf6 cards and the cream page. |
| 1.4.4 Resize text / 1.4.12 Text spacing | pass | At 200% zoom at 640 px nothing overflows (scrollWidth equals viewport width). |
| 1.4.10 Reflow | pass | At 320 px index and about have no horizontal scroll; the grid drops to one column under 760 px. |
| 1.4.3 Contrast (minimum) | pass | axe-core reported no contrast violations on the three pages; muted text #5a5f6b on cream checked by axe. |
| 2.4.4 Link purpose | pass | Each card has one link, its full title; the decorative 'Open →' is aria-hidden. |
| 2.4.6 Headings and labels | pass | Group headings name the kind of rebuild and give the count. |
| 3.1.1 Language of page | pass | lang='en' on every page. |
| 2.1.1 Keyboard | pass | Only links; all reachable by Tab. |
| 2.1.2 No keyboard trap | pass | No widgets. |
| 2.4.1 Bypass blocks | pass | Skip link to #main, and landmarks. |
| 2.4.3 Focus order | pass | Tabbed through: skip link, logo, title, nav, jump links, then cards in reading order. |
| 2.4.7 Focus visible | pass | Text links get a 3 px outline. Cards: the full-card overlay gets a 3 px ring and the title is underlined (fixed in 8769507; seen in the browser). |
| 2.4.11 Focus not obscured | pass | No sticky header or footer. |
| 2.5.8 Target size | pass | Cards are the whole card; nav links are 16 px text with padding, and inline links are exempt. |
| 1.4.13 Content on hover or focus | n/a | Hover only lifts the card; no content appears. |
| 2.2.2 Pause, stop, hide | n/a | Nothing moves or updates. |
| 3.2.2 On input | n/a | No inputs. |
| 3.3.2 Labels or instructions | n/a | No search box or filters. |
| 4.1.2 Name, role, value | pass | No custom widgets; the current nav item has aria-current='page'. |
| 4.1.3 Status messages | n/a | No dynamic messages. |
| Media (1.2.x, 1.4.2) | n/a | No audio or video. |
| Rest of WCAG 2.2 A and AA | pass | Titles name each page (2.4.2); nav repeats in the same order on every page (3.2.3); Feedback link and About in the same place (3.2.6); text is text (1.4.5); works in both orientations (1.3.4); no shortcuts, time limits, flashing, gestures, dragging, forms or sign-in. |

</details>

## Advisory (2)

Optional. These items never block a pass.

| Id | Check | Item | Where | Reference | Suggestion |
|---|---|---|---|---|---|
| `S-2146b5` | security | No content-security-policy header | `https://wayback-labs.sf.archive.org/usaid-rebuilt/` | A02:2025 · ASVS V3 | Set it; it limits the damage of any XSS that gets through; a <meta http-equiv> CSP works on static hosts. |
| `S-bcd479` | security | Page contacts a third party: wayback-labs.sf.archive.org | `/public/404.html` | ASVS V3 | Every visitor's IP address and the page they are on go to this host. Serve the file from the explorer itself (fonts and libraries can be vendored), or keep it and say so in the review. |

<!-- explorer-checks:state {"passing": true, "date": "2026-11-30", "commit": "49eddbffc378aab212ece84e55b18f00655b8add", "open": [], "titles": {}} -->
