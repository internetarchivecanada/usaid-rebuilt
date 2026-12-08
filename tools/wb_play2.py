"""Wrapper: run wb_play.main() on a chosen candidate set. MODE=dec (DEC library PDFs, held or not) or MODE=explorer (Explorer-only addresses no rebuild holds)."""
import os, sys
sys.path.insert(0, "/tmp")
import wb_play
orig = wb_play.sql
MODE = os.environ["MODE"]
Q = {
 "dec": "select e.norm_url, e.kind, e.url, coalesce(e.last200,'') from ever e where e.site='dec' and e.kind='pdf' and not e.has_query and not e.trap and not exists (select 1 from wb_play w where w.norm_url=e.norm_url and w.kind=e.kind) order by e.norm_url",
 "explorer": "select distinct on (e.norm_url, e.kind) e.norm_url, e.kind, e.url, coalesce(e.last200,'') from ever e where e.site='usaid' and not e.has_query and not e.trap and not exists (select 1 from assets a where a.site<>'usaid' and a.kind=e.kind and a.norm_url=e.norm_url) and not exists (select 1 from wb_play w where w.norm_url=e.norm_url and w.kind=e.kind) order by e.norm_url, e.kind, e.last200 desc",
}
def sql(q, stdin=None):
    if stdin is None and "distinct on (e.norm_url, e.kind)" in q and "from ever e" in q:
        q = Q[MODE]
    return orig(q, stdin)
wb_play.sql = sql
wb_play.main()
