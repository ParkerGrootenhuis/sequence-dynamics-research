# Checkpoint 26 — Why the spider counts to ten

[Project and reproduction instructions](README.md) · [Source](code/checkpoint26/) · Run `bash code/reproduce.sh geometry` from the project folder.

Section labels follow the [repository conventions](../../CONVENTIONS.md). **Theorem** applies to deductions under the stated hypotheses, **Finite** to exact computations, **Empirical** to sample checks and **Heuristic** to design choices or interpretations. Paths below refer to the prepared run directory.

## What changed — Theorem, Finite, Heuristic

Ten is already visible in the seven innermost vertices. It does not require arms of length five. Part of the motion takes two rounds to reset and another part takes five. Their first simultaneous return takes ten rounds. Yet on the unrestricted diagram the system has drifted. Repeating the ten rounds adds the same drift again, forever.

There is a way to remove exactly that drift and all its consequences without feeding the calculation the spider word, its exponent, or a modulus. This is a proposed local rule, designed with the target in mind.

1. On the starting tree put 2 on the diagonal of a table, −1 for linked vertices and 0 elsewhere. This is the usual simply laced Cartan matrix.
2. Find the smallest set of vertices whose own table has dependent rows. On the tripods tested there is exactly one such smallest set. It is the center and the first two vertices of each arm.
3. On that set, find the first prime at which modular arithmetic creates an extra dependence. It is three. Think of a counter with readings 0, 1, 2, 0, 1, 2, and so on.
4. Identify local move sequences whenever they act identically on all these local counters. Retain the original interaction rules everywhere else.

**On these seven vertices, this identifies exactly the same words as adding the spider relation.** That is stronger than verifying that the spider resets after ten rounds. It rules out accidentally discarding additional information. The spider word is used to prove equivalence with the published construction, not to define the local rule.

The choice of the smallest dependent set and the first extra dependence is a new assumption of this experiment. The computation does not show that look-and-say forces either choice. No historical novelty or minimality claim is intended.

## What this buys us — Theorem

For instance, start with three arms of length five. Give every vertex a move that cancels itself, let unlinked moves commute and impose the usual braid xyx = yxy on linked moves. Apply the local rule above. By equivalence and the Ivanov–Norton theorem this presents the Bimonster. We can omit the projective plane and its 468 ring relations from this route once the tree is given.

To extract a Monster, mark the outer tip of one arm. Compare single moves on vertices that are neither the mark nor its neighbor. Each leaves the marked move unchanged under conjugation. Keep the products of the two moves for every edge among those vertices. The remaining tree has arms 5, 5, 3. Its 13 edge products generate the even part of its image. Indeed, products along a path cancel down to its endpoints. The known Y₅₅₃ group is Monster × C₂, so its even part is simple and isomorphic to the Monster. This image cannot be trivial, since equality on an edge propagates along the connected triangle-free tree and would collapse the Bimonster to at most two elements. The image therefore is one Monster. The 11-edge Y₄₄₃ subset of checkpoint 25 still suffices as well.

If the goal is a short direct specification, one can instead start at arms 4, 4, 3, impose the same local rule and take edge products. This supplies that asymmetric tree by hand. The rule alone does not choose the arm lengths. For example the symmetric 4, 4, 4 and 5, 5, 5 trees both give the Bimonster. Checkpoint 24's extremal experiment remains a separate way to select a seed.

## Why ten appears — Finite

Use local labels 0 for the center and (1,2), (3,4), (5,6) for the arms. Write A for the local table. The operation at vertex i replaces counter xᵢ by the sum of neighboring counters minus xᵢ, leaving the others fixed. Its matrix is Rᵢ = I − eᵢ Aᵢ, with Aᵢ the ith row. These are standard simple-root reflections. Words multiply from left to right as matrices and act on columns from right to left.

The table has rank six and null vector δ = (3,2,1,2,1,2,1)ᵀ. Every move fixes δ. The gcd of all six-row, six-column minors is 3. Consequently three is the only prime that lowers the rank. The rank modulo three is five, as also follows from the six-node minor of determinant three and the null direction.

For comparison with the literature take S = R₀ R₁ R₂ R₀ R₃ R₄ R₀ R₅ R₆. Ignoring shifts along δ, its characteristic polynomial is

    (t − 1)(t + 1)(t⁴ + t³ + t² + t + 1).

The roots are distinct, and their orders are 1, 2 and 5. The projected order is exactly ten. Keeping the shift gives the exact integer identity

    S¹⁰ = I + δ f,    f = (3, 3, −3, 0, −3, −3, −3).

Since fδ = 0, the kth power of this expression is I + kδf. There is no positive return over the integers. Modulo three the drift vanishes, and no earlier power returns. All six orders of the three arms give the same projected and ternary periods. In particular the earlier guess that ten comes from twice the arm length is unnecessary.

## Why the local rule and the spider relation are equivalent — Theorem

This proof uses the standard affine Weyl group structure. It does not assume a Monster or a Bimonster. The seven-node tree is affine E₆. Deleting vertex 6 leaves finite E₆ with Cartan matrix C. Use the basis e₀ through e₅ followed by δ. The group is the semidirect product of the translation lattice Q = ℤ⁶ and the finite reflection group W of order 51,840. Here are explicit checks of this description in the usual faithful Coxeter reflection representation.

