# SLS08 — Length-free missing-XOR dynamics, exact tie-break independence, and saturation

17 December 2026. This checkpoint answers the dynamical question posed by SLS07 within a specific, classical coding-theoretic rule family. A greedy collision-avoidance process produces a chain of binary codes of increasing length, not choosing a length in advance. A separate arithmetic monitor for perfect coverage and balanced parity extension discovers length 8 and then length 24, both Type II, and a uniform lattice-neighbor test selects 24 as the first rootless event. The separation budget is searched, not specified in the discovery program. For the d=7 trajectory, exhaustive local isomorphism witnesses establish that **all** minimum-rank admissible choices, not merely a lexicographic choice, lead to the same punctured Golay code at length 23 before parity extension. We prove directly that perfect coverage entails saturated minimum-support uniformity. Controls show that unrestricted rank growth or arbitrary fixed-length subspace greediness can fail.

This is NOT independent discovery of lexicodes, perfect codes, the Golay code, the Leech lattice, or the Monster. Conway and Sloane's 1986 work already gives greedy constructions of Hamming and Golay codes and related Steiner designs. The greedy parity-check algorithm is also classical. Our contribution to this research thread is an explicit length/budget-independent stopping experiment, a certificate of choice independence for a precise version of the rule, a structural bridge to SLS07, and systematic negative controls. The use of XOR, Hamming collision avoidance, parity extension, perfect coverage, balance and rootlessness is a deliberate mathematical modeling choice. These are not derived from standard decimal look-and-say dynamics. The existing downstream lattice and algebra reconstruction still has independent constraints.

## 1. Description and conflict-avoidance rule

Interpret a nonnegative integer as a finite binary vector. Fix an odd separation parameter d=2t+1 >=3. At any stage let H=(h_1,...,h_n) be the list of existing descriptions, and S_j(H) the set of XOR sums of at most j distinct entries of H, including 0. Define S_0={0}. Starting with no entries, repeat:

    h := smallest nonnegative integer not in S_(d-2)(H)
    H := append(H,h)
    S_j := S_j union (h XOR S_(j-1)), in descending j.

The more invariant nondeterministic formulation chooses any h in the current binary span V of the columns but outside S_(d-2); only if no such h exists, enlarge V by one dimension and choose any outside vector. The mex version is a representative of this rule because the span of its columns is always the contiguous binary space {0,...,2^r-1}: the first new independent label is 2^r. Adding extra rank when a legal label already exists is deliberately disallowed.

The current object described is the collision set of short combinations, not a supplied codebook. There is no n in the update, and no template for a special length. The algorithm is related to greedy parity-check/lexicode construction (see references).

Let C(H) = {x in F2^n : XOR of h_i over the support of x is 0}. This is the kernel of the binary description map. By induction no nonempty subset of fewer than d columns has zero XOR: any new short relation would express the most recently added column as an XOR of at most d-2 old columns. The first d-1 columns are a binary basis, since every old vector is a sum of at most d-2 entries until then; at step d the all-one sum of the first d-1 is the sole in-span permissible column. Therefore every prefix from n=d onward has minimum distance exactly d. The first relation is the length-d repetition word, still present (zero-padded) in all later kernels.

For error patterns of weight at most t, the syndromes (XOR descriptions) are pairwise distinct, since coincident descriptions give a relation of weight at most 2t=d-1. The exact fraction of occupied syndrome space is

    rho(n,t) = V(n,t)/2^r, where V(n,t)=sum_{i=0}^t binom(n,i)

and r=rank(H). This is an integer count; no floating tolerance is used. At rho=1 the code is perfect: every vector lies within distance t of exactly one codeword. Disjointness follows from the separation rule; coverage follows from equal cardinality. We exclude the zero code and the repetition code as trivial perfect transitions. These do occur along the trajectories.

## 2. Perfect local description implies saturated minimum supports

This is the mathematical bridge from dynamics to the previous checkpoint.

