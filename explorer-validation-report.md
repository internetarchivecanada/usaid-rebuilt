# Explorer validation report: USAID, Rebuilt

| | |
|---|---|
| Explorer | USAID, Rebuilt (the hub and its search) |
| Live | https://wayback-labs.sf.archive.org/usaid-rebuilt/ |
| Repository | https://github.com/internetarchivecanada/usaid-rebuilt, checked at `cfe7b9c` |
| Date | December 26, 2026 |
| Checkers | explorer-checks 2026.11.30.1 (axe-core 4.14.1, html5lib, ruff, bandit, pip-audit, headless Chromium) |
| Pages checked | `public/`, `public/about.html`, `public/search/`, `public/hosts/`, `public/404.html` |

**Status: not passing.** Full detail and fixes: `security-accessibility-checks.md`.

## Summary

| Category | Must fix | Issues filed |
|---|---:|---|
| Accessibility | 2 | not filed |
| Security | 11 | not filed |
| Code validity | 0 | |
| Best practices: missing element | not checked (the design checker was not run) | |

## Findings

| What | Category | Where | Issue |
|---|---|---|---|
| The Search button's tooltip closes when the pointer moves towards it (6px gap). | Accessibility (WCAG 1.4.13) | `tools/build.py` `.tip` | not filed |
| Dark mode: the filter box's example text is 3.56:1. | Accessibility (WCAG 1.4.3) | `tools/build.py` `.brow input` | not filed |
| Harvested host names go into SQL text unescaped (3 places). | Security (A05 · V1) | `db/live_sample.py:56,75,77` | not filed |
| Code is run or imported from `/tmp`, where any local account can write (3 findings). | Security (A05/A08) | `tools/wb_alt2.py:6`, `tools/wb_play2.py:3` | not filed |
| A log with a fixed name in `/tmp` (3 places). | Security (minor) | `db/live_full.py:105,106,119` | not filed |
| SHA1 used for de-duplication without `usedforsecurity=False` (2 places). | Security (A04) | `db/load_other.py:20`, `db/load_tsr.py:36` | not filed |

None of the security items is in a file the web server serves: they are in the hand-run database and tool scripts.

## Looked at, not failing

- **Accessibility.** No axe-core violation in light or dark mode; menus, search and filter work by keyboard; nothing is hidden under the sticky bar; no sideways scroll at 320 px; text spacing clips nothing.
- **Security.** No secrets. Names and descriptions are escaped or set as text. No code from another host.
- **Code validity.** The four console errors on `404.html` happen only when served from a local copy; on the live site its fonts load.

## Not decided, for the owners

- The footer on the live pages still says accessibility was checked December 3, 2026. That was before the redesign. Fix and re-run, or take the statement down.

## Could not check

- The bar shown on the other rebuilds (`shared/rebuilt_strip.py`, changed since December 3) was read for security but not re-tested in the browser.
- The rebuilds themselves and their `/search.json` answers are other repositories.
- The studio host (ports, accounts, TLS).
