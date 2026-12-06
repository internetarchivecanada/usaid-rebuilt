insert into sites (site,name,grp,domains) values
('senegal','USAID/Senegal','Mission and program sites','senegal.usaid.gov'),
('centralasia','USAID/Central Asia','Mission and program sites','centralasia.usaid.gov'),
('russia','USAID/Russia','Mission and program sites','russia.usaid.gov'),
('indonesia','USAID/Indonesia','Mission and program sites','indonesia.usaid.gov'),
('romania','USAID/Romania','Mission and program sites','romania.usaid.gov'),
('brazil','USAID/Brazil','Mission and program sites','brazil.usaid.gov'),
('timor-leste','USAID/Timor-Leste','Mission and program sites','timor-leste.usaid.gov'),
('bulgaria','USAID/Bulgaria','Mission and program sites','bulgaria.usaid.gov'),
('colombia','USAID/Colombia','Mission and program sites','colombia.usaid.gov'),
('armenia','USAID/Armenia','Mission and program sites','armenia.usaid.gov'),
('vietnam','USAID/Vietnam','Mission and program sites','vietnam.usaid.gov'),
('eastafrica','USAID/East Africa','Mission and program sites','eastafrica.usaid.gov'),
('macedonia','USAID/Macedonia','Mission and program sites','macedonia.usaid.gov') on conflict (site) do update set name=excluded.name, grp=excluded.grp, domains=excluded.domains;
