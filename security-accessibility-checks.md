# Security and accessibility checks

**Status: passing.** All three checks passed on 2026-12-26 at commit `191ab4243d`. Nothing is open. Advisory items below are optional.

| | |
|---|---|
| Explorer | https://github.com/internetarchivecanada/usaid-rebuilt |
| Commit | `191ab4243d` on `explorer-checks` |
| Date | 2026-12-26 |
| Pages checked | `public/`, `public/about.html`, `public/search/`, `public/hosts/`, `public/404.html` |
| Served from | repository root, served locally |
| Live site (headers) | https://wayback-labs.sf.archive.org/usaid-rebuilt/ |
| Standard | WCAG 2.2 Level AA |
| Security references | OWASP Top 10:2025 and ASVS 5.0.0 |
| Tools | axe-core 4.14.1, html5lib, ruff, bandit, pip-audit, headless Chromium |
| Reviewed by | Claude (claude-sonnet-5-6) via the explorer-checks skill |
| Skill version | 2026.11.30.1 |

## Summary

| Check | Result | Must fix | Needs review | Advisory |
|---|---|---:|---:|---:|
| Code validity | Pass | 0 | 0 | 87 |
| Code security | Pass | 0 | 0 | 25 |
| Accessibility (WCAG 2.2 AA) | Pass | 0 | 0 | 0 |

## Standards met

Checked December 26, 2026 at commit `191ab4243d`, on the pages listed above:

- **WCAG 2.2 Level AA**: every Level A and AA success criterion, by automated tests and a manual review of each criterion (checklists under each check below).
- **WCAG 2.1 Level AA** and **WCAG 2.0 Level AA**, which WCAG 2.2 includes. 4.1.1 Parsing, dropped from 2.2 but still in 2.0 and 2.1, is covered by the code validity check (no HTML parse errors, no duplicate ids).
- These are the web content requirements of **Section 508** (US federal; WCAG 2.0 AA) and **EN 301 549** clause 9 (WCAG 2.1 AA).
- Security was checked against the OWASP Top 10:2025 risks and ASVS 5.0.0 chapters that apply to an explorer; each finding and checklist item names its category. That is not an ASVS verification at any level.

## What a pass means

Each check combines automated tools with a review of the code and pages against a written checklist. A pass means neither found anything open on the date and commit above. The standards are met as far as those checks can establish: it is a self-assessment, not third-party certification. Automated testing finds a minority of accessibility barriers. Testing with people who use assistive technology is still worth doing, and a change to the explorer needs a re-run.

## Code validity

No open items.

<details><summary>Cleared on review (4)</summary>

| Id | Item | Where | Why cleared |
|---|---|---|---|
| `V-cdf961` | JavaScript console on load | `/public/404.html` | Artifact of serving the branch from 127.0.0.1: 404.html names its fonts by their full live address, so the local copy is cross-origin. On the live site two missing addresses loaded the fonts (400, 600, 700) with no console error but the expected 404 (checked December 26, 2026). |
| `V-05342c` | JavaScript console on load | `/public/404.html` | Artifact of serving the branch from 127.0.0.1: 404.html names its fonts by their full live address, so the local copy is cross-origin. On the live site two missing addresses loaded the fonts (400, 600, 700) with no console error but the expected 404 (checked December 26, 2026). |
| `V-5d9fe0` | JavaScript console on load | `/public/404.html` | Artifact of serving the branch from 127.0.0.1: 404.html names its fonts by their full live address, so the local copy is cross-origin. On the live site two missing addresses loaded the fonts (400, 600, 700) with no console error but the expected 404 (checked December 26, 2026). |
| `V-c9bbf7` | JavaScript console on load | `/public/404.html` | Artifact of serving the branch from 127.0.0.1: 404.html names its fonts by their full live address, so the local copy is cross-origin. On the live site two missing addresses loaded the fonts (400, 600, 700) with no console error but the expected 404 (checked December 26, 2026). |

