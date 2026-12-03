# Explorer validation report: USAID, Rebuilt

| | |
|---|---|
| Explorer | USAID, Rebuilt (the hub page, its search across all rebuilds, and the bar every rebuild shows) |
| Live | https://wayback-labs.sf.archive.org/usaid-rebuilt/ |
| Repository | https://github.com/internetarchivecanada/usaid-rebuilt, checked at `668c98f` (first run), `82ea5db` (after fixes) and `61607ba` (restyled bar) |
| Date | December 3, 2026 |
| Checkers | explorer-checks 2026.11.30.1 (axe-core 4.14.1, html5lib, ruff, bandit, pip-audit, headless Chromium) |
| Pages checked | `public/`, `public/about.html`, `public/search/`, `public/404.html` from the repository; on the live site the search page with results and with none, and the bar on one page of each kind of rebuild (16 pages) |

**Status: passing** at commit `61607ba`, after four fixes made the same day and a restyle of the bar (version 3: a rust band in place of the near-black navy line, so it stands apart from the black notice under it; re-tested the same way). Full detail: `security-accessibility-checks.md`. The first run of the day, at `668c98f`, was not passing; its findings are the table below.

## Summary

| Category | Must fix now | Found and fixed today | Issues filed |
|---|---:|---:|---|
| Accessibility | 0 | 2 | not filed |
| Security | 0 | 1 | not filed |
| Code validity | 0 | 20 (one cause) | not filed |
| Best practices: missing element | not checked (the design checker was not run) | | |

## Findings (all fixed on the branch)

| What | Category | Where | Fixed in |
|---|---|---|---|
| The bar's menu button showed no focus ring on NeglectedDiseases pages, because that site's own style sheet removes focus rings with `!important`; the bar's links there got that site's ring, too faint on the white menu. The bar's focus rules are now `!important`. | Accessibility (WCAG 2.4.7, 1.4.11) | `shared/rebuilt_strip.py` | `b246554` |
| With the bar's menu left open, the next page links a keyboard user reached were hidden under it, and Escape did not close it. The menu now closes when focus leaves it, on Escape and on a click outside. | Accessibility (WCAG 2.4.11) | `shared/rebuilt_strip.py` | `b246554` |
| The search page used the result addresses each rebuild sends back without checking them. It now accepts only paths on this site. | Security (OWASP A05, ASVS V1) | `tools/search.js` | `53344ac` |
| The search page's two lists of the rebuilds linked by site path, not full address. | Code validity | `tools/build.py` | `2a0fa95` |

The live site and the live rebuilds still run the earlier code until these commits are deployed and the bar is copied to the other rebuilds (`tools/sync_strip.py`).

## Looked at, not failing

- **Accessibility.** After the fixes the bar was tested again on a local server running each rebuild's app with the new bar, and on NeglectedDiseases pages with it swapped in: 14 keyboard stops all with a ring, twelve menu behaviours, and no axe-core violation with the menu closed or open, light or dark, at 1280 or 320 px. In the first run, axe-core found no violation on the four hub pages, on the search page with results (light and dark, 1280 and 320 px wide), or inside the bar on six kinds of page with its menu closed and open. The bar was tabbed through with a real keyboard on four kinds of page: 14 stops, Enter opens and closes the menu, and its own focus ring shows on nine of the ten rebuilds. No hub page scrolls sideways at 320 px, and the bar stays inside the screen. The search page's progress line is a status message.
- **Security.** No secrets. Every title and note from a rebuild is put on the page as text, never as markup. No code from another host.
- **Code validity.** HTML parses, the script has no syntax error, the Python lints clean, the pages load without script errors.

## Not decided, for the owners

- Two advisories stand as before: the studio sends no content-security-policy header, and it adds its own page-view counter (apollo.archive.org) to every tile.
- The footer statement is re-dated to December 3, 2026 in `82ea5db`, with this passing run. It goes live with the next deploy.

## Could not check

- This report covers the hub's repository. The checks on the live rebuilds also showed problems that belong to those sites, not to the bar: for example unnamed thumbnail links and a low-contrast button in dark mode on the document library, faint notes and a sideways scroll at 320 px on the Website Explorer's site list, a sideways scroll on Dollars to Results country pages, and small touch targets on Country Roadmaps. None of the ten rebuilds has been through this checker itself.
- The `/search.json` answers the search page reads are code in the other rebuilds' repositories.
- usaid-www captured pages did not finish loading inside the checker's 90 seconds; the bar on one was tested separately once the page's own content had arrived.
