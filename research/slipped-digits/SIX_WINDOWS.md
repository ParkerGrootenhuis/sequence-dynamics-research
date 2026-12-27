# Six quiet windows make a run frozen

**Status: draft proof, computer-assisted.** Found by ChatGPT, asked by Parker, 27 December 2026 ([issue 151](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/issues/151)). Claude checked every step by hand, found no gap, confirmed the finite part in another way and wrote this page. No person has read it. The page continues [TWO_PHASES.md](TWO_PHASES.md) and uses its words.

## 1. What is claimed

By Theorem M, a slow endless wait that repeats is a pair of rows A and B that make each other. Each has an active part and then an endless frozen tail. Let g ≤ 2S be the number of insertions in the two steps together.

> **Bound.** In both rows the active part has at most (21S² + 35S − 44)/2 runs.

This is about an eighth of the earlier bound, 6S(14S + 27). For S = 35 it is 13,453 in place of 108,570.

**Not claimed:** that there is no such pair, or a bound that grows only like S. Both are open.

**The idea.** The digits that one sees in a few linked places without insertions already decide the length of a run. They are the same before and after the step. So the length is the same too, and the run is frozen. Unlike the mirror in [FEW_INSERTIONS.md](FEW_INSERTIONS.md), this works at every place of the rows.

## 2. Windows

The text of a row behind its first digit is c₁ v₁ c₂ v₂ …, where v_i is the digit at place i and c_i the length at place S + i. Its groups of equal symbols are the runs 1, 2, … of the other row. A count alone in its group is an insertion. For a text T let W_T(n) be the symbol of group n, L_T(n) its length, and q the number of lone counts up to it. Let e(n) be 0 if group n starts at a count and 1 if it starts at a digit.

A **window** with the centre n is the groups n − 4 to n + 8 of a text. It is *quiet* if there is no lone count among them. So q is the same in all of it. For the groups i of a quiet window:

1. L_T(i) = 2 + e(i + 1) − e(i). (A group of length 2 keeps the kind. One of length 3 starts and ends at a count, one of length 1 is a digit alone.)
2. Group i contains the digit v_{i−q}, and the count c_{i−q} is in group i − e(i). Now c_{i−q} is the length at place S + i − q of the same row, and so the length of a group of the *other* text U:

> L_U(i + S − q) = W_T(i − e(i)).

So we go on in the other text, to the window with the centre n + S − q. There the same two rules hold, and so on.

> **Lemma 28.** Let six windows, each linked to the next one like this, all be quiet. Then the symbols in the first five decide the length of the middle group of the first window.

*Proof, by computer.* Suppose two different middle lengths go with the same symbols. Go through the 13 columns from left to right. All one has to remember between two columns is the kind of the next group in each window, for both solutions, and the last symbol in each window. That is 4⁶ · 3⁵ states. Keep those that can be reached by the rules 1 and 2 and with different symbols next to each other. After the last column none is left. ∎

At the left edge rule 2 is only used from the second column on, as it may ask for the symbol before. The lemma is about all symbols that fulfil these rules, so nothing about S, the round or the start of the rows is used.

**[Finite]** Nothing smaller will do. Eight places on the right are needed, whatever one takes on the left (up to 14). With five windows or fewer, even 14 places on each side do not decide the length.

## 3. When a run is frozen

Take places where neither text has an insertion, a *gap*. Let a be the number of lone counts so far in the text of A, and b in that of B. Put D = a + b and H = 2S − D. As D ≤ g ≤ 2S, H ≥ 0.

Take run n of the row A. It is group n of the text of B. In the next step its digit is in group n + a of the text of A. The run is frozen if these two groups have the same length and group n + a + 1 is not a lone count.

Start one chain of windows at group n in the text of B and another at group n + a in that of A. The next centres, less n, are for j = 0, 1, 2:

| Window | First chain | Second chain |
|---|---|---|
| 2j + 1 | jH | jH + a |
| 2j + 2 | jH + S − b | jH + S |

