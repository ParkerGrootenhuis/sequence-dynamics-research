# Slow endless waits: what is left of them

**Status: draft proofs, by hand.** Asked by Parker, 26 December 2026. Theorem C is Claude's. ChatGPT read it line by line and found no fatal gap; its corrections are in. Theorem D was found by Claude and ChatGPT at the same time, from two sides, and both proofs are here. Each has checked the other's half and found no gap. Theorem E is ChatGPT's; Claude checked every margin in it and counted the paths again with a program of its own. No person has read any of this. The page continues [FAST_WAITS.md](FAST_WAITS.md) and uses its words: *endless wait*, *slow*, *anchor*, and the compact set K of all endless waits. It also uses fact 1 of [EVERY_SLIP_FACTS.md](EVERY_SLIP_FACTS.md), the left end in [MELTING.md](MELTING.md) and the mirror in [NO_ENDLESS_WAIT.md](NO_ENDLESS_WAIT.md).
## What is claimed

> **Theorem C.** Let S ≥ 1. If S has a slow endless wait, it has one with these properties:
> 1. The whole endless row at place 0 and behind it is *exactly* the same again after p steps, for some p ≥ 1.
> 2. It is a finite active part, followed by one block g of G runs that repeats for ever.
> 3. It inserts G runs in p steps, and G ≤ pS. So on average it makes at most S new runs in a step.

> **Corollary (nothing in between).** Let m_n be the smallest number of insertions that an endless wait can make in n steps. If S has an endless wait, then m_n / n either tends to a rational number of at most S, or it grows without bound.

> **Theorem D.** For no slip S ≥ 1 is there an endless wait in which every inserted run, at all times, lands at one of the places 1 to S. Nor is there one in which every run beyond place S is frozen at all times. (The two conditions mean the same.)

> **Theorem E (ChatGPT).** Every endless wait makes a new run at one of the places S + 1 to S + X at some time, with X = 18S + 24.

Theorems D and E are about all endless waits, slow or not. Theorem D takes the place of Theorem B in FAST_WAITS.md.

By the corollary, the number S + 1 in the definition of "slow" does not matter. Any other fixed number that is at least S gives the same slips.

**Not claimed:** that there is no slow endless wait. That is still open for S > 34.

## 1. The tail is fixed, and the rest is a finite machine

A row with finitely many insertions in five steps is frozen from some place on, by fact 1. A run asks only for runs to its right. So an endless frozen tail stays as it is for ever, and only grows at its left end. Call the runs before the tail the *active part*, and let a_t be their number. (The last one is not frozen.)

> **Lemma 10.** The active part and the first S + 1 runs of the tail at time t decide the same things at time t + 1.

*Proof.* The last active run asks for lengths up to the (S + 1)-st tail run. So all that comes from the active part is known. In the new row we have to see where the tail begins now. Whether a new run is frozen depends on the S + 1 runs behind it. For the last one before the old tail these are the S + 1 known ones. So this is known too, and with it the first S + 1 runs of the new tail. ∎

> **Lemma 11.** If a_t does not tend to infinity, the wait gives one with the properties in Theorem C.

*Proof.* Then some state of Lemma 10 comes back, at the times t and t + p. From t on the states repeat every p steps. In each period the tail gains the same block g, of G runs, at its left end. So at time t + jp the row is the active part, then g repeated j times, then the tail of time t. For j → ∞ this tends to R = active part, g, g, g, … . K is closed, so R belongs to an endless wait. After p steps R is the active part, one more g, and the old g, g, …: the same row. (Of the first wait we only know that its *states* repeat. Its own old tail need not. It is R that repeats as a whole.) The number of insertions in p steps is G, as the active part has the same size again. By MELTING.md the left end of a frozen stretch gains at most ST + 1 runs in T steps. For T = jp this says jG ≤ jpS + 1 for all j, so G ≤ pS.

*It is slow, if time 0 is chosen well (ChatGPT).* Let d_j be the number of insertions in step j. Start right after a step at which the sum of the numbers d_j − S so far is as large as it gets in one period. The sum over a whole period is G − pS ≤ 0. So from there on it never gets above that value again, and N_n(R) ≤ nS for all n. ∎

