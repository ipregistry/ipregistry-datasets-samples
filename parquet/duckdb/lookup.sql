-- Load once: the sample goes into a table, with the range bounds cast to DuckDB's INET type,
-- so that queries compare addresses and no longer cast text on every row.
CREATE TABLE geolocation AS
    SELECT *, ip_start::INET AS range_start, ip_end::INET AS range_end
    FROM read_parquet('https://samples.ipregistry.co/datasets/ipregistry-geolocation-sample.parquet');

DESCRIBE geolocation;

-- One address. A sample holds 100 random ranges, so the address looked up is the start of the first one.
-- With the full dataset, set any address instead: SET VARIABLE ip = '8.8.8.8';
SET VARIABLE ip = (SELECT ip_start FROM geolocation LIMIT 1);

SELECT getvariable('ip') AS ip, * EXCLUDE (range_start, range_end)
FROM geolocation
WHERE range_start <= getvariable('ip')::INET
  AND range_end >= getvariable('ip')::INET;

-- Many addresses: a table of your own (logs, events, users) joined to the ranges.
-- Here it holds five addresses of the sample and one that is in no range.
CREATE TABLE addresses AS
    SELECT ip_end AS ip FROM geolocation LIMIT 5;
INSERT INTO addresses VALUES ('0.0.0.1');

-- Geolocation ranges never overlap, so the range of an address is the last one that starts
-- at or before it. An ASOF join finds it without comparing every address with every range.
-- The WHERE clause drops the addresses that are in no range.
SELECT a.ip, g.country_code, g.region_name, g.city
FROM addresses a
ASOF JOIN geolocation g ON a.ip::INET >= g.range_start
WHERE a.ip::INET <= g.range_end;
