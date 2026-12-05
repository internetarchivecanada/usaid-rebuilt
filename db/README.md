# usaid_rebuilt (Postgres on the studio)

One row per (site, address) for every web page and PDF the fifty USAID rebuilds hold: `sites` (50 rows), `assets`, `live`.
Load order: `schema.sql`, `sites.sql`, `load_tsr.py` (36 sites built with the shared code), `load_other.py`
(usaid-www, usaid-archives, feedthefuture, pmi, neglecteddiseases, usaid-blog, usaid-stories, dec, ecd), `load_explorer.py`
(the Explorer lists addresses only, `holds_copies = false`), `views.sql`, `live_sample.py` (live-web sample), `estimates.sql`.
Views: `v_site_counts`, `v_unique_held`, `v_unique_all`, `v_host_est`.
Not loaded: usaid-ddl, usaid-results, usaid-roadmaps, usaid-idea (data and dashboards, not archived pages or PDFs).
Run `psql -d usaid_rebuilt` as `mark` on the studio.