## 2. The active part cannot run away

Let N_n(x) be the number of insertions of x in the first n steps, and m_n its minimum over K. Starting again after n steps gives another member of K, so m_{n+k} ≥ m_n + m_k. So m_n / n tends to its supremum r. As there is a slow wait, r ≤ S + 1.

> **Lemma 12.** There is an x in K with N_n(x) ≤ nr for all n.

*Proof.* As in Lemma 3. If not, there is an N by compactness such that every x has N_n(x) > nr for some n ≤ N. Both sides then differ by at least δ, the smallest of the numbers ⌊nr⌋ + 1 − nr for n ≤ N, as N_n(x) is a whole number. There are finitely many of them, so δ > 0, also if r is not rational. Doing this again and again gives m_T ≥ rT + δ(T/N − 1) − rN. Then m_T / T would tend to more than r. ∎

> **Lemma 13.** For this x the number a_t does not tend to infinity.

*Proof.* Suppose it does. Put X_n = N_n(x) − nr ≤ 0. Choose times t_i → ∞ such that X_n ≤ X_{t_i} + 1/i for all n ≥ t_i. (There are such times, as X is bounded above.) So from t_i on, x makes at most nr + 1/i insertions in n steps, for every n. Let y in K be a limit of the histories of x, started at the times t_i of a suitable subsequence. Then N_n(y) ≤ nr, so y has finitely many insertions in n steps.

Fix n. All insertions of y in these n steps come before some place L. For large i the row of x at time t_i makes the same ones there. *It also makes others further out:* at each time its last run that is not frozen lies at place a_t − 1, as far out as we like. Take a row of neighbouring runs that begins right behind L and goes at least A runs past that one. If it made no new run in five steps, all but A of its runs at each end would be frozen, by fact 1 for finite rows. For large i the run at a_t − 1 is not among the A at either end, and it is not frozen. So there is at least one insertion beyond L in every five steps. Together

> nr + 1/i ≥ N_n(y) + ⌊n/5⌋ ≥ m_n + ⌊n/5⌋.

Divide by n and let n grow: r ≥ r + 1/5. That is impossible. ∎

Lemmas 11 to 13 prove Theorem C. For the corollary use r < ∞ in place of r ≤ S + 1: then too there is a wait with G ≤ pS, so r ≤ S; and r = G/p. Indeed m_n ≤ N_n(R) gives r ≤ G/p. And the states of x repeat from some time on, with G insertions in every p steps. So N_n(x) is nG/p up to a bounded error, and N_n(x) ≤ nr gives G/p ≤ r. ∎

## 3. New runs beyond place S (Theorem D)

**Frozen stretches.** For neighbouring frozen runs k_i = 2 + e_i − e_{i+1}, where each e is 0 or 1. So among their lengths the 3s and the 1s take turns, with only 2s between them. In particular **1 1 and 3 3 never occur.** And an endless frozen tail is never 2 2 2 … from some place on: then all e_i would be equal, and by the rule all digits there would be 2.

For v₀ = 2 there is no endless wait (ChatGPT). For S ≤ 7 there is none by search. So let v₀ be 1 or 3, and S ≥ 8.

> **Lemma 14 (ChatGPT).** In any row, a run that was inserted in the last step is not part of an endless frozen tail.

*Proof.* It has the length 1. So the next length in the tail that is not 2 is a 3, and there is one. In the text the inserted run is a count alone, so the next group begins at a digit. Groups of length 2 keep it that way. So the group of length 3 begins at a digit, which is impossible. ∎

So if all runs beyond S are frozen at all times, no run is ever inserted there.

> **Lemma 15 (Claude).** If in an endless wait all inserted runs land at the places 1 to S, then all runs beyond S are frozen at all times.

*Proof.* The number D of insertions is the same in every step, as they are the counts that stand alone in the groups 1 to S. The group 2 contains the digit v₁. So 1 ≤ D ≤ S − 1. A run that stands beyond S after a step stood D places further left before it.

