#!/bin/bash
# Compile the proof and test the rule. Usage: LEAN=/path/to/lean bash check.sh
# Lean 4.35.0, no Mathlib. Compiled files go to a temporary folder.
set -e
cd "$(dirname "$0")"; L=${LEAN:-lean}; PY=$(command -v python3 || command -v python)
d=$(mktemp -d); trap 'rm -rf "$d"' EXIT
cp ./*.lean ./*.py "$d"; code=$(cd ../code && pwd); here=$PWD; cd "$d"; export LEAN_PATH=.
"$PY" gen_graph.py; diff --strip-trailing-cr GraphData.lean "$here/GraphData.lean"
for m in Rule GraphData Graph FiveSteps AllSlips; do "$L" -o $m.olean $m.lean; done
"$L" Check.lean
"$PY" -B compare_rule.py "$L" "$(cygpath -m "$code" 2>/dev/null || echo "$code")"
