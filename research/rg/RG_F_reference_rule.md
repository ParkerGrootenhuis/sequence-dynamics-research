# RG-F research handoff — monotone guards and countdown reproduction

**Goal:** rigorous classification of the exact deterministic RG-F orbit from `(1,)`, including asymptotic growth and a characteristic polynomial if justified. Do not substitute RG-S. This checkpoint is a continuation, not a complete classification.

## Exact rules
Signed positive integers are red; negative integers are green. Start `(1,)`. Candidates are greens with both immediate neighbours red in the original normalized word. A candidate is rejected if either unit-valued donor is shared with another original candidate, even if that other candidate is rejected elsewhere. All accepted candidates simultaneously consume one unit from each donor and gain two. Delete zero reds. Every maximal equal red run of k copies of v reproduces into `(k,v)`. Fed greens remain updated; unfed greens convert into a single red of equal value, not reproduced until next generation. Fuse maximal identical signed runs of length >=2 simultaneously into negative sum of absolute values, repeating until normalized. Right-edge outward-to-inward coordinates reverse reproduction pair order only; this is reflection of the same orbit. `reference.py` is the arbitrary-precision implementation. Original simulator and all previous data/provenance are retained.

## New results (proofs in RESEARCH_REPORT.md)
* Proven general normalized-input language: no G1 in the R1 orbit; postfeeding red runs have length <=3, with a precise characterization of the length-three case. The empirical tighter census (max run 2, max first-pass green fusion length 2, at most one nontrivial fusion pass through t319) is **not** a general normalized-input theorem; explicit counterexamples given.
* Proven: red singletons with known unequal neighbours in the pre-fusion output are separators for all fusion passes of the current transition. `strong_guard.py` implements a monotone guarded prefix map and a guarded interior factor map. Monotonicity and verified finite return imply nested prefixes at **all** later period returns; not necessarily strict increases. Does not establish infinite length or a population period.
* Computational certificates: stronger exterior phase lengths (left t80, p9) 140,138,146,149,148,152,164,161,158,165; (right t46,p4) 102,95,93,99,106; (right t80,p4) 120,129,137,132,132. All verified by `verify_new.py` from the R1 orbit. New guarded growth tables use checked C++ arithmetic and monotonicity; e.g. left prefix length 3,630,399 at t395, right 3,363,578 at t404. These runs stop at cap; no asymptotic lower exponent. By monotonicity, their minimum phase lengths give permanent finite lower bounds (N>=2,718,413 for t>=386; N>=2,958,044 for t>=400), conditional only on correctness of the finite computations. Do not add exterior lengths without overlap analysis.
* Proven conditional parameterized reproduction: isolated expiration of `(1,2)` between greens produces two new countdown gaps over five steps; explicit formula and conditions in report. Computationally certified natural occurrence at t56 index144, ending at t61. No proof that neighbouring expirations stay isolated or that this branching repeats indefinitely.
* Proven improved unconditional upper bound `N(t) <= lambda^t`, where lambda is the root >1 of `lambda^3-lambda^2-1=0` (~1.4655712319). This is an auxiliary potential-bound polynomial, NOT the exact RG-F growth polynomial.
* Negative searches: 9,427 sampled block/threshold trials, lengths 16..256, up to 50 guarded transitions; no exact or monotone-large-value self-copy detected. Cyclic motif search yielded no exact expanding cycle among tested paths. Abstract cyclic patterns did double, but no uniform parameter closure or natural tiled seed established. See report for limits.

## Reproduce
From archive root, Python 3 and C++17:
```
python3 verify_exteriors.py
python3 verify_new.py
python3 expiration.py  # regenerates expiration_certificate.json
python3 cyclic_search.py
python3 cyclic_abstract.py

g++ -O3 -std=c++17 guard_growth2.cpp -o guard_growth2
./guard_growth2 0 9 50 80 < left_seed.txt > left_growth2.csv
./guard_growth2 1 4 100 80 < right_seed.txt > right_growth2.csv
g++ -O3 -std=c++17 search2.cpp -o search2
./search2 200 50 > search2.csv
```
`verify_new.py` checks new certificates and 2,000 deterministic randomized guard regression cases (tests, not proofs). `strong_guard.hpp` is the checked-int C++ counterpart; `simulate.cpp` remains original finite-width code. Prior verifier for Hankel determinants in `prior/RG_F_initial_polynomial_search.zip` rechecked: all four nonzero (report). The original checkpoint is `START_HERE_previous.md`; `previous_notes.md` documents earlier conditional stable gaps and upper bound.

## Next priorities
1. Develop an exact event-driven grammar for countdown chains, including interacting/simultaneous expirations, stable four-red cells, and exceptional red runs. Prove reachable exclusions rather than imposing census properties.
2. Seek regenerative shields or a family of countdown configurations closed under branching with bounded return time. A finite type branching certificate must cover all allowed parameter values, not merely sign/threshold matches. The new five-step split is a concrete starting point.
3. Use monotone exterior limit construction, but prove unbounded strict extension or quantitative drift separately. Investigate whether expanding spatially periodic motifs can be proved and embedded with sufficient padding in the natural orbit.
4. Prove positive exponential lower rate, existence of growth exponent, and upper/lower equality. Derive polynomial only from exact closure, a proved substitution or rational renewal. No new numerical polynomial fitting performed.
