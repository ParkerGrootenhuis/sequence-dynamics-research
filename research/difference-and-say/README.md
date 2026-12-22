# Difference-and-Say

Global growth proof covering the XOR dynamics and periodic boundary signals. **Status: proved** (exact growth polynomial of degree 489).

| File | Contents |
|---|---|
| [Difference_and_say_GLOBAL_POLYNOMIAL_PROOF.md](Difference_and_say_GLOBAL_POLYNOMIAL_PROOF.md) | Global polynomial proof (start here) |
| [Difference_and_say.csv](Difference_and_say.csv) | Degree-489 growth polynomial A |
| [Mixed_difference_and_say.csv](Mixed_difference_and_say.csv) | Exploratory: mixed variant, polynomial x − 2 (see [polynomial conventions](../POLYNOMIALS.md)) |
| [code/](code/) | Core, factorisation and global-bound checkers, unmodified from the archives (tables above and below) |
| [data/](data/) | Core certificates, recurrence inputs, saved factor lists, expected outputs; `data/global/` holds the global-bound certificates and archived logs |
| [reports/](reports/) | The earlier handoff reports whose theorems the global proof uses |
| [Difference_and_say_GLOBAL_degree489_proof.zip](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/releases/download/v0.1.0-rg44-nc2/Difference_and_say_GLOBAL_degree489_proof.zip) | Proof and certificates (archive) (download from the [release](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/releases/tag/v0.1.0-rg44-nc2)) |

## What can be checked from the tree

The theorem has two halves, and both now have checks. Each check runs the archived programs unmodified and requires them to reproduce their archived results.

**1. The core root and its minimal polynomial.** A certified grammar from seed 1 contains a reachable 3,673-state reproductive core. Its Perron root ρ ≈ 1.10697647627 is a lower bound for global growth. The core's exact scalar annihilator (degree 1258) factors as x¹³⁸·(1 + x + … + x¹⁹)·A·B, with A of degree 489 and B of degree 612 both irreducible, and ρ the unique root of A in the certified bracket. So ρ has minimal polynomial A of degree 489. Run from the repository root:

| Check | What it establishes | Needs | Time |
|---|---|---|---|
| `scripts/checks/difference-and-say.sh core` | The 30,000-row grammar rebuilds byte for byte; every row and cut certificate holds; ordered words agree with direct simulation to generation 100 and populations to 869; exact Perron bracket and reachability; the matrices used below are exactly the grammar's core | stdlib | 50 s |
| `… recurrence` | The degree-1258 annihilator holds for every t (GMP and Cayley–Hamilton) | g++, libgmp-dev | 2 s |
| `… factors` | The annihilator's non-cyclotomic part H (degree 1101) = A·B exactly; subset-sum certificate over primes 29, 41, 47, 43, 59 leaves only degree 489; A has a unique root in the bracket and B is positive there; both CSVs regenerate byte for byte | stdlib | 2 s |
| `… recompute` | Every modular factor-degree list recomputed with `modp_repeated.cpp`, which handles non-squarefree reductions (prime 59 is one) | g++ | 2 min |
| `… rederive` | The modular Berlekamp–Massey outputs that found the annihilator reproduce byte for byte | g++ | 3 s |

**2. Global growth is at most ρ.** No part of the sequence outside the core grows faster. The proof (sections 1–3 of the [global proof](Difference_and_say_GLOBAL_POLYNOMIAL_PROOF.md)) combines inherited theorems with new finite certificates and a contraction argument. `scripts/checks/difference-and-say.sh global` (standard library plus networkx, about 6 minutes) runs the seventeen verifiers for those certificates:

