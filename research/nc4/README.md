# NC4: wider neighbour counts

NC2 lets each run see one neighbouring run on each side. NC4 lets it see two. Seed `(1)`; all symbols are positive integers. Split the string into maximal runs v^k and replace each, simultaneously, by the pair (f, v), where p₂, p are the lengths of the two runs before it and l, l₂ of the two runs after it (0 beyond the ends):

| Rule | f | Growth constant | Algebraic degree |
|---|---|---|---|
| NC2 (for comparison) | p + k + l | 1.4863439644 | 1,533 ([certified](../nc1-nc2/NC1_NC2_START_HERE.md)) |
| **NC4** | p₂ + p + k + l + l₂ | **1.5767682019** | **8,031** |
| **NC4, own length twice** | p₂ + p + 2k + l + l₂ | **1.5887569611** | **10,895** |

**Status: proved (computer-assisted)**, given the grammar (see *Scope* below). For comparison, Conway's constant has degree 71.

## Results

| | NC4 | NC4, own length twice |
|---|---|---|
| Closed grammar (states / dominant component) | 31,209 / 31,073 | 49,357 / 48,942 |
| Grammar lengths agree with the real sequence | generations 0–24 | generations 0–24 |
| Minimal recurrence over Q (exact, integer coefficients) | degree 8,043, coefficients up to 185 digits | degree 10,941, up to 258 digits |
| Cyclotomic part (exact) | Φ₁Φ₂Φ₃Φ₅Φ₁₀, degree 12 | Φ₁Φ₂Φ₄Φ₈Φ₁₆Φ₃₁, degree 46 |
| Remaining factor H | degree 8,031 | degree 10,895 |
| Irreducibility of H | modular certificate, primes 65537, 786433, 5767169, 7340033 | same primes leave only degree 1; H(−1), H(0), H(1) ≠ 0 exactly |

**[Finite]** The growth constant is the Perron root ρ of the dominant component of the grammar's reproduction matrix. It is a root of the minimal recurrence of the component's length sequence. That recurrence equals the cyclotomic part times H, and ρ > 1 is not a root of unity, so ρ is a root of H.

**[Theorem]** H is irreducible over Q, so the minimal polynomial of ρ has degree deg H: **8,031** for NC4 and **10,895** for the other rule.

- If H had a proper factor, it would have one of degree d ≤ n/2, and d would be a sum of distinct modular factor degrees for every squarefree reduction. For NC4 the four primes leave no such d ([certificate](data/certificate_nc4.json)).
- For the "own length twice" rule they leave only d = 1, an integer root. Every root of H is an eigenvalue of the dominant-component matrix, so its absolute value is at most ρ ≈ 1.589. That leaves −1, 0 and 1, and the exact H is nonzero at all three (it was earlier shown modulo nine primes with `code/rootcheck.py`).

**How the assumption was removed (December 2026).** The degrees were first found modulo primes, which left open whether the rational minimal recurrence might have higher degree. It cannot:

1. A modular minimal recurrence never has higher degree than the rational one, and the saved `bm.cpp` results (2n + 10 terms, `data/bm_*.txt`) give 8,043 and 10,941. So the rational degree is at least that.
2. The integer recurrence P was reconstructed by CRT from 40 primes near 2⁶² (`code/krylov_bm.cpp`, `code/crt.py`); it stopped changing after 10 and 14 primes. Exact GMP arithmetic then shows that P annihilates the component's length sequence for **every** t, by Cayley–Hamilton (`code/verify_poly.cpp`, unchanged from NC1/NC2). P has the lower-bound degree, so it *is* the rational minimal recurrence.
3. P reduces to all nine saved modular polynomials; P equals its cyclotomic part times a monic integer H exactly; and H mod p is exactly what the saved factorisations and certificates used (`code/exact_factor.py`).

Changing any one coefficient of P makes step 2 fail at t = 0.

