# A repeating wait flips between two rows

**Status: draft proofs, by hand.** Found by ChatGPT, asked by Parker, 27 December 2026 ([issue 148](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/issues/148)). Claude checked every step by hand, found no gap, wrote this page and tested single steps with programs of its own. Another Claude session then read all the proofs and tested the count in section 2 with a program of its own. It found no wrong result, and two places in section 4 that needed more words, now added. No person has read it. The page continues [REPEATING_WAITS.md](REPEATING_WAITS.md) and [LINEAR_CIRCLE.md](LINEAR_CIRCLE.md) and uses their words.

## 1. What is claimed

> **Theorem M.** Let an endless wait for the slip S ≥ 1 come back exactly after P steps, with at most PS insertions in these P steps. Then the whole row comes back after 2 steps, and not after 1.

By Theorem C, if S has a slow endless wait, it has one like this. So it is enough to exclude *two* rows, A and B, that make each other.

> **Theorem N.** For every circle that is not frozen, either N_t / t tends to infinity, or from some time on N_{t+2} = N_t + G with a fixed G ≥ 1.

> **Corollary.** If some circle for the slip S does not follow a linear recurrence, then for the same S there is a circle with N_{t+2} = N_t + G for all t.

*Proof.* Theorem K gives a circle that grows linearly. Theorem N applies to it. Start it late enough. ∎

> **Bound.** In a wait as in Theorem M with a finite active part and an endless frozen tail, the active part always has fewer than 6S(14S + 27) runs. The tail repeats every g runs, where g ≤ 2S is the number of insertions in two steps. **Later:** [at most (21S² + 35S − 44)/2](SIX_WINDOWS.md), also a draft.

So for each single slip a finite search would decide whether a circle grows linearly (section 5). It is far too large to be run as it stands.

**Not claimed:** that there is no such pair of rows. That is still open for S > 34.

Theorem M needs only the rule and the number of insertions. Theorem N and the bound also rest on the five-step fact and on [MELTING.md](MELTING.md), which are drafts too.

## 2. Proof of Theorem M

Number the places from the run that waits, which is place 0. Behind its digit v₀ the next text is c₁ v₁ c₂ v₂ c₃ v₃ …, where c_j = k_{S+j} is a *count*. Its groups of equal symbols are the runs at the places 1, 2, 3, … one step later. A count that stands alone in its group is an inserted run.

In a wait c₁ always stands alone, so c₁ is neither v₀ nor v₁, and it is the next v₁. So c₁ takes the two digits other than v₀ in turns, and P is even. Call the even times A and the odd times B.

Let m_A be the first place whose length is not the same at all times A, or ∞. Let m_B be the same for B. Say m_A ≤ m_B.

**The digits before place m_A are fixed, for A and for B.** By induction on the place i. The groups up to i have fixed lengths, so group i always covers the same part of the text. For i = 1 see above. For i > 1 it either contains a digit v_j, and then j < i, as group 1 has no digit in it. Or it is a lone count c_j, and then it is the third digit, next to v_{j−1} and v_j, and again j < i. ∎

If m_A = ∞, everything is fixed for A and for B, and the theorem holds. So let m_A be finite.

**At times A many runs are inserted.** Put j = m_A − S. So c_j varies among the times A. As c₁ does not, j ≥ 2. The digits up to v_j are fixed, as j < m_A.

1. *The first m_B − 1 groups end before c_j.* They always cover the same parts of the text. If one of them contained c_j, then c_j would be equal to v_{j−1} or v_j, always the same one, or it would stand alone and be the third digit. In each case it would be fixed. This also shows that m_B is finite.
2. *So at least m_B − j of them are lone counts.* For only the j − 1 digits v₁ to v_{j−1} stand before c_j, and each group without a digit is a lone count.
3. *At least once there is one more.* Suppose there are exactly m_B − j insertions at every time A. Then all these j − 1 digits are used up in the first m_B − 1 groups, so c_j begins the next group. It cannot stand alone, as that would be one more. So c_j = v_j, which is fixed. Contradiction.

So each step from A to B inserts at least S + m_B − m_A runs, and at least one of them inserts more.

**The same for the times B.** Put Δ = m_B − m_A ≥ 0.

