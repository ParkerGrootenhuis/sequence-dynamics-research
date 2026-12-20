# NC Median — The middle rule grows fastest of the three

19 December 2026 · Computer-assisted proof for seed 1 · Not peer reviewed

## Rule

Read a word as maximal runs. If the run of symbol v has length k and its neighboring runs have lengths p and l, emit the two symbols (median(p,k,l),v). Use zero for absent neighbors, including both neighbors of a single run. Process all runs simultaneously. Each integer is one symbol. Generation zero is the initial word.

**Theorem.** This is the boundary convention of [NC Max](../nc-max/NC_Max_START_HERE.md). With seed 1, NC Min settles after two steps (1 → 01 → 0001 → 0001) and NC Max has cubic length growth. NC Median has exponential length growth. Thus ordering the three operations by their numerical outputs does not order the growth rates. The length at the next generation is twice the number of current runs. Changing a count can change which symbols merge.

**Finite.** The first nine words are shown below.

| Generation | Word | Length |
|---:|---|---:|
| 0 | 1 | 1 |
| 1 | 01 | 2 |
| 2 | 1011 | 4 |
| 3 | 111011 | 6 |
| 4 | 112011 | 6 |
| 5 | 11121011 | 8 |
| 6 | 1112111011 | 10 |
| 7 | 1132112011 | 10 |
| 8 | 11131211121011 | 14 |

For instance, 111011 has lengths 3, 1 and 2. Their three padded neighborhoods give medians 1, 2 and 1. The pairs 11, 20 and 11 form 112011.

## Theorem — asymptotic growth and exact recurrence

Write N(t) for the number of symbols at generation t from seed 1. For a positive constant C,

    N(t) ~ C λ^t
    1.20403403097256688257 < λ < 1.20403403097256688258.

The degree-149 polynomial P in [NC_Median.csv](data/NC_Median.csv) is the minimal polynomial of λ over the rationals. It has exactly one real root above 1. The monic minimal recurrence polynomial for N starting at generation zero is

    Q(x) = x (x³ − 1) (1 + x + … + x⁶) P(x).

Its degree is 159. If Q has coefficients qᵢ in increasing order, then the sum of qᵢ N(t+i) is zero for every t ≥ 0. Removing the initial x gives the minimal eventual polynomial of degree 158, valid from t = 1. **Finite.** For example, N(100) = 588,354,998.

**Theorem.** The same exponential factor holds for any single positive integer symbol, and also for seed 21. The leading constant can depend on the seed. By contrast, seed 12 becomes 1112, a fixed point. The theorem does not classify arbitrary multi-symbol seeds.

## Theorem — permanent cuts

This adapts the [NC1/NC2 guarded-cut method](../nc1-nc2/NC1_NC2_closed_grammar.md). A cut is a split between unequal adjacent symbols. A guard records a known suffix L on the left and a known prefix R on the right. At every step each side has at least three visible runs. This ensures that the runs touching the cut have exact known lengths.

Evolve L using the first run length of R as exterior neighbor. The first run of L may be truncated, so drop the first two emitted pairs. Every remaining pair is exact, even if the true word extends farther to the left. Symmetrically evolve R using the last run length of L, dropping the final two pairs. The resulting words are guaranteed suffix and prefix. Keep at most the nearest 36 symbols on each side. The choice of 36 affects the search, not the validity of a surviving certificate.

Accept a cut only if these deterministic guard steps cycle without losing a side or encountering equal symbols across the cut. Induction along the transient and cycle proves permanence. Independently, the checker traverses every used guard and all its successors, verifies the unequal boundaries and checks the successor words against the guaranteed suffix and prefix using a second implementation of the local rule.

A state consists of a fragment and its left and right guards, with an empty guard at a true endpoint. Evolve using the exact exterior run lengths. Carry the advanced boundary guards and split at every new certified internal cut. A new guard need only be supported by the fragment at the time it is created. Later it describes the whole word near that boundary and may overlap other fragments. Induction shows that ordered offspring concatenate to exactly the true next word. The checker verifies every transition and that every listed state is reachable.

