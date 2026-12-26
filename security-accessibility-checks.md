# Security and accessibility checks

**Status: not passing.** 2 of 3 checks have open items. Each one below has a recommended fix. Make the fixes, then re-run the explorer-checks skill. This file is replaced on every run.

| | |
|---|---|
| Explorer | https://github.com/internetarchivecanada/usaid-rebuilt |
| Commit | `cfe7b9cf8e` on `explorer-checks` |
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
| Code validity | Pass | 0 | 0 | 57 |
| Code security | **Not passing** | 11 | 0 | 23 |
| Accessibility (WCAG 2.2 AA) | **Not passing** | 2 | 0 | 0 |

## What a pass means

Each check combines automated tools with a review of the code and pages against a written checklist. A pass means neither found anything open on the date and commit above. The standards are met as far as those checks can establish: it is a self-assessment, not third-party certification. Automated testing finds a minority of accessibility barriers. Testing with people who use assistive technology is still worth doing, and a change to the explorer needs a re-run.

## Code validity

No open items.

<details><summary>Cleared on review (4)</summary>

| Id | Item | Where | Why cleared |
|---|---|---|---|
| `V-5d9fe0` | JavaScript console on load | `/public/404.html` | Artifact of serving the branch from 127.0.0.1: 404.html names its fonts by their full live address, so the local copy is cross-origin. On the live site two missing addresses loaded the fonts (400, 600, 700) with no console error but the expected 404 (checked December 26, 2026). |
| `V-05342c` | JavaScript console on load | `/public/404.html` | Artifact of serving the branch from 127.0.0.1: 404.html names its fonts by their full live address, so the local copy is cross-origin. On the live site two missing addresses loaded the fonts (400, 600, 700) with no console error but the expected 404 (checked December 26, 2026). |
| `V-cdf961` | JavaScript console on load | `/public/404.html` | Artifact of serving the branch from 127.0.0.1: 404.html names its fonts by their full live address, so the local copy is cross-origin. On the live site two missing addresses loaded the fonts (400, 600, 700) with no console error but the expected 404 (checked December 26, 2026). |
| `V-c9bbf7` | JavaScript console on load | `/public/404.html` | Artifact of serving the branch from 127.0.0.1: 404.html names its fonts by their full live address, so the local copy is cross-origin. On the live site two missing addresses loaded the fonts (400, 600, 700) with no console error but the expected 404 (checked December 26, 2026). |

</details>

## Code security

### `S-82b20f` Probable insecure usage of temp file/directory.

- **Must fix** · found by bandit · OWASP A07:2025 · ASVS V13
- **Where:** `db/live_full.py:105`

```text
104     prev = {}
105     if os.path.exists("/tmp/probes.log"):
106         for ln in open("/tmp/probes.log"):

Review: A fixed, predictable file name in /tmp: another account on the machine could create or link it first. Minor, but real.
```

**Recommended fix:** See https://bandit.readthedocs.io/en/1.9.4/plugins/b108_hardcoded_tmp_directory.html. If the flagged input can never come from outside (say why in the review), clear it.

### `S-c74312` Probable insecure usage of temp file/directory.

- **Must fix** · found by bandit · OWASP A07:2025 · ASVS V13
- **Where:** `db/live_full.py:106`

```text
105     if os.path.exists("/tmp/probes.log"):
106         for ln in open("/tmp/probes.log"):
107             p = ln.split()

Review: A fixed, predictable file name in /tmp: another account on the machine could create or link it first. Minor, but real.
```

**Recommended fix:** See https://bandit.readthedocs.io/en/1.9.4/plugins/b108_hardcoded_tmp_directory.html. If the flagged input can never come from outside (say why in the review), clear it.

### `S-cc15f3` Probable insecure usage of temp file/directory.

- **Must fix** · found by bandit · OWASP A07:2025 · ASVS V13
- **Where:** `db/live_full.py:119`

```text
118             print("probe", h, st, fin, flush=True)
119             with open("/tmp/probes.log", "a") as pf:
120                 pf.write(f"probe {h} {st} {fin}\n")

Review: A fixed, predictable file name in /tmp: another account on the machine could create or link it first. Minor, but real.
```

**Recommended fix:** See https://bandit.readthedocs.io/en/1.9.4/plugins/b108_hardcoded_tmp_directory.html. If the flagged input can never come from outside (say why in the review), clear it.

### `S-74782d` Possible SQL injection vector through string-based query construction.