At a nontrivial perfect prefix for d=2t+1, append the overall parity bit to every codeword, giving an even code E of length N=n+1 and min distance d+1=2t+2. Write m=t+1, so min weight 2m. Take an arbitrary subset T of m+1=t+2 coordinates of E, regarded as its indicator vector. Puncture the parity coordinate to obtain a word of length n. By perfection exactly one codeword in C differs from it in at most t positions. Its extension differs from T in at most t+1 positions. Because E is even and |T|=t+2, that distance is congruent to t mod 2; hence it is at most t. The extension cannot be zero since |T|>t. The triangle inequality says its weight is at most (t+2)+t=2t+2. The minimum distance therefore forces equality, which means this minimum support contains T. If two minimum supports contained T, the distances between them would be at most 2t < 2t+2, impossible. Thus **every (m+1)-subset belongs to exactly one minimum support**. This is a Steiner S(m+1,2m,N) design. Notice that no uniform-design condition appears in the dynamics.

In the special case that E is self-orthogonal, intersections of minimum supports are even. Two distinct such blocks intersect in at most m. For N>2m, any given m-subset belongs to lambda_m=(N-m)/m>1 blocks of the Steiner design. Thus an intersection of size exactly m is possible; the even-intersection restriction forces m even. SLS07's intersection-moment theorem now applies: only (m,N)=(2,8) or (4,24) are possible, with the span of the minimum supports equal to the corresponding Hamming or Golay code. E contains that self-dual span and is self-orthogonal, so it equals it. This is an all-length conditional selection theorem; it doesn't rely on a finite search bound or the classification of general perfect codes.

Consequently: for any nontrivial perfect binary linear code of odd designed distance produced by this rule, if its even extension is self-orthogonal, then the extension is one of those two codes. In the uniform SLS06 neighbor construction both are Type II, but the rank-8 code gives roots and the rank-24 code is rootless. This connects the SLS07 saturation condition to exact syndrome coverage, without imposing it as an update rule.

## 3. Scans and an unbounded discovery algorithm

The pre-experiment PROTOCOL.md specifies testing d=3,5,7,9,11 through at most 32 columns. The resource cap ends d=11 at 29 columns; the others reach 32. The complete outputs and coverage counts are in greedy_syndrome.json/log.

| d | nontrivial perfect punctured lengths observed | parity-extended Type-II lengths |
|---:|---|---|
| 3 | 7,15,31 | 8 |
| 5 | none | none |
| 7 | 23 | 24 |
| 9 | none | none |
| 11 | none in scanned range | none |

For d=3 the rule simply enumerates nonzero columns, recovering the Hamming codes at all lengths 2^r-1. The longer Hamming codes are NOT self-orthogonal after extension. The repeated minimum-distance d block also shows that for d=1 mod 4 the extension cannot become doubly even; it already contains a word of weight d+1=2 mod 4. We do not infer anything about other d or lengths from finite negative scans.

To remove the separation parameter from the search itself, discover.py runs a dovetail over odd lengths n and admissible odd d, seeking perfect coverage and balanced dimension after parity extension. Balance means k=(n+1)/2, so r=(n-1)/2. The exact necessary arithmetic equation is

    sum_{i=0}^t binom(n,i) = 2^((n-1)/2).

This is a cheap filter before generating the corresponding prefix. It does not specify n or t; it skips only pairs that cannot meet the two measured requirements. No upper bound or target number is in the discovery loop. Stop once the generated balanced perfect extension is actually Type II and the uniform neighbor lattice is rootless. Self-orthogonality, divisibility by four, and neighbor minimum are independently checked. Balance alone does not imply orthogonality in general.

The first arithmetic candidates (and actual balanced perfect events) are (n,t)=(7,1),(23,3). In the first event k=4, r=3, V=8; in the second k=12,r=11,V=2048. The parity-extended lengths are 8 and 24. In the SLS06 neighbor, a Type-II weight-four pattern gives an even-sector root, and the odd-sector least norm is N/8 or (N+8)/8 depending on N modulo 16. At N=8 the odd minimum is 2 and weight-four patterns occur. At N=24 the odd minimum is 4 and no weight-four patterns occur, so the lattice is rootless.

This discovery loop is independent of a target dimension and collision budget but not parameter-free in the philosophical sense: perfect coverage, balance, Type II, rootlessness, and computational traversal by increasing n are human-supplied selection criteria. They are documented instead of being disguised as spontaneous outcomes. Perfect coverage itself is a naturally measurable closure of the descriptions; the proof in section 2 is what ensures its connection with uniformity.

