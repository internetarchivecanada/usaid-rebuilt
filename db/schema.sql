-- Database usaid_rebuilt: every web page and PDF the fifty USAID rebuilds hold, one row per (site, address).
-- Facts only: addresses, Wayback capture times, sizes and checksums come from the copies themselves.
CREATE TABLE IF NOT EXISTS sites (
    site        text PRIMARY KEY,          -- service name on the studio, e.g. kenya
    name        text NOT NULL,
    grp         text NOT NULL,
    domains     text NOT NULL,             -- original address(es) the copies came from
    holds_copies boolean NOT NULL DEFAULT true,  -- false: the site lists addresses only, it does not hold the files
    note        text
);
CREATE TABLE IF NOT EXISTS assets (
    id          bigserial PRIMARY KEY,
    site        text NOT NULL REFERENCES sites(site),
    kind        text NOT NULL CHECK (kind IN ('page','pdf')),
    url         text NOT NULL,             -- address as archived
    norm_url    text NOT NULL,             -- lower-case host, no scheme, no fragment, no trailing slash
    wb_ts       text,                      -- Wayback capture time of the copy shown
    bytes       bigint,
    sha1        text,                      -- checksum of the saved file (PDFs)
    title       text,
    source      text NOT NULL,             -- where the row came from
    UNIQUE (site, kind, norm_url)
);
CREATE INDEX IF NOT EXISTS assets_norm ON assets (kind, norm_url);
CREATE INDEX IF NOT EXISTS assets_sha1 ON assets (sha1) WHERE sha1 IS NOT NULL;
-- Live-web check (filled in by a separate job; empty until then)
CREATE TABLE IF NOT EXISTS live (
    asset_id    bigint PRIMARY KEY REFERENCES assets(id) ON DELETE CASCADE,
    checked_at  timestamptz NOT NULL,
    status      text,                      -- HTTP status, or dns / tls / timeout
    final_url   text,
    verdict     text                       -- available | gone | unknown
);