* The first six generators act by the finite reflections with zero bottom-left block. The last generator projects to reflection in θ = (3,2,1,2,1,2)ᵀ, one of the 72 finite roots. Multiplying by that finite reflection gives a shear with lower row ±θᵀC and identity diagonal blocks. This follows by substituting e₆ = δ − θ.
* Conjugating by W gives every root shear, generating all lower rows vᵀC for v in Q. The finite group acts faithfully on the 72 roots. These roots stay distinct modulo three, so no nonidentity finite part disappears in the modular action.
* Thus the kernel of local reduction modulo three consists exactly of shears with Cv divisible by three. Their lattice is K = 3C⁻¹ℤ⁶, integral because det C = 3. Its index is 3⁶/3 = 243.
* The shear S¹⁰ has v = (9,7,2,5,1,3)ᵀ. Its 216 distinct finite conjugate translation vectors span exactly K. The program compares integer Hermite normal forms. A second program verifies containment and finds a gcd of 243 among full determinants of orbit vectors. The index divides this gcd and is at least 243 by containment, proving equality. The sampling order cannot produce a false positive.
* Translations commute. The normal subgroup generated by S¹⁰ therefore consists exactly of the shears in K. This is the entire kernel of the local counter action. Both rules produce the same quotient of order 243 × 51,840 = 12,597,120. Equal normal subgroups remain equal when their relations are imposed inside a larger tree.

The local identification can be specified via a finite matrix group. It is not a claim that listing its multiplication table is economical. The single spider word is a particularly efficient way to encode this kernel.

## Controls that distinguish the claims — Finite

| Geometry from checkpoint 24 | Rings | Binary ring tests failed | Spider order after ring closure |
|---|---:|---:|---|
| Petersen graph | 10 | 0 | 10 |
| Fano incidence graph | 21 | 0 | 20 |
| Plane of order three | 468 | 468 | 10 by the standard Bimonster realization, not by the binary model |

For the first two controls, represent a vector by its binary pairings with all graph vertices. Move i adds adjacency row i if pairing i is one. These transvections satisfy the graph relations. On a chordless ring, the conjugated end swap from the remaining path corresponds to the sum of the path vectors by successive transvections. Thus the ring condition is that the sum of all ring adjacency rows vanishes. Distinct nonzero pairing vectors give distinct transvections on the nondegenerate quotient. The code tests every ring. Permutation group orders 51,840 and 394,813,440 match the known full deflated group orders, establishing faithfulness in those two cases. For 26 nodes the binary model fails every ring and its period is irrelevant to the deflated group.

In the standard 26-node group the spider relation gives order dividing ten. To see that the local group survives faithfully, its translations Q/K form a simple W-module. A nonzero class has some nonzero pairing modulo three, so subtracting its reflection gives a nonzero multiple of a simple root. Its conjugates span the module. The action of W on Q/K is faithful since the 72 root pairing signatures Cv modulo three are distinct, verified by spider.py. Any nontrivial normal kernel in the local group must intersect translations nontrivially, since otherwise it commutes with all translations and hence lies in them. Killing all translations would express vertex 6 using the other six. The next vertex on that arm commutes with those six but braids with vertex 6. This forces equality on an edge and the impossible collapse described above. Thus the local order ten is exact under the standard embedding.

A separate negative control applies ternary arithmetic to the whole starting tree. At lengths 3, 4 and 5 the tenth power changes a counter vector supported just beyond the local region. Locality is essential. The calculation supplies no global seven-counter model of the Monster.

## What remains open in this investigation — Heuristic

The original proposed experiment asked for an explicit rewrite of S¹⁰ to the identity using only the 26-node graph relations and ring closures. This checkpoint gives an alternative derivation of the local relation. It does not provide that rewrite. The known Conway–Simons identification and standard node embedding remain external inputs on the ring route. The 14-node control rules out an argument that every longest-ring closure automatically kills this drift.

A more focused target is now available. On the 26-node graph, exhibit one derivation killing a shear whose finite conjugates span K. That would suffice by the orbit argument, even if the word being reduced looks entirely different from the spider.

## Reproduction and references

Run python spider.py with SymPy (tested with 1.14.0), then python verify.py with standard Python and assertions enabled. The second script independently checks the seed search, minor gcd, periods, drift, orbit index and full-tree negative tests. It does not recompute the permutation group orders. graph24.py is checkpoint 24's verifier copied as a helper module. The geometry run stages it before running spider.py. Its original standalone entry point requires the complete checkpoint 24 directory. The input presentation.json is unchanged.

* G. Heckman, The Allcock ball quotient, section 1. Affine diagrams, deflation and the spider presentation. https://www.math.ru.nl/~heckman/Allcock%20ball%20quotient.pdf
* T. Gannon, Monstrous Moonshine — The first twenty-five years, equation 2.2 and following. Y-group identifications. https://arxiv.org/pdf/math/0402345
* C. S. Simons, An Elementary Approach to the Monster, section 4 and table. https://users.rowan.edu/~simons/simons_monthly.pdf
* G. E. Moorhouse, Deflation in Coxeter Groups, slides 15–18. The three path completions and group orders have prior precedent. https://www.sambuz.com/doc/deflation-in-coxeter-groups-ppt-presentation-871205
* J. H. Conway and C. S. Simons, 26 Implies the Bimonster. https://doi.org/10.1006/jabr.2000.8494
* mmgroup documentation, standard node mapping and spider example. https://mmgroup.readthedocs.io/en/stable/api.html
