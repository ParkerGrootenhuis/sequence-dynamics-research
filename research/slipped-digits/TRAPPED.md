# Every steady state grows by a factor between 1.2644 and 1.2662

**Status: Theorem, draft proof, computer-assisted.** By Claude, using the pair equations in the form found by [ChatGPT](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/issues/76). Not reviewed by a person. A [first search](README.md#earlier-work) found no earlier work on this rule.

[The limit rule](SLIP_LIMIT.md) for very large slips has at least one steady state, whose growth is computed as 1.26541030380713. That there is only one is now proved, [on its own page](ONE_STATE.md), starting from the result here:

> **[Theorem, draft proof]** At every steady state of the limit rule the growth λ satisfies 1.2644 < λ < 1.2662. The share of the count 3 lies between 0.1203 and 0.1244.

No simulation, no starting word and no mirror symmetry is assumed. In particular λ is not the growth of shuffled counts (1.26749) or of slip 0 (1.30358), 1 (1.21245) or 3 (1.25072). Slip 2 (1.26477) lies in the range.

## Idea

A steady state must reproduce itself exactly, and no pattern can have a negative share. Together these leave very little room. Cut the space of all possible values into boxes and show for each box, except those near the known state, that it contains no steady state.

## Step 1: two numbers and a curve

Let s be the share of 3 among the counts. By [the curve](WHAT_KIND_OF_NUMBER.md#one-equation-short), λ and s fix the shares of all counts and digits, and by the [pair equations](WHAT_KIND_OF_NUMBER.md#pairs-of-neighbours-give-nothing-new) also the shares c₁₁ and c₂₂. A box (s, λ) is excluded if the curve does not meet it, or if one of these numbers has an impossible value there: a negative share, a digit share above 1/2, c₁₁ > p₁ or c₂₂ > p₂. This alone gives 1.2219 < λ < 1.2737.

For growth between 1 and 1.02 some expressions become 0/0. There the same conditions are checked in coordinates that stay finite: s = (λ−1)t for small s, λ−1 = us for large s, and s = 1/2 − (λ−1)r near 1/2.

## Step 2: four counts in a row

Only one more number is needed to fix all shares of pairs of counts: J = c₁₂ − c₂₁, which by stationarity equals c₂₃ − c₃₂ and c₃₁ − c₁₃. For a box (s, λ, J):

1. **Digit triples.** Their shares v solve λv = Mv, where M depends only on the pairs of counts, together with the known shares of digit pairs. An approximate inverse P of this system St gives the exact identity v = P(St v) − (P St − 1)v. It encloses v, with all errors, even though P is only approximate.
2. **Four counts.** Let x ≥ 0 be the 81 shares of words of four counts. The steady-state equation for three counts is linear in x once the digit triples are known. So are the shares of pairs and single counts, stationarity and total 1. If this system has no solution x ≥ 0 for any values in the box, the box is empty.
3. **Certificate.** Linear programming proposes multipliers that combine the equations into a contradiction. The program does not trust them. It recomputes the combination in ball arithmetic with every quantity in its enclosure, and excludes the box only if the contradiction survives the worst case.

Boxes that cannot be excluded are halved until they are small. The rest lie around the known state.

| Boxes down to | Tested | Left | Growth in |
|---|---|---|---|
| 0.001 | 1,100 | 110 | 1.2630 to 1.2670 |
| 0.00006 | 18,650 | 3,842 | 1.2644 to 1.2662 |

## Controls

- The models that track 4, 5 and 6 counts satisfy every equation used here. The program must never exclude them, and does not at any box size tried.
- The combinatorial tables used are checked for the one property the proof relies on: new digit triples do not depend on the two outer counts.

## What would sharpen it

Smaller boxes do not help much: with words of four counts the range cannot shrink below about 1.26449 to 1.26609. Words of five need six more free numbers, too many for boxes in this form. The [ladder](LADDER.md) is another way forward.

## Reproducing

[code/limit_trap.py](code/limit_trap.py), with numpy, scipy and python-flint: `python3 limit_trap.py` (5 s, run by CI as `slipped-digits-trap`) and `python3 limit_trap.py fine` (1 min on two cores, the slow check `slipped-digits-trap-fine`).

[The limit rule](SLIP_LIMIT.md) · [The ladder](LADDER.md) · [What kind of number is it?](WHAT_KIND_OF_NUMBER.md) · [Slipped look-and-say](README.md)