## Finite — grammar certificate

| Seed | Reachable states | Largest strongly connected component | Longest fragment |
|---|---:|---:|---:|
| 1 | 3,618 | 3,568 | 84 |
| 2 | 3,670 | 3,568 | 84 |
| 3 | 3,670 | 3,568 | 84 |
| 4 | 3,670 | 3,568 | 84 |
| 21 | 3,773 | 3,568 | 84 |
| 12 | 2 | 1 | 4 |

## Theorem — recurrence and minimality

Every output alternates counts and retained values. Any four consecutive positions contain consecutive retained values, which differ. Thus run lengths never exceed three from generation one onward. A single-symbol seed above three is interchangeable with 4 through renaming. The code uses the one-digit representatives shown in the table.

Let M count offspring with multiplicity, w be the vector of fragment lengths and e the initial row selector. Then N(t) = e M^t w. Direct unsplit comparison through generation 40 supplements the exact graph check for all six seeds.

For seed 1 the checker computes the first 3,777 populations by integer matrix-vector iteration. It verifies the 3,618 residuals e M^j Q(M)w for j = 0 through 3,617. By Cayley–Hamilton all later residuals vanish. The leading 159 by 159 Hankel matrix with entries N(i+j) is nonsingular modulo the prime 1009. This proves the lower bound 159 for the recurrence order over the rationals. If a polynomial annihilates the sequence eventually, multiplying by some power of x makes it annihilate from the start. The full minimal polynomial divides that product. Since Q contains x exactly once, the stated eventual polynomial is minimal as well.

## Theorem — why P is irreducible and gives the dominant growth

Modulo two, P factors as x² (x+1)³ (x²+x+1) times an irreducible factor of degree 142. The checker performs the divisions and shows that the remaining factor is coprime to x^(2^i) − x for every i from 1 to 71. A reducible polynomial of degree 142 must have an irreducible factor of degree at most 71. Over a field of p elements an irreducible polynomial of degree i divides x^(p^i) − x. Hence this check suffices. Any nontrivial rational factorization of monic P would give a monic integral factor of degree 1 through 7 by reduction modulo two. Modulo 71 the same gcd tests through i = 7 exclude all such factors.

P(x+1) has one sign variation. Exact integer evaluation yields opposite signs at the two rational endpoints above. Descartes' rule of signs gives the unique root λ above one.

By minimality, Q divides the characteristic polynomial of M, so λ is an eigenvalue. The graph has just one strongly connected component with spectral radius above one. All others have internal row sums at most one. The large component has period one, checked by the gcd of signed distance differences d(i)+1−d(j) along its edges. Thus by Perron–Frobenius it has a simple positive leading eigenvalue ρ strictly larger in modulus than every other eigenvalue. It is reachable and w is positive. Its leading term must appear with positive amplitude in N(t), as can also be seen by following any fixed path to the component and counting only descendants staying inside. Thus Q(ρ) = 0 and ρ = λ. The checker compares the entire internal offspring graph of the large component with the graphs for seeds 2, 3, 4 and 21 and verifies the other row-sum bounds separately.

## Theorem — boundary control

If a single run instead emits its own length and a two-entry edge neighborhood uses the lower median, seed 1 begins 1 → 11 → 21. From 21 onward the zero-padded rule agrees with this alternative. It has at least two runs forever since the output retains at least two different values. Hence the exponential factor persists. Alternatively, padding with ones makes 1 → 11 → 11. The boundary convention matters.

## Reproduction

Use Python 3.10 or later with assertions enabled. All scripts use only the standard library. From the project folder run:

    python code/verify.py
    python code/recover.py | cmp data/NC_Median.csv -

The recovery script uses 318 terms modulo 1009 to reconstruct a candidate at the known order. Centering modular residues is a guess until checked. The separate verification uses exact integer residuals and rational endpoint signs. The scripts generate all states in memory and need no saved graph or external service.
