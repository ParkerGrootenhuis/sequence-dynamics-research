# An endless wait with two insertions

**Status: draft proofs, computer-assisted.** Asked by Parker, 26 December 2026. The result for the digit 1 is ChatGPT's ([issue 130](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/issues/130)); Claude checked it line by line and with a second program. The result for the digit 3 is Claude's, and nobody else has read it yet. No person has read either.

[NO_ENDLESS_WAIT.md](NO_ENDLESS_WAIT.md) leaves one question for slips S above 34: can the right end of a frozen piece *wait* for ever before it melts? It cannot if the first run that is not frozen has the digit v_0 = 2. For the digits 1 and 3 this is open. Here are two partial answers. They hold **for every slip**, but only when few runs are inserted near the place where the waiting happens.

> **Digit 1 (ChatGPT).** In an endless wait with v_0 = 1 at least two runs are inserted among the groups 1 to S. If there are exactly two, then S is even and the second one is the count c_2.

> **Digit 3 (Claude).** There is no endless wait with v_0 = 3 in which exactly two runs are inserted among the groups 1 to S and the group S + 1 starts at a digit.

Neither extends the theorem on the recurrence beyond slip 34.

## Words

They are those of [NO_ENDLESS_WAIT.md](NO_ENDLESS_WAIT.md#the-mirror). The text c_1 v_1 c_2 v_2 … is cut into groups of equal symbols. The groups 1 to S are cut in the same way in both phases. A group with a digit v_j in it carries that digit on. A *lone* count is an inserted run, and it is the third digit besides its two neighbours. The mirror F exchanges the two digits other than v_0, and at the places 1 to S the digits of phase B are the mirror images of those of phase A. So if h counts up to some place are lone, then v_{j+h} = F(v_j) there. The count c_1 is always lone.

The counts c_1, c_2, … of one phase are the lengths of the groups S + 1, S + 2, … in the text of the other phase. The only thing that can go wrong is

> (∗) a group of length 3 starts at a digit.

Call a group *even* if it starts at a count, and *odd* if it starts at a digit. A group of odd length changes this for the next group. All of the counts c_1, …, c_m that lie in the groups 1 to S are mirrored, so there the two texts have the lengths c_i and F(c_i).

## The digit 1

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

**What is left.** Trying more than eight counts does not settle a = 2: after 60 counts there are 98 beginnings left for S mod 4 = 0, and 102 for S mod 4 = 2. The number of insertions behind place S grows all the time in them, so a finite graph of this kind does not seem possible. ChatGPT also followed this case to the end for all even S up to 256, and all of v_0 = 1 up to S = 41, without finding an endless wait. Claude repeated both with the same programs, the second up to S = 45. These programs are not kept here; the first is in the issue.

## The digit 3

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

**What is left for the digit 3.** For S = 24 there are about 17.5 million ways to cut in all:

| Lone counts among the groups 1 to S | Share | |
|---|---|---|
| 1 | 48% | Open |
| 2, the group S + 1 starts at a digit | 6% | No endless wait, by this proof |
| 2, the group S + 1 starts at a count | 3% | Open |
| 3 or more | 43% | Open |

The case of one lone count looks like the hard one. There the digits only alternate, and c_2, c_3, … may be *any* string of 1s and 2s. All of them fail in the slips that were tried, but later and later as S grows.

## The checks

- [two_insertions.py](code/melting/two_insertions.py), by ChatGPT, makes the table for the digit 1, with the numbers left after each of the eight counts.
- [two_insertions_second.py](code/melting/two_insertions_second.py), by Claude, finds the last column of that table again for S = 10 to 21 from the cuts, with the texts written out. For the digit 3 it goes through all cases for S = 4 to 16 and tests every step of the proof, and the place of the contradiction.

CI runs them as `slipped-digits-two-insertions` and `slipped-digits-two-insertions-second`. The output is in [data/two_insertions.txt](data/two_insertions.txt).

[Back to slipped look-and-say](README.md)
