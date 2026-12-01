#!/bin/bash

docker run --rm -v $(pwd):/app -w /app duckdb/duckdb duckdb -c ".read lookup.sql"
