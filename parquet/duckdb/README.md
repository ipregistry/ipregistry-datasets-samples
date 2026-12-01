## Requirements

To run the DuckDB script `lookup.sql`, Docker is necessary since the script is executed within a Docker container.

## How to Run

Execute the following command on Linux:

```
$ ./test.sh
```

This reads the Parquet sample of the geolocation dataset straight from
_samples.ipregistry.co_ into a table, lists its columns with their types, then:

1. displays the row whose range contains one IP address;
2. joins a small table of addresses to the ranges, the way you would enrich
   logs or events.

## Important Information

Parquet files have the same columns and rows as the CSV files, with types:
text, `DOUBLE` for coordinates, `BIGINT` for AS numbers and `BOOLEAN` for flags.
An empty CSV value is `NULL`.

Range bounds (`ip_start`, `ip_end`) are text, IPv4 and IPv6 in the same file.
Text does not sort like addresses do, so cast the bounds once, when you load the
file, as the script does with DuckDB's `INET` type. A query that casts them
itself reads and converts every row each time it runs.

To enrich many addresses, load the file into a table, cast the bounds once and
join. Geolocation ranges never overlap, so the range of an address is the last
one that starts at or before it, which is what an `ASOF JOIN` finds.

To look up one address per request inside an application, use the
[MMDB file](../../mmdb) instead: it is built for single lookups and needs no
database.

Please be aware that the dataset samples are refreshed at least daily and contain only 100 random entries.
That is why the script looks up addresses taken from the sample. With a full
dataset, set the `ip` variable to the address you need and join your own table.