</details>

## Code security

No open items.

<details><summary>Manual checklist (7 pass, 0 fail, 14 n/a)</summary>

| Item | Result | Note |
|---|---|---|
| No secrets (A07 · V13) | pass | Build and database scripts, two browser scripts, static HTML, images, fonts; no keys, tokens or passwords found by the automated scan or a pattern search. |
| Untrusted data is escaped (A05 · V1) | pass | tools/build.py and shared/rebuilt_strip.py escape names, titles and descriptions; tools/search.js and the front page filter build with textContent and setAttribute. The hosts table writes years and rebuild names unescaped; all 429 rows of tools/hosts.json were checked to be years and [a-z0-9-] names |
| URLs from data are safe (A05 · V1) | pass | Links are relative, https or mailto; search answers pass sitePath() in tools/search.js. |
| Harvested data is validated (A08 · V2) | pass | db/live_sample.py now quotes harvested host names and addresses before they reach SQL; checked with a quoted test string against the database. The published pages are not built from that path. |
| Third-party code is pinned (A08 · V3) | pass | No script or stylesheet from another host; the typeface is now kept in public/fonts/. |
| No mixed content (A04 · V12) | pass | Every absolute URL a page loads is https. |
| Dependencies are pinned and maintained (A03 · V15) | n/a | No requirements file; the page build uses the Python standard library. Pillow and Playwright are used by hand-run tools only. |
| Dependencies have no known vulnerabilities (A03 · V15) | n/a | No served dependencies and no requirements file. |
| Third parties a visitor's browser contacts (V3) | pass | Only wayback-labs.sf.archive.org; on the live site the studio adds its page-view counter at apollo.archive.org. |
| What Pages publishes (A01 · V13) | n/a | Not on GitHub Pages; the studio serves public/ only, so db/ and tools/ are not served. |
| Server input is validated (A05 · V1) | n/a | The hub is static files; no server code of its own takes requests. |
| Response headers reflect no CR or LF (A05 · V1) | n/a | The hub is static files; no server code of its own takes requests. |
| Configuration is safe to serve (A02 · V13) | n/a | The hub is static files; no server code of its own takes requests. |
| Errors are handled and do not leak (A10 · V16) | n/a | The hub is static files; no server code of its own takes requests. |
| Commands built from data (A05 · V1) | n/a | The hub is static files; no server code of its own takes requests. |
| Who can write (A01 · V8, CSRF V3) | n/a | No contributions or uploads. |
| Fetches of submitted URLs (A01 · V1, V5) | n/a | No contributions or uploads. |
| Scope of writes (A06 · V5) | n/a | No contributions or uploads. |
| Limits (V2) | n/a | No contributions or uploads. |
| Model output is untrusted (A05 · AISVS Model Behavior, Output Control & Safety Assurance) | n/a | No AI component in the explorer. |
| Models are pinned (A03 · AISVS Supply Chain Security for Models) | n/a | No AI component in the explorer. |

</details>

<details><summary>Cleared on review (17)</summary>

