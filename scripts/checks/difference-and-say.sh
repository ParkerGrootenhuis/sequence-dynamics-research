#!/usr/bin/env bash
# Checks for research/difference-and-say: the core half of the degree-489 theorem.
#
#   scripts/checks/difference-and-say.sh core        the 30,000-row grammar rebuilt byte for byte; every row and cut
#                                                    certificate, word equality to generation 100, populations to 869,
#                                                    exact Perron bracket; the recurrence inputs equal the grammar's core  [stdlib]
#   scripts/checks/difference-and-say.sh recurrence  the degree-1258 core annihilator holds for all t (GMP)               [g++, libgmp-dev]
#   scripts/checks/difference-and-say.sh factors     H = A*B exactly; A (489) and B (612) irreducible from saved factor
#                                                    lists; unique root of A in the Perron bracket                         [stdlib]
#   scripts/checks/difference-and-say.sh recompute   every modular factor-degree list recomputed from scratch             [g++]
#   scripts/checks/difference-and-say.sh rederive    the modular Berlekamp-Massey outputs reproduced byte for byte        [g++]
#   scripts/checks/difference-and-say.sh global      the seventeen global-upper-bound verifiers, in their original layout,
#                                                    each reproducing its archived log                                    [networkx]
#
# core, recurrence, factors, recompute and rederive establish the core half: the growth root has
# minimal polynomial of degree 489 and is a lower bound for global growth. global checks the
# certificates of the matching upper bound. See research/difference-and-say/README.md.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
self="$here/$(basename "${BASH_SOURCE[0]}")"
repo="$(cd "$here/../.." && pwd)"
run="$repo/scripts/scratch_run.sh"
expect="$repo/scripts/expect.sh"
cd "$repo/research/difference-and-say"

case "${1:-}" in
  core)
    "$run" -c "code/grammar_reference.py code/anchor.py code/search.py code/verify_graph.py code/verify_extended.py \
               data/coverage.csv data/coverage_extended.csv data/core_certificate.json data/core_polynomial.json \
               data/core_noncyclo.json data/verify.in data/core.in data/bm.in data/SHA256SUMS" \
      -r "python3 -c 'from grammar_reference import build; build(30000)' >/dev/null && mv graph.json graph30000.json \
          && sha256sum --quiet -c SHA256SUMS && echo 'graph30000.json matches SHA256SUMS' \
          && python3 verify_graph.py && python3 verify_extended.py \
          && python3 '$here/difference_and_say_core_inputs.py' graph30000.json core_certificate.json core_polynomial.json \
               verify.in core.in bm.in" \
    | "$expect" '^graph30000.json matches SHA256SUMS$' \
                '^PASS all 30000 grammar rows and cut certificates$' \
                '^PASS ordered word equality through generation 100$' \
                '^PASS all population counts through generation 249, archive through 138$' \
                '^PASS exact core eigenvector inequalities and reachability$' \
                '^PASS exact compressed population through generation 869; first unresolved mass 51$' \
                '^PASS factorization and exact rational endpoint signs$' \
                '^PASS verify.in: polynomial equals' '!^FAIL'
    ;;
  recurrence)
    "$run" -c "code/verify_poly.cpp data/verify.in" \
      -r "g++ -O3 verify_poly.cpp -lgmpxx -lgmp -o verify_poly && ./verify_poly < verify.in" \
    | "$expect" '^PASS exact recurrence all t by Cayley-Hamilton$' '!FAIL'
    ;;
  factors)
    "$run" -c "code/verify_factors.py data/core_noncyclo.json data/factor_exact.json data/factor_degree_certificate.json \
               data/DS_other_degree612.csv" \
      -r "mv DS_other_degree612.csv committed_612.csv && python3 verify_factors.py \
          && cmp DS_other_degree612.csv committed_612.csv && mv DS_core_minimal_degree489.csv Difference_and_say.csv" \
      -s data/factor_verification.txt -e . -o "Difference_and_say.csv"
    ;;
  recompute)
    "$run" -c "code/verify_factors.py code/modp_repeated.cpp data/core_noncyclo.json data/factor_exact.json \
               data/factor_degree_certificate.json" \
      -r "python3 verify_factors.py --recompute" -s data/factor_verification.txt
    ;;
  rederive)
    "$run" -c "code/bm.cpp data/bm.in" -r "g++ -O3 bm.cpp -o bm && ./bm < bm.in > bm.out" -e data -o "bm.out"
    ;;
  global)
    python3 "$here/difference_and_say_global.py"
    ;;
  *)
    sed -n '2,/^[^#]/p' "$self" | sed '$d' | sed 's/^# \{0,1\}//'
    exit 2
    ;;
esac