**Scope.** The proof is relative to the grammar. The grammars were built by the NC2 cut-certificate method and checked against the real sequence through generation 24, but every transition has not been rechecked independently (the equivalent of NC2's `check_graph.py`). That is the one remaining gap.

## Checking

Run from the repository root (`scripts/checks/exact_recurrence.py --project nc4 <name>`). Data are in `data/exact/`: P for both rules and the two dominant-component matrices, xz-compressed, with `SHA256SUMS`.

| Check | What it establishes | Needs | Time |
|---|---|---|---|
| `factor` | P is monic of the right degree, reduces to every saved modular polynomial, and equals cyclotomic part × H exactly; H(−1), H(0), H(1) ≠ 0 | sympy | 2 s |
| `inputs` | The same, plus H mod p equals the inputs of the saved factorisations at all nine primes | sympy | 4 min |
| `recurrence` | P annihilates each component's length sequence for all t, exactly | g++, libgmp-dev | 6 min |
| `rederive` | Modular Krylov and Berlekamp–Massey at the 40 recorded primes, then CRT, give the committed P | g++ | 15 min |
| `rebuild` | The grammar code regenerates both dominant components byte for byte | numpy, scipy | 16 min |

`factor` runs on every push; `inputs` and `recurrence` are in the slow tier; `rederive` and `rebuild` are recorded in the manual tier.

## How the rules were found ([Finite], seed 1)

* **Neighbour-only rules don't beat NC2** (32 tried: [data/sweep_radius1.jsonl](data/sweep_radius1.jsonl)). The string's length is 2 × the number of runs, so only which neighbouring symbols come out equal matters. Doubling f or adding 1 gives exactly NC2's constant again. Every rule f = a·p + b·k + c·l + d with a, b, c ∈ {1, 2}, d ∈ {0, 1}, in both output orders, gives recurrence degree 1,536 or less.
* **Two neighbours on each side** ([data/sweep_radius2.jsonl](data/sweep_radius2.jsonl)): recurrence degrees from 1,467 to 10,941. The weightings (1,0,1,0,1), (1,1,0,1,1), (1,2,1,2,1) and the three-neighbour sum (seven runs) did not close within the limits used.

## Reproducing

```sh
cd research/nc4 && mkdir run && cd run
cp ../code/* . && g++ -O3 -std=c++17 bm.cpp -o bm && gcc -O3 -march=native ddf.c -o ddf
python3 ncgen2.py 1,1,1,1,1              # NC4: grammar, dominant component, recurrence degree (~2 min)
python3 build5.py 1,1,1,1,1 nc4          # writes bm_nc4.in (dominant component + primes)
#   replace the last three lines of bm_nc4.in with the primes to use, then:
./bm < bm_nc4.in > bm_nc4.out            # or copy ../data/bm_nc4.txt
python3 strip.py bm_nc4.out nc4          # exact cyclotomic part; writes ddf_nc4_<p>.in
./ddf < ddf_nc4_65537.in > ddf_nc4_65537.log   # one prime: about 10 minutes for NC4, 25 for the other rule
python3 certify.py nc4                   # subset-sum certificate
python3 rootcheck.py nc4                 # integer-root check
```

Use `1,1,2,1,1` for the "own length twice" rule. To check the saved certificates without rerunning: `python3 code/certify.py nc4 'data/factorisations/nc4_[0-9]*.log'` and `python3 code/certify.py twice 'data/factorisations/nc4_twice_*.log'`.

| File | Purpose |
|---|---|
| [code/ncgen.py](code/ncgen.py), [code/ncgen2.py](code/ncgen2.py) | The NC1/NC2 pipeline (cut certificates, closed grammar, dominant component, recurrence degree) with the formula as a parameter; `ncgen2.py` allows any number of neighbours |
| [code/build5.py](code/build5.py) | Build and check a grammar; write the dominant component for `bm` |
| [code/bm.cpp](code/bm.cpp) | Modular Krylov sequence + Berlekamp–Massey, unchanged from the [NC1/NC2 archive](../nc1-nc2/) |
| [code/strip.py](code/strip.py), [code/cyclo.c](code/cyclo.c) | Exact cyclotomic part (Φₙ, n ≤ 120) and its removal mod each prime; quick root-of-unity degree check |
| [code/ddf.c](code/ddf.c) | Distinct-degree factorisation mod NTT-friendly primes (NTT multiplication, Newton reduction); checked on cyclotomic polynomials with known factorisations |
| [code/certify.py](code/certify.py), [code/rootcheck.py](code/rootcheck.py) | Subset-sum irreducibility certificate; integer-root check |
| [code/krylov_bm.cpp](code/krylov_bm.cpp), [code/crt.py](code/crt.py) | Modular Krylov + Berlekamp–Massey at many 62-bit primes using only 2·degree terms; CRT reconstruction with a stability report |
| [code/verify_poly.cpp](code/verify_poly.cpp), [code/exact_factor.py](code/exact_factor.py) | Exact all-t recurrence check (GMP, from NC1/NC2); exact division by the cyclotomic part |
| [data/exact/](data/exact/) | Integer recurrences P, dominant-component matrices, the 40 CRT primes |
| [data/](data/) | Modular recurrences for 9 primes (`bm_*.txt`: one line per prime, "p degree c0 c1 …"), cut certificates, cyclotomic parts, certificates, factor-degree logs, sweeps |

[Back to the research index](../README.md)
