#!/usr/bin/env bash
# The degrees of the six rules of PREDICTIONS.md, from the stored lists of cuts.  [Finite, modulo one prime]
#
# Usage: bash predicted_degrees.sh > ../data/predicted_degrees.txt     (needs g++; under a minute)
#
# For each rule: base_cuts proves the cuts and builds the pieces, and word_recurrence finds the shortest recurrence.
set -euo pipefail
code="$(cd "$(dirname "$0")" && pwd)"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
g++ -O2 -std=c++17 -o "$work/cuts" "$code/base_cuts.cpp"
g++ -O3 -std=c++17 -o "$work/recurrence" "$code/word_recurrence.cpp"
while read -r base slip terms; do
  echo "base $base, S = $slip"
  "$work/cuts" "${base}s" "$slip" 10 0 "$work/g" "$work/w" "$code/../data/stutter/cuts_${base}_$slip.txt"
  "$work/recurrence" "$work/g" "$work/w" "$terms" > "$work/out"
  grep '^whole word' "$work/out"
done <<'RULES'
4 2 1500
5 2 7500
3 9 13000
6 1 2500
7 1 2500
8 1 2500
RULES
