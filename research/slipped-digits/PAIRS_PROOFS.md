# Three facts about pairs, with proofs

**Status: draft proofs.** All three were found by ChatGPT, asked by Parker, 27 December 2026 ([PR 164](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/pull/164)). Claude checked every step by hand, found no gap, repeated the finite part of the third with a program of its own, and wrote this page. No person has read it. The page belongs to [PAIRS.md](PAIRS.md) and uses its words: *pair*, *wait*, and *changing part* of m runs, which does not count place 0.

**The tails, extended.** Let X and Y be the two rows of a pair, in any order. Go on with the frozen tail of X to the left for ever, with its period. Call this X̄, and Ȳ the same for Y. They agree with X and Y at the places beyond m. If the step from X to Y makes a new runs, then Ȳ(j + a) = X̄(j) for every j. Both are frozen at every place.

## 1. At which slips a pair occurs

Fix the two rows, but not the lengths at place 0, which follow from rule (1) of [PROOF.md](PROOF.md). Let p be the shortest period of the *lengths* in the tail. It can be smaller than that of the runs. For S = 2 the frozen circle with the digits 1321213232 and the lengths 2221322213 is an example.

> **Theorem Q.** If two rows are a pair for S, they are a pair for exactly these slips:
> - only S, if m > S;
> - all T ≥ m that differ from S by a multiple of p, if m ≤ S.

*Proof that these work.* The text of a row from the lone count c₁ on asks for the lengths at the places S + 1 and beyond. If S and T are at least m, all these are in the tail. If they differ by a multiple of p, they are the same lengths. So the same rows come out. ∎

*Proof that no others do.* Let two slips work, and let U be the smaller one.

- The runs of Y from place 1 on, written out, are the text of X from c₁ on. So both slips give the same counts. So in X the lengths from place U + 1 on repeat with the difference of the two slips, and the same for Y. So this difference is a multiple of p, and **both rows have the lengths of X̄ and Ȳ at all places beyond U.**
- **Claim: m ≤ U.** Suppose m > U.
  1. *No new run lands beyond place m.* Take the last one that does, in the step from X to Y, at place i > m, behind the old run j = i − a ≥ 0. Its digit is the length of X at place j + U + 1, which is that of X̄. It is also the digit of Ȳ at i, and so that of X̄ at j. By rule (1) for X̄, run j has a length of at least 2 there. But that is the length of Ȳ at i, which is 1.
  2. So all new runs land before the image of run m, which moves to m + a > m. So X has the digit of X̄ at place m, and by m > U also the length. The same holds for Y. Then both tails begin at place m or before, against the choice of m. ∎

So the four single pairs of PAIRS.md occur at no other slip at all, and the first slip of each family is forced.

> **Also:** if m ≤ S, the last new run of the two steps lands exactly at place m.

*Proof.* Point 1 holds with S for U, as it only uses that the lengths beyond S are those of the tail. So the new runs land at m or before. Suppose that in both rows the run at place m is an old one. By point 2 its digit is that of the tail. It came from place m − a ≥ 1, and it saw only lengths beyond S ≥ m. So its length is that of the tail too, against the choice of m. ∎

## 2. A wait would need a long changing part

> **Theorem R.** Every wait has m ≥ 3S/2 − O(S / log S), whatever the period of its tail.

