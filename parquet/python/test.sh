#!/bin/bash

docker run --rm -v $(pwd):/app -w /app python:3.13-slim sh -c "pip install --quiet --root-user-action=ignore --disable-pip-version-check -r requirements.txt && python lookup.py"
