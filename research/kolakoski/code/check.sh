#!/bin/sh
set -eu
root=$(CDPATH='' cd "$(dirname "$0")/.." && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd "$work"
cp "$root/data/rates.txt" .
for name in cycles verify loops; do
    g++ -std=c++17 -O3 -fsanitize=signed-integer-overflow -fno-sanitize-recover=all "$root/code/$name.cpp" -o "$name"
done
./cycles 21 > cycles.txt
diff -u "$root/data/cycles.txt" cycles.txt
python3 "$root/code/analyze.py"
./verify > results.txt 2> twins.txt
python3 "$root/code/summary.py" > summary.csv
python3 "$root/code/auto.py"
./loops > loops.csv
for file in results.txt twins.txt summary.csv loops.csv; do
    diff -u "$root/data/$file" "$file"
done
echo 'All three checkpoints passed.'
