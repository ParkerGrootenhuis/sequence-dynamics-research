#!/usr/bin/env bash
# The table of SURVIVING_LOOPS.md without base 10, S = 1.   [Finite, exact]
# Usage: bash surviving_loops.sh > ../../data/walks/surviving_loops.txt      (needs numpy, scipy, python-flint)
set -euo pipefail
cd "$(dirname "$0")"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
export OMP_NUM_THREADS=1
xargs -P 4 -I{} bash -c 'set -- {}; python3 surviving_loops.py "$@" > "'"$work"'/$1.$2"' <<'RULES'
decimal 0 132 90
ternary 1 102 90
ternary 2 102 60
binary 1 100 120
negabinary 1 100 120
gray 1 100 300
backwards3 0 102 90
backwards3 1 102 120
negaternary 1 102 120
negaternary 2 102 60
factorial 1 102 90
factorial 2 102 120
doubled 0 102 90
RULES
cd "$work"
for f in decimal.0 ternary.1 ternary.2 binary.1 negabinary.1 gray.1 backwards3.0 backwards3.1 negaternary.1 negaternary.2 factorial.1 factorial.2 doubled.0; do cat "$f"; done