- **Must fix** · found by bandit · OWASP A05:2025 · ASVS V1
- **Where:** `db/live_sample.py:56`

```text
55 def work(host):
56     rows = q(f"select id, url, kind from assets where site in (select site from sites where holds_copies) and split_part(norm_url,'/',1) = '{host}' order by md5(id::text) limit 4

Review: host comes from harvested addresses (split_part of norm_url) and goes into the SQL text unescaped; home_final only strips quotes. A crafted address with a quote would change the statement.
```

**Recommended fix:** See https://bandit.readthedocs.io/en/1.9.4/plugins/b608_hardcoded_sql_expressions.html. If the flagged input can never come from outside (say why in the review), clear it.

### `S-7545c2` Possible SQL injection vector through string-based query construction.

- **Must fix** · found by bandit · OWASP A05:2025 · ASVS V1
- **Where:** `db/live_sample.py:75`

```text
74         for host, hs, hf, out in ex.map(work, hosts):
75             sql = [f"insert into host_live values ('{host}', '{now}', '{hs}', '{hf.replace(chr(39), '')}') on conflict (host) do update set 

Review: host comes from harvested addresses (split_part of norm_url) and goes into the SQL text unescaped; home_final only strips quotes. A crafted address with a quote would change the statement.
```

**Recommended fix:** See https://bandit.readthedocs.io/en/1.9.4/plugins/b608_hardcoded_sql_expressions.html. If the flagged input can never come from outside (say why in the review), clear it.

### `S-b8ffa4` Possible SQL injection vector through string-based query construction.

- **Must fix** · found by bandit · OWASP A05:2025 · ASVS V1
- **Where:** `db/live_sample.py:77`

```text
76             for aid, st, fin, v in out:
77                 sql.append(f"insert into live values ({aid}, '{now}', '{st}', '{fin.replace(chr(39), '%27')}', '{v}') on conflict (asset_id) do update set

Review: host comes from harvested addresses (split_part of norm_url) and goes into the SQL text unescaped; home_final only strips quotes. A crafted address with a quote would change the statement.
```

**Recommended fix:** See https://bandit.readthedocs.io/en/1.9.4/plugins/b608_hardcoded_sql_expressions.html. If the flagged input can never come from outside (say why in the review), clear it.

### `S-b1ddf3` Use of weak SHA1 hash for security. Consider usedforsecurity=False

- **Must fix** · found by bandit · OWASP A04:2025 · ASVS V11
- **Where:** `db/load_other.py:20`

```text
19     try:
20         h = hashlib.sha1()
21         with open(p, "rb") as f:
```

**Recommended fix:** See https://bandit.readthedocs.io/en/1.9.4/plugins/b324_hashlib.html. If the flagged input can never come from outside (say why in the review), clear it.

### `S-f80626` Use of weak SHA1 hash for security. Consider usedforsecurity=False

- **Must fix** · found by bandit · OWASP A04:2025 · ASVS V11
- **Where:** `db/load_tsr.py:36`

```text
35         try:
36             h = hashlib.sha1(open(p, "rb").read()).hexdigest()
37         except OSError:
```

**Recommended fix:** See https://bandit.readthedocs.io/en/1.9.4/plugins/b324_hashlib.html. If the flagged input can never come from outside (say why in the review), clear it.

### `S-a01996` Probable insecure usage of temp file/directory.

- **Must fix** · found by bandit · OWASP A07:2025 · ASVS V13
- **Where:** `tools/wb_alt2.py:6`

```text
5 import sys,subprocess,json,threading,queue,time,tempfile,os,re,urllib.request,urllib.parse
6 src=open("/tmp/classify_na.py").read().replace("\nmain()\n","\n");ns={};exec(compile(src,"cl","exec"),ns)

Review: tools/wb_alt2.py:6 reads /tmp/classify_na.py, a path any local account can write.
```

**Recommended fix:** See https://bandit.readthedocs.io/en/1.9.4/plugins/b108_hardcoded_tmp_directory.html. If the flagged input can never come from outside (say why in the review), clear it.

### `S-a5f7e4` Use of exec detected.

- **Must fix** · found by bandit · OWASP A07:2025 · ASVS V13
- **Where:** `tools/wb_alt2.py:6`

```text
5 import sys,subprocess,json,threading,queue,time,tempfile,os,re,urllib.request,urllib.parse
6 src=open("/tmp/classify_na.py").read().replace("\nmain()\n","\n");ns={};exec(compile(src,"cl","exec"),ns)

Review: tools/wb_alt2.py:6 runs the contents of /tmp/classify_na.py with exec: whoever can write that file runs code as the user.
```

