# Conway's cosmological theorem on a circle

**Status: draft proof, not independently reviewed.** The argument was proposed by ChatGPT in [issue 51](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/issues/51) and checked, corrected and completed by Claude. It is a corollary of the known theorem on a line. It covers ordinary look-and-say only: S = 0 in [slipped digits](README.md).

## Statement

Write look-and-say around a circle: replace each run by its length and its digit. If the whole circle is one run of m digits d, the next circle is (m, d).

**[Theorem, draft proof]** Every circle except `22` eventually splits into Conway's elements (the 92 common ones and the two with a digit above 3), and the pieces never interact again, including where the circle closes.

- Generation 24 is enough for a circle over 1, 2, 3 that is not a single run and has no four equal neighbours in a row. The start counts as generation 0.
- Generation 28 is enough for any other start.
- So `22`, which maps to itself, is the only circle that does not grow, and every other one grows at Conway's rate 1.303577….

The circle `22` really is an exception: it is the element hydrogen, but closing it joins 2 to 2, so it has no permanent cut. The number 24 cannot be lowered: the circle `1131333222` needs all 24 [Finite].

From the famous start 1 the circle is quick: 1, 11, 21. Read around the circle, 21 is 12, which is Conway's element calcium. So on a circle the sequence from 1 is, from step 2 on, nothing but the descendants of calcium. On a line the start 1 needs 7 steps to become elements. (On average neither is faster: over all 94,176 starts of length 11 covered by the theorem, both need about 8.5 steps [Finite].)

## What is used

T is look-and-say on a line and C on a circle. A **permanent cut** of a word XY is a place where, for every n, the last symbol of Tⁿ(X) differs from the first symbol of Tⁿ(Y), so that Tⁿ(XY) = Tⁿ(X)Tⁿ(Y) for ever. An **atom** is a nonempty word without a permanent cut inside.

**The theorem on a line** (Conway; in the form of Lairez and Storozhenko, *Conway's cosmological theorem and automata theory*, [arXiv:2409.20341](https://arxiv.org/abs/2409.20341), Theorem 5). Let w be a word over 1, 2, 3 and one placeholder for all larger digits, with no four equal symbols in a row. Then for every n ≥ 24, Tⁿ(w) splits into atoms that are among the 94 elements. The bound does not depend on the length of w. That is what makes the proof below possible.

## Proof for 24 generations

Let the circle be over 1, 2, 3 (and the placeholder), not a single run, with at most three equal neighbours in a row. Open it between two runs to get a word w. Its ends differ, so the theorem on a line applies to every power wᵐ. Let v be the circle's 24th generation, and p its length.

**1. A long periodic stretch.** Take a word that contains q copies in a row of an opened circle u. Leave out the first and last copy. The runs of the others are complete, because the ends of u differ, so T writes at least q − 2 copies of T(u) in a row, and T(u) is the next circle, opened somewhere. If that is not between two runs, shift to the nearest place that is, at the cost of one more copy. Such a place always exists: the old run values survive in order, so a circle with two different symbols never becomes a single run. After 24 steps the number of lost copies has a bound that does not depend on m. So for large m, T²⁴(wᵐ) contains as many copies of v in a row as we like, up to rotation.

**2. A block of whole atoms.** T²⁴(wᵐ) splits into elements, which have bounded length. So arbitrarily many atom boundaries lie in the periodic stretch. Label each by its position modulo p and by the atom that follows it. There are finitely many labels, so two boundaries share one. Let B be the word between them. It consists of whole atoms, and B = uᵏ, where u is v opened somewhere and k ≥ 1.

The last atom of B, say z, was followed on the line by the same atom e that B begins with. So z|e is a permanent cut, and since cuts inside B are permanent too, Tⁿ(B) ends as Tⁿ(z) does and begins as Tⁿ(e) does. Hence the ends of Tⁿ(B) differ for every n: **B can be closed into a circle and its closing join is permanent.**

**3. From k turns to one.** Claim: Tⁿ(B) = Tⁿ(u)ᵏ for all n. It holds for n = 0. If it holds for n, then Tⁿ(u) begins and ends as Tⁿ(B) does, so its ends differ, no run crosses from one copy to the next, and it holds for n + 1. So the joins between copies of u inside B, and the closing join of u itself, are all permanent cuts.

**4. A permanent cut never lies inside an atom.** Let B = XY be such a cut, and suppose it falls strictly inside an atom: X = PA′ and Y = A″S, where A = A′A″ is an atom of B and P, S are the atoms before and after it. Claim: for all n,

- Tⁿ(X) = Tⁿ(P)Tⁿ(A′), Tⁿ(Y) = Tⁿ(A″)Tⁿ(S), and Tⁿ(A) = Tⁿ(A′)Tⁿ(A″).

This holds for n = 0. Suppose it holds for n. No run crosses any of the three joins at step n:

- P | A′: Tⁿ(A′) begins as Tⁿ(A) does, and P | A is a permanent cut of B.
- A″ | S: Tⁿ(A″) ends as Tⁿ(A) does, and A | S is a permanent cut of B.
- A′ | A″: Tⁿ(A′) ends as Tⁿ(X) does and Tⁿ(A″) begins as Tⁿ(Y) does, and X | Y is a permanent cut.

So the claim holds for n + 1. (If P or S is empty, its line is not needed.) The third equation then says that A splits, but it is an atom. Contradiction.

**5. Conclusion.** By 3 and 4, u consists of whole atoms, and its closing join is permanent. So the circle v = C²⁴(w) splits into elements, all joins are permanent, and C^{24+n}(w) is Tⁿ(u) closed up, for every n. ∎

## Any other start

- **Two or more runs.** After one step the circle alternates counts and old run values. Four neighbours in a row include two consecutive run values, which differ, so there are never four equal ones. After a second step all counts are 1, 2 or 3, so every larger symbol stands between two counts and is isolated, for ever. Replacing all larger symbols by the placeholder therefore changes no run. The proof above applies from generation 2 and gives generation 26; then the original symbols are put back.
- **One run** of m digits d becomes (m, d). If m ≠ d, there are now two runs, and generation 27 is enough. If m = d, the next circle is (2, d), which is `22` when d = 2, and otherwise has two runs; generation 28 is enough. ∎

These two bounds are probably not sharp; 24 was enough in every test.

## Growth

Let the circle have at least two different symbols, and open it as u above. The lengths from then on are those of Tⁿ(u). By Conway's results every word other than `22` and the empty word contains all 92 common elements in its later generations, and its length grows at Conway's rate. The word u is not `22`, since its ends differ. A single run other than `22` gives two different symbols within two steps. ∎

## Tests

[code/circle_elements.cpp](code/circle_elements.cpp) finds the permanent cuts of a circle exactly, and derives the 94 elements itself. Results are in [data/circle_elements.txt](data/circle_elements.txt).

| Test | Result |
|---|---|
| All 19,301 circles of 2 to 11 symbols in the first case of the theorem | split into elements by generation 24 |
| The circle `1131333222` | needs all 24 |
| 59,913 other circles: digits up to 9, long runs, single runs | split into elements by generation 24 |
| Closing joins, followed for six more steps in every case | never merge |

CI runs a shorter version as `slipped-digits-circle-elements`.

## Not covered

- **S ≥ 1.** Steps 1 to 4 pass a theorem from the line to the circle. For slipped digits there is no such theorem on the line yet, and its statement would have to allow for the other [loops](README.md#loops).
- **Novelty.** One search found no earlier statement for circles. No claim of priority is made.
- **The published theorem** was consulted through an automated summary, not read line by line.

[Back to slipped digits](README.md) · [Research index](../README.md)
