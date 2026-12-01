## Requirements

To run the DuckDB script `lookup.sql`, Docker is necessary since the script is executed within a Docker container.

## How to Run

Execute the following command on Linux:

```
$ ./test.sh
```

This reads the Parquet sample of the geolocation dataset straight from
_samples.ipregistry.co_, lists its columns with their types, then displays the
row whose range contains the IP address looked up.

## Important Information

Parquet files have the same columns and rows as the CSV files, with types:
text, `DOUBLE` for coordinates, `BIGINT` for AS numbers and `BOOLEAN` for flags.
An empty CSV value is `NULL`.

Range bounds (`ip_start`, `ip_end`) are text, IPv4 and IPv6 in the same file.
The script casts them to DuckDB's `INET` type to compare them as addresses. If
you run many lookups against a full dataset, cast them once into a table of your
own rather than in each query.

Please be aware that the dataset samples are refreshed at least daily and contain only 100 random entries.
That is why the script looks up the first address of the sample. With a full
dataset, set the `ip` variable to the address you need.
