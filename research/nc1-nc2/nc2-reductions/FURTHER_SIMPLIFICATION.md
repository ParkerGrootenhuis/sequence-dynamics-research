# NC2 further exact simplification

## Scope and results
Seed (1), generation zero, NC2 emits (p+k+l,v) per maximal run v^k. The 4190-state maximal permanent-cut graph and prior 3735-state selective-cut graph are inherited. This continuation preserves exact ordered words and their population sequence. The degree-1533 irreducible Perron factor and degree-1553 minimal full scalar recurrence are inherited, not refactored or recomputed here.

| Metric | Previous best autonomous | New autonomous |
|---|---:|---:|
| autonomous states | 3735 | 3366 |
| distinct words | 3437 | 3084 |
| population equitable classes | 3587 | 3225 |
| maximum word length | 109 | 132 |
| median length | 24 | 25 |
| stored symbols | 104677 | 97465 |

Original autonomous count 4393; reduction 1027 (23.38%). The finest split catalogue still has only 2800 distinct words, maximum length 72. The new catalogue is smaller in autonomous state count, not in every measure. Last new state generation 51. 4991 retained cuts. Search is heuristic, not a global minimization.

## Selective cut search
For each adjacent pair of maximal states (a,b), T(a,b)=(last(E(a)),first(E(b))). A set of selected cuts C must satisfy T(C) subset C. At each trial toggle a cut only if an insertion has selected successor, or a removal has no selected predecessor. Generate all reachable compound words as ordered tuples of maximal atoms, splitting their ordered offspring at C. Cap candidate searches at 5000 states or length 500; minimize lexicographically count, maximum word length, stored symbols. Five shuffled sweeps of the full 8833-pair set considered 9964 legal modifications, 776 accepted, obtaining 3735 -> 3547 -> 3431 -> 3395 -> 3375 -> 3366. This is independent of any population-only equivalence. The literal NC2 independent checker verifies every row, exact exterior signals, every reachable adjacent pair, closure and reachability, hence by induction the complete word from seed 1 in all generations. All 3366 ordered rows and 7636 pairs pass. Exact populations 0..200, literal words 0..24 also match the original reference. The unordered equitable partition yields 3225 classes; ordered word quotient does not merge any further states.

## Four exact positive additive identities
Let F_i(t) be the population after t steps from population-equitable class i in population_quotient.json. Class indices are zero-based, specific to this catalogue. Each compound representative expands into a multiset of the maximal grammar's population-equitable classes. Equality of these multisets implies equality of all population histories, not merely equality of a finite sample. Four exact identities are found:

- F_302 = F_657 + F_2590 (lengths 23=6+17)
- F_391 = F_797 + F_2725 (38=10+28)
- F_929 = F_1881 + F_3099 (68=34+34)
- F_1546 = F_1881 + F_3096 (72=34+38)

The pair search uses 128 modulo-2^64 outputs as necessary conditions only. All 3225 signatures are distinct. Four pair matches, all exactly certified by the maximal-class multisets. No unverified positive matches. An independent exhaustive multiset-cover search with smaller retained classes, allowing arbitrarily many summands, finds the same four identities and no additional ones within that sufficient criterion. Other positive identities not arising from equality of maximal-class multisets (three or more terms) remain possible. Strictly smaller lengths ensure recursive substitutions terminate. Substitute each eliminated class by the sum on the right in every reproduction rule and initial state. Each retained state's complete history agrees by induction on t, using the established all-time identities; hence the positive integer population-only reproduction grammar on 3221 reachable states is exact. Counts 0..200 match. Ordered words are not preserved by this count-only representation.

## Timed grammars
Compress consecutive single-offspring states into paths ending at a branch. A timed entry port stores phase words or length weights and the ordered or multiplicity-weighted offspring ports. Ordered grammar: 1889 ports, 1863 branch states, maximum duration 8. Population-only additive grammar: 1824 ports, 1797 branch states, maximum duration 8. Each phase path and branch rule independently verified, and timed evolution matches ordered states 0..24, populations 0..200. Since phase transitions agree by construction the simulation is exact at all times. Phase metadata remains necessary; these counts are not dimensions of one-step matrices.

## 117-variable polynomial feedback representation
Use the 3225-state population quotient (before additive substitutions). Its largest strongly connected component has 3186 states, all other SCCs have maximum internal row sum <=1 and all states are reachable. Thus the dominant component A has Perron root equal to the inherited growth constant (which is >1). Let z be the reciprocal spectral variable. Eliminate vertices in order of a greedy minimum-fill rule, only when the current polynomial path matrix has zero diagonal at that vertex. Initial entries are z A_ij. On elimination of v, update B_ij += B_iv B_vj, deleting row and column v. This is an exact Schur complement of I-B with unit pivot. The eliminated 3069 states form an acyclic induced graph, verified independently. Retain 117 states R, with eliminated set I. The reduced polynomial path matrix is

K(z) = z A_RR + z^2 A_RI (I - z A_II)^(-1) A_IR.

A_II is nilpotent, so the inverse is a finite polynomial. Each K_ij coefficient counts weighted paths from retained i to retained j with only eliminated states internally. Schur complement gives exact determinant identity det(I - z A) = det(I - K(z)) because det(I - z A_II)=1. The smallest positive zero of this determinant is 1/lambda. Equivalently det(I-K(1/lambda))=0. The determinant may include other factors of the full core characteristic polynomial; we did not compute its expanded coefficients or claim it equals the minimal irreducible polynomial. No reduction of algebraic degree is implied. A numerical Collatz check gives 1.486343964363105 .. 1.4863439643631065; inherited exact growth proof is used for equality, not floating point.

K has 117 x 117 entries, 11467 nonzero entries, 1452892 nonzero coefficient monomials, max degree 316, max coefficient 35786. All 13689 entries independently rederived by topological path-count propagation (not the elimination algorithm). Python-integer total path bound 3563727 guarantees exact int64 coefficient propagation. Longest path 316. This is a smaller nonlinear feedback dimension (96.33% fewer than the 3186-state core), not necessarily a smaller expanded data representation; the expanded matrix is large and dense. The sparse original graph and elimination order suffice to describe it without listing every polynomial. For efficient routine population calculation the positive one-step or timed grammar is preferable. Minimum feedback dimension not established.

## Reproduction
The ZIP includes this directory and the exact dependencies under nc2_reduction and a nested copy of the previous full handoff. From nc2_further, use `g++ -O3 optimize.cpp -o optimize; ./optimize 5 < opt.in` to rerun the deterministic search (writes cuts.out). Run `python export.py` for literal verification and graph export; `python additive.py` and `python multisum.py` for exact positive reductions; `python verify_timed.py` to verify stored timed grammars; `python eliminate.py population_quotient.json` and `python verify_feedback.py` for the polynomial matrix and independent verification. Dependencies Python, NumPy, SciPy, C++ compiler. Previous handoff contains the original selective-cut method and historical results. No arbitrary-seed theorem, global minimum, or new minimal-polynomial factorization is claimed.
