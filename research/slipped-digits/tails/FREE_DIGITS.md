# Tails whose lengths repeat within 20 runs, with any digits

**Status: a draft proof with a large computer part.** By Claude, asked by Parker, 27 December 2026. ChatGPT [read it](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/pull/170), found no gap in the proof, and corrected two statements in section 3. No person has read it. It joins the method of [SHORT_TAILS.md](SHORT_TAILS.md), which is ChatGPT's, with ChatGPT's idea to look at the lengths alone ([READING_FROZEN_RUNS.md](READING_FROZEN_RUNS.md#3-short-lengths-any-digits)). The page uses the words of [PAIRS.md](../PAIRS.md): *pair*, *wait*, *walk*.

## 1. The result

The digits of a frozen tail can take far longer to repeat than its lengths. So this covers infinitely many tails that SHORT_TAILS.md does not.

> **Theorem Z.** No slip has a wait with a tail whose *lengths* repeat within 20 runs, except perhaps in three cases. Let d be the shortest period of the lengths. The open cases are
> - d = 6 and S = 4 mod 6,
> - d = 6 and S = 1 mod 6,
> - d = 17 and S = 1 mod 17.

*Proof.*

- *S ≤ 34:* there is no wait at all ([NO_ENDLESS_WAIT.md](../NO_ENDLESS_WAIT.md)).
- *S = 35 to 81:* **[Finite]** the exact search of section 3.
- *S ≥ 80:* by section 2 no walk has more than S + 20 places. The rest is as in [SHORT_TAILS.md](SHORT_TAILS.md#1-the-result): from S = 82 on there are at least d + 1 mirrored frozen lengths, so two neighbouring lengths 2 2 among them, whose mirror image cannot be frozen. This step uses only the lengths.
- *One class, d = 17 and S = 8 mod 17,* has a wider limit: S + 39 places, for S ≥ 120. Then S ≥ 114 is enough for the same step. The slips 93 and 110 are done by the exact search. ∎

**What it does not say.** At slip S also the lengths may take up to 2S runs to repeat. So this does not close the open step of [the proof for every slip](../PROOF.md).

## 2. Large slips: digits as sets

By Theorem Y the lengths give, for each place j modulo d, the set D[j] of digits that are possible there. It has one digit, or two. In the second case the place is called *free*. The program works as `short_tails.py`, with d for n, and with these changes.

**A digit is a set.** The digit of a tail run begins as the set D[j]. The rules ask whether a digit is equal to a count, or to another digit. If the set leaves the answer open, both answers are tried, and the set is made smaller. Sometimes the program forgets such a decision, as when the digit is read again later. This only allows more. So does the choice of all free digits one by one: the real tail may repeat them. What has to hold is this: *for every real walk there is a branch in which each stored set contains the real digit.* It does. Take the branch with the true answers. A digit is only taken out of a set if the true answers exclude it.

The numbers a + b of new runs are multiples of the period of the whole tail, so of d too.

**Shortening a walk.** This is as in [section 2 of SHORT_TAILS.md](SHORT_TAILS.md#2-what-changes-for-other-repeat-lengths), but for the digits at the seam. Now two runs that are d places apart may have different digits. So choose the seam behind a run that is not free. That is possible, as of two neighbouring places at most one is free. For if place j is free, its run takes neither of its two counts. So these belong to the runs j − 1 and j + 1, which gives both a fixed digit. After an ordinary run, the next run is compared only with this last digit. So nothing changes at the seam. A stretch of d + 2 ordinary places is long enough as before.

**The two copies of B.** Far outside, for h > 0, the program follows two copies of row B: one from depth 0 on, and one from depth h − 1 on. In SHORT_TAILS.md they knew nothing of each other. With free digits this allows too much, and walks seem to survive that do not exist. But both are the same row. So the state in which the second copy begins has to be one that the first copy can still reach. The program tests this as long as the first copy stands before depth H − 1. Here is why no real walk is lost:

1. Up to depth h − 2 row B reads only the tail, for its digits and for its lengths, as h < S and h < g. Digits that are given there obey the same rules.
2. So the real row B gives a path of states from the first copy's place to depth h − 1, by the moves of section 3 of [READING_FROZEN_RUNS.md](READING_FROZEN_RUNS.md#3-short-lengths-any-digits). The state at its end is one of those the second copy may begin in. Take this one.
3. The first copy can reach it, and the program allows any number of steps. So one value H stands for all h ≥ H here too: the places agree modulo d, and H − 1 ≤ h − 1.
4. Beyond depth H − 1 there is no test. The first copy is there for good once i is large. So the test plays no part when the set of states has to come back.

**[Finite]** [free_digits.py](../code/melting/free_digits.py) settles all classes (d, S mod d) with d ≤ 20 but the three open ones. Four classes needed more room, and one the wider limit.

## 3. Small slips: an exact search

[free_digits_exact.cpp](../code/melting/free_digits_exact.cpp) does the search of [PAIRS.md](../PAIRS.md#5-the-search-from-the-tail-to-the-left) for one slip and one d, with none of the simplifications above. The digits of the tail are a + b variables, since its period divides a + b. A variable gets a value only when a rule asks for it. So one run settles all tails with these lengths, whatever their digits. As in PAIRS.md the first event may be moved into the first places of the tail, here by a multiple of d. This keeps the lengths, and only gives the variables other names.

- **[Finite]** For S = 35 to 81 and all d ≤ 20 there is no wait. The three open classes are included here.
- It finds the known pairs, and no others. For S = 17 and d = 5 these are all five: two from families and the three single ones. (If both steps make the same number of new runs, a pair may be counted twice, with A and B exchanged.)
- **[Finite]** For S = 35 to 81 and d other than 6, the longest walks have at most S + 14 places, with one exception: **S + 23 for S = 42 and d = 17.** There the digits repeat every 34 runs only, so SHORT_TAILS.md does not see this walk. ChatGPT found the case and followed the walk without this program.
- **[Finite]** For S = 82 to 130 and d other than 6, no walk has more than S + 14 places, and there is no wait. This is a test of section 2, which claims S + 20, or S + 39 in one class.
- **[Finite]** For d = 5 and S = 2 mod 5 the longest walk has S + 8 places at all these slips, whatever the digits. [Theorem U](FIVE_RUN_TAILS.md) says this only if the digits repeat every 5 runs too. At other slips the walks for d = 5 are shorter.

## 4. What is special about 6

There are 88 patterns of lengths with d ≤ 16, up to rotation. In just two of them **every second digit is a 2**: the two with d = 6. Here ? is a free place, a 1 or a 3.

| Slips | Digits | Lengths | Longest walks |
|---|---|---|---|
| S = 4 mod 6 | 1 2 3 2 ? 2 | 2 3 2 2 1 2 | 2S + 8 places and more |
| S = 1 mod 6 | 1 2 ? 2 3 2 | 2 2 1 2 2 3 | about 4S/3 for some slips: S + 53 places at S = 157 |

A run can only be inserted if it and its two neighbours are all different. So while this pattern is intact, a new run can only be a 2 between a 1 and a 3. Whether this is why the walks get so long is not known.

**Corrected on 28 December 2026.** An earlier version said that the walks for S = 1 mod 6 have 14 to 29 places more than S. But they get longer: at S = 67, 85, 103, 121, 139 and 157 there are walks of S + 23, 29, 35, 41, 47 and 53 places. So no limit of the form S + constant is likely there. It also hoped for an upper bound on the insertions. Up to depth S their number grows with S.

The third open case, d = 17, looks different. Its longest walks have S + 14 places at S = 86, 103 and 120. So the limit should hold, but the program did not finish.

## 5. The checks

- CI runs `slipped-digits-free-digits`: the control, d = 4 to 9, and the exact search for a few slips.
- The manual check `slipped-digits-free-digits-all` does all of sections 2 and 3.
- CI also looks at the *length* of the longest walk in three cases. If the program lost the late repeating digits by mistake, it would still find no wait, but not the walk of S + 23 places.
- ChatGPT made the list of patterns with another program: the same 95 classes and 224 patterns. It also ran the exact search again for S = 35 to 81. It did not run section 2 for d = 10 to 20.
- **The control.** Walks of S + 8 places for d = 5, S + 14 for d = 6 and S + 5 for d = 9 exist. Asked to exclude them, the program has to fail, and does.

## 6. Where to look for a mistake

1. Section 2: may the program really forget a decision about a digit, and never lose a real walk?
2. Section 2: the seam. Is the last digit all that the next runs see?
3. Section 2: the test for the two copies of B. Is the first copy always still before the second when it is used?
4. Section 3: is every real tail one choice of the variables? Is a value always tried when it matters?

[Tails that repeat within 20 runs](SHORT_TAILS.md) · [A row that reads only frozen runs](READING_FROZEN_RUNS.md) · [Rows that make each other](../PAIRS.md) · [The proof for every slip](../PROOF.md) · [Slipped look-and-say](../README.md)

[Why these pages are off the main path](README.md)