- *If Δ ≥ S,* each step from A inserts at least 2S runs and each step from B at least one.
- *If Δ < S,* put j′ = m_B − S. Then j′ < m_A, so the digits up to v_{j′} are fixed at the times B as well. The argument above, with A and B exchanged, gives at least S + m_A − m_B = S − Δ insertions in each step from B.

In both cases the P steps insert more than (P/2)(S + Δ) + (P/2)(S − Δ) = PS runs, or more than (P/2) · 2S = PS. Contradiction. So m_A = m_B = ∞. The row is not the same after one step, as v₁ changes. ∎

The lemma "two steps" in NO_ENDLESS_WAIT.md needed that no run ever moves by S places or more. Here that is not needed: a row that varies more has to pay for it with insertions.

## 3. What melting costs

> **Lemma 24.** Take two long frozen stretches of a circle, one after the other, or one stretch and its own next copy around the circle. Let the *gap* be the number of runs between the right end of the first and the left end of the second. Once the first has lost runs in a step, the gap grows by at least T − 1 in the next T steps, as long as both keep at least S + 2 frozen runs.

*Proof.* By statements 2 and 3 of MELTING.md, each of these steps is good or neutral. A good step gives S + 1 runs to the gap. A neutral one gives S runs, and one more is inserted behind the first run that is not frozen, which stands in the gap. So the gap gets at least (S + 1)T runs. The second stretch takes in at most ST + 1. ∎

So the number of neutral steps in a row need not be bounded here.

## 4. Proof of Theorem N

Suppose N_t / t does not tend to infinity. Then N_T ≤ CT for some C and for T as large as one likes. A is now the margin of fact 1 for finite rows.

1. *Few active runs.* If a run is not frozen, then in the next five steps there is an insertion among the A runs before it, itself, the A runs behind it, and what comes from them. Give each insertion to the run at time t from which it comes. It then counts for at most 2A + 1 runs. So at most (2A + 1)(N_{t+5} − N_t) runs are not frozen, once the circle is large. On average over the times up to such a T this is bounded. So there is a b ≥ 1 such that exactly b runs are not frozen on a set of times of positive upper density.
2. *Walls and islands.* At these times there are b gaps between the runs that are not frozen, some perhaps empty. Take the largest k for which there is a D such that at least k of the gaps have at most D runs, on a set of times of upper density α > 0. As the circle grows for ever, k < b. For every M > D the times at which k + 1 gaps have at most M runs have density 0. Leave them out. The upper density is still α, and now b − k gaps, the *walls*, have more than M runs, and the others at most D. The *islands* between the walls have at most W = b(D + 1) runs. An island begins and ends with a run that is not frozen. So if the wall before it waits, its first run is the run that waits, place 0 of section 2.
3. *Three equal moments.* Write down the islands in their order, each with the first S + 2 runs of the wall behind it. There are at most H such records, and H does not depend on M. Let R = W + 5. Take first L with 2HR/L < α, and then M very large compared with 2^L (W + S). Some L times in a row contain more than 2HR of our times, so 2H + 1 of them at distances of at least R. So three of them, x < y < z, have the same record.
4. *The walls are the same ones.* In these L steps a wall loses at most L(S + 1) runs, so a long core remains. Two walls never join: the runs that were between them would then be far from both ends of one long frozen stretch, so by fact 2 for finite stretches they would come from runs that were frozen before the step. But then the two walls were one stretch already. A gap between them at most doubles in a step and gets S + 1 more runs, so no new wall can form in it. So at the times y and z the walls are the old ones, and all islands have at most W runs.
5. *No wall melts.* If a wall lost runs in a step between x and y, or gained one run at its right end, which makes it lose runs in the next step, then by Lemma 24 the gap behind it would have grown by at least R − 2 = W + 3 at time z. But it has at most W runs. So from x to y all right ends wait.
6. *It goes on for ever.* As long as they wait, an island and the first S + 2 runs of the wall behind it decide the next island (Lemma 10). They also decide whether its first run waits. The wall before the island stays frozen whatever its own digits are: of the island it asks only for the first digit and the lengths at the places 0 to S, and these do not change in a wait. So it does not matter behind which wall an island stands. At time y all of this is as it was at time x, perhaps with the islands moved around the circle by some places. So the same steps follow again and again, and the walls only grow. After some number P of steps each island is itself again.
7. *Two steps.* An island that comes back has given all its insertions to the wall behind it, always the same block. Put endless copies of this block behind it. Each finite beginning of this row occurs in the circle at some time, so the row is an endless wait that comes back after P steps. By MELTING.md its wall takes in at most kPS + 1 runs in kP steps, for every k. So there are at most PS insertions in P steps, and Theorem M applies. So all islands come back after two steps, and N_{t+2} − N_t is fixed. It is positive, as each wait inserts a run in every step. ∎

