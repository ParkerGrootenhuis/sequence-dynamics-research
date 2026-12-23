# NC variants: range, blind, consensus and rebellion

These are five more neighbour-count rules in the NC family. Start from the seed `(1)`. Split the word into maximal runs v^k. For each run, p and l are the lengths of the previous and next runs, and are 0 beyond the ends. Replace every run at the same time by the pair (f, v):

| Rule | f |
|---|---|
| NC Range | max(p, k, l) − min(p, k, l) |
| Blind, sum | p + l (the run ignores its own length) |
| Blind, max | max(p, l) |
| Consensus | p if p = l, otherwise k (adopt the neighbours' length when they agree) |
| Rebellion | if k > p and k > l, then min(p, l); if k < p and k < l, then max(p, l); otherwise k |

## Results

| Rule | Growth constant | Algebraic degree | Status |
|---|---|---|---|
| **Rebellion** | **1.2869367024** | **28** | **Theorem** (computer-assisted). The exact minimal polynomial is in [data/Rebellion.csv](data/Rebellion.csv); its constant term is −1, so the growth constant is an algebraic unit |
| **Blind, max** | **1.3090312826** | **476** | **Theorem** (computer-assisted, given the grammar) |
| **Blind, sum** | **1.3955677757** | **7,506** | **Theorem** (computer-assisted, given the grammar) |
| **Consensus** | **1.2294758942** | **127** | **Theorem** (computer-assisted); see [NC Consensus](#nc-consensus). Minimal polynomial: [data/Consensus.csv](data/Consensus.csv) |
| **NC Range** | **1.1679656178** | **73** | **Theorem** (computer-assisted); see [NC Range](#nc-range). Minimal polynomial: [data/Range.csv](data/Range.csv) |

For comparison, NC2 has degree 1,533 and Conway's constant has degree 71. Blind sum is the largest degree among radius-1 rules so far. It comes from a rule that never looks at the run's own length. Its algebraic degree is about five times NC2's.

| | Rebellion | Blind, max | Blind, sum |
|---|---|---|---|
| Closed grammar: states / dominant component | 82 / 41 | 1,424 / 1,323 | 20,185 / 20,007 |
| Grammar lengths agree with the real sequence | generations 0–24 | generations 0–24 | generations 0–24 |
| Minimal recurrence over Q | degree 32 | degree 489, coefficients up to 9 digits (exact) | degree 7,513, up to 153 digits (exact) |
| Cyclotomic part (exact) | Φ₁Φ₂Φ₄ | Φ₁Φ₃Φ₁₁ | Φ₁Φ₃Φ₅ |
| Remaining factor H | degree 28 | degree 476 | degree 7,506 |
| Irreducibility of H | modular certificate, 4 primes | modular certificate, 3 primes | 8 primes leave only degree 18, ruled out separately |

**[Finite]** For each rule, the growth constant ρ is the Perron root of the grammar's dominant component. As in [NC4](../nc4/README.md), ρ is a root of H.

**[Theorem]** Rebellion. `code/exact_rebellion.py` rebuilds the integer polynomial H from its reductions modulo the primes. It then checks that H divides the exact characteristic polynomial of the 41-state matrix, and that ρ is a root of H. So H is an exact integer polynomial with ρ as a root, and the [modular certificate](data/certificate_rebellion.json) proves that it is irreducible. No assumption is needed.

**[Theorem]** Blind max: the [certificate](data/certificate_blind_max.json) leaves no possible factor degree.

**[Theorem]** Blind sum.
- The [certificate](data/certificate_blind_sum.json) leaves only a factor of degree 18. Every root of H is an eigenvalue of the nonnegative dominant-component matrix, so it has absolute value at most ρ. So a degree-18 factor has coefficients of size at most about 1.24 million.
- Modulo 5,767,169 the factor degrees allow only one way to make 18: the single irreducible factor of degree 18. Every coefficient bound is below half the prime, so a true factor would equal that factor's centred lift. The lift breaks the bound at 15 of its 19 coefficients (`code/exclude_small_factors.py`), so no such factor exists.

**How the assumption was removed (December 2026).** The blind degrees were first conditional, as NC4's were, on the rational minimal recurrence having the degree found modulo primes. The [NC4 method](../nc4/README.md) removes it. For each rule, the integer recurrence P was reconstructed by CRT at 40 primes near 2⁶² (stable after 1 and 9 primes). Exact GMP arithmetic shows P annihilates the dominant component's length sequence for every t. A modular degree can never exceed the rational one, so P is the rational minimal recurrence. P equals its cyclotomic part times a monic integer H exactly, and H mod p equals the inputs of the saved factorisations at all 12 primes. So the certificates, and for blind sum the exclusion of degrees 2 and 18, apply to the true H. Blind sum's exact H(0) = −432, so that step no longer relies on modular evidence.

**Scope.** As for NC4, the proofs for the blind rules are relative to the grammars. Each grammar matches the real sequence through generation 24, but every transition has not been rechecked independently.

## NC Range

**[Theorem, computer-assisted]** From the seed 1, NC Range has a closed grammar of 501 states, built from a single kind of cut. Its growth constant is 1.1679656178, an algebraic number of degree exactly 73.

**What was in the way.** The word contains growing stretches 222x222y222z…, where x, y, z are single markers other than 2, mostly 0 and 1. The run lengths there are 3, 1, 3, 1, …, so every run writes 3 − 1 = 2, and the stretch maps to itself whatever the markers are. The markers follow no short repeating pattern, so neither ordinary cuts nor the [self-consistent cuts](../nc-closure/README.md#self-consistent-cuts) that expect a repeating block could split it.

**The cut that works** is a self-consistent cut on lengths only. Cut after a marker with three blocks 222x on each side. Assume that the left side goes on ending in a single symbol other than 2, and that the right side goes on starting with exactly three 2s. Then the lengths passed across are always 1 and 3. The assumption is checked in every state of the finished grammar, and induction on time does the rest. All 926 piece ends beside these cuts pass. Nothing else is needed: no other cut is used anywhere.

**The proof** has two parts, both short to run:

- [code/nc_verify.cpp](code/nc_verify.cpp) builds the grammar, checks the cuts, and compares lengths with the real sequence through generation 75. With only two blocks on each side the check fails, and rightly: a grammar built that way was seen to give wrong lengths. With no cut at all the word never splits.
- [code/nc_exact.py](code/nc_exact.py) uses exact arithmetic and only the standard library. It encloses the growth constant ρ in a short rational interval, proves that a polynomial P of degree 77 annihilates the dominant component's lengths for every t, and shows that H divides P exactly while the cofactor has no root in the interval. So H(ρ) = 0. Factor degrees 28 + 45 modulo one prime and 2 + 71 modulo another leave no degree for a proper factor of H.

**The number of states depends on the cuts, not only on the rule.** [code/nc_search.cpp](code/nc_search.cpp) finds ordinary cuts as well. Adding ones that take up to 40 steps to repeat gives a correct grammar of 3,637 states with a recurrence of degree 963, for the same growth constant of degree 73. The extra states only track where each cut is in its cycle. So the size of a grammar, and the degree of its recurrence, are upper bounds that can be far too large; only the irreducible factor belongs to the rule. [Finite] The 501 states are the fewest found with equal margins on both sides; four blocks on the left and three on the right give 491. Smaller grammars may exist.

```sh
g++ -O2 -std=c++17 -o nc_verify code/nc_verify.cpp
./nc_verify range data/range/cuts.txt /tmp/range_graph   # under a second
python3 code/nc_exact.py range /tmp/range_graph             # a few seconds
```

This runs in CI as `nc-range` on every push.

## Checking the blind rules

Run from the repository root: `scripts/checks/exact_recurrence.py --project nc-variants <name>`. The programs are shared with [NC4](../nc4/README.md#checking); the data are in [data/exact/](data/exact/) (P for both rules and the two dominant-component matrices, xz-compressed, with `SHA256SUMS`).

| Check | What it establishes | Needs | Time |
|---|---|---|---|
| `factor` | P matches all 12 saved modular polynomials and equals cyclotomic part × H exactly; both certificates regenerate byte for byte with their verdicts | sympy | 1 s |
| `inputs` | H mod p equals the factored inputs at all 12 primes; blind sum's degree-2 and degree-18 exclusion passes on the true H | sympy, numpy | 3 min |
| `recurrence` | P annihilates each component's length sequence for all t, exactly | g++, libgmp-dev | 1 min |
| `rederive` | The CRT search at the 40 recorded primes gives the committed P | g++ | 4 min |
| `rebuild` | `build.py` regenerates both dominant components byte for byte | numpy, scipy | 4 min |

Rebellion's exact check (`code/exact_rebellion.py`) runs after a grammar build and is not yet registered in the check manifest.

## NC Consensus

**[Theorem, computer-assisted]** From the seed 1, NC Consensus has a closed grammar of 286 states, built from a single ordinary cut. Its growth constant is 1.2294758942, an algebraic number of degree exactly 127.

**The cut.** Wherever the digits 21232113 121113122123313 occur, the word can be cut at the gap, for ever. The pattern comes back around the cut every 16 steps. No frozen cut is needed.

**Why it was missed.** The earlier search followed 3,000 random positions for 200 steps and found no cut at all, and this page suggested that a different kind of argument was needed. The restriction was in the search. At every step the rule writes a new count between the two sides of a cut, and the old search always gave it to the right side. Letting it go to **either** side is enough: cuts are then common, and 156 of 169 tried close the grammar on their own.

**The proof** uses the same two programs as [NC Range](#nc-range). `nc_verify` proves the cut, builds the grammar and compares lengths with the real sequence through generation 64. `nc_exact.py` finds that the recurrence of the dominant component's 175 states has degree 142, and that the irreducible factor H of degree 127 ([data/Consensus.csv](data/Consensus.csv)) carries the growth. The factor degrees of H modulo five primes leave no degree for a proper factor.

[Finite] 286 is the fewest states found among these cuts and pairs of them. Smaller grammars may exist. Cuts that take longer to repeat give far larger ones: allowing up to 60 steps gave 97,566 states for the same sequence.

```sh
./nc_verify consensus data/consensus/cuts.txt /tmp/consensus_graph   # under a second
python3 code/nc_exact.py consensus /tmp/consensus_graph              # about 10 seconds
```

This runs in CI as `nc-consensus` on every push. With it, all five rules on this page are solved.

## The boundary convention

Seeing only existing neighbours at the ends does not change the growth estimates. With end runs seeing only the neighbour they have, Range gives about 1.165 and Consensus about 1.229 over shorter runs (Empirical). Rebellion and the two blind rules don't depend on this convention away from the ends (`python3 code/rules.py`).

## Reproducing

The pipeline is the [NC4 code](../nc4/code/); only the formula changes.

```sh
cd research/nc-variants && mkdir run && cd run
cp ../../nc4/code/* ../code/*.py . && g++ -O3 -std=c++17 bm.cpp -o bm && gcc -O3 -march=native ddf.c -o ddf
python3 build.py rebellion             # grammar, checks against the real sequence, writes bm_rebellion.in (12 primes)
./bm < bm_rebellion.in > bm_rebellion.out
python3 strip.py bm_rebellion.out rebellion
for p in 65537 786433 5767169 7340033; do ./ddf < ddf_rebellion_$p.in > ddf_rebellion_$p.log; done
python3 certify.py rebellion
python3 exact_rebellion.py             # exact polynomial; writes Rebellion.csv
```

Use `blind_max` or `blind_sum` in place of `rebellion`.
- **Blind sum is slow.** Building its grammar and recurrences takes about 10 minutes, and each `ddf` prime about 10 more. Use the primes 65537 786433 5767169 7340033 23068673 104857601 167772161 469762049, then run `python3 exclude_small_factors.py`.
- **Checking without rerunning.** To check the saved certificates, run `python3 ../nc4/code/certify.py blind_sum 'data/factorisations/blind_sum_*.log'` from this folder (and likewise for the other two).

| File | Purpose |
|---|---|
| [code/rules.py](code/rules.py) | The five rules, a plain simulator and growth estimates under both boundary conventions |
| [code/build.py](code/build.py) | Build and check the grammar with the NC4 pipeline; write the dominant component for `bm` and the cut certificates |
| [code/exact_rebellion.py](code/exact_rebellion.py) | Exact degree-28 polynomial, divisibility of the exact characteristic polynomial, `Rebellion.csv` |
| [code/exclude_small_factors.py](code/exclude_small_factors.py) | Rules out factors of degree 2 and 18 for blind sum |
| [code/nc_verify.cpp](code/nc_verify.cpp), [nc_exact.py](code/nc_exact.py), [nc_search.cpp](code/nc_search.cpp) | Range and Consensus: build and verify the grammar, prove the degree, search for ordinary cuts |
| [data/Range.csv](data/Range.csv), [data/range/](data/range/), [data/Consensus.csv](data/Consensus.csv), [data/consensus/](data/consensus/) | Range and Consensus: minimal polynomial, the cut, recurrence polynomial P |
| [data/Rebellion.csv](data/Rebellion.csv) | Minimal polynomial of rebellion's growth constant, in descending degree ([conventions](../POLYNOMIALS.md)) |
| [data/](data/) | Modular recurrences for 12 primes (`bm_*.txt`), cut certificates, cyclotomic parts, irreducibility certificates, factor-degree logs and seed-1 lengths to generation 40 |

[Back to the research index](../README.md)
