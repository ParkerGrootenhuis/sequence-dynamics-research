# Checkpoint 27 — Counting the whole construction

[Project and reproduction instructions](README.md) · [Source](code/checkpoint27/) · Run `bash code/reproduce.sh geometry` from the project folder.

Section labels follow the [repository conventions](../../CONVENTIONS.md). **Theorem** applies to deductions under the stated hypotheses, **Finite** to exact computations, **Empirical** to sample checks and **Heuristic** to design choices or interpretations. Paths below refer to the prepared run directory.

## Verdict — Finite, Heuristic

The published spider recipe wins the compact-description comparison among the recipes tested. Checkpoint 26 explained the exponent, but its construction program costs 676 Python tokens against 297 for the classic recipe on the same tree. Changing from standard spider relations to local counter identities is interesting mathematically and more expensive algorithmically in this implementation.

There is a concrete improvement in another measure. We can replace the 90-letter relation by a 48-letter one. This is the shortest possible nontrivial relation in the same seven-node kernel using the same seven reflections. The two presentations obtained after imposing these relations are identical as quotients. When a repeated block can be written once and given an exponent, the 48-letter version loses its advantage.

No claim of historical priority, shortest known presentation, shortest possible program or independent rediscovery of the Monster is made. The lower bound is local. It does not restrict changes of generators, extra vertices, other presentations or relations involving the rest of the tree.

## Plain-language comparison — Finite

The published instruction is nine moves repeated ten times. The replacement is twelve moves repeated four times. One is faster to recite in full, the other easier to write on a card. This distinction persists even when we generate all the other rules and specify how to isolate a single Monster.

For a second sanity check, encode each local move in three bits. Use a self-delimiting positive integer code of length 2 floor(log₂ n) + 1 for both the block size and the repeat count. The standard block costs 27 + 7 + 7 = 41 bits. The replacement costs 36 + 7 + 5 = 48 bits. This example only compares what changes between the two methods. The common tree and interpretation are charged in the program benchmark.

## What counts as the answer? — Heuristic

A complete answer here is a finite group presentation plus an explicit generating list for a subgroup isomorphic to one Monster, or a presentation of the Monster itself. Every row generates one of these answers from scratch. No external group library, database, prior certificate or pre-existing Monster elements are read. A finite presentation specifies all the group relations. It does not give efficient multiplication, matrix actions or a practical equality test.

A pair of known Monster elements is therefore not counted as a two-instruction construction. Likewise the explicit linear operators in checkpoint 23 and the matrices of Farooq, Norton and Wilson solve a harder computational problem. Charging their entire implementation against an abstract presentation would favor the abstract route. The study compares a selection of compact geometric alternatives, not the whole literature.

## Reproducible results — Finite

For each row the first three figures describe the ambient presentation. Letters count every occurrence, including inverses, after expanding all powers. The pairs column is the number of two-letter generators retained to get one Monster. For the direct rows no further selection is needed. Program sizes include the output step. Bray lists 400 and 452 letters for the two classic trees, independently matching the generator's counts.

| Recipe | Generators | Relations | Letters | Pairs | Python tokens | Bytes | zlib bytes |
|---|---:|---:|---:|---:|---:|---:|---:|
| Classic 443 | 12 | 79 | 400 | 11 | 297 | 830 | 380 |
| Replacement 443 | 12 | 79 | 358 | 11 | 297 | 832 | 383 |
| CP26 counters 443 | 12 | 84 | 778 | 11 | 676 | 1,720 | 741 |
| Classic 444, select 443 | 13 | 92 | 452 | 11 | 332 | 932 | 421 |
| Replacement 444, select 443 | 13 | 92 | 410 | 11 | 332 | 934 | 426 |
| CP26 counters 444, select 443 | 13 | 97 | 830 | 11 | 711 | 1,822 | 779 |
| Classic 555, mark a tip | 16 | 137 | 632 | 13 | 334 | 931 | 421 |
| Replacement 555, mark a tip | 16 | 137 | 590 | 13 | 334 | 933 | 425 |
| CP26 counters 555, mark a tip | 16 | 142 | 1,010 | 13 | 713 | 1,821 | 781 |
| Plane supplied by coordinates, CP25 selection | 26 | 819 | 11,752 | 36 | 423 | 1,072 | 486 |
| CP24 bounded growth, CP25 selection | 26 | 819 | 11,752 | 36 | 915 | 2,515 | 922 |
| Classic 443, direct Monster | 11 | 67 | 321 | 0 | 377 | 1,046 | 470 |
| Replacement 443, direct Monster | 11 | 67 | 297 | 0 | 377 | 1,048 | 475 |

