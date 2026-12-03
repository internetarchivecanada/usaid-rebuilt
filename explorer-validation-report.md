# Explorer validation report: USAID, Rebuilt

| | |
|---|---|
| Explorer | USAID, Rebuilt (the hub page, its search across all rebuilds, and the bar every rebuild shows) |
| Live | https://wayback-labs.sf.archive.org/usaid-rebuilt/ |
| Repository | https://github.com/internetarchivecanada/usaid-rebuilt at `668c98f` |
| Date | December 3, 2026 |
| Checkers | explorer-checks 2026.11.30.1 (axe-core 4.14.1, html5lib, ruff, bandit, pip-audit, headless Chromium) |
| Pages checked | `public/`, `public/about.html`, `public/search/`, `public/404.html` from the repository; on the live site the search page with results and with none, and the bar on one page of each kind of rebuild (16 pages) |

**Status: not passing.** Full detail: `security-accessibility-checks.md`.

## Summary

| Category | Must fix | Issues filed |
|---|---:|---|
| Accessibility | 2 | not filed |
| Security | 1 | not filed |
| Code validity | 20 (one cause) | not filed |
| Best practices: missing element | not checked (the design checker was not run) | |

## Findings

| What | Category | Where | Issue |
|---|---|---|---|
| The bar's menu button shows no focus ring on NeglectedDiseases pages, because that site's own style sheet removes focus rings with `!important`; the bar's links there get that site's ring, which is too faint on the white menu. | Accessibility (WCAG 2.4.7, 1.4.11) | `shared/rebuilt_strip.py`, the two `:focus-visible` rules | not filed |
| With the bar's menu left open, the next page links a keyboard user reaches are hidden under it, and Escape does not close it. | Accessibility (WCAG 2.4.11) | `shared/rebuilt_strip.py`, the menu | not filed |
| The search page uses the result addresses each rebuild sends back without checking that they are addresses on this site. | Security (OWASP A05, ASVS V1) | `tools/search.js`, `section()` | not filed |
| The search page's two lists of the rebuilds link to them by site path (`/dec/search`), not by full address, so the links cannot be checked from the repository; the other pages use full addresses. Twenty links, one cause. | Code validity | `tools/build.py`, `search()` | not filed |

## Looked at, not failing

- **Accessibility.** axe-core found no violation on the four hub pages, on the search page with results (light and dark, 1280 and 320 px wide), or inside the bar on six kinds of page with its menu closed and open. The bar was tabbed through with a real keyboard on four kinds of page: 14 stops, Enter opens and closes the menu, and its own focus ring shows on nine of the ten rebuilds. No hub page scrolls sideways at 320 px, and the bar stays inside the screen. The search page's progress line is a status message.
- **Security.** No secrets. Every title and note from a rebuild is put on the page as text, never as markup. No code from another host.
- **Code validity.** HTML parses, the script has no syntax error, the Python lints clean, the pages load without script errors.

## Not decided, for the owners

- Two advisories stand as before: the studio sends no content-security-policy header, and it adds its own page-view counter (apollo.archive.org) to every tile.
- The footer statement "Meets WCAG 2.2 Level AA, checked November 30, 2026" was written before the search page existed. It should be re-dated only after a passing run.

## Could not check

- This report covers the hub's repository. The checks on the live rebuilds also showed problems that belong to those sites, not to the bar: for example unnamed thumbnail links and a low-contrast button in dark mode on the document library, faint notes and a sideways scroll at 320 px on the Website Explorer's site list, a sideways scroll on Dollars to Results country pages, and small touch targets on Country Roadmaps. None of the ten rebuilds has been through this checker itself.
- The `/search.json` answers the search page reads are code in the other rebuilds' repositories.
- usaid-www captured pages did not finish loading inside the checker's 90 seconds; the bar on one was tested separately once the page's own content had arrived.