**Recommended fix:** See https://bandit.readthedocs.io/en/1.9.4/plugins/b102_exec_used.html. If the flagged input can never come from outside (say why in the review), clear it.

### `S-4d1132` Probable insecure usage of temp file/directory.

- **Must fix** · found by bandit · OWASP A07:2025 · ASVS V13
- **Where:** `tools/wb_play2.py:3`

```text
2 import os, sys
3 sys.path.insert(0, "/tmp")
4 import wb_play

Review: tools/wb_play2.py:3 puts /tmp first on the import path, then imports from it: any local account can plant the module.
```

**Recommended fix:** See https://bandit.readthedocs.io/en/1.9.4/plugins/b108_hardcoded_tmp_directory.html. If the flagged input can never come from outside (say why in the review), clear it.

<details><summary>Manual checklist (6 pass, 1 fail, 14 n/a)</summary>

| Item | Result | Note |
|---|---|---|
| No secrets (A07 · V13) | pass | Build and database scripts, two browser scripts, static HTML, images, fonts; no keys, tokens or passwords found by the automated scan or a pattern search. |
| Untrusted data is escaped (A05 · V1) | pass | tools/build.py and shared/rebuilt_strip.py escape names, titles and descriptions; tools/search.js and the front page filter build with textContent and setAttribute. The hosts table writes years and rebuild names unescaped; all 429 rows of tools/hosts.json were checked to be years and [a-z0-9-] names |
| URLs from data are safe (A05 · V1) | pass | Links are relative, https or mailto; search answers pass sitePath() in tools/search.js. |
| Harvested data is validated (A08 · V2) | fail | db/live_sample.py puts harvested host names into SQL unescaped (S-74782d, S-7545c2, S-b8ffa4). The published pages are not built from that path. |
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

<details><summary>Cleared on review (13)</summary>

| Id | Item | Where | Why cleared |
|---|---|---|---|
| `S-475b9b` | Possible SQL injection vector through string-based query construction. | `db/build_ever.py:80` | db/build_ever.py:80: the interpolated host key is built from domains that site_domains() (line 31) extracts with the pattern [a-z0-9.-]+\.[a-z]{2,}, so it cannot hold a quote. |
| `S-17ab4c` | By default, Python will create a secure, verified ssl context for use in such classes as HTTPSConnection. However, it still allows using an insecure context via the _create_unverified_context that  reverts to the previous behavior that does not validate certificates or perform hostname checks. | `db/live_full.py:46` | db/live_full.py:46: the unverified TLS context is a liveness probe that reads only the status of public addresses and sends nothing sensitive. |
| `S-bde3fd` | Possible SQL injection vector through string-based query construction. | `db/live_full.py:80` | db/live_full.py:80: the interpolated values are site names typed on the command line by whoever runs the script. |
| `S-212aa1` | Possible SQL injection vector through string-based query construction. | `db/live_full.py:99` | db/live_full.py:99: the only path in the statement is the temporary file the script itself created (f.name). |
| `S-9196e3` | Possible SQL injection vector through string-based query construction. | `db/load_explorer.py:39` | db/load_explorer.py:39: fixed statement; no outside data in the text. |
| `S-3b7d13` | Possible SQL injection vector through string-based query construction. | `db/load_other.py:41` | db/load_other.py:41: \copy from a temporary file the script created (f.name). |
| `S-93030a` | Possible SQL injection vector through string-based query construction. | `db/load_tsr.py:45` | db/load_tsr.py:45: \copy from a temporary file the script created (f.name). |
| `S-c55f4e` | Possible SQL injection vector through string-based query construction. | `db/wb_play.py:67` | db/wb_play.py:67: the only interpolated path is the script's own temporary file. |
| `S-9436bc` | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. | `tools/monitor.py:57` | tools/monitor.py:57: the address comes from the --base argument and fixed https paths. |
| `S-c1bf11` | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. | `tools/monitor.py:128` | tools/monitor.py:128: same source as line 57: --base and fixed https paths. |
| `S-7c1173` | Audit url open for permitted schemes. Allowing use of file:/ or custom schemes is often unexpected. | `tools/wb_alt2.py:13` | tools/wb_alt2.py:13: fixed https CDX address. |
| `S-ca57c4` | Possible SQL injection vector through string-based query construction. | `tools/wb_alt2.py:27` | tools/wb_alt2.py:27: \copy from the script's own temporary file. |
| `S-b73254` | Possible SQL injection vector through string-based query construction. | `tools/wb_play.py:67` | tools/wb_play.py:67: the only interpolated path is the script's own temporary file. |