## 4. Exact path robustness

The 20 uniform random legal in-span-choice trajectories for each d=3,5,7,9 and the maximal-legal-label trajectory agree on nontrivial perfect events in their tested ranges. All 20 of the d=7 random trajectories achieve perfect length 23 and the parity-extended Golay weight enumerator and full pentad coverage. This is an empirical observation only; the stronger statement follows from the certificate.

For d=7 we computed EVERY admissible in-span choice after EVERY canonical prefix up to length 23. At steps requiring new rank, all possible outside vectors are equivalent by a linear map fixing the previous span pointwise; using the first new basis vector is therefore without loss of generality.

| step containing multiple choices | permissible in-span columns |
|---:|---:|
| 11 | 35 |
| 13 | 54 |
| 14 | 16 |
| 17 | 28 |
| 18 | 12 |
| 19 | 5 |
| 20 | 4 |
| 21 | 3 |
| 22 | 2 |

All other steps have exactly one normalized legal choice. There are 159 witnesses at the nine multi-choice steps, including the canonical choice at each.

For each possible new column g, compare the kernel of the canonical prefix plus its canonical next column h with the kernel of the same prefix plus g. The exact incidence-refinement isomorphism search of SLS07 finds a coordinate permutation fixing the latest coordinate and carrying one kernel to the other. It verifies the entire generating basis, not just minimum words. Because equal-rank kernels are equivalent under this coordinate map, the map descends to a linear isomorphism of the two syndrome spaces, carrying the old collection of columns to the old collection up to permutation and h to g. The code explicitly constructs and verifies this map. Thus all legal continuations are equivalent at each step, not just the final codes observed in random samples. Induction: any alternate prefix is equivalent to the canonical prefix, the admissibility and rank preference criteria are invariant under such equivalences, and each of its admissible children is equivalent to the canonical child. By induction every allowed path has the same code-equivalence class and rank at each of the first 23 steps. The result concerns this invariant minimum-rank choice rule, not arbitrary orderings of all binary words, arbitrary greedy extensions, or relaxed rank growth.

The independently checkable JSON certificate records the admissible choices and coordinate permutations. verify_certificate.py uses only the Python standard library and the local greedy_syndrome module, recomputes every set S_5, checks completeness of each list of choices, and verifies kernel equivalence by direct syndrome evaluations on generators. Its output confirms all 23 steps and 159 multi-choice witnesses. One proof path may use external SymPy for finding permutations, but verifying the witness list does not.

The canonical resulting columns are:

    1,2,4,8,16,32,63,64,128,256,455,512,729,874,948,1024,
    1259,1393,1437,1660,1678,1831,2002

This is an output, not an input. We verified all 4096 parity-extended words and their weight enumerator 1+759*x^8+2576*x^12+759*x^16+x^24. All 42504 pentads are covered once by the 759 octads. An exact coordinate isomorphism to the SLS06 delta379 code is also recorded:

    [0,1,2,3,4,15,23,5,16,14,8,18,17,22,12,9,20,7,6,19,11,13,10,21]

Coordinates numbered 0..23. This is a third computational route to the same code (after cyclic difference-parity selection and double-circulant delta). The greedy rule is known; comparing trajectories and documenting a finite orbit certificate are the research-relevant outputs.

## 5. Negative controls: the rule matters

A. Permit a new independent syndrome label at just one step where the canonical rule had an in-span option, then revert to canonical choices. At d=7, a single forced rank increase at step 7,11,13,14,15 still recovers perfection at n=23; a forced increase at any of steps 17..23 yields rank 12 rather than 11 and fails perfection at n=23. Enlarging the description space prematurely is not harmless. This is not a claim those altered trajectories never achieve perfection at later lengths.

B. Given length n and minimum distance d in advance, grow an arbitrary doubly-even self-orthogonal code by repeatedly adding a random legal coset in C^perp/C such that all resulting nonzero codewords preserve the distance threshold. Use random uniform choices of cosets, and exhaustively check for a legal extension when the quotient dimension is <=17; at larger dimensions use rejection with a cap and distinguish an unresolved search from an exact trap. None of the runs were unresolved. This is a different process to the column dynamics; it supplies both the length and minimum distance. Results:

