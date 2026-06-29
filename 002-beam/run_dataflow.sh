#!/bin/bash
set -euo pipefail

PROJECT="egfl-main"
REGION="europe-west2"
BUCKET="gs://egfl-data-2"

uv run 05_json.py \
  --runner=DataflowRunner \
  --project="$PROJECT" \
  --region="$REGION" \
  --temp_location="$BUCKET/tmp/beam-temp" \
  --staging_location="$BUCKET/tmp/beam-staging" \
  --no_wait_until_finish
