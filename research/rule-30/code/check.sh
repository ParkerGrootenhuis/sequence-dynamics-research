#!/bin/bash
# Checks of this folder, from research/rule-30. Usage: bash code/check.sh jump | sideways | wall | sets | cycles | slowest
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
  "$d/jump" 30 12 > "$d/table"; head -n 14 data/jump_sizes.txt | cmp - "$d/table" ;;
sideways) python3 -B code/sideways.py 1000 4 4 > "$d/o"; cmp "$d/o" data/sideways.txt ;;
wall) python3 -B code/wall_lemma.py 11 500 > "$d/o"; cmp "$d/o" data/wall_lemma.txt ;;
sets) python3 -B code/certify_all.py > "$d/o"; cmp "$d/o" data/certify_all.txt ;;
cycles)
  g++ -O3 -fopenmp code/cycles.cpp -o "$d/c"
  for P in 4 8 12 16; do "$d/c" $P 20000000; done > "$d/o"; cmp "$d/o" data/cycles.txt ;;
slowest)
  g++ -O3 -fopenmp code/slowest.cpp -o "$d/s"
  "$d/s" 14 4000 > "$d/o"; cmp "$d/o" data/slowest.txt ;;
*) echo "usage: check.sh jump | sideways | wall | sets | cycles | slowest"; exit 2 ;;
esac
echo "$1: OK"
