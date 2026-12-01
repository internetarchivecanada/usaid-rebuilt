# USAID, Rebuilt

One page that brings together Wayback Machine Labs' rebuilds of USAID's websites, document libraries and data
dashboards, served on the studio at `/usaid-rebuilt/` (static).

- `tools/build.py` writes `public/index.html`, `about.html`, `404.html`, `sitemap.xml` and `robots.txt`. The ten
  rebuilds and their texts are listed at the top of it, copied from each one's tile in the waybacklabs repo.
- `tools/make_cover.py` makes `cover/usaid-rebuilt-cover.jpg` (the tile cover) from `public/covers/`.

After editing: `python3 tools/build.py`, commit, push, then on the studio `sudo deploy-tile deploy usaid-rebuilt`.
