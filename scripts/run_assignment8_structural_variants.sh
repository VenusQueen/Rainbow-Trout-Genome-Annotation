#!/usr/bin/env bash
# Reconstructed from the command lines recorded in BIOI610 Assignment 8.
# Runs chromosome A17 vs W17 alignment and SyRI analysis.
# Usage: bash scripts/run_assignment8_structural_variants.sh OmyA17.fna OmyW17.fna
set -euo pipefail

REF="${1:-OmyA17.fna}"
QUERY="${2:-OmyW17.fna}"
PREFIX="${3:-Omy17}"

for cmd in nucmer delta-filter show-coords syri; do
  command -v "$cmd" >/dev/null 2>&1 || { echo "Missing command: $cmd" >&2; exit 1; }
done
test -f "$REF" || { echo "Missing reference FASTA: $REF" >&2; exit 1; }
test -f "$QUERY" || { echo "Missing query FASTA: $QUERY" >&2; exit 1; }

nucmer --maxmatch -c 500 -b 500 -l 100 -p "$PREFIX" "$REF" "$QUERY"

# -m means many-to-many alignments, NOT one-to-one.
delta-filter -i 90 -l 100 -m "${PREFIX}.delta" > "${PREFIX}.filtered.delta"

show-coords -THrd "${PREFIX}.filtered.delta" > "${PREFIX}.filtered.coords"

syri \
  -c "${PREFIX}.filtered.coords" \
  -r "$REF" \
  -q "$QUERY" \
  -d "${PREFIX}.filtered.delta" \
  --prefix "$PREFIX"

echo "Finished: inspect SyRI output and filtered coordinates before interpretation."
echo "Plotting was performed separately in the original assignment."
