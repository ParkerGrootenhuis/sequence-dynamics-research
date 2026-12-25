# Sporadic Look-and-Say (SLS01): Difference-and-Parity

## Scope and result
A targeted counting-and-rewriting experiment recovers the extended binary Golay code and hence M24 as the symmetry group of the terminal family, not as a proved group of symmetries of every intermediate step. This is an alternative presentation of known cyclic-code constructions, not a claim of a novel Golay code, spontaneous Monster symmetry, or an ordinary run-length substitution. No group tables or Golay masks are inputs to the p=23 enumeration. The circumference 23, parity criterion and extra coordinate were deliberately chosen with Golay theory in mind.

## Rule
For odd p and a marked subset S of Z/p, describe S by c_k=|S intersect (S+k)|. Select the smallest odd cardinality w for which all c_k are odd. Enumerate subsets in lexicographic order, choose the first accepted seed, translate it around the circle, and append a marked extra coordinate infinity to each translate. Set F_0 to these extended translates plus the empty set. F_{n+1}=F_n union {A symmetric-difference B: A,B in F_n}. The stable set is the F2-span. Because F_n contains zero, it consists exactly of sums of at most 2^n initial generators. Stabilization occurs by ceil(log2(rank)) for nonzero rank.

## General theorem
Write f(x)=sum_{s in S} x^s in R=F2[x]/(x^p-1), J=1+x+...+x^(p-1), and f*=f(x^-1) in R. The acceptance condition is equivalent to ff*=J. The coefficient of x^k is the parity of c_k. The extended translates are pairwise orthogonal since their dot product is c_k+1 mod 2; hence the span is self-orthogonal in length p+1.

For odd prime p, factor x^p-1 into x-1 and irreducibles indexed by the nonzero 2-cyclotomic cosets modulo p. All nontrivial factors have degree r=ord_p(2); inversion pairs the cosets. Since p is odd, the polynomial is squarefree. At x=1 acceptance forces f(1)=1. At each nontrivial root alpha, acceptance requires f(alpha)f(alpha^-1)=0, i.e. at least one factor of each reciprocal pair must divide f. If -1 is in <2>, every nontrivial factor is self-reciprocal, so f=J (degree <p and f(1)=1), the full set only. If r is odd, there are m=(p-1)/(2r) reciprocal pairs. Choosing exactly one factor per pair yields 2^m distinct maximal cyclic ideals of dimension (p+1)/2. Every accepted seed belongs to at least one. The parity-extended ideals are self-dual because each selected generator polynomial g has g(1)=1, satisfies gg*=J, and its cyclic translates span the ideal. Distinct ideals remain distinct after parity extension. An accepted seed that vanishes on both factors of any pair generates a smaller ideal. In particular for p=23, r=11, there are two maximal codes; every accepted seed other than J generates one of them. Reflection swaps them. These statements are direct cyclic-code algebra, and do not require computational sampling.

## Exact p=23 certificate
w(w-1)>=p-1 is necessary, ruling out w=1,3,5. All 245157 seven-subsets were tested; 506 pass. First seed {0,1,2,3,5,14,17}. All 506 generate one of two distinct 4096-element codes, 253 seeds per code. Intersection consists of zero and all-one word; reflection interchanges codes. XOR population 24,277,3819,4096,4096. Weight distribution 0:1, 8:759,12:2576,16:759,24:1. For each code all 42504 pentads occur exactly once among the 759 octads. Thus by the classical Witt design theorem the coordinate automorphism group is M24 (order 244823040). This identification uses the known theorem, not an independent group order computation.

## Further tests
p=3,5,11,13,17,19 have only the full set passing (also follows from -1 in <2>). p=7 produces 14 minimal three-subsets; first {0,1,3}; extended span has 16 words and weights 0:1,4:14,8:1 (extended Hamming code). At p=31, ord_31(2)=5, three reciprocal pairs; all eight maximal codes enumerated, each length32, dimension16, minimum distance8, weight distribution 0:1,8:620,12:13888,16:36518,20:13888,24:620,32:1. This does not establish equivalence or automorphism groups of the eight codes. The p=31 calculation uses factor construction, not exhaustive minimum-seed search.

## Symmetry caveat and obstruction
If a deterministic map F commutes with a group G, then any element of G fixing the seed fixes every iterate (by induction). Thus a fully S_n-equivariant deterministic rule on an S_n-invariant seed cannot select a particular Witt design on n=24 named points. A cyclic structure, symmetry-breaking seed/choice, branching into a family, or a different action is needed. Here the selected seed and initial cyclic coordinate structure restrict symmetry; the terminal code has much larger symmetry. Reflection interchanges the two terminal codes rather than fixing either. This is symmetry enhancement of the terminal object, not an unbiased emergence from a featureless seed.

## Next research
1. Compute the exact coordinate groups of the eight p=31 codes and distinguish equivalence classes.
2. Investigate whether a genuinely local descriptive rule can generate the accepted seeds without exhaustive search or explicit target-specific constraints.
3. Use octad families to construct lattice-valued rewrites and test symmetry at the Leech lattice stage. Merely reproducing Golay code or Leech lattice is not constructing the Monster: additional algebraic structure and verified group generators are necessary.
4. Keep SLS separate from the RG/NC projects. The two total handoffs remain untouched.

## Reproduction
Python 3.10+ standard library: `python difference_parity.py` and `python cyclic_extensions.py`. Logs included. Both completed with all assertions passing.

## Established external references
- A. A. Ivanov, Geometry of Sporadic Groups, chapter 2, Cambridge (1999), https://doi.org/10.1017/CBO9780511525933.003 (Golay code, quadratic residues, Witt design, M24).
- The Binary Golay Code, The Art of Working with the Mathieu Group M24, https://www.cambridge.org/core/books/abs/art-of-working-with-the-mathieu-group-m24/binary-golay-code/F25287CBCB1DB20040A8CDD993727122
- P. J. Cameron, The large Mathieu groups, https://webspace.maths.qmul.ac.uk/p.j.cameron/pps/pps9.pdf (Theorem 9.5; cited as external theorem, not independently reproduced).
- mmgroup documentation, https://mmgroup.readthedocs.io/en/latest/api.html (Golay code in Conway's Monster construction).
