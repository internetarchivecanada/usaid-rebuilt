# Explorer validation report: USAID, Rebuilt

| | |
|---|---|
| Explorer | USAID, Rebuilt |
| Live URL | https://wayback-labs.sf.archive.org/usaid-rebuilt/ |
| Repository | https://github.com/internetarchivecanada/usaid-rebuilt |
| Commit checked | `49eddbf` |
| Date | November 30, 2026 |
| Checker | explorer-checks skill 2026.11.30.1; axe-core 4.14.1, html5lib, ruff, bandit, pip-audit, headless Chromium |
| Pages checked | `public/` (index), `public/about.html`, `public/404.html` |

## Summary

| Category | Must fix | Issues filed |
|---|---:|---|
| Accessibility | 0 | none |
| Security | 0 | none |
| Code validity | 0 | none |
| Best practices: missing element | 0 | none (explorer design checker passed except this report, November 30, 2026) |

## Findings fixed in this run

| What | Category | Where | Fixed in |
|---|---|---|---|
| Keyboard focus on the cards was not visible: the link's own outline was turned off and the card ring did not show | Accessibility (WCAG 2.4.7) | `tools/build.py` card CSS | `8769507` |
| 45 links pointed at `/usaid-rebuilt/…` and the sibling rebuilds by site-absolute path, so they could not be checked against the repository; in-site links are now relative and sibling links full addresses | Code validity | `tools/build.py` | `8769507` |
| Five style warnings (several imports or statements on one line) | Code validity | `tools/build.py`, `tools/make_cover.py` | `8769507` |

## Looked at, not failing

- **Code validity:** the three pages parse without errors, every local link and image resolves, and the pages load in Chromium with no console errors or failed requests. The footer has a Last updated date, time and zone written at build time.
- **Security:** no JavaScript in the pages; every title and description passes through `html.escape()` and every link is a literal in `tools/build.py`. No secrets, nothing over `http:`, no served dependencies.
- **Accessibility:** axe-core found no WCAG 2.0, 2.1 or 2.2 A or AA violation. By hand: reflow at 320 px, 200% zoom, heading order, landmarks and skip link, focus order and visibility, alt text, link purpose.

## Not decided, for the owners (advisory)

- **No Content-Security-Policy header.** A strict policy would also block the analytics the studio adds to every service, so it is a studio-wide decision.
- **Analytics.** On the live site the studio adds Internet Archive analytics to every service: Umami on the same host and Matomo at apollo.archive.org, with cookies disabled. This repository does not set it.

## Could not check

- Testing with people who use screen readers or other assistive technology.
- The studio host itself (Caddy configuration and server).
