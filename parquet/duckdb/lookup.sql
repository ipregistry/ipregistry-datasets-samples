-- Loads the Parquet sample of the geolocation dataset, shows its columns and looks up an IP address.

CREATE TABLE geolocation AS
    SELECT * FROM read_parquet('https://samples.ipregistry.co/datasets/ipregistry-geolocation-sample.parquet');

DESCRIBE geolocation;

-- A sample holds 100 random ranges, so the address looked up is the start of the first one.
-- With the full dataset, set any address instead: SET VARIABLE ip = '8.8.8.8';
SET VARIABLE ip = (SELECT ip_start FROM geolocation LIMIT 1);

-- Range bounds are text, as in the CSV file: they are cast to INET to be compared as addresses.
-- IPv4 and IPv6 ranges share the file; an INET value of one family never falls between two of the other.
SELECT getvariable('ip') AS ip, *
FROM geolocation
WHERE ip_start::INET <= getvariable('ip')::INET
  AND ip_end::INET >= getvariable('ip')::INET;