</details>

## Accessibility (WCAG 2.2 AA)

### `A-434bb0` Dark mode: the filter box's example text is too faint

- **Must fix** · found by review · WCAG 1.4.3
- **Where:** `public/index.html #filter`

```text
The placeholder measures 3.56:1 on the dark box; 4.5:1 is required.
```

**Recommended fix:** In tools/build.py add .brow input::placeholder{color:var(--mut)} after the .brow input rule, then rebuild.

### `A-6a1269` The Search button's tooltip closes when the pointer moves towards it

- **Must fix** · found by review · WCAG 1.4.13
- **Where:** `tools/build.py:1810 (.tip)`

```text
A 6px gap separates the button and the tip; with the pointer in the gap the tip hides, so it cannot be hovered or selected. Esc dismisses it correctly.
```

**Recommended fix:** In tools/build.py change .tip from top:calc(100% + 6px) to top:100% (or add a .tip::before that covers the gap), then rebuild.

<details><summary>Manual checklist (35 pass, 2 fail, 16 n/a)</summary>

| Item | Result | Note |
|---|---|---|
| 1.1.1 Non-text content | pass | Logo has alt text; card covers and the menu arrows are decorative (alt='' / aria-hidden). |
| 1.3.1 Info and relationships | pass | One h1; h2 for the browse bar and the framing section; h3 for regions; menus are named groups; the host tables have scoped th. |
| 1.3.2 Meaningful sequence | pass | Each menu's panel follows its button in the DOM; visual and reading order match. |
| 1.4.1 Use of color | pass | Current nav item is underlined; a chosen option is filled and bold and its name appears on the menu button. |
| 1.4.11 Non-text contrast | pass | Box borders and focus rings are visible on light, dark and blue backgrounds; the menu buttons are identified by their text and arrow. |
| 1.4.4 Resize text / 1.4.12 Text spacing | pass | With WCAG text spacing at 1280, 844, 640 and 320 px nothing clips or overlaps. |
| 1.4.10 Reflow | pass | No sideways scroll at 320 px on the front page, About, search and hosts (the host tables scroll in their own focusable regions); menu panels fit the width. |
| 1.4.3 Contrast (minimum) | fail | Dark mode: filter placeholder 3.56:1. Other text passes (axe in light and dark; search box measured). |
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
| 1.4.13 Content on hover or focus | fail | The Search tooltip closes as the pointer crosses the gap to it. |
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

## Advisory (80)

Optional. These items never block a pass.