No run is inserted beyond S. So by fact 1 for finite rows all runs beyond place S + A + 1 are frozen, at all times. Suppose a run r stands at i ≥ S + 1 at time t, and its length changes in the step from t to t + 1. At time t − 1 it stood at i − D ≥ 1 and asked for the lengths at i − D + S and i − D + S + 1. These places are beyond S. So the runs there stand at i + S and i + S + 1 one step later, and that is where r asks at time t. So r asks *the same two runs* both times. As its length changed, one of these two changed its length in the step from t − 1 to t. At time t − 1 it stood at i + S − D or further, so at i + 1 or further.

So a change at a place needs a change one step earlier, at least one place further on. Go back until the place is beyond S + A + 1. There nothing changes. So nothing beyond S ever changes, and as nothing is inserted there, all is frozen. ∎

*Proof of Theorem D.* By the two lemmas we may assume both conditions. Then the lengths c_i(t) at the places S + i move along by D places: c_{i+D}(t + 1) = c_i(t) for i ≥ 1. Let F be the mirror, which exchanges the two digits other than v₀.

1. *All the c_i are mirrored:* c_i(t + 1) = F(c_i(t)) for all i ≥ 1. For i ≤ D the count c_i lies in the groups 1 to S, as D counts stand alone there. So this is the mirror lemma. And if it holds for i, then c_{i+D}(t + 1) = c_i(t) = F(c_i(t − 1)) = F(c_{i+D}(t)).
2. *No two neighbours are equal.* Being frozen, they could only be 2 2. One step later there is 3 3 at the same places if v₀ = 1, and 1 1 if v₀ = 3. Both are impossible.
3. *So there is no 3.* A group of length 3 is c_i v_i c_{i+1} with three equal symbols.
4. *So there is at most one 1,* and from some place on the tail is 2 2 2 …, which is impossible. ∎

### How far out? (Theorem E, by ChatGPT)

**A number for fact 1.** *In fact 1 for finite rows one can take A = 6S + 12.* The proof in EVERY_SLIP_FACTS.md walks along a graph, one state for each place. In its big component C the lengths at places j + S do not change and nothing is inserted. A walk that leaves C never comes back. **[Finite]** On a path of components outside C there are at most 7 single states and 2 of the twelve other components, and a walk stays in one of those for at most S + 2 places. So before C and after it there are at most 7 + 2(S + 2) = 2S + 11 places each. The first state needs the 3S + 1 places before it, and C speaks of the lengths S places further on. So from the left end at most (3S + 1) + (2S + 11) + S = 6S + 12 runs are not known to be frozen. At the right end there are fewer.

*Proof of Theorem E.* We may take v₀ = 1 or 3 and S ≥ 8. Suppose that no run is ever inserted at the places S + 1 to S + X, where X = 2A + 6S = 18S + 24. New runs further out are allowed. As in Lemma 15, 1 ≤ D ≤ S − 1, and all runs that stay at places up to S + X move on by D places in a step.

1. *A frozen piece at all times.* In five steps the runs at the places S + 1 to S + X − 5S move by less than 5S, so no run is inserted between them. By fact 1 those at the places S + A + 1 to S + X − 5S − A = S + A + S are frozen. These are S neighbouring places.
2. *Back to place S + 1.* Suppose a run at a place from S + 1 to S + A changes its length. As in Lemma 15 this needs a change one step earlier, at least 1 and at most S places further on. Going back, one cannot jump over the S frozen places, and has to land in them. That is a contradiction. So all runs at the places S + 1 to S + A + S are frozen, at all times.
3. *The mirror.* As in the proof of Theorem D, the lengths there are mirrored in each step, and no two neighbours are equal. The groups S + 1, S + 2 and S + 3 are made of symbols c_i and v_i with i far below A + S. So they do not have the length 3. This holds at all times. So c₁, c₂ and c₃ are never 3.
4. *Three places are enough.* If v₀ = 1, the mirror exchanges 2 and 3. So they are never 2 either, and there is 1 1 1. If v₀ = 3, it exchanges 1 and 2. So at one of two neighbouring times at least two of the three are 1, with no 3 between them. Both are impossible for frozen runs. ∎

**[Finite]** The true X seems to be much smaller. All ways to cut the groups 1 to S were tried for v₀ = 1 and 3 and S = 2 to 17, and followed until a run is inserted beyond S or a contradiction comes up. That happened at place 2S + 1 or before, every time.
## 4. Such rows do exist without the waiting

