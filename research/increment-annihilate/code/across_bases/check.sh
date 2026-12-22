#!/bin/sh
# Quick checks (a few minutes): solver against the literal rule, known periods, two settled base-8 seeds.
set -eu
here=$(cd "$(dirname "$0")" && pwd);work=$(mktemp -d);trap 'rm -rf "$work"' EXIT
cp "$here"/*.cpp "$work";cd "$work"
for f in ia settle brent all_seeds;do g++ -O3 -march=native -std=c++17 -w $f.cpp -o $f;done
for a in "4 3210" "5 3141" "6 1" "7 50" "8 03" "9 03" "10 1" "4 023232032103";do ./ia check $a 1000000;done
expect(){ ./ia run $1 $2 $3 | grep -q "CYCLE period=$4 " && echo "base $1 seed $2 period $4 OK" || { echo "base $1 seed $2 FAILED";exit 1; }; }
expect 4 1 1000000 15; expect 5 1 1000000 20; expect 6 1 1000000 16251; expect 8 1 1000000 63; expect 9 1 1000000 72
expect 7 312 100000000 1344; expect 7 313 100000000 1751400; expect 7 50 1000000000 21290166
expect 8 5015 400000000 896; expect 8 605 400000000 3584; expect 10 053 1000000 360; expect 10 1010 1000000 144
./settle 6 all 5 100000000 2>/dev/null
