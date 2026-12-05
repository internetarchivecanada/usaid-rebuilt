create or replace view v_host_est as
with tot as (
  select split_part(norm_url,'/',1) host, kind, count(distinct norm_url) n
  from assets where site in (select site from sites where holds_copies) group by 1,2),
smp as (
  select split_part(a.norm_url,'/',1) host, a.kind, count(*) s,
         count(*) filter (where l.verdict='gone') g, count(*) filter (where l.verdict='available') av,
         count(*) filter (where l.verdict='unknown') u
  from live l join assets a on a.id=l.asset_id group by 1,2)
select t.host, t.kind, t.n, coalesce(s.s,0) sampled, coalesce(s.g,0) g, coalesce(s.av,0) av, coalesce(s.u,0) u,
       h.home_status,
       case when h.home_status='dns' then t.n else round(t.n*coalesce(s.g,0)::numeric/nullif(s.s,0)) end est_gone,
       case when h.home_status='dns' then 0 else round(t.n*coalesce(s.av,0)::numeric/nullif(s.s,0)) end est_avail,
       case when h.home_status='dns' then 0 else round(t.n*coalesce(s.u,0)::numeric/nullif(s.s,0)) end est_unknown
from tot t left join smp s using (host,kind) left join host_live h on h.host=t.host;
