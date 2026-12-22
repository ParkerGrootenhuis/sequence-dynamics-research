#!/bin/sh
# Quick check (about a minute). For all 40 saved transitions run: python3 prove.py 0 40  (about 40 minutes)
set -eu
here=$(cd "$(dirname "$0")" && pwd);work=$(mktemp -d);trap 'rm -rf "$work"' EXIT
cp "$here"/*.py "$here"/*.cpp "$work";cd "$work"
g++ -O3 -march=native registers.cpp -o registers;g++ -O3 -march=native field.cpp -o field;g++ -O3 -march=native flow.cpp -o flow
for b in 5 6 10 18 34;do ./field $b 300000;./registers $b 300000;done
./flow 10 1000000
python3 -B crystals.py
python3 -B symbolic.py 10 26 >/dev/null
python3 -B prove.py 0 10
python3 -B controls.py
