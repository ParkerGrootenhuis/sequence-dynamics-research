#!/bin/sh
set -eu
root=$(CDPATH='' cd "$(dirname "$0")/.." && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
g++ -O3 -std=c++17 "$root/code/base_scan.cpp" -o "$work/scan"
"$work/scan" > "$work/result.csv"
diff -u "$root/data/base_sweep.csv" "$work/result.csv"
python3 -B "$root/code/verify_bases.py"
