# What an endless wait must look like

**Status: draft proofs, computer-assisted.** Asked by Parker, 26 December 2026. The results for the digit 1 are ChatGPT's ([issue 130](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/issues/130)); Claude checked them line by line and with programs of its own. The results for the digit 3 are Claude's. Another Claude session then read all the proofs line by line, for both digits. It found no gap, and it repeated the checks with a program of its own. No person has read any of it.

[NO_ENDLESS_WAIT.md](NO_ENDLESS_WAIT.md) leaves one question for slips S above 34: can the right end of a frozen piece *wait* for ever before it melts? It cannot if the first run that is not frozen has the digit v_0 = 2. For the digits 1 and 3 this is open. Here are partial answers that hold **for every slip**: two about waits with exactly two insertions near the place where the waiting happens, and [two rules](#any-number-of-insertions-the-gap-rules) for any number of them.

> **Digit 1 (ChatGPT).** In an endless wait with v_0 = 1 at least two runs are inserted among the groups 1 to S. If there are exactly two, then S is even and the second one is the count c_2.

> **Digit 3 (Claude).** There is no endless wait with v_0 = 3 in which exactly two runs are inserted among the groups 1 to S and the group S + 1 starts at a digit.

> **The gap rules (ChatGPT for the digit 1, Claude for the digit 3).** As long as the number of insertions so far is not a multiple of 3, a long enough stretch without one forces new ones further on.

None of this extends the theorem on the recurrence beyond slip 34.

## Words

They are those of [NO_ENDLESS_WAIT.md](NO_ENDLESS_WAIT.md#the-mirror). The text c_1 v_1 c_2 v_2 … is cut into groups of equal symbols. The groups 1 to S are cut in the same way in both phases. A group with a digit v_j in it carries that digit on. A *lone* count is an inserted run, and it is the third digit besides its two neighbours. The mirror F exchanges the two digits other than v_0, and at the places 1 to S the digits of phase B are the mirror images of those of phase A. So if h counts up to some place are lone, then v_{j+h} = F(v_j) there. The count c_1 is always lone.

The counts c_1, c_2, … of one phase are the lengths of the groups S + 1, S + 2, … in the text of the other phase. The only thing that can go wrong is

> (∗) a group of length 3 starts at a digit.

Call a group *even* if it starts at a count, and *odd* if it starts at a digit. A group of odd length changes this for the next group. All of the counts c_1, …, c_m that lie in the groups 1 to S are mirrored, so there the two texts have the lengths c_i and F(c_i).

## Exactly two insertions, digit 1

*By ChatGPT.* In phase A let c_1 = 2, so v_1 = 3 and v_2 = 2. The mirror exchanges 2 and 3. For S < 10 the claim is part of the finite search, so let S ≥ 10. One of the two texts has the length 3 for the group S + 1. So that group is even, in both texts. So the groups 1 to S are made of m whole pairs c_i v_i. Each digit is in a group of its own, so S = m + h, where h is the number of lone counts. In particular m ≥ S/2.

**At least two.** Of any three neighbouring counts one is a 1. If not, one of the phases would have two 3s with nothing but 2s between them, and by (∗) both would be even, but the first 3 makes the next group odd and the 2s leave it so. So the first 1 is c_2 or c_3. It stands between 2 and 3: for c_2 these are v_2 and v_1, and for c_3 they are v_2 = 2 and v_3 = F(v_2) = 3. So it is lone, and h ≥ 2.

**Exactly two.** Let the second lone count be c_a, with a = 2 or 3. Then m = S − 2 ≥ 8. The digits of phase A begin with 1 3 2 1 for a = 2 and with 1 3 2 3 1 for a = 3, and from then on v_j = F(v_{j−2}). They repeat after four places. So the last three, v_m, v_{m+1} and v_{m+2} = v_S, depend only on a and on S mod 4. For i other than 1 and a, the count c_i is v_{i−1} or v_i.

Now try all beginnings c_1, …, c_8 that keep to (∗) in both texts. They are the lengths of the groups S + 1 to S + 8. The three last digits and the groups before are enough to read these, and they give new counts c_{m+1}, c_{m+2}, … in each phase. These are lengths of later groups again. Whether the first of those is even or odd is not known here, so both are allowed, for each phase on its own. That can only let too many through.

**[Finite]** The number of beginnings that are left:

| Second lone count | S mod 4 = 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| c_2 | 4 | 0 | 2 | 0 |
| c_3 | 0 | 0 | 0 | 0 |

So S is even and a = 2. ∎

**What is left.** Trying more than eight counts does not settle a = 2: after 60 counts there are 98 beginnings left for S mod 4 = 0, and 102 for S mod 4 = 2. The number of insertions behind place S grows all the time in them, so a finite graph of this kind does not seem possible. ChatGPT found the reason: the counts are too small on average. In phase A the first n of them add up to at most (7n + 4)/4, and in phase B to at most (7n + 10)/4. (In the issue the two phases were exchanged by mistake. These are the corrected bounds; both are reached.) ChatGPT also followed this case to the end for all even S up to 268, and all of v_0 = 1 up to S = 41, without finding an endless wait. Claude repeated both with the same programs, the second up to S = 45. These programs are not kept here; the first is in the issue.

## Exactly two insertions, digit 3

In phase A let c_1 = 1, so v_1 = 2 and v_2 = 1. The mirror exchanges 1 and 2, and leaves 3 as it is. The group S + 1 is odd. So the groups 1 to S are c_1 v_1 … v_{m−1} c_m, and as there are m − 1 digits and two lone counts, S = m + 1. Let c_a be the second lone count.

A pair of mirrored counts is (1, 2), (2, 1) or (3, 3). The first two change the kind, even or odd, in one of the texts, and the 3 changes it in both. By (∗) a 3 needs both to be even, and makes both odd.

**1. Up to c_a.** The first lone count shifts the digits by one, so v_1, …, v_a are 2, 1, 2, 1, …. The counts before c_a are 1s and 2s. The lone count c_a stands between a 1 and a 2, so it is 3. Its groups are even, and the group S + 1 is odd. So among c_1, …, c_{a−1} there is an odd number of 1s and an odd number of 2s. So a − 1 is even, a is odd, and v_a = 2.

**2. The digits after it.** From here on v_j = F(v_{j−2}), and v_{a+1} = 3. So the digits from v_a on are

> 2 3 1 3 2 3 1 3 2 3 1 3 …

For i > a the count c_i is v_{i−1} or v_i. One of these is always 3.

**3. The counts after it.** After c_a both texts are odd. So c_{a+1} is not 3, and it is 2. Now the texts differ, so c_{a+2} is not 3 either, and it is 1. Now both are even, and c_{a+3} may be 1 or 3.

- If it is 1, the texts differ again, so c_{a+4} = 2, and both are odd. Everything repeats, four places further on.
- If it is 3, both are odd, and the next counts are 2, 2, 1, 1, 2, 2, …: after one of them the texts differ, and after two of them both are odd again. So there is never another 3.

**4. The end.** We look at the group S + m + 1 in the text whose lengths are the counts of phase A. This is the text of phase B. *It is odd.*

- If there was a 3 after c_a, both texts are odd at every odd distance from a, by step 3.
- If there was none and m − a = 4k + 1, both were odd before c_m = 2, which changes nothing. If m − a = 4k + 3, both were even before c_m = 1, which makes them odd.
- If m = a, both are odd after c_a.
- Other cases do not occur. If m − a is even and not 0, then c_m is in the group of v_{m−1} = 3. But 3s come only at an odd distance from a.

**5. The contradiction.** The group S + 1 of the text A has the length 2, as c_1 = 2 in phase B. It starts at the digit v_m, so c_{m+1} = v_m in phase A.

- *m − a is odd.* Then c_{m+1} = v_m = 3. It is the length of the group S + m + 1 in the text B, which is odd. That breaks (∗).
- *m = a.* Then v_m = 2 and v_{m+1} = 3. So c_{m+1} = 2 in phase A, and the group S + m + 2 of the text B is odd too.
  - If c_2 = 2 in phase A, the group S + 2 of the text B has the length 2 and starts at c_{m+1}. So c_{m+1} = v_{m+1} = 3 in phase B. It is the length of the group S + m + 1 in the text A, which is odd as well, as m = a.
  - If c_2 = 1 in phase A, it is 2 in phase B. The group S + 2 of the text A starts at v_{m+1} = 3 and has the length 2, so c_{m+2} = 3 in phase A. It is the length of the group S + m + 2 in the text B, which is odd.

  Both break (∗). ∎

**What is left for the digit 3.** For S = 24 there are 12,943,253 ways to cut that do not break (∗) at once, already with the mirrored counts:

| Lone counts among the groups 1 to S | Cuts | Share | |
|---|---|---|---|
| 1 | 8,388,608 | 65% | Open for S > 62, see [below](#exactly-one-insertion-digit-3-a-complete-search-up-to-slip-62) |
| 2, the group S + 1 starts at a digit | 1,048,576 | 8% | No endless wait, by this proof |
| 2, the group S + 1 starts at a count | 442,730 | 3% | Open |
| 3 or more | 3,063,339 | 24% | Open |

(The numbers were counted by two programs, which are not kept here.) The case of one lone count is the largest and looks like the hard one. There the digits only alternate, and c_2, c_3, … may be *any* string of 1s and 2s. All of them fail in the slips that were tried, but later and later as S grows.

## Exactly one insertion, digit 3: a complete search up to slip 62

This is the largest open case in the table above, and its candidates last longest. *Asked by Parker, 26 December 2026, as a hunt for an endless wait.* Programs and search by Claude; nobody else has checked them.

> **[Finite]** For S = 12 to 62 there is no endless wait with v_0 = 3 in which exactly one run is inserted among the groups 1 to S.

For S ≤ 34 this was known from [the cuts](NO_ENDLESS_WAIT.md#everything-follows-from-the-first-cuts). For S = 35 to 62 it rests on one program.

**One tree for all slips.** The one new run is c_1. The digits at the places 1 to S alternate, 2 1 2 1 … in phase A. The counts c_2, …, c_{S−1} are free: 1 or 2 in phase A, and mirrored in phase B. For c_S there are two cases, so there are 2^{S−1} candidates. The group S + i has the length c_i of the other phase. What stands in it depends on c_2, …, c_i and on whether S is even, but not on S itself. So the candidates of all slips can be tried together, one count after the other.

**Dropping early.** What stands in the groups S + 1, S + 2, … gives the counts c_{S+1}, c_{S+2}, …, and these are the lengths of the groups 2S + 1, 2S + 2, …. By (∗) a group of length 3 begins at a count. Whether the group 2S + 1 begins at a count is known only at the end, so both are kept until one of the texts allows neither. Nothing else is dropped. So no endless wait can be lost.

**How long do they last?** Every candidate meets a contradiction with (∗). No length was ever needed before it was known. The number still alive at a place:

| S | Candidates | 3S | 3.25S | 3.5S | 3.75S | Last place | Longest stretch beyond 2S without a new run |
|---|---|---|---|---|---|---|---|
| 31 | 2^30 | 3,873 | 275 | 14 | 0 | 114 | 29 |
| 40 | 2^39 | 44,701 | 1,012 | 24 | 0 | 146 | 37 |
| 50 | 2^49 | 666,285 | 6,640 | 49 | 0 | 184 | 46 |
| 62 | 2^61 | 17,014,725 | 55,393 | 95 | 0 | 230 | 59 |

- **[Empirical]** The further out, the more slowly the number of survivors grows with S. For S = 31 to 62 none got further than 3.86S.
- **[Empirical]** A slow endless wait needs an endless stretch without new runs at the end. Here the longest one had at most S places.
- No common reason was found why they fail. Beyond 3S about a third of those alive fail at each further place.

This makes an endless wait of this kind unlikely for larger S too, but it proves nothing about them. It says nothing about the other cases in the table.

## Any number of insertions: the gap rules

A *gap* is a stretch of neighbouring counts c_i in the groups 1 to S with no lone count among them. Its *delay* d is the number of lone counts before it, c_1 included. Two things hold in a gap from c_l to c_r:

- (a) c_i is v_{i−1} or v_i, as it is not lone. Say that it goes *left* or *right*.
- (b) v_{j+d} = F(v_j) for j = l − 1, …, r, as the digit v_j is in the group j + d.

The counts of the gap are lengths of groups further on, in the text of the other phase. We ask when a lone count must turn up among *those* groups, so that the delay grows there.

> **Digit 1 (ChatGPT).** If 3 does not divide d, any 4d + 3 neighbouring counts in the gap give at least one lone count, in each of the two texts.

> **Digit 3 (Claude, after ChatGPT's proof).** If 3 does not divide d, any 2d + 5 neighbouring counts in the gap give at least one lone count, in at least one of the two texts.

*Both proofs.* Suppose there is no lone count. A group of length 1 is a lone count if it is even. So now, besides (∗), a 1 needs an odd group. We follow whether the two texts are even (0) or odd (1). Let x_i be the lengths in the text we look at; the other text has the lengths F(x_i). (a) and (b) hold for x_i with the digits of its own phase.

*Digit 1.* Only the text of the x_i is without lone counts. We write its kind first:

> 00: 2 → 01, 3 → 10.  01: 3 → 11.  10: 1 → 01, 2 → 11.  11: 1 → 00.

So the x_i are a piece of a chain of the blocks 231, 321 and 3131. Neighbours are different. Of any three neighbours exactly one is a 1, except in 131. And 121 does not occur.

*Digit 3.* Both texts are without lone counts:

> 00: 3 → 11.  11: 1 → 01, 2 → 10.  01: 2 → 00.  10: 1 → 00.

So the x_i are a piece of a chain of the blocks 312 and 321. Neighbours are different, and every third one is a 3.

*Left, then right.* If x_i goes right and x_{i+1} goes left, both are v_i. But neighbours are different. So first all go left, and from some place on all go right. In each of these two parts x_{i+d} = F(x_i), by (b), if both are in the part.

*The end, for the digit 3.* Let one part have at least d + 3 counts. One of its first three is a 3, and d places on there is again F(3) = 3. The 3s stand three places apart, so 3 divides d. So if 3 does not divide d, each part has at most d + 2 counts, and both together at most 2d + 4. ∎

*The end, for the digit 1.* Let one part have at least 2d + 2 counts. Then every three neighbours in it have a copy under F, d places before or after them, in the same part. So 131 does not occur, as its copy would be 121. So every third count is a 1. As F(1) = 1, the shift by d takes 1s to 1s, and 3 divides d. So if 3 does not divide d, each part has at most 2d + 1 counts, and both together at most 4d + 2. ∎

**What this gives and what not.** As long as the delay is not a multiple of 3, new insertions have to come again and again, as far as the gaps are long enough. It does not say that the wait must end. **If 3 divides d the rules fail:** for d = 3 the counts 2 3 1 3 2 1, repeated, fit for the digit 1, and 3 1 2 3 2 1 for the digit 3. These are only local patterns, not endless waits. Something else has to exclude them.

## The checks

- [two_insertions.py](code/melting/two_insertions.py), by ChatGPT, makes the table for the digit 1, with the numbers left after each of the eight counts.
- [two_insertions_second.py](code/melting/two_insertions_second.py), by Claude, finds the last column of that table again for S = 10 to 21 from the cuts, with the texts written out. For the digit 3 it goes through all cases for S = 4 to 16 and tests every step of the proof, and the place of the contradiction.

- [wait_gaps.py](code/melting/wait_gaps.py), by Claude, tests both gap rules on every gap of every way to cut, for S = 4 to 20 (digit 1) and S = 4 to 16 (digit 3), and also the facts (a) and (b).

- [one_new_run.cpp](code/melting/one_new_run.cpp), by Claude, makes the search above. For S = 12 to 24 all its numbers from 3S on agree with [one_new_run_plain.cpp](code/melting/one_new_run_plain.cpp), which tries every candidate and drops none early. CI repeats S = 12 to 40, and the plain program up to 21, as `slipped-digits-one-new-run`. S = 31 to 62 took 15 minutes with 26 threads; to repeat it there is the manual check `slipped-digits-one-new-run-62`. The output is in [data/one_new_run.txt](data/one_new_run.txt), with the candidates that lasted longest.

CI runs the others as `slipped-digits-two-insertions`, `slipped-digits-two-insertions-second` and `slipped-digits-wait-gaps`. The output is in [data/wait_structure.txt](data/wait_structure.txt).

[Back to slipped look-and-say](README.md)
