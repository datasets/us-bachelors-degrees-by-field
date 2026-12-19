#!/bin/sh
# Download NCES Digest of Education Statistics table 322.10 (2023 edition) into archive/ (frozen snapshot).
set -eu
cd "$(dirname "$0")/../archive"
curl -sSf -A "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)" -o tabn322.10.xlsx \
  https://nces.ed.gov/programs/digest/d23/tables/xls/tabn322.10.xlsx
