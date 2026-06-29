#!/bin/bash
set -euo pipefail

# Build the custom module package
cd sample-modules && bash build.sh && cd -
P=$(ls sample-modules/dist/*.tar.gz | tail -1)

PROJECT="egfl-main"
REGION="europe-west2"
BUCKET="gs://egfl-data-2"
JOB_NAME="sample-$(date +%Y%m%d-%H%M%S)"
DATE_STAMP=$(date -u +%Y-%m-%d)

uv run --python 3.12 --with pip --with "$P" pipeline.py \
  --runner=DataflowRunner \
  --project="$PROJECT" \
  --region="$REGION" \
  --job_name="$JOB_NAME" \
  --temp_location="$BUCKET/data-engineering/retention/7/${DATE_STAMP}/temp/" \
  --staging_location="$BUCKET/data-engineering/retention/7/${DATE_STAMP}/temp/" \
  --requirements_file=requirements.txt \
  --save_main_session \
  --extra_package="$P" \
  --no_wait_until_finish
