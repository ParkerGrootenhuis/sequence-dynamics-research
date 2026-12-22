# Difference-and-Say

Global growth proof covering the XOR dynamics and periodic boundary signals. **Status: proved** (exact growth polynomial of degree 489).

| File | Contents |
|---|---|
| [Difference_and_say_GLOBAL_POLYNOMIAL_PROOF.md](Difference_and_say_GLOBAL_POLYNOMIAL_PROOF.md) | Global polynomial proof (start here) |
| [Difference_and_say.csv](Difference_and_say.csv) | Degree-489 growth polynomial A |
| [Mixed_difference_and_say.csv](Mixed_difference_and_say.csv) | Exploratory: mixed variant, polynomial x − 2 (see [polynomial conventions](../POLYNOMIALS.md)) |
| [code/](code/) | Core-grammar and factorisation checkers, unmodified from the archive (table below) |
| [data/](data/) | Certificates, recurrence inputs, saved factor lists, expected outputs |
| [Difference_and_say_GLOBAL_degree489_proof.zip](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/releases/download/v0.1.0-rg44-nc2/Difference_and_say_GLOBAL_degree489_proof.zip) | Proof and certificates (archive) (download from the [release](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/releases/tag/v0.1.0-rg44-nc2)) |

## What can be checked from the tree

The theorem has two halves. Only the first is checkable from this repository so far.

**1. The core root and its minimal polynomial: checked here.** A certified grammar from seed 1 contains a reachable 3,673-state reproductive core. Its Perron root ρ ≈ 1.10697647627 is a lower bound for global growth. The core's exact scalar annihilator (degree 1258) factors as x¹³⁸·(1 + x + … + x¹⁹)·A·B, with A of degree 489 and B of degree 612 both irreducible, and ρ the unique root of A in the certified bracket. So ρ has minimal polynomial A of degree 489. Run from the repository root:

| Check | What it establishes | Needs | Time |
|---|---|---|---|
| `scripts/checks/difference-and-say.sh core` | The 30,000-row grammar rebuilds byte for byte; every row and cut certificate holds; ordered words agree with direct simulation to generation 100 and populations to 869; exact Perron bracket and reachability; the matrices used below are exactly the grammar's core | stdlib | 50 s |
| `… recurrence` | The degree-1258 annihilator holds for every t (GMP and Cayley–Hamilton) | g++, libgmp-dev | 2 s |
| `… factors` | The annihilator's non-cyclotomic part H (degree 1101) = A·B exactly; subset-sum certificate over primes 29, 41, 47, 43, 59 leaves only degree 489; A has a unique root in the bracket and B is positive there; both CSVs regenerate byte for byte | stdlib | 2 s |
| `… recompute` | Every modular factor-degree list recomputed with `modp_repeated.cpp`, which handles non-squarefree reductions (prime 59 is one) | g++ | 2 min |
| `… rederive` | The modular Berlekamp–Massey outputs that found the annihilator reproduce byte for byte | g++ | 3 s |

The 15.8 MB grammar is rebuilt and checked against `data/SHA256SUMS` rather than committed. The step tying the recurrence inputs to the grammar (`scripts/checks/difference_and_say_core_inputs.py`) was written for this repository; the archive left that link implicit.

**2. Global growth equals ρ: not yet checkable from the tree.** The matching upper bound — that no part of the sequence outside the core grows faster than ρ — is the induction in sections 1–3 of the proof. Its certificates are spread across the nested archives inside the release ZIP: twelve levels, each an earlier handoff nested unchanged in the next, about 145 MB uncompressed. Its verifiers import code from as deep as the core level and read files by their original working-tree paths (`continuation/graph.json`, `prior/core/…`), so they do not run from the flat archive layout. Making them run means reconstructing that layout and lifting the certificates level by level. Until then, this half rests on the reports and the archive. The core half above stands on its own as a lower bound with an exact minimal polynomial.

## Programs

| Program | Role |
|---|---|
| `grammar_reference.py`, `anchor.py`, `search.py` | The anchored-run grammar and its cut certificates; `search.py` is the independent direct simulation |
| `verify_graph.py` | Rechecks every grammar row and cut, word equality, population counts, Perron bracket |
| `verify_extended.py` | Populations through generation 869; factorisation of the annihilator and endpoint signs |
| `verify_poly.cpp`, `bm.cpp` | Exact all-time recurrence check (GMP); modular Krylov–Berlekamp–Massey |
| `verify_factors.py`, `modp_repeated.cpp` | A·B factorisation, irreducibility certificate, root isolation; `--recompute` reruns the modular factorisations |

`data/core_verification.txt` is the archive's `verification.txt` for the core level, renamed to sit beside `factor_verification.txt`.

Archives (`.zip`) are the original working packages, attached to the [v0.1.0-rg44-nc2 release](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/releases/tag/v0.1.0-rg44-nc2). [Back to the research index](../README.md)
