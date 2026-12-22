#!/usr/bin/env bash
# Checks for research/nc1-nc2, one per link in the proof chain.
#
#   scripts/checks/nc1-nc2.sh irreducibility   H1 (752) and H2 (1533) irreducible, from saved factor lists   [stdlib]
#   scripts/checks/nc1-nc2.sh intervals        unique Perron root in each width-1e-25 interval              [stdlib]
#   scripts/checks/nc1-nc2.sh grammar          closed grammars rebuilt, every certificate and edge rechecked,
#                                              exact Perron brackets                                         [numpy, scipy]
#   scripts/checks/nc1-nc2.sh recurrence       the recurrence polynomials annihilate the grammar exactly,
#                                              for all t (GMP)                                               [g++, libgmp-dev, sympy]
#   scripts/checks/nc1-nc2.sh rederive         the recurrence polynomials rediscovered by modular
#                                              Berlekamp-Massey and CRT, byte for byte                       [g++, sympy]
#   scripts/checks/nc1-nc2.sh recompute        every modular factor-degree list recomputed from scratch      [g++]
#
# Every check runs the archived programs unmodified in a temporary copy (scripts/scratch_run.sh)
# and never writes into the checkout. See research/nc1-nc2/README.md for how the links combine.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
self="$here/$(basename "${BASH_SOURCE[0]}")"
repo="$(cd "$here/../.." && pwd)"
run="$repo/scripts/scratch_run.sh"
expect="$repo/scripts/expect.sh"
cd "$repo/research/nc1-nc2"

grammar_inputs="code/explore.py code/grammar.py data/library1.json data/library2.json"
factor_inputs="code/verify.py data/rem1.json data/rem2.json data/poly1_core.json data/poly2_core.json $(echo data/full*.log) data/mod2_2.log"

case "${1:-}" in
  irreducibility)
    "$run" -c "$factor_inputs data/irreducibility_certificate.json" \
      -r "mv irreducibility_certificate.json committed_certificate.json && python3 verify.py \
          && cmp irreducibility_certificate.json committed_certificate.json \
          && mv NC1_minimal_growth_polynomial.csv NC1.csv && mv NC2_minimal_growth_polynomial.csv NC2.csv" \
      -s data/verification.txt -e . -o "NC1.csv NC2.csv"
    ;;
  intervals)
    "$run" -c "code/refine.py data/rem1.json data/rem2.json" -r "python3 refine.py" -s data/refined_roots.txt
    ;;
  grammar)
    "$run" -c "$grammar_inputs code/cuts.py code/census.py code/check_graph.py code/verify_roots.py \
               data/root_cert1.json data/root_cert2.json data/JSON_DIGESTS" \
      -r "python3 grammar.py >/dev/null \
          && python3 '$repo/scripts/json_digest.py' --drop-floats graph1.json graph2.json | diff - JSON_DIGESTS \
          && echo 'graph1.json and graph2.json match JSON_DIGESTS' \
          && python3 check_graph.py && python3 verify_roots.py" \
    | "$expect" '^PASS 1 certificates 13 all reachable rows 2419$' \
                '^PASS 2 certificates 39 all reachable rows 4393$' \
                '^PASS exact root bound 1 1422928778675 1422928778677 1000000000000$' \
                '^PASS exact root bound 2 1486343964363 1486343964364 1000000000000$'
    ;;
  recurrence)
    "$run" -c "$grammar_inputs code/prepare_bm.py code/verify_poly.cpp data/SHA256SUMS \
               data/poly1_core.json data/poly2_core.json data/poly1_full.json data/poly2_full.json" \
      -r 'python3 grammar.py >/dev/null && python3 prepare_bm.py \
          && sha256sum --quiet --ignore-missing -c SHA256SUMS && echo "bm inputs match SHA256SUMS" \
          && g++ -O3 verify_poly.cpp -lgmpxx -lgmp -o verify_poly \
          && for s in 1 2; do for n in core full; do
               echo "NC$s $n:"
               (head -n -36 "bm${s}_${n}.in"
                python3 -c "import json; a=json.load(open(\"poly${s}_${n}.json\")); print(len(a)-1); print(*a)") \
                 | ./verify_poly || exit 1
             done; done' \
    | "$expect" 'bm inputs match SHA256SUMS' '!FAIL'
    ;;
  rederive)
    "$run" -c "$grammar_inputs code/prepare_bm.py code/bm.cpp code/reconstruct.py data/SHA256SUMS" \
      -r 'python3 grammar.py >/dev/null && python3 prepare_bm.py && g++ -O3 bm.cpp -o bm \
          && for s in 1 2; do for n in full core; do head -n -28 "bm${s}_${n}.in" | ./bm > "bm${s}_${n}.out" || exit 1; done; done \
          && sha256sum --quiet -c SHA256SUMS && echo "bm inputs and outputs match SHA256SUMS" \
          && python3 reconstruct.py' \
      -e data -o "poly1_core.json poly2_core.json poly1_full.json poly2_full.json \
                  poly1_core.csv poly2_core.csv poly1_full.csv poly2_full.csv"
    ;;
  recompute)
    "$run" -c "$factor_inputs code/mod2.py code/modp_fast.cpp" -r "python3 verify.py --recompute" -s data/verification.txt
    ;;
  *)
    sed -n '2,/^[^#]/p' "$self" | sed '$d' | sed 's/^# \{0,1\}//'
    exit 2
    ;;
esac
