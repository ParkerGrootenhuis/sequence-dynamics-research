#!/bin/bash
# Checks of this folder, from research/rule-30. Usage: bash code/check.sh jump | sideways | wall | sets | cycles | slowest | stubborn | freedom | periods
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
  for P in 8 12 16 20; do "$d/c" $P 3e7; done > "$d/o"
  head -n "$(wc -l < "$d/o")" data/cycles.txt | cmp - "$d/o" ;;
freedom)
  g++ -O3 code/freedom.cpp -o "$d/f"
  for c in 0001 0011 0111; do "$d/f" $c 200000 4 6 8 10 12 14; done > "$d/o"
  grep -Ev 'm=1[68]' data/freedom.txt | cmp - "$d/o"
  python3 -B code/check_freedom.py data/freedom.txt data/periods.txt ;;
periods)
  g++ -O3 -fopenmp code/periods.cpp -o "$d/p"
  for P in 4 8 12 16 20; do "$d/p" $P 34 300000; done > "$d/o"
  head -n "$(wc -l < "$d/o")" data/periods.txt | cmp - "$d/o" ;;
stubborn)
  g++ -O3 -fopenmp code/stubborn.cpp -o "$d/s"
  for c in 0001 0011 0111; do "$d/s" $c 150 104 12000 > "$d/o_$c" & done; wait
  cat "$d"/o_* | cmp - data/stubborn.txt ;;
slowest)
  g++ -O3 -fopenmp code/slowest.cpp -o "$d/s"
  "$d/s" 14 4000 > "$d/o"; cmp "$d/o" data/slowest.txt ;;
*) echo "usage: check.sh jump | sideways | wall | sets | cycles | slowest | stubborn | freedom | periods"; exit 2 ;;
esac
echo "$1: OK"