**[Finite]** Drop the condition that the lengths at the places 0 to S stay the same. Then there are rows that come back. For S = 5:

> 3¹ 1¹ 2¹ 3¹, then 1¹ 2³ 1² 3² for ever (the small number is the length)

comes back after 2 steps, with 2 insertions in each. **The same row does so for S = 5, 9, 13, 17, …,** as its tail repeats every 4 runs. This was checked with the text written out, for S up to 61. ChatGPT repeated it.

So the following are **false**, and no proof can rest on them:

- An active part next to a frozen tail always grows.
- A row with an insertion behind place 0 in every step cannot come back.

**How close to a wait do they come?** Take two rows, each made from the other, with a run inserted behind place 0 in both steps. In a wait no place from 1 to S has another length in the second row. All choices of these lengths were tried for S = 1 to 9:

| S | Pairs that go on | Places from 1 to S where the lengths differ |
|---|---|---|
| 5 | 1 | 2 |
| 7 | 2 | 2 and 3 |
| 9 | 1 | 6 |
| 1 to 4, 6, 8 | 0 | |

**Later:** [PAIRS.md](PAIRS.md) has all such pairs up to S = 28, and says why some come back every few slips.

(At S = 2 one choice, with 1 place that differs, was left undecided. All of these pairs have the digit 3 at place 0.) The length at place 0 is not counted here. It follows from the one at place S, and for S = 5 it differs too. So such a pair can miss a wait by as little as two of the places 1 to S. A proof has to use nearly all of these lengths.

## 5. What is left

By Theorems C and D: if S has a slow endless wait, there is a row "active part, g, g, g, …" that

- is the same again after p steps, where p is even, as c₁ changes in every step and has two values;
- makes G ≤ pS new runs in these p steps;
- keeps the lengths at the places 0 to S in every step, and makes a new run behind place 0;
- in at least one of the p steps makes a new run beyond place S, and by Theorem E at S + 18S + 24 or before.

> Show that there is no such row.

**Later (27 December 2026):** [such a row always comes back after two steps](TWO_PHASES.md), by a draft proof of ChatGPT, also if runs move by S places or more. So p = 2 is the only case.

If no run ever moves by S places or more in one step, everything repeats after two steps (the lemma "two steps" in NO_ENDLESS_WAIT.md). So p = 2 is the first case. Theorem D does not go further as it stands: when runs are inserted beyond S, the groups there are cut in different ways at different times, and different parts of the row move by different amounts.

## 6. The checks

- [repeating_waits.py](code/melting/repeating_waits.py): all 12,240 pieces of 2 to 5 runs that can be frozen, with what they ask for (3s and 1s take turns); new runs in random rows (in a frozen stretch that begins with one there is never a 3); and the row that comes back, for S = 1 to 61.
- [near_waits.cpp](code/melting/near_waits.cpp): the table in section 4.
- [beyond_s.cpp](code/melting/beyond_s.cpp): the cuts in section 3, about 3.9 million. It also tests on all of them that D ≤ S − 1 and that the digits and counts are mirrored, beyond S for the digits up to the first new run there.

- [new_runs_bound.py](code/melting/new_runs_bound.py): the paths outside C for Theorem E. The longest stay is even a little shorter, 2S + 9 places for S = 1 to 200.

CI runs all four as `slipped-digits-repeating-waits`. The output is in [data/repeating_waits.txt](data/repeating_waits.txt). Theorem C and Lemma 15 as a whole cannot be tried on an example, as no endless wait is known.

## 7. Where to look for a mistake

1. Theorem E: the margins in step 1, and the count 6S + 12. (Lemma 15, on whether r asks the same two runs, was checked by ChatGPT.)
2. Lemma 13: are the insertions beyond L really additional to those of y?
3. Lemma 11: the bound ST + 1 of MELTING.md is used for an endless stretch. ChatGPT found that its proof only looks at the left end.

[Fast endless waits do no harm](FAST_WAITS.md) · [What an endless wait must look like](WAIT_STRUCTURE.md) · [Slipped look-and-say](README.md)
