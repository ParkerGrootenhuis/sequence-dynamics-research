# Checkpoint 25 — What remains when two descriptions agree?

[Project and reproduction instructions](README.md) · [Source](code/checkpoint25/) · Run `bash code/reproduce.sh geometry` from the project folder.

Section labels follow the [repository conventions](../../CONVENTIONS.md). **Theorem** applies to deductions under the stated hypotheses, **Finite** to exact computations, **Empirical** to sample checks and **Heuristic** to design choices or interpretations. Paths below refer to the prepared run directory.

18 December 2026 · Follows the graph route of checkpoint 24

## The result in plain language — Theorem, Finite

The last step of checkpoint 24 asked us to search the Bimonster for even-length instructions that leave the original center unchanged. This time we can write down a small set of instructions directly from the graph. They generate one whole Monster, using the established Bimonster and Y-group results specified below.

Imagine two people starting with the same object. Each makes the same number of moves. They show you identical results. Follow the first person's route and then retrace the second person's route. The object returns to its starting state, but the rest of the system may have changed. **Keep that difference.** Repeating and combining such differences is the extraction rule.

Returning to the start and taking an even number of steps both happen automatically. There is no search through the enormous group. In fact, the shortest version just compares single moves. A longer version shows how the same differences arise on the very rings that completed the graph.

There is a limit to this unification. Checkpoint 24 equated descriptions of a move. Here we retain the difference between histories that agree on one object. If we equated the histories themselves, we would erase the information we need. The choice to compare at the same depth is also substantive. We have a common operation and a new use for its output. We still lack a single rule that forces every step from the initial seed.

## 1. Exact statement — Theorem

Use the 26 involutions of the Conway–Simons presentation from checkpoint 24. Write a vertex name for its involution. Choose any vertex r, for example the center 0 of the original three arms. Let S consist of all other vertices not joined to r. Output the words xy for edges within S. Reversing an edge just gives the inverse word.

**Claim under the standard group identifications in section 4.** These 36 words generate exactly one Monster inside the Bimonster. They give the same subgroup as all equal-length history comparisons at r. Every one of the 36 words or its inverse is also a product of two comparisons on a single original ring, at depths six and seven. All 26 choices of r work. This gives equivalent copies, with no preferred vertex needed for the isomorphism type. Combining the outputs from different roots is not the rule.

## 2. Why comparing histories works — Theorem

The operation on a current object t is to wrap it with a letter x, giving x t x. This is the palindrome operation of checkpoint 24. A word p acts by p t p⁻¹, with the rightmost move first. If p and q give the same result on r, then q⁻¹p fixes r by conjugation, equivalently it commutes with r. Equal lengths make q⁻¹p even. Conversely split any even word commuting with r into two halves, writing it as q⁻¹p. The two histories then agree on r. This proves equality for unrestricted depths without assuming a bound.

In the Bimonster B = (M × M) ⋊ ⟨swap⟩, the even words form M × M. Word parity is well defined by the even relators and nontrivial, and each simple nonabelian factor maps trivially to a group of order two. Every odd involution is a conjugate of the swap, so take coordinates with r the swap. A pair commutes with r exactly when its entries agree. This leaves the diagonal pairs (m,m), a single copy of M. In particular we extract a diagonal copy, without deciding which of the two interchanged factors to favor.

**Control.** Allow unequal lengths and compare any returning word with the empty word. The result now includes r itself and gives the full centralizer M × C₂. This explains precisely what the same-depth convention removes.

**Depth one.** For x in S we have x r x = r. Comparing x with y in S gives yx. All pairs can be obtained from the edges alone because S is connected and intermediate letters in a path product cancel in pairs. Section 4 proves that even this depth suffices. These histories are stationary on the observed object. The next experiment asks whether the long rings supply genuinely moving examples too.

## 3. A ring calculation that can be checked by hand — Theorem

Number the vertices of a ring through r in cyclic order from 0 to 11, locally, with r at 0. In this section sᵢ is the swap of positions i and i+1 modulo 12. The chain of the first 11 swaps presents the symmetric group on 12 positions. Checkpoint 24's closing relation identifies the last swap with the interchange of the ends. Thus any identity in this model holds in the ring subgroup, even without assuming that subgroup acts faithfully.

Observe the two positions interchanged by r, initially {0,1}. Wrapping by a swap changes the two labels accordingly. Here are the indices in chronological order.

| Route | Six moves | Final ordered images of 0 and 1 |
|---|---|---|
| P | 1, 2, 3, 4, 5, 6 | 0, 7 |
| Q | 11, 0, 10, 9, 8, 7 | 7, 0 |

Every step changes the observed pair. The final swaps agree because order within a pair is invisible. The difference g = Q⁻¹P interchanges 0 and 1 and rotates the other ten positions, sending 2 to 11, 3 to 2, through 11 to 10.

