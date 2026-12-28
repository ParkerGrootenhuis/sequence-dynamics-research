#!/bin/bash
# Compile the proof and test the rule. Usage: LEAN=/path/to/lean bash check.sh
# Lean 4.35.0, no Mathlib. Compiled files go to a temporary folder.
set -e
cd "$(dirname "$0")"; L=${LEAN:-lean}; PY=$(command -v python3 || command -v python)
d=$(mktemp -d); trap 'rm -rf "$d"' EXIT
cp ./*.lean ./*.py "$d"; code=$(cd ../code && pwd); here=$PWD; cd "$d"; export LEAN_PATH=.
"$PY" gen_graph.py; diff --strip-trailing-cr GraphData.lean "$here/GraphData.lean"
# Files on one line do not need each other, so they are compiled at the same time.
build() { local ps=() m p; for m; do "$L" -o $m.olean $m.lean & ps+=($!); done; for p in "${ps[@]}"; do wait $p; done; }
build Rule GraphData
build Graph TwoRows
build FiveSteps RowCircle
build AllSlips FiniteRows
build Ends
build Endless
build Anchors
build Melting
build Labels
build Recurrence
build RecurrenceAll
build EachCircle
"$L" Check.lean
"$PY" -B compare_rule.py "$L" "$(cygpath -m "$code" 2>/dev/null || echo "$code")"