## 5. How large the active part can be

Take a wait as in Theorem M, with a finite active part followed by an endless frozen tail. Let g be the number of insertions in two steps. So g ≤ 2S. After two steps the row is the same and the old tail stands g places further on. So the tail repeats every g runs, from its first run on.

> **Lemma 25.** Every frozen stretch inside the active part has at most 2S + 2 runs.

*Proof.* Suppose one has at least 2S + 3, and cannot be made longer. In a step it loses at most S + 1 runs at its right end, so its first run is still frozen after two steps. This run has moved by at least 2 and at most g ≤ 2S places. So it still stands inside the same places, where the same stretch stands again. So the stretch comes back to itself every two steps, and in between it keeps at least S + 2 runs.

- *If it ever loses runs,* the gap between it and the tail grows without bound, by Lemma 24. But the row comes back.
- *If not,* it waits in each step, as gaining a run would make it lose some in the next step. So its last run is always the same one. But that run moves to the right in each step. Contradiction. ∎

*Proof of the bound.* Take 2A + 2S + 3 neighbouring runs of the active part. If nothing were inserted among them in five steps, the middle 2S + 3 would be frozen, against Lemma 25. In five steps there are at most 3g − 1 insertions, as each of the two kinds of step makes at least one. So the active part has fewer than 3g(2A + 2S + 3) runs. With A = 6S + 12 (from Theorem E, which uses a finite check) this is at most 6S(14S + 27). ∎

**A finite search for each S.** So for a fixed S there are finitely many pairs of rows to try. Draw an arrow from one such wait U to another V, or to itself, if frozen runs can be put before V, one after the other, until they look like the first run and the first S + 1 lengths of the wall of U. (A frozen run to be put before a stretch must have a digit other than the first digit v there. If c is the length at place S of the stretch, the new digit or v must be c.)

> A circle that is not frozen and grows linearly exists for S exactly if these arrows contain a closed path.

*Proof.* If there is such a circle, take it at a late time in the proof of Theorem N. Its islands and walls form a closed path. For the other direction build the circle from the active parts and the frozen runs between them. If a path is short, make it longer by whole periods of the wall. It goes on as in section 7 of LINEAR_CIRCLE.md. ∎

## 6. What is left

> Show that for no S there are two rows A and B with these properties: each makes the other; both have the same digit, 1 or 3, at place 0 and the same lengths at the places 0 to S; both insert a run right behind place 0; and both end in an endless frozen tail.

By Theorem D at least one of them has a run beyond place S that is not frozen. Such a pair also needs [more than 12 insertions in two steps](FEW_INSERTIONS.md) for the digit 1, and more than 8 for the digit 3, whatever S is (a later draft). Without the condition on the lengths such pairs do exist, for S = 5, 9, 13, … (section 4 of REPEATING_WAITS.md).

## 7. The checks

[two_phases.py](code/melting/two_phases.py) tests three single steps. CI runs it as `slipped-digits-two-phases`, and the output is in [data/two_phases.txt](data/two_phases.txt).

- **[Finite]** The count in steps 1 to 3 of section 2, on all pairs of texts with up to 5 counts, the same digits and the same first count.
- **[Empirical]** Lemma 24, on random circles made mostly of frozen pieces. Each run carries a name, so nothing is assumed about where it goes. The bound T − 1 is reached.
- **[Finite]** The rule for putting a frozen run before a stretch, against the text written out, for S = 1 to 5.

ChatGPT's five scripts are in the issue. Claude ran them too, and got the numbers given there. None of this tests the theorems as a whole, as no endless wait is known.

## 8. Where to look for a mistake

1. Section 2, step 1: do the first m_B − 1 groups really always cover the same parts of the text at the times A?
2. Section 4, step 3: H and R must not depend on M.
3. Section 4, step 6: the islands may come back in another place of the circle.
4. Lemma 25: is it really the same stretch after two steps?

[Slow endless waits](REPEATING_WAITS.md) · [Only a circle that grows linearly can be in the way](LINEAR_CIRCLE.md) · [Slipped look-and-say](README.md)