| Id | Item | Where | Why cleared |
|---|---|---|---|
| `S-475b9b` | Possible SQL injection vector through string-based query construction. | `db/build_ever.py:80` | db/build_ever.py:80: the interpolated host key is built from domains that site_domains() (line 31) extracts with the pattern [a-z0-9.-]+\.[a-z]{2,}, so it cannot hold a quote. |
| `S-17ab4c` | By default, Python will create a secure, verified ssl context for use in such classes as HTTPSConnection. However, it still allows using an insecure context via the _create_unverified_context that  reverts to the previous behavior that does not validate certificates or perform hostname checks. | `db/live_full.py:48` | db/live_full.py:46: the unverified TLS context is a liveness probe that reads only the status of public addresses and sends nothing sensitive. |
| `S-bde3fd` | Possible SQL injection vector through string-based query construction. | `db/live_full.py:82` | db/live_full.py:80: the interpolated values are site names typed on the command line by whoever runs the script. |
| `S-212aa1` | Possible SQL injection vector through string-based query construction. | `db/live_full.py:101` | db/live_full.py:99: the only path in the statement is the temporary file the script itself created (f.name). |
| `S-e66a55` | Possible SQL injection vector through string-based query construction. | `db/live_sample.py:60` | db/live_sample.py:60: host goes through lit(), which doubles quotes. |
| `S-0aa49c` | Possible SQL injection vector through string-based query construction. | `db/live_sample.py:79` | db/live_sample.py:79 and 81: every harvested value goes through lit(), which doubles quotes; the id is int(). |
| `S-6a3c43` | Possible SQL injection vector through string-based query construction. | `db/live_sample.py:81` | db/live_sample.py:79 and 81: every harvested value goes through lit(), which doubles quotes; the id is int(). |
| `S-9196e3` | Possible SQL injection vector through string-based query construction. | `db/load_explorer.py:39` | db/load_explorer.py:39: fixed statement; no outside data in the text. |
| `S-3b7d13` | Possible SQL injection vector through string-based query construction. | `db/load_other.py:41` | db/load_other.py:41: \copy from a temporary file the script created (f.name). |
| `S-93030a` | Possible SQL injection vector through string-based query construction. | `db/load_tsr.py:45` | db/load_tsr.py:45: \copy from a temporary file the script created (f.name). |
| `S-c55f4e` | Possible SQL injection vector through string-based query construction. | `db/wb_play.py:67` | db/wb_play.py:67: the only interpolated path is the script's own temporary file. |
| `S-1eaaed` | Possible SQL injection vector through string-based query construction. | `tools/classify_na.py:46` | tools/classify_na.py:46: \copy from the script's own temporary file. |
| `S-9436bc` | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. | `tools/monitor.py:57` | tools/monitor.py:57: the address comes from the --base argument and fixed https paths. |
| `S-c1bf11` | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. | `tools/monitor.py:128` | tools/monitor.py:128: same source as line 57: --base and fixed https paths. |
| `S-7c1173` | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. | `tools/wb_alt2.py:12` | tools/wb_alt2.py:13: fixed https CDX address. |
| `S-ca57c4` | Possible SQL injection vector through string-based query construction. | `tools/wb_alt2.py:26` | tools/wb_alt2.py:27: \copy from the script's own temporary file. |
| `S-b73254` | Possible SQL injection vector through string-based query construction. | `tools/wb_play.py:67` | tools/wb_play.py:67: the only interpolated path is the script's own temporary file. |

</details>

## Accessibility (WCAG 2.2 AA)

No open items.

<details><summary>Manual checklist (37 pass, 0 fail, 16 n/a)</summary>