An exact comparison of the two direct outputs gives a reduction of 24/321, about 7.5% in expanded length. The number 297 in the letters column and the 297 tokens elsewhere are unrelated. A few bytes of compressed source are not evidence of a meaningful difference. Source compression uses zlib level 9 and may vary slightly across runtimes.

### Inputs, choices and stopping conditions — Finite

All rows pay for generating the graph, the pairwise Coxeter rules and their output selection. The common group convention says that each generator squares to one, products on edges have cube one, and products on nonedges have square one. On the tree the three shape entries are written out even if equal. This is not a claim that the entries are statistically independent.

| Family | Supplied choices | Repetition and stopping | Additional machinery |
|---|---|---|---|
| Classic | Tree and nine local labels, repeat 10 | Once per vertex and pair, one extra word | None beyond lists and arithmetic |
| Replacement | Same tree and twelve labels, repeat 4 | Same | Same |
| Counters | Same tree, smallest singular region, first rank drop, last local tip as basis convention | Scan subsets by size, then translate six directions and remove reflections to identity | Determinants, gcd, integer matrices |
| Coordinate plane | Order 13 cyclic labels and offsets 0, 1, 3, 9, mark 0 | Enumerate induced rings, use longest only | Graph traversal and sets |
| Bounded growth | Equal tripod, upper search endpoint 6, maximum path, no triangles, unique forced additions | Descend until success, close until stable, then longest rings | Subsets, path traversal, growth and rejection tests |
| Extraction | All edges of 443, specified 443 subtree of 444, deletion of a tip and its neighbor in 555, or nonneighbors at 0 on plane | One pass over edges | Direct version instead converts relations by alternating signs |

The plane implementation writes one relation per ring. Any omitted ring vertex is interchangeable by the finite chain presentation. The bounded experiment explicitly supplies 6 and tries 6 then 5. The proof excluding larger sizes is in checkpoint 24, outside the program, and is not a discovery by this benchmark. The growth routine is specialized to these unambiguous instances. The counters implementation uses the proven E₆ translation description to compile the local counter rule into six relators. It does not identify the spider or the replacement by looking up a word. It assumes the selected set has the E₆ form and a last tip of mark one. These are specializations, not a general solver for arbitrary diagrams.

The compiler takes only the functions called, their imports and the invocation from recipes.py. It canonicalizes the interchangeable method name, preserves the rest of the spelling, and executes that source independently. No test code, mathematical verification, output file formatting or data from previous runs is charged. Python and its standard library are the shared language. Token counts ignore spacing, comments and line metadata. This measures the supplied implementations, not Kolmogorov complexity. No weighted overall score is used.

## The 48-letter replacement — Theorem

Label the center 0 and the first two positions on each arm (1,2), (3,4), (5,6). Read digits as successive group letters. The vertical layout of the tree beyond these positions is irrelevant.

    Classic       (012034056)^10 = 1
    Replacement   (210534031056)^4 = 1

These local names differ from the full graph names. The programs translate labels automatically. This replacement was found by choosing a shortest translation in the checkpoint 26 kernel and reducing its matrix by simple reflections. The resulting sequence was four equal blocks. No search over the Monster was needed.

### Equivalence certificate — Theorem

Work first in the ordinary affine E₆ Coxeter group on these seven nodes. In its faithful root representation each reflection replaces one coordinate with the sum of neighboring coordinates minus that coordinate. Let δ = (3,2,1,2,1,2,1)ᵀ. For the finite diagram on nodes 0 through 5 write C for twice identity minus adjacency, Q = ℤ⁶ and P = C⁻¹Q. The affine group is Q acted on by the finite Weyl group. A translation v acts as I + δ f, where the first six entries of the row f are Cv transposed and fδ = 0. Checkpoint 26 develops this basis. For completeness, use the first six simple roots followed by δ as basis. The omitted simple root equals δ minus the highest root. Its reflection times the corresponding finite reflection gives a highest-root translation up to sign, and the finite conjugates span Q.

Direct multiplication gives the following exact data.

| Word | First six entries of f | v | Orbit size | Index of orbit span in Q |
|---|---|---|---:|---:|
| Classic | 3,3,−3,0,−3,−3 | 9,7,2,5,1,3 | 216 | 243 |
| Replacement | 0,0,3,0,0,0 | 6,5,4,4,2,3 | 27 | 243 |

Translations commute. Thus all consequences of imposing either translation are precisely the integral span of its finite conjugates in this local group. Both spans lie in K = 3P, whose index is 3⁶/det(C) = 243. The verifier independently computes both orbits and determinants of sets of six vectors. The true index divides their gcd, which reaches 243 for each orbit. Containment supplies the matching lower bound. Consequently both normal closures equal K. Substitution into any larger presentation preserves equality of the normal closures. This argument proves equality of the two local rules without appealing to the Monster.

