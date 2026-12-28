# Rows that make each other: nine pairs, and a guess

**Status: a search, one small proof and a guess.** By Claude, asked by Parker, 27 December 2026. ChatGPT then [read it and the programs](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/pull/164), found a mistake in the check script, which did not touch the results, and proved [three more facts](PAIRS_PROOFS.md). It found no gap here. No person has read it. The page is about the one open step of [the proof for every slip](PROOF.md), and uses its words.

## 1. Why these rows matter

The open step asks for two rows A and B that begin at place 0, with these properties: A becomes B in one step and B becomes A, both steps put a new run right behind place 0, and from some place on both rows are frozen for ever. Call this a *pair*. A pair is a *wait* if also the lengths at the places 1 to S are the same in A and in B. **If no slip has a wait, every slip has its recurrence.**

So a pair that is not a wait does no harm. But pairs are easier to find, and one can see how they are built.

The *changing part* of a pair is the shortest beginning after which both rows only repeat their frozen tail. Its length m does not count place 0.

## 2. What was found

**[Finite]** For S = 1 to 28 these are all pairs, with any tail. **[Finite]** Up to S = 100 they are all pairs with a short tail: one that repeats every 45 runs or fewer for S = 29 to 45, every 36 or fewer for S = 46 to 60, and every 21 or fewer for S = 61 to 100.

| Digit at place 0 | Slips | Tail repeats every | New runs in the two steps | Changing part | Places 1 to S where the lengths differ |
|---|---|---|---|---|---|
| 3 | 5, 9, 13, … | 4 | 2 + 2 | 4 | 2, 6, 10, … |
| 3 | 7, 12, 17, … | 5 | 2 + 3 | 7 | 3, 7, 11, … |
| 2 | 17, 22, 27, … | 5 | 4 + 6 | 16 | 8, 11, 14, … |
| 1 | 22, 31, 40, … | 9 | 4 + 5 | 15 | 13, 21, 29, … |
| 3 | 22, 31, 40, … | 9 | 4 + 5 | 18 | 12, 20, 28, … |
| 3 | 7 only | 5 | 2 + 3 | **8** | 2 |
| 3 | 17 only | 5 | 4 + 6 | **21** | 8 |
| 3 | 17 only | 5 | 4 + 6 | **24** | 10 |
| 3 | 17 only | 5 | 4 + 6 | **25** | 9 |

So there are five families and four single pairs. None is a wait. The rows are in [data/pairs.txt](data/pairs.txt). The first and simplest pair, for S = 5, 9, 13, … (the small number is the length, the tail stands in brackets, place 0 is left out):

> A: 1¹ 2¹ 3¹ (1¹ 2³ 1² 3²) and B: 2¹ 1¹ 2² 1¹ (3² 1¹ 2³ 1²)

**The single pair for S = 7 as a picture:**

![Five rows of coloured boxes, in turn A, B, A, B, A. A bit of frozen ice stands on the left of the first row. In each step two or three new runs appear in the changing part and push the frozen tail to the right. Below, the sizes of the first eight boxes in A and B are compared: six match and two do not.](media/pair_flips.svg)