| Verifiers | What they check | Report |
|---|---|---|
| `verify_pruned_extension`, `verify_continuation`, `verify_parity`, `verify_frontier_reduction` | The grammar extended past row 30,000 to 31,500: every new row reconstructed independently, a single active frontier, and the safe transients drain into certified states | [global bound 1.1073](reports/global_bound_1.1073_START_HERE.md), [1.1071](reports/global_bound_1.1071_START_HERE.md) |
| `verify_permanent_anchor`, `verify_symbolic_corridor` | Permanent-anchor theorem and binary-corridor reduction | [permanent anchor](reports/permanent_anchor_START_HERE.md) |
| `verify_emission_closure` | The 23,251-row emitted-fragment graph: every fragment reaches a terminal safe or inert state. Two later verifiers use its states as a certified safe set | [emission closure](reports/emission_closure_START_HERE.md) |
| `verify_event_map`, `verify_bounded_event_closure`, `verify_unbounded_reset` | Exact event recurrence and the unconditional reset theorem (the 127-word set U) | [event reset](reports/NEXT_EVENT_RESET_START_HERE.md) |
| `verify_nested_anchor` | Nested-anchor recursion, reaching q₉₃ | [nested anchor](reports/NEXT_NESTED_ANCHOR_START_HERE.md) |
| `verify_corridor_signal_closure` | 32-phase suffix and the 74 normalised signals | [corridor signal](reports/NEXT_CORRIDOR_SIGNAL_START_HERE.md) |
| `verify_prefix_new` | Good-pair transfer and the nine-state one-3 theorem | [single anchor](reports/NEXT_SINGLE_ANCHOR_START_HERE.md) |
| `verify_terminal_prefix`, `verify_block_transfer`, `verify_terminal_bootstrap`, `verify_contraction` | The new certificates closing the last missing bound E2, and the contraction for ρ ≥ 11/10 | [global proof](Difference_and_say_GLOBAL_POLYNOMIAL_PROOF.md), section 2 |

Each verifier must exit cleanly and print exactly its archived log. The check also requires that no input changes during the run, and that the stored 30,000-row grammar matches the hash the `core` check demands of the one it rebuilds. Every results file a verifier reads is either rewritten by an earlier verifier in the run (and must come out byte-identical) or re-checked by the verifier that reads it: the bounded-event replay asserts each stored field, and the nested-anchor verifier re-walks all 48 stored paths. Several logs say a question is "open". That was each level's status when it was written; later levels close those questions, and the final open one, E2, is what the top layer settles.

**What the verifiers do not do.** They check the finite certificates. The inductions that join them into all-time bounds, including the contraction step, are proofs written out in the reports, as in the original handoffs.

**How the files are stored.** The certificates came from a tower of twelve nested handoff archives (about 145 MB uncompressed). Only the levels the global proof uses are lifted; levels 9–10's numerical upper bounds are superseded by the exact result, apart from level 9's factorisation, which is used above. The verifiers read about 103 MB of JSON, which xz compresses to 1.6 MB, so the sixteen largest files are committed as `.xz` in `data/global/` and decompressed by the check. The grammar extensions to 30,300 and 31,500 rows are stored rather than regenerated: rebuilding them ran out of memory in 7 GB well before row 30,300. They do not need rebuilding to be trusted, because `verify_pruned_extension` and `verify_continuation` independently re-verify every row beyond the certified 30,000. The reports for each lifted level are in [reports/](reports/), renamed after what they cover.

## Programs

| Program | Role |
|---|---|
| `grammar_reference.py`, `anchor.py`, `search.py` | The anchored-run grammar and its cut certificates; `search.py` is the independent direct simulation |
| `verify_graph.py` | Rechecks every grammar row and cut, word equality, population counts, Perron bracket |
| `verify_extended.py` | Populations through generation 869; factorisation of the annihilator and endpoint signs |
| `verify_poly.cpp`, `bm.cpp` | Exact all-time recurrence check (GMP); modular Krylov–Berlekamp–Massey |
| `verify_factors.py`, `modp_repeated.cpp` | A·B factorisation, irreducibility certificate, root isolation; `--recompute` reruns the modular factorisations |
| the seventeen `verify_*` programs in the second table | Global-bound certificates; run in their original layout by `scripts/checks/difference_and_say_global.py`, written for this repository |

`data/core_verification.txt` is the archive's `verification.txt` for the core level, renamed to sit beside `factor_verification.txt`.

Archives (`.zip`) are the original working packages, attached to the [v0.1.0-rg44-nc2 release](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/releases/tag/v0.1.0-rg44-nc2). [Back to the research index](../README.md)