The counter compiler simply uses the columns of 3C⁻¹, a basis of K. It derives 3 from the gcd of maximal nonzero minors. Its six outputs are checked by their exact shear rows. Using this basis gives a longer explicit presentation, though it avoids specifying either repeated word.

### Why 48 is a sharp local lower bound — Theorem

Any nonidentity local element that can be set to the identity without imposing more than the old local relation belongs to K. It is a translation. The affine Weyl translation length formula gives its shortest word length as the sum, over the 36 positive finite roots, of the absolute pairings with the translation. Geometrically these terms count the parallel reflecting walls crossed in each direction.

Apply a finite symmetry to move the translation into the dominant chamber. The sum is unchanged because the symmetry permutes roots up to sign. Its six simple pairings are now nonnegative multiples of three, and at least one is positive. Summing the six coefficients of all positive roots column by column gives

    42, 30, 16, 30, 16, 22.

The verifier reconstructs these roots by reflection from a single simple root. The minimum possible sum is at least 3 × 16 = 48. The replacement attains it. This also gives a geometric description of the replacement as a shortest nonzero translation in K, rather than a privileged string of digits. This lower bound does not apply to the length after re-encoding, to words outside the seven nodes, or to presentations with different generators.

## Direct presentations of one Monster — Theorem

The published Y₄₄₃ group is M × C₂. Its even words form M, since the simple nonabelian factor has trivial image in C₂ and every generator is odd. Tree edge products generate all even words by cancellation along paths. In the two Bimonster variants, the selected subtree is an image of Y₄₄₃ or Y₅₅₃. Its even part cannot vanish, since equality of adjacent generators propagates by commutation and braiding along the triangle-free tree and collapses the ambient group. Simplicity gives the required copy. The plane selection uses the checkpoint 25 theorem.

To remove even the subgroup selection, let a be the central vertex generator and put xᵢ = sᵢ a, with x₀ = 1. Before the extra relation, the even subgroup has generators x₁ through x₁₁ and one relation (xᵢ xⱼ⁻¹)^m per unordered pair, with m equal to 3 on edges and 2 elsewhere. To verify completeness, simultaneous inversion of the generators preserves these relations up to cyclic conjugacy and reversal. Adjoining an involution acting by this automorphism restores exactly the original Coxeter presentation by sᵢ = xᵢ a. The rewriting of an even word simply alternates signs and drops zeros.

Usually the extra relator and its conjugate by a would both be needed. For the classic word the odd nine-letter block commutes with its tenth power. For the replacement the odd central vertex reflection fixes v, as Cv has zero central entry. It therefore commutes with this translation. In either case an odd element centralizes the relator. Every conjugation by an odd word is then equivalent on the relator to one by an even word. One additional relation suffices in each direct presentation.

The JSON files use positive generator indices starting from 1, with a minus sign for the inverse. Each listed word equals the identity. The verifier expands the signed words back into the ambient alphabet and checks them after immediate cancellations. Identification of the final group still depends on the established Y-group theorem.

## Reproduce and extend

Run python benchmark.py and then python verify.py with Python 3.10 or later and assertions enabled. No installation is required. The verification checks the local lattice and lower bound, both direct encodings, the six counter relations on three trees, lengths six and five for graph growth, and the rings and output edges of both plane recipes. It does not enumerate the Monster or reprove the classification of Y-groups.

A useful next test is to search for a short rule generating the 12-letter block or an equivalent shortest word using fewer bits than the nine-letter spider. Charge for the decoder and all choices. The main unsolved task is still to produce the seed and local rule without prior knowledge of the target.

## Sources and comparison scope

* J. N. Bray, Sporadic Monster group M, published presentation counts and diagram conventions. https://webspace.maths.qmul.ac.uk/j.n.bray/web/Pres/Mnst.html
* T. Gannon, Monstrous Moonshine — The first twenty-five years, equation 2.2 and Y identifications. https://arxiv.org/pdf/math/0402345
* C. S. Simons, An Elementary Approach to the Monster, section 4. https://users.rowan.edu/~simons/simons_monthly.pdf
* J. H. Conway and C. S. Simons, 26 Implies the Bimonster. https://doi.org/10.1006/jabr.2000.8494
* A simple character formula, equation 2.1, for the Iwahori–Matsumoto length formula specialized here to translations. https://ahl.centre-mersenne.org/item/10.5802/ahl.79.pdf
* A. Farooq, S. Norton and R. A. Wilson, A presentation of the Monster and a set of matrices which satisfy it. https://doi.org/10.1016/j.jalgebra.2013.01.015
* Prior checkpoints 24–26 in the cumulative handoff for the extremal argument, selection proof, and local reduction. The 48-letter calculation and direct outputs are derived here. The literature check was targeted and cannot establish novelty.
