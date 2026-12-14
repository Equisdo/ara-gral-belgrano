#!/bin/sh
# Download the third-party data used by the analysis. Nothing is redistributed here.
set -u
cd "$(dirname "$0")" || exit 1
mkdir -p data phase2/recovered/awi

get() { curl -gfLSs --max-time 300 --max-filesize 50000000 "$1" -o "$2"; }

failed=0
while read -r name url; do
  [ -n "$name" ] || continue
  get "$url" "data/$name" || { echo "failed: $name" >&2; failed=1; }
  sleep 1
done <sources/urls
get https://hs.pangaea.de/bathy/ps34/950317_hsall.dux.gz phase2/recovered/awi/950317_hsall.dux.gz ||
  { echo "failed: 950317_hsall.dux.gz" >&2; failed=1; }

# Live catalogues may change: a checksum mismatch means the provider updated the file.
sha256sum -c --quiet sources/sha256 || failed=1
exit $failed
