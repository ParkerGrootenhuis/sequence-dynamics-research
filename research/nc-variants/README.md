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
| **Blind, max** | **1.3090312826** | **476** | **Theorem, given one assumption** (the same as [NC4](../nc4/README.md)) |
| **Blind, sum** | **1.3955677757** | **7,506** | **Theorem, given one assumption** |
| NC Range | about 1.1675 | — | **Open.** The growth estimate is **Empirical** |
| Consensus | about 1.2295 | — | **Open.** The growth estimate is **Empirical** |

For comparison, NC2 has degree 1,533 and Conway's constant has degree 71. Blind sum is the largest degree among radius-1 rules so far. It comes from a rule that never looks at the run's own length. Its algebraic degree is about five times NC2's.

| | Rebellion | Blind, max | Blind, sum |
|---|---|---|---|
| Closed grammar: states / dominant component | 82 / 41 | 1,424 / 1,323 | 20,185 / 20,007 |
| Grammar lengths agree with the real sequence | generations 0–24 | generations 0–24 | generations 0–24 |
| Recurrence degree, same for all 12 primes | 32 | 489 | 7,513 |
| Cyclotomic part (exact) | Φ₁Φ₂Φ₄ | Φ₁Φ₃Φ₁₁ | Φ₁Φ₃Φ₅ |
| Remaining factor H | degree 28 | degree 476 | degree 7,506 |
| Irreducibility of H | modular certificate, 4 primes | modular certificate, 3 primes | 8 primes leave only degree 18, ruled out separately |

**[Finite]** For each rule, the growth constant ρ is the Perron root of the grammar's dominant component. As in [NC4](../nc4/README.md), ρ is a root of H.

**[Theorem]** Rebellion. `code/exact_rebellion.py` rebuilds the integer polynomial H from its reductions modulo the primes. It then checks that H divides the exact characteristic polynomial of the 41-state matrix, and that ρ is a root of H. So H is an exact integer polynomial with ρ as a root, and the [modular certificate](data/certificate_rebellion.json) proves that it is irreducible. No assumption is needed.

**[Theorem, given the assumption]** Blind max: the [certificate](data/certificate_blind_max.json) leaves no possible factor degree.

**[Theorem, given the assumption]** Blind sum.
- The [certificate](data/certificate_blind_sum.json) leaves only a factor of degree 18. Every root of H is an eigenvalue of the nonnegative dominant-component matrix, so it has absolute value at most ρ. So a degree-18 factor has coefficients of size at most about 1.24 million.
- Modulo 5,767,169 the factor degrees allow only one way to make 18: the single irreducible factor of degree 18. Every coefficient bound is below half the prime, so a true factor would equal that factor's centred lift. The lift breaks the bound at 15 of its 19 coefficients (`code/exclude_small_factors.py`), so no such factor exists.

**Assumption (not proved) for blind max and blind sum.** It is the same assumption as for NC4: the rational minimal recurrence has the degree found modulo the primes. Removing it needs the exact integer polynomial, which was done here for rebellion only.

**Also not done.** Every grammar transition has not been rechecked independently.

## The two open rules

* **NC Range [Empirical]:** the length grows by a factor of about 1.1675 per step, measured over generations 55–75, with 3.4 million symbols at generation 75.
  - The cut method finds cuts, but one fragment of about 40,000 symbols is never split.
  - A wider search (60,000 samples, windows of 24 runs, 60 steps ahead) found only 8 cuts, all of period 3, and the grammar still did not close.
* **Consensus [Empirical]:** growth is about 1.2295, measured over generations 44–64.
  - No cut certificate exists in any sample: out of 3,000 random positions, none repeats even when followed for 200 steps.
  - Consensus probably needs a different kind of argument.

The boundary convention does not change the growth estimates. With end runs seeing only the neighbour they have, Range gives about 1.165 and Consensus about 1.229 over shorter runs. Rebellion and the two blind rules don't depend on this convention away from the ends (`python3 code/rules.py`).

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
| [data/Rebellion.csv](data/Rebellion.csv) | Minimal polynomial of rebellion's growth constant, in descending degree ([conventions](../POLYNOMIALS.md)) |
| [data/](data/) | Modular recurrences for 12 primes (`bm_*.txt`), cut certificates, cyclotomic parts, irreducibility certificates, factor-degree logs and seed-1 lengths to generation 40 |

[Back to the research index](../README.md)
