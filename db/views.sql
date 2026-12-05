create or replace view v_site_counts as
select s.site, s.name, s.holds_copies,
  count(*) filter (where a.kind='page') as pages,
  count(*) filter (where a.kind='pdf') as pdf_addresses,
  count(distinct a.sha1) filter (where a.kind='pdf') as pdf_checksums
from sites s left join assets a on a.site=s.site group by s.site, s.name, s.holds_copies order by s.site;
-- Unique across the fifty: one page per address, one PDF per address; sites that hold copies only
create or replace view v_unique_held as
select kind, count(distinct norm_url) as unique_addresses, count(distinct sha1) as unique_checksums
from assets where site in (select site from sites where holds_copies) group by kind;
create or replace view v_unique_all as
select kind, count(distinct norm_url) as unique_addresses from assets group by kind;