In each line the two windows are in different texts, and the first text's group i has the same symbol as the second text's group i + a (or i + b): this group contains the digit at place i, and that digit is the symbol of group i. **So if all twelve windows are in the gap, both chains see the same symbols.** By Lemma 28 the two lengths are the same, and the run is frozen. For a run of the row B exchange A and B.

The centres spread over

> R = 2H + max(S, a) − min(0, S − b) = 5S − 2D + max(0, a − S, b − S)

places, as a and b cannot both be more than S. So a gap of l places gives at least l − R − 12 neighbouring frozen runs, in either row.

## 4. Proof of the bound

*A gap that ends.* Let l be its length and let a lone count follow at place y + 1, say in the text of A. It is inserted behind the run y − a of A. So this run is not frozen, and the tail of A begins later. The frozen runs n of A that we found have n + a + 8 ≤ y. So they are in the active part, and by Lemma 25 there are at most 2S + 2 of them. As a and b are at least 1,

> l ≤ R + 12 + 2S + 2 ≤ 7S + 14 − 2D + max(0, D − S − 1).

*All of them.* Group 1 is a lone count in both texts, so after it D = 2. At each later place with a lone count D grows, and before the last one it is at most g − 1. So each value of D from 2 to g − 1 belongs to at most one gap, perhaps an empty one. The last lone count is at a place M with

> M ≤ 1 + Σ_{D=2}^{g−1} (7S + 15 − 2D + max(0, D − S − 1)).

*Behind the last one* the gap has no end. There all windows fit as soon as n ≥ M + 5 + max(0, g − S − 1). From there on both rows are frozen. Each term of the sum is positive, so the bound is largest for g = 2S, and then it is (21S² + 35S − 44)/2. ∎

The margin A = 6S + 12 of Theorem E is no longer needed here, nor is the count over five steps. Lemma 25 still is.

