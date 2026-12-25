#!/usr/bin/env bash
# The degrees of the twelve rules of PREDICTIONS_2.md, from the stored lists of cuts.  [Finite, modulo one prime]
#
# Usage: bash degrees.sh > ../../data/numerals/degrees.txt     (needs g++; under a minute)
#
# For each rule: base_cuts proves the cuts and builds the pieces, and word_recurrence finds the shortest recurrence.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
g++ -O2 -std=c++17 -o "$work/cuts" "$here/../base_cuts.cpp"
g++ -O3 -std=c++17 -o "$work/recurrence" "$here/../word_recurrence.cpp"
while read -r system slip start terms; do
  echo "$system, S = $slip"
  "$work/cuts" "$system" "$slip" "$start" 0 "$work/g" "$work/w" "$here/../../data/numerals/cuts_${system}_$slip.txt"
  "$work/recurrence" "$work/g" "$work/w" "$terms" > "$work/out"
  grep '^whole word' "$work/out"
done <<'RULES'
negabinary 1 100 3000
gray 1 100 3000
backwards3 0 102 3000
backwards3 1 102 3000
backwards3 2 102 6000
negaternary 1 102 3000
negaternary 2 102 4000
factorial 1 102 3000
factorial 2 102 3000
doubled 0 102 3000
doubled 1 102 3000
doubled 2 102 15000
RULES