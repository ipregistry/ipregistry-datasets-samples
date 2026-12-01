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

# A sample holds 100 random ranges, so the address looked up is the start of the first one.
# With the full dataset, set any address instead: ip_address = '8.8.8.8'
ip_address = rows[0]['ip_start']

# Range bounds are text, as in the CSV file: they are parsed to be compared as addresses.
# IPv4 and IPv6 ranges share the file, hence the test on the address version.
ip = ipaddress.ip_address(ip_address)
for row in rows:
    start = ipaddress.ip_address(row['ip_start'])
    end = ipaddress.ip_address(row['ip_end'])
    if start.version == ip.version and start <= ip <= end:
        print(f'Data for IP: {ip_address}')
        for name, value in row.items():
            print(f'    {name}: {value}')