For j from 3 through 10, first apply x = sⱼ to both routes. This one shared step leaves r unchanged. The difference of the two seven-step histories is h = x g x. Now

    g h⁻¹ = (g x g⁻¹) x = s_{j−1} sⱼ.

This recovers the eight edges along the nine internal vertices of the ring away from r and its two neighbors. Over the 216 rings through each r these cover exactly the 36 edges in S. The shared preliminary step matters to this proof. We have not shown that the moving six-step comparisons alone suffice. Neither route requires solving an arbitrary word equality in the Bimonster.

## 4. Why the subgroup cannot be smaller — Theorem

This part uses published mathematics. Abstractly knowing the name of the ambient group alone would not justify the short generating set. We use the standard 26-node realization with its embedded Y₅₅₅ satisfying the spider relation, and the Y₄₄₃ identification. Here Y denotes the Coxeter generators with the additional spider relation, not the bare tree group. The external inputs are listed below. The programs check labels and local identities, not those theorems.

Start with the standard tree centered at 0 with arms 1–5, 6–10, 11–15. Use r = 15, the tip of the third arm. Keep the first four, four and three vertices respectively, plus the center. These 12 vertices lie in S. The spider relation uses only the center and the first two vertices on each arm. In these labels it is

    (0 1 2 0 6 7 0 11 12)^10 = identity

where juxtaposition means word multiplication. Thus the subgroup on the retained tree is an image of Y₄₄₃ ≅ M × C₂. Its even part is an image of M, because parity is nontrivial on the generators and M has no quotient of order two. The eleven edge products generate this even part by path cancellation.

The image of M is nontrivial. Otherwise all retained vertices represent the same involution. In the connected triangle-free diagram, if two adjacent generators agree, each further neighbor of one commutes with the other and has product of order dividing three with the first. The product then has order dividing both two and three, so the neighbor agrees as well. Propagation collapses the whole group to at most two elements, contradicting the Bimonster theorem. Simplicity now makes the image a copy of M. It lies inside the diagonal Monster from section 2. Since both are finite of the same order, they coincide.

The coordinate check uses points Pᵢ and lines Lⱼ with i+j modulo 13 in {0,1,3,9} for incidence. The original seed matches the published node table. Shifting point and line indices by opposite amounts and optionally exchanging point and line types moves tip 15 to any chosen root. These graph automorphisms preserve all the ring relations and therefore transport the proof. The certificate includes each permutation.

For root 0, one sufficient list of eleven words is

    (3,21) (3,22) (5,16) (12,19) (12,23) (14,15)
    (14,20) (15,18) (15,21) (16,20) (18,23)

Each pair denotes two graph generators multiplied together. This selection uses the known tree. The uniform rule can simply take all edges of S. No minimality is claimed.

## 5. Reproduction and limits — Finite

Run python extract.py and then python verify.py with Python 3.10 or later and assertions enabled. The geometry run supplies presentation.json from checkpoint 24. The first program independently traverses the rings at each root, finds the second route, computes shifts and writes certificate.json. Coordinates 0–12 denote points and 13–25 denote lines. Each witness gives a graph edge, an ordered ring and the local index of the preliminary move. The second program directly acts on each position and checks 936 witnesses including the 286 selected tree edges across roots. These counts include repeated use of rings. There are 468 distinct rings globally.

This is a construction by words in a known presented group. It does not enumerate the Monster, compute its matrices, establish a new presentation on the eleven words alone, or derive the Bimonster theorem. The one-step saturation result depends on the standard Y embedding and identification. The arbitrary-depth argument requires only the Bimonster presentation and wreath product. The 21-generator connection with the affine plane is already in the literature. No priority claim is made.

A sharper next test is to forbid stationary moves throughout and use only the two six-step routes on every oriented ring through one root. Determine whether their differences alone generate the same subgroup. The present seven-step proof gives a benchmark for that stricter experiment.

## Sources and dependencies

* Conway and Simons, 26 Implies the Bimonster, Journal of Algebra 235 (2001), 805–814. https://doi.org/10.1006/jabr.2000.8494
* Simons, An Elementary Approach to the Monster, section 4, for the ring presentation and wreath product. https://users.rowan.edu/~simons/simons_monthly.pdf
* Gannon, Monstrous Moonshine — The first twenty-five years, section 1, for the Y-group identifications and the prior 21-involution connection. https://arxiv.org/pdf/math/0402345
* The mmgroup API reference, sections on extending Y555 to the projective plane and checking the spider relation, for the explicit standard generator convention and a reproducible external spider check. https://mmgroup.readthedocs.io/en/stable/api.html

The mmgroup example was consulted as documentation. It was not executed in this run.
