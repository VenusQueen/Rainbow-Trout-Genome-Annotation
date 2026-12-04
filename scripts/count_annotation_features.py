#!/usr/bin/env python3
"""Count exact GFF/GTF feature labels, not unique biological genes."""
import argparse
import csv
import gzip
import sys
from collections import Counter
from pathlib import Path

def count_features(path):
    counts = Counter()
    opener = gzip.open if str(path).endswith(".gz") else open
    with opener(path, "rt", encoding="utf-8") as handle:
        for number, line in enumerate(handle, 1):
            if line.startswith("##FASTA"):
                break
            if not line.strip() or line.startswith("#"):
                continue
            fields = line.rstrip("\r\n").split("\t")
            if len(fields) != 9:
                raise ValueError(f"{path}:{number}: expected nine columns")
            counts[fields[2]] += 1
    return counts

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["file", "feature", "count"])
    for path in args.files:
        counts = count_features(path)
        for feature, count in sorted(counts.items()):
            writer.writerow([path.name, feature, count])

if __name__ == "__main__":
    main()