| n,d | trials | full self-dual | maximal but non-self-dual |
|---|---:|---:|---|
| 8,4 | 30 | 30 | 0 |
| 24,8 | 100 | 14 | 86 (dimension 10) |
| 32,8 | 30 | 10 | 20 (dimension 15) |

All 14 full length-24 extensions have the Golay weight enumerator. The 86 other runs end in maximal admissible codes that cannot accept even one further coset under these rules; they are not examples where we merely cut the search off. Four weight distributions occur among those length-24 dimension-10 traps. Results are seeded samples of this specified random procedure, not probabilities under a universal ensemble of codes. Compare the 14% sample success with the proved 100% success of minimum-rank column choice in the d=7 trajectory. The test shows that merely imposing parity, distance and greediness does not guarantee emergence even when target length is given.

## 6. Implications and next investigation

The desired direction now has a concrete success: a simple incremental description process produces perfect coverage; perfect coverage mathematically forces saturated local uniformity of parity-extended minimum supports. If self-orthogonality is present, the SLS07 theorem forces two lengths. The first rootless balanced perfect event is the generated Golay code at N=24; under the uniform SLS06 lattice lift it gives the Leech lattice. SLS03-05 then reconstruct the Griess algebra and standard Monster generators subject to their explicitly prescribed local product/axis axioms and established identification theorems.

This removes target length, target minimum distance, predefined octad structure, and arbitrary tie ordering from the *discovery algorithm*. It does not remove the modeling vocabulary (binary XOR, parity, collision avoidance, balance, rootlessness, and the neighbor lift), establish an independent emergence of the Monster from ordinary look-and-say, or prove global minimality of the rule. In particular the stopping predicates remain supplied by the researcher. No novelty claim is made for the known classical construction or for the elementary packing/design argument. The next research test should be to ask whether the balanced-description condition and the parity extension/neighbor lift can themselves be explained by local reuse and reciprocity rather than supplied at recognition. Also study alternative alphabets and collision operations with the same stopping tests to identify how selective binary XOR actually is; preregister comparisons before examining results. At the higher layer, use SLS05's one-axis rigidity theorem to seek a description principle that yields its local fusion constraints, rather than simply installing them.

## Reproduction

From handoff/checkpoint08:

    python greedy_syndrome.py
    python tie_break_proof.py
    python verify_certificate.py
    python controls.py
    python discover.py

The tie-break search uses sibling checkpoint07 for the exact isomorphism algorithm, delta generator, and SymPy. The other scripts use only the Python standard library and local greedy_syndrome.py. Logs, seeds, full JSON records, and witnesses are retained. The greedy scan caps set size after each stage; the discovery loop is unbounded but terminates at the first verified rootless event. The controls' random rejection cap is explicitly reported if hit. Reproducibility includes all earlier checkpoint files and archives.

## References and relationship to known mathematics

- J. H. Conway and N. J. A. Sloane, *Lexicographic Codes: Error-Correcting Codes from Game Theory*, IEEE Transactions on Information Theory 32 (1986), 337–348. https://www2.kenyon.edu/Depts/Math/Aydin/Teach/Sp21/328/Lexicodes.pdf . Established greedy constructions of Hamming and binary Golay codes; the extended binary Golay code at distance 8 and length 24 is a lexicode. Our implementation is in syndrome-column form for odd distance and then parity extension.
- R. A. Brualdi and V. S. Pless, *Greedy Codes*, Journal of Combinatorial Theory, Series A 64 (1993), 10–30. https://www2.kenyon.edu/Depts/Math/Aydin/Teach/Sp24/328/GreedyCodesBrualdiPless1993.pdf . Greedy parity-check construction in triangular bases, with lexicodes as instances. Do not mistake our exact equivalence class certificate for a literature novelty claim.
- SLS07, section 2, saturated even-intersection moment theorem; SLS06, section 4, uniform lattice-neighbor lift; SLS03–05, algebra construction and identification with established Griess/FLM ingredients.