*Proof.* In a wait the digit at place 0 is 1 or 3 and m > S ([NO_ENDLESS_WAIT.md](NO_ENDLESS_WAIT.md#the-digit-2-a-proof-for-every-slip), [Theorem D](REPEATING_WAITS.md)).

**A mirrored stretch of the tail.** The lengths at the places 1 to S are the same in both rows. So the first S groups cut both texts in the same way. They cover M = ⌈(k₁ + … + k_S)/2⌉ ≥ S/2 counts. Let F exchange the two digits other than v₀. As in the mirror lemma, these M counts are mirrored: c₁ is, a group with a digit in it takes the symbol of an earlier place, and a lone count is the third digit beside two earlier ones. So the lengths at the places S + 1 to S + M in B are the mirror images of those in A. Those beyond m are frozen in both rows. This leaves an interval I of L = max(0, S + M − m) places.

**In I every third length is v₀.** Among the lengths of neighbouring frozen runs the 1s and 3s take turns, with only 2s between. This holds for the lengths in I and for their mirror images. So between two neighbouring v₀ there is exactly one of each other digit, and no two neighbours in I are equal. So an interval inside I consists of triples with a 1, a 2 and a 3 each, and at most 4 more places at its ends. **If it has at most b twos, or at most b lengths 1 and 3, it has at most 3b + 4 places.**

**Go back by S places.** Now work in Ā, where everything is frozen. Let J be an interval of l places, and let J′ begin S places before J and have l − 1 places. A run in J′ sees only two neighbouring lengths of J. Then

> (number of 2s in J′) ≤ 2 · (number of 1s and 3s in J), and (number of 1s and 3s in J′) ≤ (number of 2s in J) + 1.

- A run of length 2 sees its digit exactly once, so the two lengths differ, and one of them is not 2. Each length serves at most two runs.
- A run of length 3 sees its digit twice. Two equal neighbours among frozen lengths are 2 2. Neighbouring runs do not both have the length 3, so these couples do not overlap. So there are at most half as many 3s as 2s in J. There is at most one more 1 than there are 3s.

Begin with I and go back t times. As I has no equal neighbours, there is no 3 after the first time, and at most one 1. So after t times there are at most b_t lengths 1 and 3 if t is odd, and at most b_t twos if t is even, with

> b₁ = 1, then b_{t+1} = 2b_t for odd t and b_t + 1 for even t: 1, 2, 3, 6, 7, 14, 15, …

**Come round to I again.** Let the tail repeat every n runs, and let r_t be the distance from tS to the nearest multiple of n. After t times the interval has L − t places. Moved by whole periods, it begins at most r_t places away from the beginning of I. So at least L − t − r_t of its places lie in I, and what was shown for I holds there:

> (4) L ≤ r_t + t + 3b_t + 4 for every t ≥ 1.

Among 0, S, 2S, …, KS two are at most n/(K + 1) apart, counted around a circle of n places. So r_t ≤ n/(K + 1) for some t from 1 to K. Take K = ⌊log₂ S⌋. Then b_t is at most of the order √S, and n ≤ 2S. So L = O(S / log S), and m ≥ S + M − L. ∎

**[Finite]** With the best t for each period n ≤ 2S, (4) and L ≤ n give at least m ≥ 109 for S = 100, 499 for S = 400 and 5,402 for S = 4,000. Up to S = 74 it gives no more than m > S. (L ≤ n, as each frozen circle has two neighbouring 2s: without a 3 it has no 1 either, and it cannot consist of 2s only.)

*Where it ends.* If the changing part goes on through the whole mirrored stretch, L is 0 and nothing follows. One must not go back by S places in the changing part itself.

## 3. Fewer than 2S new runs

> **Theorem T.** For no slip S does a pair make exactly g = 2S new runs in its two steps. So g ≤ 2S − 1.

For S ≤ 7 the search of PAIRS.md finds none. Let S ≥ 8 and suppose g = 2S. This is the only case in which that search has to guess a length.

**Both ends gain S runs.** In each row let place 0 now be its *last run that is not frozen*. The tail begins at place 1, and repeats every 2S runs from there. In the two steps its left end gains 2S runs. By Lemma 4 of [PROOF.md](PROOF.md) a step gains at most S + 1, and after S + 1 comes 0. So each step gains S. By point 1 of that lemma no inserted run is among them. So the S gained runs are the old runs at the places 1 − S to 0, with nothing inserted between them or behind the last one. The first run of the row, with a new run behind it in each step, is not gained. So there is a run at place −S too.

So run j of the tail moves to place j + S, and *the digits at the places 1 − S to 0 are those of the extended tail.* The length at place 0 is not. For this run sees only the tail, and nothing is inserted behind it, so its new length is that of the extended tail. If the old one were the same, it would be frozen.

**The two tails side by side.** Let e_i be 1 if the digit of X̄ at i is the length at i + S, and 0 if not. Take a_i = (e_i, e_{i+S}). The first entry gives the lengths of X̄, the second those of Ȳ at the same places, and a_{i+S} is a_i with its entries exchanged. A length 3 in one row needs two equal lengths in the other row at the same place and the next. A length 2 needs two different ones. **[Finite]** This allows 32 steps between neighbouring couples. Only 10 of them lie on closed walks. Four belong to the patterns 00 01 00 01 … and 00 10 00 10 …, which do not fit the exchange. In the other six, 11 stands at every second place. So

> both tails fall into blocks of two places, with the lengths 3 1 in one row and 2 2 in the other. Above 2 2 the digits are 3 1. Above 3 1 they are 2 and then 1 or 3.

**The block at place 0.** Say that X̄ has a 2 there, and Ȳ an odd length r. The digit of X̄ at place 0 is r, and that at −1 is odd.

- *Let X be made from Y.* Its run 0 is not inserted: its digit r would be the length of Y at place 1, next to a frozen r. So it is the old run −S. The count before its digit is the length of Y at place 0. So this length is a digit of X at place −1 or 0. It is odd, and it is not r.
- *Let Y be made from X.* If its run 0 were old, its length would come from the same two lengths as in Ȳ but for one of them. So it would differ from r by at most 1, but it is the other odd number. So this run was inserted. So its length is 1, and r = 3.

So a block begins at place 0, with 3 1 in Ȳ, and the true lengths there are 1 in Y and 1 in X.

**Eight places.** Go on to the left from place 0. The digits down to place 1 − S are those of the blocks. For each run try whether it is old or inserted, and each length. The rules are those of section 5 of PAIRS.md. The old run for place i stands at i − S + u, where u is the number of new runs so far. So it sees the lengths of the other row at i + u and i + u + 1, and S drops out. **[Finite]** Down to place −5 there are solutions, and down to place −7 there is none. As S ≥ 8, all these places have the digits of the blocks. ∎

This says nothing about g just below 2S.

## 4. The checks

CI runs both programs in `slipped-digits-pairs`.

- [pairs_facts.py](code/melting/pairs_facts.py), by ChatGPT: the steps of section 2 on all frozen circles of up to 12 runs, the graph and the eight places of section 3, and the circle in section 1.
- [pairs_facts_second.py](code/melting/pairs_facts_second.py), by Claude: the eight places again, written differently and with fewer conditions, and the numbers after (4).
- [pairs_check.py](code/melting/pairs_check.py) tries each pair of PAIRS.md at the slips 1 to 120, on the written text. It is a pair exactly where Theorem Q says.

## 5. Where to look for a mistake

1. Theorem Q: do the runs of Y from place 1 on really give back *all* counts of X from c₁ on?
2. Theorem R: do both rows have to be frozen on I, and are they? Is every run in J′ asking only for lengths in J?
3. Theorem T: is the first entry of a_i always about the row X? And do the digits at the places 1 − S to 0 agree with the extended tail, but those further left perhaps not?

[Rows that make each other](PAIRS.md) · [The proof for every slip](PROOF.md) · [Slipped look-and-say](README.md)