| Item | Result | Note |
|---|---|---|
| 1.1.1 Non-text content | pass | Logo has alt text; card covers and the menu arrows are decorative (alt='' / aria-hidden). |
| 1.3.1 Info and relationships | pass | One h1; h2 for the browse bar and the framing section; h3 for regions; menus are named groups; the host tables have scoped th. |
| 1.3.2 Meaningful sequence | pass | Each menu's panel follows its button in the DOM; visual and reading order match. |
| 1.4.1 Use of color | pass | Current nav item is underlined; a chosen option is filled and bold and its name appears on the menu button. |
| 1.4.11 Non-text contrast | pass | Box borders and focus rings are visible on light, dark and blue backgrounds; the menu buttons are identified by their text and arrow. |
| 1.4.4 Resize text / 1.4.12 Text spacing | pass | With WCAG text spacing at 1280, 844, 640 and 320 px nothing clips or overlaps. |
| 1.4.10 Reflow | pass | No sideways scroll at 320 px on the front page, About, search and hosts (the host tables scroll in their own focusable regions); menu panels fit the width. |
| 1.4.3 Contrast (minimum) | pass | axe in light and dark; search box and filter placeholder measured (dark filter 7.85:1). |
| 2.4.4 Link purpose | pass | Card links are the site names; host table links carry the host name. |
| 2.4.6 Headings and labels | pass | Search, Look in, filter and menu labels say what they do. |
| 3.1.1 Language of page | pass | lang='en' on every page. |
| 2.1.1 Keyboard | pass | Menus open with Enter or Space, options are buttons, Esc closes and returns focus; search and filter work from the keyboard. |
| 2.1.2 No keyboard trap | pass | Tab leaves an open menu and closes it. |
| 2.4.1 Bypass blocks | pass | Skip link and landmarks. |
| 2.4.3 Focus order | pass | Follows reading order; choosing an option returns focus to its menu button. |
| 2.4.7 Focus visible | pass | Every stop shows a 3 px ring (white on the blue areas). |
| 2.4.11 Focus not obscured | pass | Shift+Tab under the sticky bar: none of 30 stops hidden; the bar is not sticky on narrow or short windows. |
| 2.5.8 Target size | pass | Buttons and options are at least 30 px; smaller text links are inline or their click area covers the whole card. |
| 1.4.13 Content on hover or focus | pass | The Search tooltip stays open as the pointer moves onto it (tested at 1280 and 375 px) and Esc dismisses it. |
| 2.2.2 Pause, stop, hide | n/a | Nothing moves or updates by itself. |
| 3.2.2 On input | pass | Typing filters in place; 'Look in' does nothing until Search is pressed. |
| 3.3.2 Labels or instructions | pass | Every box has a visible label. |
| 4.1.2 Name, role, value | pass | Native buttons with aria-expanded and aria-pressed; the tip is role=tooltip, linked by aria-describedby. |
| 4.1.3 Status messages | pass | The site count (role=status) announces filter results, including 0; the search page reports progress the same way. |
| 1.2.1 | n/a | No audio or video. |
| 1.2.2 Captions | n/a | No audio or video. |
| 1.2.3 / 1.2.5 Audio description | n/a | No audio or video. |
| 1.2.4 Captions (live) | n/a | No audio or video. |
| 1.4.2 Audio control | n/a | No audio or video. |
| 1.3.3 Sensory characteristics | pass | No instruction depends on shape, colour or position. |
| 1.3.4 Orientation | pass | Works at 844x390 and in portrait. |
| 1.3.5 Identify input purpose | n/a | No fields for personal details. |
| 1.4.5 Images of text | pass | Text is text; covers are thumbnails of the sites. |
| 2.1.4 Character key shortcuts | pass | None. |
| 2.2.1 Timing adjustable | n/a | No time limits. |
| 2.3.1 Three flashes or below threshold | pass | Nothing flashes. |
| 2.4.2 Page titled | pass | Each page has its own title. |
| 2.4.5 Multiple ways | pass | Navigation, browsing and search. |
| 2.5.1 Pointer gestures | n/a | No gestures. |
| 2.5.2 Pointer cancellation | pass | Actions happen on click release. |
| 2.5.3 Label in name | pass | Accessible names start with the visible text. |
| 2.5.4 Motion actuation | n/a | No motion input. |
| 2.5.7 Dragging movements | n/a | No dragging. |
| 3.1.2 Language of parts | pass | The pages are in English; names of foreign origin are proper names. |
| 3.2.1 On focus | pass | Focus changes nothing by itself. |
| 3.2.3 Consistent navigation | pass | Same navigation order on every page. |
| 3.2.4 Consistent identification | pass | Search and navigation are named alike across pages. |
| 3.2.6 Consistent help | pass | About and the contact address are in the same place. |
| 3.3.1 Error identification | n/a | No input can be in error. |
| 3.3.3 Error suggestion | n/a | No input errors. |
| 3.3.4 Error prevention (legal, financial, data) | n/a | Read-only. |
| 3.3.7 Redundant entry | n/a | No multi-step process. |
| 3.3.8 Accessible authentication (minimum) | n/a | No sign-in. |

