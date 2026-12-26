# USAID, Rebuilt

One page that brings together Wayback Machine Labs' rebuilds of USAID's websites, document libraries and data
dashboards, served on the studio at `/usaid-rebuilt/` (static).

- `tools/build.py` writes `public/index.html`, `about.html`, `404.html`, `sitemap.xml` and `robots.txt`. The ten
  rebuilds and their texts are listed at the top of it, copied from each one's tile in the waybacklabs repo.
- `tools/make_cover.py` makes `cover/usaid-rebuilt-cover.jpg` (the tile cover) from `public/covers/`.

After editing: `python3 tools/build.py`, commit, push, then on the studio `sudo deploy-tile deploy usaid-rebuilt`.

## The bar on every rebuild, and the search across all of them

- `shared/rebuilt_strip.py` is the "USAID, Rebuilt" bar shown at the top of every page of every rebuild (a link back
  here, a menu of all rebuilds, a link to the search). Each rebuild's repo carries an identical copy. Change it here,
  run `python3 tools/sync_strip.py` (or `... check`), then commit and deploy each repo it changed. usaid-www keeps
  an untracked copy on the studio (see the note at the top of `tools/sync_strip.py`).
- `public/search/` is the search across all rebuilds. `tools/search.js` asks each rebuild's `/search.json?q=` for its
  count and first five matches (NeglectedDiseases, a static site, is asked through its Pagefind index). The list of
  rebuilds and what each one searches is `SEARCH` in `tools/build.py`.
- The front page browses by topic and country (`TOPICS` and `PLACES` in `tools/build.py`); add a new rebuild to one of them.
  The two menus in its browse bar are built from those lists; `REGIONS` groups the countries, and a place it does not name
  is listed under “Other”. A choice is kept in the address as `?show=`.
- The typeface is Source Sans Pro, as on usaid.gov, served from `public/fonts/` (SIL Open Font License, `public/fonts/OFL.txt`).
  Its small thumbnail: `sips -Z 240 public/covers/<name>.jpg --out public/covers/small/<name>.jpg`.
- Adding a rebuild: add it to `GROUPS` and `SEARCH` in `tools/build.py` and to `GROUPS` in `shared/rebuilt_strip.py`,
  give its app a `/search.json`, then build, sync and deploy.


## Nightly monitor and measurement scripts

- `tools/monitor.py` (alerts by ntfy push) checks every rebuilt site every night at 03:15 on the studio (`com.wbmstudio.usaid-monitor`, plist in
  `tools/`): front page, up to three of its own links, About page, the bar, and front-page size and link count against the
  last clean night. Results: `~/tmp/usaid-monitor/latest.json`, log `~/logs/usaid-monitor.log`; exit status 1 when a site is
  flagged. The baseline moves only after a night with no flags.
- `tools/wb_play.py`, `tools/wb_play2.py`: play back Wayback captures of each address (`MODE=dec` or `MODE=explorer`).
- `tools/report2.sql`, `tools/total2.sql`: per-site and deduplicated numbers in the `usaid_rebuilt` database.
