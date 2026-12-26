# Explorer validation report: USAID, Rebuilt

| | |
|---|---|
| Explorer | USAID, Rebuilt (the hub and its search) |
| Live | https://wayback-labs.sf.archive.org/usaid-rebuilt/ |
| Repository | https://github.com/internetarchivecanada/usaid-rebuilt, checked at `cfe7b9c` (first run) and `191ab42` (after fixes) |
| Date | December 26, 2026 |
| Checkers | explorer-checks 2026.11.30.1 (axe-core 4.14.1, html5lib, ruff, bandit, pip-audit, headless Chromium) |
| Pages checked | `public/`, `public/about.html`, `public/search/`, `public/hosts/`, `public/404.html` |

**Status: passing** at commit `191ab42`, after 13 fixes made the same day. The first run, at `cfe7b9c`, was not passing; its findings are below. Full detail: `security-accessibility-checks.md`.

## Summary

| Category | Must fix now | Found and fixed today | Issues filed |
|---|---:|---:|---|
| Accessibility | 0 | 2 | not filed |
| Security | 0 | 11 | not filed |
| Code validity | 0 | 0 | |
| Best practices: missing element | not checked (the design checker was not run) | | |

## Findings (all fixed)

| What | Category | Where | Fixed in |
|---|---|---|---|
| The Search button's tooltip closed as the pointer moved towards it. | Accessibility (WCAG 1.4.13) | `tools/build.py` | `51c8338` |
| Dark mode: the filter box's example text was 3.56:1. | Accessibility (WCAG 1.4.3) | `tools/build.py` | `51c8338` |
| Harvested host names went into SQL text unescaped (3 places). | Security (A05, ASVS V1) | `db/live_sample.py` | `7b019cb` |
| Code was run or imported from `/tmp`, where any local account can write (3 findings). | Security (A05, A08) | `tools/wb_alt2.py`, `tools/wb_play2.py` | `7b019cb` |
| A log with a fixed name in `/tmp` (3 places). | Security (minor) | `db/live_full.py` | `7b019cb` |
| SHA1 used for duplicate detection without saying so (2 places). | Security (A04) | `db/load_other.py`, `db/load_tsr.py` | `7b019cb` |

None of the security items was in a file the web server serves.

## Looked at, not failing

- **Accessibility.** No axe-core violation in light or dark mode; menus, search and filter work by keyboard; nothing is hidden under the sticky bar; no sideways scroll at 320 px; text spacing clips nothing.
- **Security.** No secrets. Names and descriptions are escaped or set as text. No code from another host.
- **Code validity.** The four console errors on `404.html` happen only when served from a local copy; on the live site its fonts load.

## Not decided, for the owners

- The `db/` scripts call `/opt/homebrew/bin/psql`, which is not on the studio now (it is under `/opt/homebrew/opt/postgresql@16/bin/`). They need that path changed before they run again. Not a security or accessibility item.
- Advisory items in the full report are optional.

## Could not check

- The bar shown on the other rebuilds (`shared/rebuilt_strip.py`, changed since December 3) was read for security but not re-tested in the browser.
- The fixed hand-run scripts were parsed, and the quoting and the recovered helper were exercised; the scripts were not run end to end.
- The rebuilds themselves and their `/search.json` answers are other repositories.
- The studio host (ports, accounts, TLS).
