#!/bin/sh
set -eu
here=$(cd "$(dirname "$0")" && pwd)
saved="$here/../../data/collisions"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd "$work"
python3 -B "$here/proof.py"
python3 -B "$here/small.py"
python3 -B "$here/test.py"
python3 -B "$here/trials.py" > timings.csv
cmp timings.csv "$saved/timings.csv"
g++ -O3 -std=c++17 "$here/reference.cpp" -o ref
./ref > reference.txt
python3 -B "$here/bench.py" > stats.txt
cmp stats.txt "$saved/stats.txt"
cmp predicted.txt reference.txt
python3 -B "$here/compare.py" > pascal_checks.txt
cmp pascal_checks.txt "$saved/pascal_checks.txt"
echo 'All collision checks passed.'
