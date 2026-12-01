import bisect
import ipaddress
import urllib.request

import pyarrow.parquet as pq

parquet_url = 'https://samples.ipregistry.co/datasets/ipregistry-geolocation-sample.parquet'
local_parquet_file_path = 'ipregistry-geolocation-sample.parquet'

urllib.request.urlretrieve(parquet_url, local_parquet_file_path)
print(f'Parquet sample downloaded and saved locally as {local_parquet_file_path}')

table = pq.read_table(local_parquet_file_path)
print(f'{table.num_rows} rows')
print(table.schema)

rows = table.to_pylist()


def address_key(address):
    """An address as a value that sorts like addresses do: IPv4 before IPv6, then by number."""
    ip = ipaddress.ip_address(address)
    return ip.version, int(ip)


# Convert once: range bounds are text, as in the CSV file. They are parsed a single time
# and sorted by start, so that a lookup is a binary search and not a pass over every row.
ranges = sorted(
    ((address_key(row['ip_start']), address_key(row['ip_end']), row) for row in rows),
    key=lambda entry: entry[0])
starts = [entry[0] for entry in ranges]


def lookup(address):
    """The row whose range holds the address, or None.

    Geolocation ranges never overlap, so the range of an address is the last one
    that starts at or before it.
    """
    key = address_key(address)
    index = bisect.bisect_right(starts, key) - 1
    if index >= 0 and ranges[index][1] >= key:
        return ranges[index][2]
    return None


# A sample holds 100 random ranges, so the addresses looked up are taken from it,
# plus one that is in no range. With the full dataset, look up any address: lookup('8.8.8.8')
for ip_address in [rows[0]['ip_start'], rows[-1]['ip_end'], '0.0.0.1']:
    row = lookup(ip_address)
    if row is None:
        print(f'No data for IP: {ip_address}')
        continue
    print(f'Data for IP: {ip_address}')
    for name, value in row.items():
        print(f'    {name}: {value}')
