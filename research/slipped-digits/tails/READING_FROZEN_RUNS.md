# A row that reads only frozen runs

**Status: a conjecture, with draft proofs for two endless kinds of tails.** The proofs are by ChatGPT, asked by Parker, 27 December 2026 ([issue 168](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/issues/168)). Claude read them, found no gap, repeated the computer parts with programs of its own, and wrote this page. No person has read it. The page belongs to [section 3 of SHORT_TAILS.md](SHORT_TAILS.md#3-a-row-that-reads-only-frozen-runs).

## 1. The question

Take a frozen tail with the digits V and the lengths K. Build a row from it to the left, as in [PAIRS.md](../PAIRS.md#5-the-search-from-the-tail-to-the-left), and let everything it reads be frozen. With r insertions so far, the count at run p is c = K[p + S + 1 + r]. The rules are:

- After a run that is not inserted, c has to be V[p] or V[p + 1]. If c = V[p], the run may be inserted. Then r grows by 1.
- After an inserted run, V[p] has to differ from V[p + 2], and the run is not inserted. It reads the same count again.

> **Conjecture.** Whatever the tail and the slip, only finitely many insertions are possible.

The tail repeats, so this says: there is no *closed path* with an insertion, one that comes back to the same place of the tail, for the digits and for the counts.

**[Finite]** It holds for all tails of up to 70 runs. A SAT solver looked for a tail and a closed path together, in all 2,242 classes (n, S mod n) that have a frozen tail, and found none. Up to 39 runs another program went through all tails one by one, with the same result.

## 2. An inequality

Fix a digit x. Let F[p] = K[p + S + 1] be the count between the runs p and p + 1 in the frozen tail itself. It is V[p] or V[p + 1]. Call the couple p, p + 1 *spare* if one of its two digits is x, but F[p] is not. If x is the digit of B runs in each period, and the length of A runs, there are 2B − A spare couples in each period: 2B couples have an x, and each count x lies in one of them.

> **Theorem W.** Start with r = 0 and make T moves, R of them insertions. Look at the T couples passed, and at their counts F in the order passed. The last R of these counts have not been read yet, or the last R − 1 if the last move was an insertion. **Among them there are at most as many counts other than x as there are spare couples among the T.**

*Proof.* An insertion and the move after it read the same count, all other moves read the next one. So the counts read are the first T − R, or T − R + 1 if the last move was an insertion.

The count read at run p is always V[p] or V[p + 1]. After an insertion too: then it is the digit of the inserted run p + 1. So a couple without x reads a count other than x. Two such couples cannot read the same one. For then run j was inserted, and the couples are j and j − 1. The digits V[j − 1], V[j], V[j + 1] are all different, so one of them is x, and one of the two couples has it. So at least as many counts other than x were read as there are couples without x.

In the tail itself, the T counts have one other than x for each couple without x, and one for each spare couple. The rest follows by subtraction. ∎

So insertions have to be paid for by spare couples. Where there are none, they stop:

> **Theorem X.** If some x has A = 2B, at most B insertions are possible from r = 0, and there is no closed path with an insertion.

*Proof.* No couple is spare. After the first insertion, at run j, the count F[p] at each further move is not read yet, so by Theorem W it is x. This goes on for fewer than n places, as K is not x everywhere: the mean of K is 2, and if all lengths were 2, each run would see its digit 0 or 2 times and have the length 1 or 3.

All later insertions read one of these counts, so they are at runs with the digit x. These are different runs of the period. If run j has the digit x too, there are at most B in all. If not, run j − 1 has it, as the couple j − 1 has the count x. But this run cannot be inserted. So again there are at most B.

On a closed path with an insertion r takes every value modulo n. So at some time r is a multiple of n, and at the latest one move after it became so, the last run is not inserted. From there the path is one that starts with r = 0. It has endlessly many insertions, against the first part. ∎

**It is sharp, for an endless family.** Let n = 4m and S = 2m − 1. Take the lengths 1 3 1 3 … 1 3 (m times) and then 2m twos. Take the digits 1 2 3 2 1 2 3 2 … (2m places) and then 1 3 1 3 … (m times). This is frozen, and its shortest period is 4m. Here x = 2 has A = 2m and B = m. Exactly m insertions are possible: at the places 2m and 2m − 3, 2m − 5, …, 1. **[Finite]** [family.py](../code/melting/frozen_reading/family.py) checks this for m = 1 to 100.

## 3. Short lengths, any digits

The digits of a frozen tail can take much longer to repeat than its lengths. For S = 1 the digits 121232 and 123232 both have the lengths 221223, and can be put one after the other in any order.

> **Theorem Y.** If the *lengths* of the tail repeat within 20 runs, at most 14 insertions are possible from r = 0, whatever the period of the digits. So there is no closed path with an insertion.

*Proof.* Let the lengths repeat every d runs. Let e[j] be 1 if K[j + S] = V[j], and 0 if not. Then K[j] = 2 + e[j] − e[j + 1]. There is a length 3, and there e[j] = 1. So K alone gives all e[j], and they repeat every d runs. So the digit at place j is one of the set D[j] of all x with

> x = K[j + S] exactly if e[j] = 1, and x = K[j + S + 1] exactly if e[j + 1] = 0.

These sets repeat every d runs too. Now let the row choose any digit from D[p] at each place, and remember only the last two. This allows every real tail, and more. There are at most 12d² states, with r modulo d. So either the number of insertions is limited, or there is a closed path with an insertion. **[Finite]** [lengths.py](../code/melting/frozen_reading/lengths.py) goes through all lengths up to d = 20 and all slips. There is no such closed path. ∎

| d | 4 | 5 | 6 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Most insertions | 1 | 3 | 3 | 2 | 4 | 3 | 7 | 3 | 4 | 6 | 5 | 7 | 14 | 6 | 10 | 6 |

## 4. What is left

Tails whose lengths take more than 20 runs to repeat, and where all three digits have spare couples. Local rules alone cannot settle them: ChatGPT found, with a SAT solver, paths past the four shifts that were blocked in all small tails, if only a patch of the tail has to fit together. **The idea to try** is Theorem W for all three digits at once, with the *places* of the spare couples and not only their number.

## 5. The checks

- CI runs `slipped-digits-frozen-reading`: `family.py`, and `lengths.py` up to d = 16. The manual check `slipped-digits-frozen-reading-all` goes to 20.
- [second.py](../code/melting/frozen_reading/second.py), by Claude, is written without looking at the other two. It tests Theorem W on 916,833 beginnings of paths in all tails of up to 15 runs, and Theorem X on 9,049. It also makes the table again up to d = 15. CI goes to 12 in both.
- [cycle.py](../code/melting/frozen_reading/cycle.py), by Claude, is the SAT search for n = 4 to 70, in the manual check (about a minute on 16 cores). For n = 2 and 3 there is no frozen tail. It needs `python-sat`. With half of the frozen rule left out it does find closed paths, as it should. ChatGPT made such a search too, up to n = 97, but there some cases stayed undecided.

## 6. Where to look for a mistake

1. Theorem W: the last move. Is the number of counts read right, also if it was an insertion?
2. Theorem X: the first insertion, if its digit is not x.
3. Theorem Y: are two remembered digits enough, also when the path goes round more than once?

[Tails whose lengths repeat within 20 runs](FREE_DIGITS.md) · [Tails that repeat within 20 runs](SHORT_TAILS.md) · [Rows that make each other](../PAIRS.md) · [The proof for every slip](../PROOF.md) · [Slipped look-and-say](../README.md)

[Why these pages are off the main path](README.md)
