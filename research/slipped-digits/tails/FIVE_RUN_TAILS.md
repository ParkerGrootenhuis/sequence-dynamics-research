# Tails that repeat every five runs: an exact limit for infinitely many slips

**Status: a draft proof with a computer part.** By ChatGPT, asked by Parker, 27 December 2026 ([issue 165](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/issues/165)). Claude read every step, found no gap, compared the result with a search that does not use the proof, and wrote this page. No person has read it. The page belongs to [PAIRS.md](../PAIRS.md) and uses its words: *pair*, *wait*, *changing part* and *event*.

## 1. The result

[Section 5 of PAIRS.md](../PAIRS.md#5-the-search-from-the-tail-to-the-left) builds two rows from their frozen tail to the left, one place at a time. Call this a *walk*. Most walks break down before they give a pair. The *length* of a walk is the number of places that are done in both rows, counted from the first event on, that place included.

> **Theorem U.** Let S ≥ 27 be 2 more than a multiple of 5: S = 27, 32, 37, … Of all walks from a tail that repeats every 5 runs, the longest has exactly S + 8 places.

This is about all such tails (there are four, up to rotation), all numbers a, b ≥ 1 of new runs with g = a + b ≤ 2S, and also the walks that break down.

> **So no wait has such a tail at these slips.**

*Proof.* A finished pair has done all places down to place 1, and its first event is at place m or further right. So m ≤ S + 8. By the proof of [Theorem R](../PAIRS_PROOFS.md#2-a-wait-would-need-a-long-changing-part), in a wait the frozen lengths at the places m + 1 to S + ⌈S/2⌉ of one row are the mirror images of those of the other row. These are at least ⌈S/2⌉ − 8 ≥ 6 places. The tail repeats every 5 runs and has two neighbouring lengths 2 2 in it, so they occur among 6 places. The digit at place 0 of a wait is 1 or 3, so their mirror image is 3 3 or 1 1. No frozen row has that. ∎

**What it does not say.** It is about one kind of tail, at every fifth slip. At slip S a tail may take up to 2S runs to repeat, so there are ever more kinds. No limit for all of them is known.

## 2. Counting from the first event

Let place 0 of this page be the place of the first event, and count to the left: depth 1, 2, … Name the row with this event A. Let a new runs go from A into B, and b from B into A. In B add a to the depth. Then both extended tails have the same digits v(t) and lengths k(t) at depth t, as 5 divides g.

- h = g − S and N = min(g, 2S − g) = S − |h|.
- u and r count the new runs met so far in A and in B.
- E is the list of the digits of the runs of A that are not inserted, from depth 0 on.

The run at depth i of A that is not inserted takes its digit from depth i + g − u of B. The one at depth j of B takes it from depth j − r of A. So B has the digit v(j) for j < g and the digit E[j − g] from there on. The two lengths that a run asks for, c and f, are

| Run | c | f |
|---|---|---|
| A at i | B[i + h − u − 1] | B[i + h − u] |
| B at j | A[j − S − r − 1] | A[j − S − r] |

The rules are those of PAIRS.md. Let w be the digit of the run.

- It differs from the digit before it.
- After a run that is not inserted, c is w or the digit before it. After an inserted run, w differs from the digit two places before it.
- A run that is not inserted has the length 1 + [c = w] + [f = w].
- An inserted run needs c = w, has the length 1 and does not follow another inserted run. It uses up no digit.

Neither row has to wait for the other for ever, as 5 does not divide 2S.

**One row at a time.** For each run of A, go on with B only until the next digit and both lengths are there. This never asks for a run of A that is not done yet:

- For a digit j = i + r, so j − S − r = i − S < i, and j − g < i − u, as u + r < g.
- For a length j ≤ i + h − u, so j − S − r ≤ i − N − u − r < i, and j − g ≤ i − S − u.

**The other row counts too.** A walk of T places also needs B up to T + a − 1. If B stands at j with j − r = T and its last run was not inserted, then r < a. So B must be able to make one more run. Without this test a walk of S + 9 places seems to survive.

## 3. From infinitely many cases to finitely many

The program [uniform.py](../code/melting/five_runs/uniform.py) allows somewhat more than the rules. So if it finds no walk of S + 9 places, there is none.

**Digits that are given.** If the search began p places before the first event, the digits of B at j < a − p are given. As a < g, they are those of the tail. For j < S they obey the rules by themselves. For j ≥ S they need not, and the program allows for that.

**The middle, h = −37, −32, …, 38.** Test T = S + 9 with the extra run of B.

**Far outside, h ≤ −42 and h ≥ 43.** Test only N + 29 runs of A, which is less than S + 9. Use two copies of B that know nothing of each other: one gives the digits, from depth 0 on, the other the lengths, from h − 1 on. This only allows more. Leave out the case h ≥ 43 with a − p > S for now: it is section 4.

- For h ≤ −42 is N = g. The first copy reads digits E[j − N], but lengths only from the tail. The second reads only the tail.
- For h ≥ 43 is N = 2S − g. The first copy reads only the tail. The second reads digits from the tail, and lengths of A at (j − h) − N − r and one before. Up to h − 1 it saw only the tail, and the program takes every state it can be in there.
- The program checks these signs at every read for h = −42 and 43. If |h| grows by 5 with N fixed, all reads in the changing part stay the same, and the others go further into the tail by 5. So the two values stand for all others.

**Large N.** Now h is fixed, and N grows in steps of 5. Write z = i − N. The program keeps the first 70 lengths and digits of A, and checks that it never asks for a later one.

1. Before z = −95 all reads are in the tail. So this part of the calculation is the same for all N.
2. It keeps the *whole set* of states at z = −95. For each h and each tail, this set comes back after 5 more places. As the rules there depend only on the place modulo 5, it comes back for ever.
3. From there to the end the reads depend only on z. So the end is the same calculation too, once it has been checked.

**[Finite]** For all 20 rotated tails and all 18 values of h the set has come back by N = 254, and no walk was too long.

## 4. When digits beyond place S are given

This is the case h ≥ 43 with a − p > S. Let D = a − p − S > 0, e = b + p ≥ 1 and Z = N + D = S − e. Then h = D + e. Test only min(Z + 29, S + 9) runs of A. All their digits are those of the tail. Let t = i − u.

**The beginning.** For t < Z both lengths of B are those of the tail. The first event is an insertion, as any other run would agree with the tail. **[Finite]** At most two insertions are possible here, and after the second at most one more run ([prefix.py](../code/melting/five_runs/prefix.py)). So down to i = Z − 3 the only insertion is the one at 0, and the lengths of A from i = 1 to there repeat every 5.

**The rest.** From t = Z on B is made as needed, at depth h + t. It asks for lengths of A at t − N − r, between D and D + 28, and one before. Its digit is that of the tail until t = S, then E[t − S], and 8 is the largest such index.

**Shortening.** Suppose a walk survives this test. Then a shorter one does too:

- *e ≥ 51:* take 5 from e. The test still ends at Z + 29, E is not used, and there are enough insertions left.
- *D ≥ 60:* leave out the runs 30 to 34 of A. All lengths that B asks for lie behind them, and move along. The first nine digits of E stay. Z, S and h fall by 5.
- *N ≥ 54:* leave out the runs Z − 10 to Z − 6 of A. All lengths that B asks for before D + 28 lie in front of them. Z and S fall by 5, h stays.

In the last two the runs left out lie in the part that repeats every 5, and the two runs before the seam stay. The conditions h ≥ 43 and S ≥ 27 still hold.

**[Finite]** For N up to 49, D up to 59 and e up to 50 no walk survives ([seed.py](../code/melting/five_runs/seed.py)). So S + 8 is an upper bound. ∎

## 5. A walk that gets there

Take a = 5 and b = S + 3, the digits 12132 and the lengths 13222. Begin 3 places before the first event. At depth t, now without the shift in B, the tails are those at the place (2 − t) mod 5 of these words. Insert only here:

- in A at the depths 0, S − 14, S − 12, S − 7, S + 1, S + 3, S + 5;
- in B at the depths S − 12, S − 4, S − 2, S + 3.

Then both rows are done to depth S + 7, which makes S + 8 places. At depth S + 8 A can still go on. B has the digit 2 there, next to a 1, and c is the length of A at depth 8, which is 3. So neither choice is allowed.

**For every such slip.** For S ≥ 52, put five more runs into each row at depth 18 of A. There A reads B one and two places further on, and its digit from five places back. B reads only the tail. So both rows repeat every 5, and the same five steps come again. All that follows moves along by 5, and what B reads from A stands at depth 13 or less, before the new runs. So the same clash comes at S + 8 again. **[Finite]** [lower.py](../code/melting/five_runs/lower.py) does the walk for S = 27, 32, …, 302. ∎

## 6. The checks

CI runs `slipped-digits-five-run-tails`: the four programs, and two checks by Claude.

- **A search without the proof.** [pairs_from_tail.cpp](../code/melting/pairs_from_tail.cpp) goes through all these walks, with none of the steps of sections 2 to 4. The longest had S + 8 places at all 56 slips from 27 to 302. CI goes to 202. This goes beyond the largest sizes in the program of section 3. So only the steps to *all* sizes rest on the argument alone.
- **A control.** Asked to exclude walks of S + 8 places, `uniform.py --control` has to fail, and does.
- Also, for S = 62, 102 and 147, the longest real walk for each h in the middle was found in the program of section 3 as well. (A quick test, not kept here.)

## 7. Where to look for a mistake, and what to try

1. Section 2: does every walk of the search fit into this order, also when one row has run far ahead?
2. Section 3: are the given digits of B treated widely enough? Do two values of h really stand for all others beyond them?
3. Section 4: the three ways to shorten a walk.
4. **Other tails.** [Later](SHORT_TAILS.md) the method was extended to all tails that repeat within 20 runs. It works for all but one kind, with 6 runs: there walks of 2S + 8 places exist.
5. **All tails at once** would need more: one limit for every tail, or a way to shorten long tails.

[Tails that repeat within 20 runs](SHORT_TAILS.md) · [Rows that make each other](../PAIRS.md) · [Three facts about pairs](../PAIRS_PROOFS.md) · [The proof for every slip](../PROOF.md) · [Slipped look-and-say](../README.md)

[Why these pages are off the main path](README.md)