| Id | Check | Item | Where | Reference | Suggestion |
|---|---|---|---|---|---|
| `V-5364d0` | validity | Multiple imports on one line | `db/build_ever.py:5` |  | Split imports |
| `V-fa622a` | validity | Multiple imports on one line | `db/live_full.py:8` |  | Split imports |
| `V-f19e37` | validity | Multiple imports on one line | `db/live_sample.py:4` |  | Split imports |
| `V-d7bf2a` | validity | Multiple statements on one line (semicolon) | `db/live_sample.py:5` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-c587bd` | validity | Multiple statements on one line (semicolon) | `db/live_sample.py:7` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-0f50f6` | validity | Ambiguous variable name: `l` | `db/live_sample.py:15` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-d5853f` | validity | Multiple statements on one line (colon) | `db/live_sample.py:22` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-e58dbc` | validity | Multiple statements on one line (semicolon) | `db/live_sample.py:35` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-f355c3` | validity | Multiple statements on one line (colon) | `db/live_sample.py:48` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-e4e462` | validity | Multiple statements on one line (colon) | `db/live_sample.py:49` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-2ca7b6` | validity | Multiple statements on one line (colon) | `db/live_sample.py:52` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-33c234` | validity | Multiple statements on one line (semicolon) | `db/live_sample.py:58` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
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
| `V-199b2b` | validity | Do not assign a `lambda` expression, use a `def` | `tools/build.py:2129` |  | Rewrite `slug` as a `def` |
| `V-8c7fba` | validity | Multiple imports on one line | `tools/wb_alt2.py:5` |  | Split imports |
| `V-a88652` | validity | `subprocess` imported but unused | `tools/wb_alt2.py:5` |  | Remove unused import: `subprocess` |
| `V-764f61` | validity | Multiple statements on one line (semicolon) | `tools/wb_alt2.py:6` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-0ff336` | validity | Multiple statements on one line (colon) | `tools/wb_alt2.py:13` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-98133c` | validity | Multiple statements on one line (colon) | `tools/wb_alt2.py:14` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-fc2057` | validity | Multiple statements on one line (colon) | `tools/wb_alt2.py:19` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-7613da` | validity | Multiple statements on one line (semicolon) | `tools/wb_alt2.py:21` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-76e481` | validity | Multiple statements on one line (colon) | `tools/wb_alt2.py:23` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-55a627` | validity | Multiple statements on one line (colon) | `tools/wb_alt2.py:24` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-bdc7f4` | validity | Multiple statements on one line (colon) | `tools/wb_alt2.py:26` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-d2d041` | validity | Multiple statements on one line (semicolon) | `tools/wb_alt2.py:27` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-aa5a8b` | validity | Multiple statements on one line (colon) | `tools/wb_alt2.py:30` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-c709b2` | validity | Multiple statements on one line (colon) | `tools/wb_alt2.py:31` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-22ed5f` | validity | Multiple statements on one line (semicolon) | `tools/wb_alt2.py:37` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-833b50` | validity | Multiple statements on one line (colon) | `tools/wb_alt2.py:40` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-fe896d` | validity | Multiple statements on one line (semicolon) | `tools/wb_alt2.py:40` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-422eab` | validity | Multiple statements on one line (semicolon) | `tools/wb_alt2.py:41` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-94ca50` | validity | Multiple statements on one line (colon) | `tools/wb_alt2.py:43` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-7b4871` | validity | Multiple statements on one line (semicolon) | `tools/wb_alt2.py:44` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-75038d` | validity | Multiple statements on one line (semicolon) | `tools/wb_alt2.py:46` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-9ac2b2` | validity | Multiple statements on one line (semicolon) | `tools/wb_alt2.py:48` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-363c8a` | validity | Multiple statements on one line (colon) | `tools/wb_alt2.py:49` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-5a8a1c` | validity | Multiple statements on one line (semicolon) | `tools/wb_alt2.py:49` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-3e5117` | validity | Multiple statements on one line (colon) | `tools/wb_alt2.py:51` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-40ca35` | validity | Multiple statements on one line (colon) | `tools/wb_alt2.py:52` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-673562` | validity | Multiple statements on one line (semicolon) | `tools/wb_alt2.py:52` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-23efd8` | validity | Multiple statements on one line (semicolon) | `tools/wb_alt2.py:53` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-a232d2` | validity | Multiple statements on one line (semicolon) | `tools/wb_alt2.py:55` |  | See https://docs.astral.sh/ruff/rules/ for this rule. |
| `V-e68217` | validity | Multiple imports on one line | `tools/wb_play.py:5` |  | Split imports |
| `V-f0d930` | validity | `sys` imported but unused | `tools/wb_play.py:5` |  | Remove unused import: `sys` |
| `V-14e047` | validity | Multiple imports on one line | `tools/wb_play2.py:2` |  | Split imports |
| `S-94633d` | security | Consider possible security implications associated with the subprocess module. | `db/build_ever.py:5` |  | See https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-6eae4b` | security | subprocess call - check for execution of untrusted input. | `db/build_ever.py:14` | A05:2025 · ASVS V1 | See https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-a1ecd5` | security | subprocess call - check for execution of untrusted input. | `db/build_ever.py:89` | A05:2025 · ASVS V1 | See https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-1910d1` | security | Consider possible security implications associated with the subprocess module. | `db/live_full.py:8` |  | See https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-7d7f01` | security | subprocess call - check for execution of untrusted input. | `db/live_full.py:16` | A05:2025 · ASVS V1 | See https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-4e8140` | security | subprocess call - check for execution of untrusted input. | `db/live_full.py:100` | A05:2025 · ASVS V1 | See https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-4cd363` | security | Consider possible security implications associated with the subprocess module. | `db/live_sample.py:4` |  | See https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-23af19` | security | subprocess call - check for execution of untrusted input. | `db/live_sample.py:14` | A05:2025 · ASVS V1 | See https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-f7ae65` | security | subprocess call - check for execution of untrusted input. | `db/live_sample.py:78` | A05:2025 · ASVS V1 | See https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-bb6120` | security | Consider possible security implications associated with the subprocess module. | `db/load_explorer.py:2` |  | See https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-804474` | security | subprocess call - check for execution of untrusted input. | `db/load_explorer.py:23` | A05:2025 · ASVS V1 | See https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-433018` | security | subprocess call - check for execution of untrusted input. | `db/load_explorer.py:44` | A05:2025 · ASVS V1 | See https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-884e37` | security | Consider possible security implications associated with the subprocess module. | `db/load_other.py:2` |  | See https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-bbb241` | security | subprocess call - check for execution of untrusted input. | `db/load_other.py:45` | A05:2025 · ASVS V1 | See https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-5d04f5` | security | Consider possible security implications associated with the subprocess module. | `db/load_tsr.py:2` |  | See https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-83a94b` | security | subprocess call - check for execution of untrusted input. | `db/load_tsr.py:49` | A05:2025 · ASVS V1 | See https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-fb348f` | security | Consider possible security implications associated with the subprocess module. | `db/wb_play.py:5` |  | See https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-ff7ae9` | security | subprocess call - check for execution of untrusted input. | `db/wb_play.py:13` | A05:2025 · ASVS V1 | See https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-a6079c` | security | Consider possible security implications associated with the subprocess module. | `tools/wb_alt2.py:5` |  | See https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-0d1be8` | security | Consider possible security implications associated with the subprocess module. | `tools/wb_play.py:5` |  | See https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-77d259` | security | subprocess call - check for execution of untrusted input. | `tools/wb_play.py:13` | A05:2025 · ASVS V1 | See https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html. If the flagged input can never come from outside (say why in the review), clear it. |
| `S-2146b5` | security | No content-security-policy header | `https://wayback-labs.sf.archive.org/usaid-rebuilt/` | A02:2025 · ASVS V3 | Set it; it limits the damage of any XSS that gets through; a <meta http-equiv> CSP works on static hosts. |
| `V-0379d7` | validity | Request failed (net::ERR_FAILED): https://wayback-labs.sf.archive.org/usaid-rebuilt/fonts/sourcesanspro-semibold.woff2 | `/public/404.html` |  | A third-party resource failed; check it is still served, or vendor it. |
| `V-ebd079` | validity | Request failed (net::ERR_FAILED): https://wayback-labs.sf.archive.org/usaid-rebuilt/fonts/sourcesanspro-regular.woff2 | `/public/404.html` |  | A third-party resource failed; check it is still served, or vendor it. |
| `V-f5fcfe` | validity | Request failed (net::ERR_FAILED): https://wayback-labs.sf.archive.org/usaid-rebuilt/fonts/sourcesanspro-bold.woff2 | `/public/404.html` |  | A third-party resource failed; check it is still served, or vendor it. |
| `S-bcd479` | security | Page contacts a third party: wayback-labs.sf.archive.org | `/public/404.html` | ASVS V3 | Every visitor's IP address and the page they are on go to this host. Serve the file from the explorer itself (fonts and libraries can be vendored), or keep it and say so in the review. |