</details>

<details><summary>Cleared on review (4)</summary>

| Id | Item | Where | Why cleared |
|---|---|---|---|
| `A-28fb85` | Elements must meet minimum color contrast ratio thresholds | `/public/ color-contrast` | Measured on the empty search box (light): placeholder rgb(117,117,117) on white 4.61:1, typed text 17.22:1. |
| `A-55a92b` | Elements must meet minimum color contrast ratio thresholds (dark mode) | `/public/ color-contrast (dark mode)` | Measured on the empty search box (dark mode): the box stays white, placeholder 4.61:1, typed text 17.22:1. |
| `A-de10da` | Elements must meet minimum color contrast ratio thresholds | `/public/search/ color-contrast` | Measured on the empty search box (light): placeholder rgb(117,117,117) on white 4.61:1, typed text 17.22:1. |
| `A-53f6bc` | Elements must meet minimum color contrast ratio thresholds (dark mode) | `/public/search/ color-contrast (dark mode)` | Measured on the empty search box (dark mode): the box stays white, placeholder 4.61:1, typed text 17.22:1. |

</details>

## Fixed since the last run

- `A-434bb0` Dark mode: the filter box's example text is too faint
- `A-6a1269` The Search button's tooltip closes when the pointer moves towards it
- `S-4d1132` Probable insecure usage of temp file/directory.
- `S-74782d` Possible SQL injection vector through string-based query construction.
- `S-7545c2` Possible SQL injection vector through string-based query construction.
- `S-82b20f` Probable insecure usage of temp file/directory.
- `S-a01996` Probable insecure usage of temp file/directory.
- `S-a5f7e4` Use of exec detected.
- `S-b1ddf3` Use of weak SHA1 hash for security. Consider usedforsecurity=False
- `S-b8ffa4` Possible SQL injection vector through string-based query construction.
- `S-c74312` Probable insecure usage of temp file/directory.
- `S-cc15f3` Probable insecure usage of temp file/directory.
- `S-f80626` Use of weak SHA1 hash for security. Consider usedforsecurity=False

## Advisory (112)

Optional. These items never block a pass.

