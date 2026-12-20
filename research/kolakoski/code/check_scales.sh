#!/bin/sh
set -eu
root=$(CDPATH='' cd "$(dirname "$0")/.." && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd "$work"
cp "$root/data/rates.txt" "$root/data/windows.jsonl" .
for name in paired_bound joint faces; do
    g++ -std=c++17 -O3 -fsanitize=signed-integer-overflow -fno-sanitize-recover=all "$root/code/$name.cpp" -o "$name"
done
./paired_bound > bounds.csv
./joint > joint.csv
python3 "$root/code/witnesses.py" > examples.csv
python3 "$root/code/compare.py" > ratios.csv
for f in bounds.csv joint.csv examples.csv ratios.csv; do
    diff -u "$root/data/$f" "$f"
done
echo 'Checkpoint 4 passed.'
./faces > faces.csv
python3 "$root/code/profiles.py" > profiles.csv
python3 -B "$root/code/certify.py" > windows.csv
for f in faces.csv profiles.csv windows.csv; do
    diff -u "$root/data/$f" "$f"
done
echo 'Checkpoint 5 passed.'
