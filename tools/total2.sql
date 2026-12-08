with e as (select kind, norm_url from ever where not has_query and not trap group by 1,2),
held as (select distinct kind, norm_url from assets where site<>'usaid')
select e.kind, count(*) ever,
 count(*) filter (where w.verdict='available' or (h.norm_url is not null and w.verdict is null)) wb_now,
 count(*) filter (where w.verdict='not_available') wb_not,
 count(*) filter (where w.verdict='unknown' or (w.verdict is null and h.norm_url is null)) wb_untested,
 count(*) filter (where l.verdict='gone') live_gone, count(*) filter (where l.verdict='moved') live_moved,
 count(*) filter (where l.verdict='available') live_avail,
 count(*) filter (where l.verdict is distinct from 'gone' and l.verdict is distinct from 'moved' and l.verdict is distinct from 'available' and split_part(e.norm_url,'/',1) in ('www.usaid.gov','usaid.gov')) likely_www,
 count(*) filter (where l.verdict is distinct from 'gone' and l.verdict is distinct from 'moved' and l.verdict is distinct from 'available' and split_part(e.norm_url,'/',1) not in ('www.usaid.gov','usaid.gov')) cant
from e left join held h using (kind, norm_url) left join wb_play w using (kind, norm_url) left join live_full l using (kind, norm_url) group by 1 order by 1;