| Id | Check | Item | Where | Reference | Suggestion |
|---|---|---|---|---|---|
| `V-5364d0` | validity | Multiple imports on one line | `db/build_ever.py:5` |  | Split imports |
| `V-fa622a` | validity | Multiple imports on one line | `db/live_full.py:8` |  | Split imports |
| `V-f19e37` | validity | Multiple imports on one line | `db/live_sample.py:4` |  | Split imports |
| `V-d7bf2a` | validity | Multiple statements on one line (semicolon) | `db/live_sample.py:5` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-c587bd` | validity | Multiple statements on one line (semicolon) | `db/live_sample.py:7` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-0f50f6` | validity | Ambiguous variable name: `l` | `db/live_sample.py:15` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-d5853f` | validity | Multiple statements on one line (colon) | `db/live_sample.py:26` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-e58dbc` | validity | Multiple statements on one line (semicolon) | `db/live_sample.py:39` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-f355c3` | validity | Multiple statements on one line (colon) | `db/live_sample.py:52` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-e4e462` | validity | Multiple statements on one line (colon) | `db/live_sample.py:53` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-2ca7b6` | validity | Multiple statements on one line (colon) | `db/live_sample.py:56` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-33c234` | validity | Multiple statements on one line (semicolon) | `db/live_sample.py:62` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-88f208` | validity | Multiple imports on one line | `db/load_explorer.py:2` |  | Split imports |
| `V-055f9c` | validity | `re` imported but unused | `db/load_explorer.py:2` |  | Remove unused import: `re` |
| `V-dc36a9` | validity | Multiple imports on one line | `db/load_other.py:2` |  | Split imports |
| `V-f20094` | validity | Multiple statements on one line (semicolon) | `db/load_other.py:5` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-472f8c` | validity | Ambiguous variable name: `l` | `db/load_other.py:58` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-540532` | validity | Ambiguous variable name: `l` | `db/load_other.py:68` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-c58e5a` | validity | Ambiguous variable name: `l` | `db/load_other.py:93` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-fc103c` | validity | Multiple imports on one line | `db/load_tsr.py:2` |  | Split imports |
| `V-c50ded` | validity | Multiple imports on one line | `db/wb_play.py:5` |  | Split imports |
| `V-10e1b8` | validity | `sys` imported but unused | `db/wb_play.py:5` |  | Remove unused import: `sys` |
| `V-199b2b` | validity | Do not assign a `lambda` expression, use a `def` | `tools/build.py:2131` |  | Rewrite `slug` as a `def` |
| `V-20f9d6` | validity | Multiple imports on one line | `tools/classify_na.py:3` |  | Split imports |
| `V-0c95ad` | validity | `sys` imported but unused | `tools/classify_na.py:3` |  | Remove unused import |
| `V-b1198a` | validity | Multiple statements on one line (semicolon) | `tools/classify_na.py:10` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-73e28e` | validity | Multiple statements on one line (semicolon) | `tools/classify_na.py:15` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-bd0d4f` | validity | Multiple statements on one line (semicolon) | `tools/classify_na.py:16` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-bfe79b` | validity | Local variable `e` is assigned to but never used | `tools/classify_na.py:17` |  | Remove assignment to unused variable `e` |
| `V-4280e4` | validity | Multiple statements on one line (colon) | `tools/classify_na.py:17` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-474489` | validity | Multiple statements on one line (semicolon) | `tools/classify_na.py:19` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-bb648b` | validity | Multiple statements on one line (colon) | `tools/classify_na.py:23` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-5319d8` | validity | Multiple statements on one line (colon) | `tools/classify_na.py:24` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-3daa66` | validity | Multiple statements on one line (colon) | `tools/classify_na.py:26` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-0213d0` | validity | Multiple statements on one line (colon) | `tools/classify_na.py:27` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-c69561` | validity | Multiple statements on one line (colon) | `tools/classify_na.py:28` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-691b08` | validity | Multiple statements on one line (colon) | `tools/classify_na.py:29` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-3c11e9` | validity | Multiple statements on one line (colon) | `tools/classify_na.py:30` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-4b74c9` | validity | Multiple statements on one line (colon) | `tools/classify_na.py:31` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-d9dedb` | validity | Multiple statements on one line (semicolon) | `tools/classify_na.py:32` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-c86faa` | validity | Multiple statements on one line (colon) | `tools/classify_na.py:33` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-955617` | validity | Multiple statements on one line (semicolon) | `tools/classify_na.py:40` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-ee1f90` | validity | Multiple statements on one line (colon) | `tools/classify_na.py:42` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-8d63c6` | validity | Multiple statements on one line (colon) | `tools/classify_na.py:43` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-589666` | validity | Multiple statements on one line (colon) | `tools/classify_na.py:45` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-e8e236` | validity | Multiple statements on one line (semicolon) | `tools/classify_na.py:46` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-004adf` | validity | Multiple statements on one line (colon) | `tools/classify_na.py:49` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-667452` | validity | Multiple statements on one line (colon) | `tools/classify_na.py:50` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-fae9d5` | validity | Multiple statements on one line (semicolon) | `tools/classify_na.py:51` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-fd29b4` | validity | Multiple statements on one line (colon) | `tools/classify_na.py:52` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-1a3536` | validity | Multiple statements on one line (semicolon) | `tools/classify_na.py:52` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-e03749` | validity | Multiple statements on one line (semicolon) | `tools/classify_na.py:53` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-fe5a7c` | validity | Multiple statements on one line (semicolon) | `tools/classify_na.py:55` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-8c7fba` | validity | Multiple imports on one line | `tools/wb_alt2.py:5` |  | Split imports |
| `V-a88652` | validity | `subprocess` imported but unused | `tools/wb_alt2.py:5` |  | Remove unused import: `subprocess` |
| `V-0ff336` | validity | Multiple statements on one line (colon) | `tools/wb_alt2.py:12` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-98133c` | validity | Multiple statements on one line (colon) | `tools/wb_alt2.py:13` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-fc2057` | validity | Multiple statements on one line (colon) | `tools/wb_alt2.py:18` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-7613da` | validity | Multiple statements on one line (semicolon) | `tools/wb_alt2.py:20` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-76e481` | validity | Multiple statements on one line (colon) | `tools/wb_alt2.py:22` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-55a627` | validity | Multiple statements on one line (colon) | `tools/wb_alt2.py:23` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-bdc7f4` | validity | Multiple statements on one line (colon) | `tools/wb_alt2.py:25` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-d2d041` | validity | Multiple statements on one line (semicolon) | `tools/wb_alt2.py:26` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-aa5a8b` | validity | Multiple statements on one line (colon) | `tools/wb_alt2.py:29` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-c709b2` | validity | Multiple statements on one line (colon) | `tools/wb_alt2.py:30` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-22ed5f` | validity | Multiple statements on one line (semicolon) | `tools/wb_alt2.py:36` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-833b50` | validity | Multiple statements on one line (colon) | `tools/wb_alt2.py:39` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-fe896d` | validity | Multiple statements on one line (semicolon) | `tools/wb_alt2.py:39` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-422eab` | validity | Multiple statements on one line (semicolon) | `tools/wb_alt2.py:40` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-94ca50` | validity | Multiple statements on one line (colon) | `tools/wb_alt2.py:42` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-7b4871` | validity | Multiple statements on one line (semicolon) | `tools/wb_alt2.py:43` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-75038d` | validity | Multiple statements on one line (semicolon) | `tools/wb_alt2.py:45` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-9ac2b2` | validity | Multiple statements on one line (semicolon) | `tools/wb_alt2.py:47` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-363c8a` | validity | Multiple statements on one line (colon) | `tools/wb_alt2.py:48` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-5a8a1c` | validity | Multiple statements on one line (semicolon) | `tools/wb_alt2.py:48` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-3e5117` | validity | Multiple statements on one line (colon) | `tools/wb_alt2.py:50` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-40ca35` | validity | Multiple statements on one line (colon) | `tools/wb_alt2.py:51` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-673562` | validity | Multiple statements on one line (semicolon) | `tools/wb_alt2.py:51` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-23efd8` | validity | Multiple statements on one line (semicolon) | `tools/wb_alt2.py:52` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-a232d2` | validity | Multiple statements on one line (semicolon) | `tools/wb_alt2.py:54` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-e68217` | validity | Multiple imports on one line | `tools/wb_play.py:5` |  | Split imports |
| `V-f0d930` | validity | `sys` imported but unused | `tools/wb_play.py:5` |  | Remove unused import: `sys` |
| `V-14e047` | validity | Multiple imports on one line | `tools/wb_play2.py:2` |  | Split imports |
| `V-d93edc` | validity | `sys` imported but unused | `tools/wb_play2.py:2` |  | Remove unused import: `sys` |
| `S-94633d` | security | Consider possible security implications associated with the subprocess module. | `db/build_ever.py:5` |  | See https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-6eae4b` | security | subprocess call - check for execution of untrusted input. | `db/build_ever.py:14` | A05:2025 · ASVS V1 | See https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-a1ecd5` | security | subprocess call - check for execution of untrusted input. | `db/build_ever.py:89` | A05:2025 · ASVS V1 | See https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-1910d1` | security | Consider possible security implications associated with the subprocess module. | `db/live_full.py:8` |  | See https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-7d7f01` | security | subprocess call - check for execution of untrusted input. | `db/live_full.py:18` | A05:2025 · ASVS V1 | See https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-4e8140` | security | subprocess call - check for execution of untrusted input. | `db/live_full.py:102` | A05:2025 · ASVS V1 | See https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-4cd363` | security | Consider possible security implications associated with the subprocess module. | `db/live_sample.py:4` |  | See https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-23af19` | security | subprocess call - check for execution of untrusted input. | `db/live_sample.py:14` | A05:2025 · ASVS V1 | See https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-f7ae65` | security | subprocess call - check for execution of untrusted input. | `db/live_sample.py:82` | A05:2025 · ASVS V1 | See https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-bb6120` | security | Consider possible security implications associated with the subprocess module. | `db/load_explorer.py:2` |  | See https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-804474` | security | subprocess call - check for execution of untrusted input. | `db/load_explorer.py:23` | A05:2025 · ASVS V1 | See https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-433018` | security | subprocess call - check for execution of untrusted input. | `db/load_explorer.py:44` | A05:2025 · ASVS V1 | See https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-884e37` | security | Consider possible security implications associated with the subprocess module. | `db/load_other.py:2` |  | See https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-bbb241` | security | subprocess call - check for execution of untrusted input. | `db/load_other.py:45` | A05:2025 · ASVS V1 | See https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-5d04f5` | security | Consider possible security implications associated with the subprocess module. | `db/load_tsr.py:2` |  | See https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-83a94b` | security | subprocess call - check for execution of untrusted input. | `db/load_tsr.py:49` | A05:2025 · ASVS V1 | See https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-fb348f` | security | Consider possible security implications associated with the subprocess module. | `db/wb_play.py:5` |  | See https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-ff7ae9` | security | subprocess call - check for execution of untrusted input. | `db/wb_play.py:13` | A05:2025 · ASVS V1 | See https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-65a189` | security | Consider possible security implications associated with the subprocess module. | `tools/classify_na.py:3` |  | See https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-721305` | security | subprocess call - check for execution of untrusted input. | `tools/classify_na.py:8` | A05:2025 · ASVS V1 | See https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-a6079c` | security | Consider possible security implications associated with the subprocess module. | `tools/wb_alt2.py:5` |  | See https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-0d1be8` | security | Consider possible security implications associated with the subprocess module. | `tools/wb_play.py:5` |  | See https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-77d259` | security | subprocess call - check for execution of untrusted input. | `tools/wb_play.py:13` | A05:2025 · ASVS V1 | See https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-2146b5` | security | No content-security-policy header | `https://wayback-labs.sf.archive.org/usaid-rebuilt/` | A02:2025 · ASVS V3 | Set it; it limits the damage of any XSS that gets through; a <meta http-equiv> CSP works on static hosts. |
| `V-ebd079` | validity | Request failed (net::ERR_FAILED): https://wayback-labs.sf.archive.org/usaid-rebuilt/fonts/sourcesanspro-regular.woff2 | `/public/404.html` |  | A third-party resource failed; check it is still served, or vendor it. |
| `V-0379d7` | validity | Request failed (net::ERR_FAILED): https://wayback-labs.sf.archive.org/usaid-rebuilt/fonts/sourcesanspro-semibold.woff2 | `/public/404.html` |  | A third-party resource failed; check it is still served, or vendor it. |
| `V-f5fcfe` | validity | Request failed (net::ERR_FAILED): https://wayback-labs.sf.archive.org/usaid-rebuilt/fonts/sourcesanspro-bold.woff2 | `/public/404.html` |  | A third-party resource failed; check it is still served, or vendor it. |
| `S-bcd479` | security | Page contacts a third party: wayback-labs.sf.archive.org | `/public/404.html` | ASVS V3 | Every visitor's IP address and the page they are on go to this host. Serve the file from the explorer itself (fonts and libraries can be vendored), or keep it and say so in the review. |

<!-- explorer-checks:state {"passing": true, "date": "2026-12-26", "commit": "191ab4243d343114a3f156c41f141c1e2cdee206", "open": [], "titles": {}} -->
