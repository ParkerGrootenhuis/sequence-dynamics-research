#!/bin/bash
# Checks of this folder. Usage: bash code/check.sh jump | lock | sideways   (from research/rule-30)
set -e
d=$(mktemp -d); trap 'rm -rf "$d"' EXIT
case "$1" in
jump)
  g++ -O3 -fopenmp code/jump.cpp -o "$d/jump"
  for r in 30 90 110; do
    python3 -B code/check_jump.py $r 5 > "$d/slow"
    "$d/jump" $r 5 | tail -n +3 | sed 's/^ *//; s/  */ /g' > "$d/fast"
    cmp "$d/slow" "$d/fast"
  done
  "$d/jump" 30 12 > "$d/table"; head -n 14 data/jump_sizes.txt | cmp - "$d/table"
  echo "jump sizes: OK" ;;
lock)
  g++ -O3 code/lock.cpp -o "$d/lock"
  for c in 0 1 01 001 011 0001 0011 0111; do
    b=10; case $c in 01|001|011) b=5;; esac
    "$d/lock" $c 18 $b 3000 > "$d/out_$c" &
  done; wait
  for c in 0 1 01 001 011 0001 0011 0111; do cat "$d/out_$c"; done | cmp - data/lock.txt
  python3 -B code/check_lock.py data/lock.txt 12
  echo "lock: OK" ;;
sideways)
  python3 -B code/sideways.py 1000 4 4 | cmp - data/sideways.txt
  echo "sideways: OK" ;;
*) echo "usage: check.sh jump | lock | sideways"; exit 2 ;;
esac
