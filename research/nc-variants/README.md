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
| **NC Range** | **1.1679656178** | **73** | **Theorem** (computer-assisted); see [NC Range](#nc-range). Minimal polynomial: [data/Range.csv](data/Range.csv) |
| Consensus | about 1.2295 | — | **Open.** The growth estimate is **Empirical** |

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

**[Theorem, computer-assisted]** From the seed 1, NC Range has a closed grammar of 3,637 states. Its growth constant is 1.1679656178, an algebraic number of degree exactly 73.

**What was in the way.** The word contains growing stretches 222x222y222z…, where x, y, z are single markers other than 2, mostly 0 and 1. The run lengths there are 3, 1, 3, 1, …, so every run writes 3 − 1 = 2, and the stretch maps to itself whatever the markers are. The markers follow no short repeating pattern, so neither ordinary cuts nor the [self-consistent cuts](../nc-closure/README.md#self-consistent-cuts) that expect a repeating block could split it.

**The cut that works** is a self-consistent cut on lengths only. Cut after a marker with three blocks 222x on each side. Assume that the left side goes on ending in a single symbol other than 2, and that the right side goes on starting with exactly three 2s. Then the lengths passed across are always 1 and 3. The assumption is checked in every state of the finished grammar, and induction on time does the rest. All 897 piece ends beside these cuts pass. The other 334 cuts are ordinary ones, each proved separately.

**The proof** has two parts, both short to run:

- [code/range_verify.cpp](code/range_verify.cpp) takes the list of cuts in [data/range/cuts.txt](data/range/cuts.txt), trusts none of it, proves every ordinary cut, builds the grammar, checks the frozen cuts, and compares lengths with the real sequence through generation 75. It was written independently of [code/range_search.cpp](code/range_search.cpp), which found the cuts. It rejects a shortened cut, a shifted cut, and frozen cuts with only two blocks on each side, for which the grammar does give wrong lengths.
- [code/range_exact.py](code/range_exact.py) uses exact arithmetic and only the standard library. It encloses the growth constant ρ in a short rational interval, proves that a polynomial P of degree 963 annihilates the dominant component's lengths for every t, and shows that H divides P exactly while the cofactor has no root in the interval. So H(ρ) = 0. Factor degrees 28 + 45 modulo one prime and 2 + 71 modulo another leave no degree for a proper factor of H.

**A large grammar can hide a small degree.** The dominant component has 3,110 states and P has degree 963, but only 73 of that belongs to the growth constant. For the slipped rules the degree is close to 40% of the number of states; here it is 2%. One difference is that Range's grammar reuses words: its 3,637 states contain only 1,553 different words, the rest being the same words with different neighbours, while in the slip-1 and slip-2 grammars almost every state is a different word. That does not explain all of the gap.

```sh
g++ -O2 -std=c++17 -o range_verify code/range_verify.cpp
./range_verify data/range/cuts.txt /tmp/range_graph   # under a second
python3 code/range_exact.py /tmp/range_graph             # about 20 seconds
```

These run in CI as `nc-range` on every push.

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

## The open rule: Consensus

* **Consensus [Empirical]:** growth is about 1.2295, measured over generations 44–64.
  - No cut certificate exists in any sample: out of 3,000 random positions, none repeats even when followed for 200 steps.
  - Consensus probably needs a different kind of argument.

The boundary convention does not change the growth estimates. With end runs seeing only the neighbour they have, Range gives about 1.165 and Consensus about 1.229 over shorter runs (Empirical). Rebellion and the two blind rules don't depend on this convention away from the ends (`python3 code/rules.py`).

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
| [code/range_verify.cpp](code/range_verify.cpp), [range_exact.py](code/range_exact.py), [range_search.cpp](code/range_search.cpp) | NC Range: verify the grammar, prove the degree, find the cuts |
| [data/Range.csv](data/Range.csv), [data/range/](data/range/) | NC Range: minimal polynomial, list of cuts, recurrence polynomial P |
| [data/Rebellion.csv](data/Rebellion.csv) | Minimal polynomial of rebellion's growth constant, in descending degree ([conventions](../POLYNOMIALS.md)) |
| [data/](data/) | Modular recurrences for 12 primes (`bm_*.txt`), cut certificates, cyclotomic parts, irreducibility certificates, factor-degree logs and seed-1 lengths to generation 40 |

[Back to the research index](../README.md)