*The first run is the one at place 0. The row goes on like this for ever. It is not a wait, as two sizes differ. So frozen runs in front of it (the ice) begin to melt: see [the picture of that](MELTING.md#what-starts-the-melting). ([Program](code/melting/pair_pictures.py))*

In all of them the lengths differ for the first time at place 2, 3 or 4. That may only be so because there are so few.

## 3. Why the families repeat, and why they are never waits

> **Lemma 30.** Let two rows be a pair for S, with a changing part of m ≤ S runs and a tail that repeats every n runs. Then the same two rows, but for the length at place 0, are a pair for every slip S′ ≥ m that differs from S by a multiple of n.

*Proof.* What becomes of a run i ≥ 1, and what is inserted behind the runs i ≥ 0, depends on the digits, which are the same for both slips, and on lengths at the places S + 1 and beyond. (Only the length of run 0 also asks for place S.) As m ≤ S, all these places lie in the tail. For S′ in place of S they do too, and as the tail repeats every n runs, the same lengths stand there. So the same runs come out. No other run asks for the length at place 0. The tail stays frozen for the same reason. ∎

**At no other slip.** ChatGPT proved that the converse holds as well ([Theorem Q](PAIRS_PROOFS.md#1-at-which-slips-a-pair-occurs)). A pair with m ≤ S occurs *only* at these slips, if for n one takes the period of the lengths in the tail. **A pair with m > S occurs at no other slip at all.** So the first slip of each family is forced: the smallest one that is at least m. And the four single pairs are really single.

> **Such a pair is never a wait.** All runs beyond place S are in the tail of A and in that of B, so they are frozen at all times. By [Theorem D](REPEATING_WAITS.md), a draft proof too, no endless wait is like that.

Only the four single pairs have a changing part longer than the slip. So a wait would have to be a single pair too: rows that occur at one slip only.

## 4. The guess

> **Conjecture.** For S > 17 every pair has a changing part of at most S runs.

By section 3 it would follow that there is no wait for S > 17. For S up to 34 there is none [by another search](NO_ENDLESS_WAIT.md). So **the conjecture closes the open step.** It is enough to have it for S ≥ 35.

**Less would do.** ChatGPT proved that a wait needs even m ≥ 3S/2 − O(S / log S) ([Theorem R](PAIRS_PROOFS.md#2-a-wait-would-need-a-long-changing-part)), so for example m ≥ 499 for S = 400. So it would be enough to show m ≤ 1.49 · S for all large slips. Then only finitely many slips would be left. For S ≤ 74 the theorem gives nothing new.

**For it:** it holds for all tails up to S = 28, and for the shorter tails above up to S = 100. **Against it:** there were three exceptions at S = 17 after none from 8 to 16. A similar surprise may come later. The longest tails at S ≥ 29 have not been tried.

**Fewer new runs than allowed.** All pairs make 4, 5, 9 or 10 new runs in the two steps, though up to 2S − 1 would be allowed. (2S itself is [impossible](PAIRS_PROOFS.md#3-fewer-than-2s-new-runs), by ChatGPT.) A wait needs [more than 12 for the digit 1 and more than 8 for the digit 3](FEW_INSERTIONS.md). So this would do as well:

> If for S ≥ 35 every pair makes at most G new runs in the two steps, for one fixed G, then a finite check is left for all slips together, by the [cutting argument](SIX_WINDOWS.md#6-also-in-the-issue). It may be a large one.

**[Empirical]** In the search below a pair must use up all its new runs before place 0. With tails of up to 14 runs many starts are far from that: for S = 70, a start with 114 new runs never got below 82 left, and no start used more than 35. But with *all* tails the most that was used is 16 for S = 17, 30 for S = 22 and 22 for S = 25. So a fixed G may not exist. (Quick tests; their program is not kept here.)

## 5. The search: from the tail to the left

Read from place 0, a pair has a huge number of beginnings: 22 billion for S = 17 and the digit 3 alone. From the other end nearly everything is forced.

**The tail.** Let the two steps make a and b new runs. The tail of A moves by a places and then by b, and is the same again. So it repeats every n runs, where n divides g = a + b. It is a frozen circle of n runs for the slip S. In two steps its left end gains g runs, and by Lemma 4 of [PROOF.md](PROOF.md) g ≤ 2S. So for each S there are finitely many choices of a tail, a and b. The order of A and B does not matter, so let a ≤ b.

**One place further left.** Let row Y be made from row X, and let everything to the right of place i be known. Let j = i − d, where d is the number of new runs that X still has to make up to here. The run at place i of Y is either run j of X, or was inserted behind it.

- *Its digit w is known.* The run at place i of Y has its own image in X, further right, with the same digit.
- Let c be the length of X at place j + S + 1.
- *If it is run j:* then c is w or the digit at place i + 1 of Y (unless a run was inserted there). Its length follows from rule (1), and the digit of run j in X is now known to be w.
- *If it was inserted:* then w = c, and the length is 1. From here on d is smaller by 1.

So there is a choice only where c = w and the place to the right was not inserted. The walk ends well if d becomes 0 for both rows at the same place, which is place 1. It ends badly if a rule is broken.

**Is every length known in time?** One row may run ahead of the other. If neither can go on, each waits for a length of the other. That needs a + b = 2S. Then this one length is guessed and compared later. (By Theorem T there is no such pair, but the search does not use that.)

**Nothing is left out.** Let the *first event*, seen from the right, be a new run in one of the rows, or a run that differs from the tail. There is one: at place 1 there is a new run at the latest. We may move both rows by whole periods of the tail, so it is enough to look at walks whose first event is within the first n places. No walk was cut off for its length; the program would stop with an error.

The number of tails grows by about 1.6 for each slip, and the time doubles: about four minutes for S = 28, on 16 cores. For S = 35 that would be some hours. So the open step can now be decided for single slips beyond 34. That is not a proof for every slip.

## 6. The checks

| Program | What it does |
|---|---|
| [pairs_from_tail.cpp](code/melting/pairs_from_tail.cpp) | The search of section 5 |
| [pairs_forward.cpp](code/melting/pairs_forward.cpp) | The search from place 0, all beginnings, with no assumption about a tail. Faster than [the first one](REPEATING_WAITS.md#4-such-rows-do-exist-without-the-waiting) |
| [pairs_check.py](code/melting/pairs_check.py) | Writes out the text of every pair at every slip and does both steps on it. Tries each pair at the slips 1 to 120. Compares the two searches |

- The two searches give the same pairs for S = 1 to 13. Earlier versions of both also agreed for S = 14 to 17.
- A few beginnings stay open in the forward search, as the text asks for something not yet known: 1 for S = 2, 8 for S = 11, 1 each for S = 13 and 14. They do not lead to a pair, as the search from the tail is complete there. Rows without a frozen tail are not excluded.
- ChatGPT ran the search again for S = 1 to 20 and 28 with all tails, and for S up to 100 with short ones, and got the same.
- CI runs `slipped-digits-pairs`: all tails to S = 18, short tails to S = 40, forwards to S = 12, and the programs of [PAIRS_PROOFS.md](PAIRS_PROOFS.md). The whole range is the manual check `slipped-digits-pairs-all`, about 13 minutes on 16 cores.

## 7. Where to look for a mistake, and what to try

1. Section 5: is the digit w always known, also when a or b is more than S? Are there really no more than the two cases?
2. Section 5: is it enough to let the rows leave the tail within its first n places?
3. Lemma 30: does no run but run 0 ask for the length at place S? And does nothing ask for the length at place 0?
4. **To break the conjecture:** a pair for S > 17 with a changing part longer than S. Look at the longest tails for S ≥ 29, or at S > 100. By Theorem Q each such pair occurs at one slip only, so it cannot be found by looking at other slips.
5. **To prove it:** once the changing part is longer than S, the walk reads lengths that it made itself, and no longer only the tail. Why does it nearly always break then? For tails that repeat every 5 runs, at S = 27, 32, 37, …, [there is an answer](tails/FIVE_RUN_TAILS.md): every walk breaks after S + 8 places at the latest. For nearly all tails that repeat within 20 runs [there is a similar limit](tails/SHORT_TAILS.md).

[Three facts about pairs, with proofs](PAIRS_PROOFS.md) · [Tails that repeat every five runs](tails/FIVE_RUN_TAILS.md) · [within 20 runs](tails/SHORT_TAILS.md) · [The proof for every slip](PROOF.md) · [What is left of the slow waits](REPEATING_WAITS.md) · [Slipped look-and-say](README.md)