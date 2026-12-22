#!/bin/sh
# Run every seed in a list in parallel, one per core, in rounds of growing length.
# Usage: sh run_search.sh BASE SEEDFILE JOBS        e.g.  sh run_search.sh 8 seeds_base8.txt 15
# Stop with Ctrl+C at any time; rerun the same command to resume. Results are in results/.
set -eu
B=${1:-8}; SEEDS=${2:-seeds_base8.txt}; J=${3:-15}
here=$(cd "$(dirname "$0")" && pwd); cd "$here"
[ -x ./ia ] || g++ -O3 -march=native -std=c++17 ia.cpp -o ia
[ -x ./dedup ] || g++ -O3 -march=native -std=c++17 dedup.cpp -o dedup
mkdir -p results
if [ ! -s results/seeds_merged.txt ]; then
  echo "Merging seeds that turn into the same sequence (a few minutes)..."
  ./dedup "$B" 1000000 < "$SEEDS" | awk '{print $1}' > results/seeds_merged.txt
fi
echo "$(wc -l < results/seeds_merged.txt) distinct seeds"
for CAP in 1000000000 10000000000 100000000000 1000000000000 10000000000000; do
  echo "=== round: up to $CAP steps per seed ($(date))"
  : > results/todo.txt
  while read s; do
    f=results/b${B}_$s.ckpt
    if [ -f "$f" ] && grep -q '^RESULT.*\(CYCLE\|DIES\)' "$f"; then continue; fi
    echo "$s" >> results/todo.txt
  done < results/seeds_merged.txt
  [ -s results/todo.txt ] || { echo "every seed has settled"; break; }
  xargs -P "$J" -I{} sh -c "./ia run $B {} $CAP results/b${B}_{}.ckpt > results/b${B}_{}.out" < results/todo.txt
  python3 summary.py "$B"
done
