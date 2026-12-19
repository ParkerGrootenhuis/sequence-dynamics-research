#!/usr/bin/env bash
# Keep generated artifacts out of the checkout. Retain the work directory for inspection.
set -euo pipefail
cd "$(dirname "$0")"
src=$PWD
work=$(mktemp -d "${TMPDIR:-/tmp}/sporadic.XXXXXXXX")
echo "Output directory: $work"
export OPENBLAS_NUM_THREADS=1
export PYTHONUNBUFFERED=1
unset PYTHONOPTIMIZE
case ${1:-geometry} in
    geometry)
        cp -R checkpoint2{4..8} "$work/"
        cd "$work/checkpoint24"
        for name in completion obstruction verify allow_triangles parity_control illustrate; do
            python "$name.py"
        done
        cp presentation.json ../checkpoint25/
        cp presentation.json ../checkpoint26/
        cp verify.py ../checkpoint26/graph24.py
        cd ../checkpoint25
        python extract.py
        python verify.py
        cd ../checkpoint26
        python spider.py
        python verify.py
        cd ../checkpoint27
        python benchmark.py
        python verify.py
        cp classic_direct.json short_direct.json ../checkpoint28/
        cd ../checkpoint28
        python audit.py
        python verify.py
        ;;
    linear|history)
        if [[ $1 == history ]]; then
            : "${HANDOFF20:?Set HANDOFF20 to the absolute path of the checkpoint 20 working ZIP}"
            python -m zipfile -e "$HANDOFF20" "$work"
            cp -R checkpoint21 "$work/"
        fi
        cp -R checkpoint2{2,3} "$work/"
        cd "$work"
        if [[ $1 == history ]]; then
            for name in explore compound short_witness graded stabilizer all_graded_contexts \
                multicontext verify reflection_explore reflection_bound multiset_symmetry \
                verify_reflections nonlinear_search; do
                python "checkpoint21/$name.py"
            done
            python checkpoint22/verify.py --historical .
            python checkpoint23/cyclic_control.py
        else
            python checkpoint22/constructor.py --output checkpoint22/generated.json
            python checkpoint22/verify.py
            python checkpoint23/closure_exchange.py
            python checkpoint23/verify_closure.py
            cp checkpoint23/{closure_exchange,griess_family,recover_coefficients}.py checkpoint23/portable/
            cp "$src/requirements.txt" checkpoint23/portable/
            python checkpoint23/portable/constructor.py
        fi
        ;;
    *) echo 'Use geometry, linear or history' >&2; exit 2 ;;
esac