<!-- explorer-checks:state {"passing": false, "date": "2026-12-26", "commit": "cfe7b9cf8e3187d2bf21e976ae4a512a5f7fb9c2", "open": ["A-434bb0", "A-6a1269", "S-4d1132", "S-74782d", "S-7545c2", "S-82b20f", "S-a01996", "S-a5f7e4", "S-b1ddf3", "S-b8ffa4", "S-c74312", "S-cc15f3", "S-f80626"], "titles": {"S-82b20f": "Probable insecure usage of temp file/directory.", "S-c74312": "Probable insecure usage of temp file/directory.", "S-cc15f3": "Probable insecure usage of temp file/directory.", "S-74782d": "Possible SQL injection vector through string-based query construction.", "S-7545c2": "Possible SQL injection vector through string-based query construction.", "S-b8ffa4": "Possible SQL injection vector through string-based query construction.", "S-b1ddf3": "Use of weak SHA1 hash for security. Consider usedforsecurity=False", "S-f80626": "Use of weak SHA1 hash for security. Consider usedforsecurity=False", "S-a01996": "Probable insecure usage of temp file/directory.", "S-a5f7e4": "Use of exec detected.", "S-4d1132": "Probable insecure usage of temp file/directory.", "A-6a1269": "The Search button's tooltip closes when the pointer moves towards it", "A-434bb0": "Dark mode: the filter box's example text is too faint"}} -->
