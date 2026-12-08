drop table if exists report63_sampled;
create table report63_sampled as select * from report63;
drop table if exists report63;
create table report63 as
with e as (
  select site, kind, norm_url from ever where not has_query and not trap group by 1,2,3
), held_any as (select distinct kind, norm_url from assets where site<>'usaid'),
x as (
  select e.site, e.kind, e.norm_url,
    (h.norm_url is not null or (e.site<>'usaid' and exists (select 1 from assets a where a.site=e.site and a.kind=e.kind and a.norm_url=e.norm_url))) as held,
    w.verdict as wb, l.verdict as lv
  from e
  left join held_any h on h.kind=e.kind and h.norm_url=e.norm_url and e.site='usaid'
  left join wb_play w on w.kind=e.kind and w.norm_url=e.norm_url
  left join live_full l on l.kind=e.kind and l.norm_url=e.norm_url
)
select site, kind,
  count(*) ever,
  count(*) filter (where wb='available' or (held and wb is null)) wb_now,
  count(*) filter (where wb='not_available') wb_not,
  count(*) filter (where wb='unknown' or (wb is null and not held)) wb_untested,
  count(*) filter (where lv='gone') live_gone,
  count(*) filter (where lv='moved') live_moved,
  count(*) filter (where lv='available') live_avail,
  count(*) filter (where lv is distinct from 'gone' and lv is distinct from 'moved' and lv is distinct from 'available' and split_part(norm_url,'/',1) in ('www.usaid.gov','usaid.gov')) live_likely_gone_www,
  count(*) filter (where lv is distinct from 'gone' and lv is distinct from 'moved' and lv is distinct from 'available' and split_part(norm_url,'/',1) not in ('www.usaid.gov','usaid.gov')) live_cant_tell
from x group by 1,2 order by 1,2;
select kind, sum(ever) ever, sum(wb_now) wb_now, sum(wb_not) wb_not, sum(wb_untested) untested, sum(live_gone) gone, sum(live_moved) moved, sum(live_avail) avail, sum(live_likely_gone_www) likely, sum(live_cant_tell) cant from report63 group by 1 order by 1;
select kind, sum(ever) ever, sum(wb_now) wb_now, sum(wb_not) wb_not, sum(wb_untested) untested from report63_sampled group by 1 order by 1;
