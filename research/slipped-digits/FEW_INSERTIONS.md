# A repeating wait needs more than a few insertions

**Status: draft proof, computer-assisted.** By Claude, asked by Parker, 27 December 2026. Nobody else has checked it, neither the proof nor the long computation. The page continues [TWO_PHASES.md](TWO_PHASES.md) and uses the words of [WAIT_STRUCTURE.md](WAIT_STRUCTURE.md#words).

## 1. What is claimed

By Theorem M, a slow endless wait that repeats is a pair of rows A and B that make each other. Let g be the number of insertions in the two steps together. So far we knew 4 ≤ g ≤ 2S and g ≠ 7.

> **Theorem P.** For *no* slip S is there such a pair with the digit 1 at place 0 and g ≤ 12, or with the digit 3 at place 0 and g ≤ 8.

For the digit 2 there is no endless wait at all, and for S ≤ 34 there is none for any digit ([NO_ENDLESS_WAIT.md](NO_ENDLESS_WAIT.md)). So let the digit be 1 or 3 and S ≥ 35.

**Not claimed:** that there is no such pair. For a large slip g may be as large as 2S, so most of the range is still open. For any fixed number in place of 12 and 8 the same method gives a finite check. It says nothing about a g that grows with S.

**The idea.** With few insertions, a long slip has a long stretch where nothing is inserted. There everything repeats with a known period. Cut out one period, and what is left is a candidate for a smaller slip. Go on until the slip is small enough for the computer.

## 2. Candidates

Take the texts c₁ v₁ c₂ v₂ … of A and of B. The groups 1 to S are cut in the same way in both, and v_i in B is the mirror image F(v_i) of that in A, for 1 ≤ i ≤ S. The count c_i is the length at place S + i. So the first S lengths force the rest: they cut the groups 1 to S, this gives further counts, these are the lengths of further groups, and so on.

Fix a number G, the *cap*. A **candidate** is a choice of the first S lengths. It *reaches 3S* if among the groups 1 to 3S of both texts no group of length 3 starts at a digit, and at most G counts are lone. A pair with g ≤ G reaches 3S, as each lone count is an insertion. *So it is enough to show that no candidate reaches 3S.*

For S > G nothing needed is ever unknown: with δ lone counts so far, c_i is in a group with a number of at most i + δ < i + S, and the length of that group is a count before c_i.

Write the places 1 to 3S in three *levels* of S places each, one below the other. A *column* is a place in each level, S apart. In a text let δ be the number of lone counts up to a group. Then group n has the digit v_{n−δ} in it, if it has one at all. So a group looks at most G columns back.

## 3. Quiet stretches repeat

> **Lemma 26.** Let x₁, …, x_m with m ≥ 3 be the lengths of neighbouring groups in one text, and F(x₁), …, F(x_m) those in the other. Let there be no lone count among them, and no 3 that starts at a digit. Then v₀ stands at exactly every third place of x₁, …, x_m, neighbours are different, and the x_i alone decide which of the groups start at a count.

*Proof.* Write 0 for a group that starts at a count and 1 for one that starts at a digit, first for the text of the x_i. A 1 needs a group of kind 1, a 3 needs one of kind 0, and odd lengths change the kind. That leaves:

- v₀ = 1: 00: 2 → 01, 3 → 10. 01: 3 → 11. 10: 2 → 11. 11: 1 → 00.
- v₀ = 3: 00: 3 → 11. 11: 1 → 01, 2 → 10. 01: 2 → 00. 10: 1 → 00.

So each way goes round in three steps, once through v₀ and once through each of the two other digits. ∎

> **Lemma 27.** Let the counts written by the groups of Lemma 26 again be lengths of groups without a lone count and without a 3 at a digit. Then among any five of these counts in a row (away from the ends) there is a 1 or a 3.

*Proof.* A group of length L writes the digit in it L − 1 times. Three groups with the lengths 1, 2, 3 in some order write one digit y twice, and another digit z once. Two neighbours 3 3 are impossible, and of two neighbours 1 1 one is a lone count. So y = 2. The digit z stands next to the y of its own three groups or of the next three. Neighbouring digits differ, so z is 1 or 3. The words are 2 2 z or z 2 2, so at most four 2s stand in a row. ∎

Now let S > G, and take a candidate that reaches 3S. Let h be the number of lone counts in the groups 1 to S. It is the same in both texts. Take columns x to y in which there is no lone count, in either text, at any of the three levels. Let L be their number. Let d ≤ h be δ at level 1 there, and δ_A and δ_B the values for the two texts at level 2. Both are at least h.

**Level 1.** For x ≤ i ≤ y − d the counts c_i fulfil Lemma 26, as they are lengths at level 2. So c_i ≠ c_{i+1} there, and no group of level 1 in the columns x + d to y has the length 3. If one has the length 1, it starts at a digit, and the next ones start at a count. After that another 1 would be a lone count. So there is at most one 1. So there are columns x₁ to y₁, at least (L − d − 1)/2 of them, in which all lengths of level 1 are 2.

There every group n has the digit v_{n−d}, and this is the digit at place n of the other row. So v_n = F(v_{n−d}). Either every count there is equal to the digit after it, or every count is equal to the digit before it. So c_{i+d} = F(c_i). As F leaves v₀ where it is, Lemma 26 says that 3 divides d, if there are at least d + 3 of these columns. In particular h ≥ d ≥ 3. And level 1 repeats after 2d columns.

**Level 2.** So the lengths repeat after 2d columns too, and by Lemma 26 so do the kinds of the groups. As no count is lone, v_n = v_{n−δ_A} with v_n in B and v_{n−δ_A} in A, and the same the other way round with δ_B. So the digits repeat after δ_A + δ_B columns. Let ℓ be the least common multiple of 2d and δ_A + δ_B. All of level 2 repeats after ℓ columns.

**Level 3.** Its lengths are the counts that level 2 writes. So they repeat after ℓ columns. Their kinds do too: without lone counts and without a 3 at a digit, 1s and 3s take turns. By Lemma 27 there is one of them among the first five columns, say at column o. The same length stands at column o + ℓ, so the number of odd lengths from o to o + ℓ − 1 is even.

These statements lose some columns at the ends: at most d + δ + 1 on the right, where δ is the larger of δ_A and δ_B, and five on the left. We want δ + 2 neighbouring columns that are the same as those ℓ further on, in the lengths, kinds and digits (at level 3 only lengths and kinds). So this many columns are enough:

> Z = ℓ + d + 2δ + 8 columns from x₁ to y₁, so L ≥ 2Z + d + 2.

**Cutting out.** Let the columns up to m, δ + 2 of them, be the same as those up to m + ℓ. Let all this be more than G columns away from both ends. Take out the columns m + 1 to m + ℓ at all three levels. *What is left is a candidate for S − ℓ that reaches 3(S − ℓ).* Look at each group. In the columns up to m nothing has changed for it. Further on, a group looks at most δ + 1 columns back. If these are now other columns than before, they carry the same digits and lengths. The kind of the group is the same. So all groups are cut as the rule demands, none has a 3 at a digit, and there are not more lone counts than before. At level 3 the digits are only needed in the first G columns, for the counts up to c_{2S}, and those columns are untouched. The first lengths are still the same in A and B. ∎

## 4. From which slip on this works

A lone count at level 1 is there in both texts. So at most E = G − h columns have a lone count at some level. Leave out G + 2 columns at each end. Then one of the at most E + 1 stretches in between has at least (S − 2(G + 2) − E)/(E + 1) columns. It is long enough as soon as

> S ≥ 2(G + 2) + E + (E + 1)(2Z + d + 2).

If 3 does not divide d, or h < 3, much shorter stretches already give a contradiction: they need less than 2G + 8 columns. Now take the largest value over all h, d and δ_A + δ_B that are possible with 3 ≤ d ≤ h, where 3 divides d, and 2h ≤ δ_A + δ_B ≤ G. Here δ ≤ δ_A + δ_B − h. Call it S₀(G):

| G | 6 | 8 | 10 | 12 | 14 |
|---|---|---|---|---|---|
| S₀ | 223 | 787 | 1,047 | 1,947 | 3,424 |

*Proof of Theorem P.* Suppose that some S ≥ 35 has a candidate that reaches 3S, with G = 12 for the digit 1 or G = 8 for the digit 3. If S ≥ S₀, cut out a period, again and again, until the slip is below S₀. A period has at most 66 columns for G = 12 and 42 for G = 8. So we stop far above 35. So there is such a candidate for a slip from 35 to S₀ − 1. But there is none:

> **[Finite]** For the digit 1, G = 12 and S = 35 to 1,946, and for the digit 3, G = 8 and S = 35 to 786, no candidate reaches 3S. ∎

## 5. What the search shows

The first program followed 119,482,336 candidates for the digit 1 and 870,544 for the digit 3. How far the best one gets depends only on S mod 6, in the whole range:

| S mod 6 | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Digit 1, G = 12: places beyond 2S | 11 | 5 | 6 | 9 | 16 | 8 |
| Digit 3, G = 8: places beyond 2S | 6 | 4 | 7 | 4 | 4 | 7 |

- **[Finite]** With a larger cap this is no longer so. For the digit 3 and G = 10 there are candidates that get to 3S − 7 when 6 divides S (tried for S = 24 to 96), and then fail. For G = 10 no candidate reaches 3S for S = 16 to 100, and for G = 12 none for S = 35 to 100. (These come from an earlier program that is not kept here.)
- G = 10 for the digit 3 would need the slips up to 1,046, roughly an hour or more on 16 cores. It has not been run, as a slightly larger cap would not change the picture.

## 6. What is left

> Show that g is at least a fixed part of S, and then exclude the pairs with many insertions as well.

Looking at a few neighbouring groups cannot give the first part. A frozen tail has no insertions at all, for ever, and it is allowed. So one has to use how the digits of one level are linked to those of the level before, over a distance that itself grows with the number of insertions.

## 7. The checks

- [few_insertions.cpp](code/melting/few_insertions.cpp) makes the search. The whole range took under 4 minutes with 24 threads. It is the manual check `slipped-digits-few-insertions-all`. CI repeats S = 35 to 100 as `slipped-digits-few-insertions`. **The slips above 100 rest on this program alone.**
- [few_insertions_second.py](code/melting/few_insertions_second.py) writes the texts out slot by slot and drops nothing early. For six small cases (S = 11 to 13) it finds the same furthest places and the same number of candidates that reach 3S. It also tries Lemma 26 on all strings of up to 10 lengths, computes S₀, and tests the cutting: from 47 real candidates it took out a period, and each time the shorter one ended in the same way, at the place moved along.

The output is in [data/few_insertions.txt](data/few_insertions.txt).

## 8. Where to look for a mistake

1. Section 3, *level 3*: are the kinds really the same after ℓ columns?
2. *Cutting out*: does a group ever look further back than δ + 1 columns, or across the cut from one level to the next?
3. Is a lone count at level 1 always counted for both texts, so that E = G − h?
4. Section 2: is it enough to stop at 3S?

[A repeating wait flips between two rows](TWO_PHASES.md) · [What an endless wait must look like](WAIT_STRUCTURE.md) · [Slipped look-and-say](README.md)