**Where the square comes from.** There can be about 2S gaps, and each may be about 5S places long or more before the windows fit. An insertion can shift the two chains against each other for about S places. If one could follow a run across an insertion, the bound might grow like S only. That is the missing step on this way. [Section 5](#5-when-the-chains-get-out-of-step) does the first part of it.

## 5. When the chains get out of step

ChatGPT went on with this, and Claude checked it (27 December 2026). It does not make the bound smaller. It says how far this method goes.

If an insertion stands between the windows of the two chains, they no longer see the same symbols. Number the pairs of windows by *stages*. Stage 0 is the first one in section 3, and the chains can also be followed back, to the stages −1, −2, …, as long as the places are beyond S. At stage t let the second chain see at its place i what the first one sees at i + d_t. So d_0 = 0. If the windows are at x and y at one stage, then at the next the second one is at x + S + d, in the same text as x was, and

> d_{t+1} = d_t − (the number of lone counts in the groups x + 1 to x + S + d_t).

So d never grows from one stage to the next. Call this loss a *drop*.

> **Lemma 29.** Let the 8 places on each side of the centres be quiet in both chains at all stages from −8 to 6, and let d_{−8} − d_5 ≤ 2. Then the run is frozen.

*Proof, by computer.* There are 105 ways to put at most two drops between these stages. For each, a solver finds that the rules 1 and 2 of section 2 do not allow two different lengths at stage 0. The group behind the second one is in its window, so it is not a lone count. ∎

*ChatGPT's own proof* needs 48 places on each side and no solver. If there is no drop from stage 0 to 4, Lemma 28 is enough. If there is none from −4 to 0, the symbols at the stages −4 to 0 decide the lengths, as long as stage 1 is quiet too (A). Otherwise there is one drop before stage 0 and one after it. Then the lengths agree at the first stage with d = 0 (B). From there the agreement goes on to stage 0, by hand (C). The finite parts of A and B are two small graphs.

**With three drops it is false.** ChatGPT found a pattern with a period of 8 places, with one drop at each of the steps from stage −1 to 2, and as many quiet stages before and after as one likes. At stage 0 the lengths are 21232123 and 23212321. It is not a row, only a pattern that fulfils the rules inside the windows. So more quiet windows alone cannot settle this. A proof has to use what happens at the insertions.

**[Finite]** Three drops can be put between the stages −8 and 5 in 455 ways. For 11 of them the lengths can differ. If all stages from −14 to 12 are quiet, with no more drops, 3 are left, all with the drops close to stage 0: at the steps that begin at −2, −1, 0, at −1, −1, 0, and at −1, 0, 1.

**Why the bound stays.** One lone count can cause a drop for up to S runs at each stage. So the number of runs with three or more drops is again only bounded by a multiple of S².
## 6. Also in the issue

These are ChatGPT's too. The proofs are in the issue. Claude read them and found no gap.

- **A better cutting argument.** For any cap G ≥ 2 on the insertions, let S be the *smallest* slip above G for which some candidate reaches 3S. Then S < 2(G + 2) + G + (G + 1)(17G + 24). This grows like G², as the period cut out is at most 3G. For the caps done so far the number in [FEW_INSERTIONS.md](FEW_INSERTIONS.md) is smaller (787 against 1,468 for G = 8, and 1,947 against 3,004 for G = 12), so Theorem P stays as it is.
- **Cheap or regular, for the first three rounds together.** Round k is the places (k − 1)S + 1 to kS. If a candidate reaches 3S, then one of the first three rounds has at least S/60 insertions, or at least S/2 − 7 places of round 2 are made of groups of three with a simple description. This is not a statement about each single round.
- **What cannot work.** There are endless patterns without insertions that fulfil the rules of one or two rounds, and still have periods as long as one likes or no order at all. They do not fulfil the conditions at place 0. So a proof has to use more rounds or place 0.

## 7. The checks

CI runs the first three as `slipped-digits-six-windows`. The output is in [data/six_windows.txt](data/six_windows.txt).

- [six_windows.cpp](code/melting/six_windows.cpp), by Claude: Lemma 28 as in the proof above, and that nothing smaller will do.
- [six_windows_certificate.py](code/melting/six_windows_certificate.py), by ChatGPT: the lemma again, as a list of clauses with a proof that they contradict each other, and a small program that checks this proof. It needs no solver.
- [six_windows_rows.py](code/melting/six_windows_rows.py), by Claude. **[Empirical]** Section 3 on real rows that make each other, for S = 5, 9, …, 61 ([section 4 of REPEATING_WAITS.md](REPEATING_WAITS.md)). They lack only the equal lengths at the places 1 to S, which are not used here. Whenever all twelve windows are quiet, the run is frozen. This tests section 3 and not the size of the bound, as these rows have only 5 active runs each. It also cuts a period out of all three rounds of two candidates, for S = 72 and 96, at 74 places. The rest stays the same each time.

For section 5, with the output in [data/two_drops.txt](data/two_drops.txt):

- [two_drops.py](code/melting/two_drops.py) and [three_drops.py](code/melting/three_drops.py), by ChatGPT: the graphs for A and B, and the pattern with three drops. CI runs them as `slipped-digits-two-drops`.
- [two_drops_sat.py](code/melting/two_drops_sat.py), by Claude: Lemma 29 as a whole, and the count for three drops. It also shows that 7 places on each side are not enough and that all 105 kinds of strip exist. It needs the package python-sat, so it is the manual check `slipped-digits-two-drops-sat`.

Claude also ran the other scripts of the issue and got the numbers given there.

## 8. Where to look for a mistake

1. Rule 2 in section 2: is it the count c_{i−q}, and does it stand at place S + i − q?
2. Section 3: do both chains see the same symbols also when a or b is more than S?
3. Section 4: are the frozen runs really in the active part of the row whose text has the next lone count?
4. Lemma 25 in [TWO_PHASES.md](TWO_PHASES.md), on which the bound rests.
5. Section 5: is d_{t+1} right also when a window moves to the left?

[A repeating wait flips between two rows](TWO_PHASES.md) · [A repeating wait needs more than a few insertions](FEW_INSERTIONS.md) · [Slipped look-and-say](README.md)
