## Requirements

To run the Python script `lookup.py`, Docker is necessary since the script is executed within a Docker container.

Outside Docker, it needs Python 3 and `pip install -r requirements.txt` ([pyarrow](https://arrow.apache.org/docs/python/)).

## How to Run

Execute the following command on Linux:

```
$ ./test.sh
Parquet sample downloaded and saved locally as ipregistry-geolocation-sample.parquet
100 rows
ip_start: string
ip_end: string
country_code: string
country_name: string
region_code: string
region_name: string
city: string
postal: string
latitude: double
longitude: double
time_zone: string
...
Data for IP: 99.115.92.64
    ip_start: 99.115.92.64
    ip_end: 99.115.92.87
    country_code: US
    country_name: United States
    region_code: US-TX
    region_name: Texas
    city: Longview
    postal: 75601
    latitude: 32.50068
    longitude: -94.74057
    time_zone: America/Chicago
...
No data for IP: 0.0.0.1
```

This will download the Parquet sample and save it locally as
_ipregistry-geolocation-sample.parquet_. It then lists the columns with their
types and displays the row whose range contains each IP address looked up.

## Important Information

Parquet files have the same columns and rows as the CSV files, with types:
text, doubles for coordinates, 64-bit integers for AS numbers and booleans for
flags. An empty CSV value is null.

Range bounds (`ip_start`, `ip_end`) are text, IPv4 and IPv6 in the same file.
The script parses them once with the standard `ipaddress` module and sorts the
ranges by start. Geolocation ranges never overlap, so the range of an address is
the last one that starts at or before it: each lookup is a binary search, not a
pass over every row.

A full dataset has millions of rows. To enrich many addresses, join them in an
engine such as DuckDB, as in the [DuckDB example](../duckdb). To look up one
address per request inside an application, use the [MMDB file](../../mmdb)
instead: it is built for single lookups.

Please be aware that the dataset samples are refreshed at least daily and contain only 100 random entries.
That is why the script looks up addresses taken from the sample. With a full
dataset, call `lookup` with the address you need.
