# Only a circle that grows linearly can be in the way

**Not needed for the main proof any more.** [The proof in one piece](PROOF.md) goes a shorter way. This page is part of [another way in](EVERY_SLIP.md#another-way-in-a-circle-that-grows-linearly).

**Status: draft proofs, by hand.** Asked by Parker, 26 December 2026. By ChatGPT and Claude, in turns. ChatGPT found Lemma 19, Theorem I, the circle that grows linearly and how to glue it. Claude checked these, wrote them out, closed two gaps in the outline of Theorem K, and found Lemmas 20 to 23. ChatGPT read the drafts of sections 2 to 7 and found no gap; its clarifications are in. It has not read Lemma 23. Another Claude session then read the final text, sections 1 to 8 without the tables. It found no gap, and asked for more words at three places, which are in. The definition of X in step 2 of Theorem I was changed after that. It read the new one too, found no gap, and tried it on 24,000 random rows (its program is not kept here). No person has read any of it. The page continues [CHAINS_OF_WAITS.md](CHAINS_OF_WAITS.md) and uses the words of [FAST_WAITS.md](FAST_WAITS.md) and [MELTING.md](MELTING.md). (Theorems G, H and J were in drafts and were dropped.)

## 1. The claim

Circles are made of 1s, 2s and 3s and have no run longer than 3. N_t is the number of runs after t steps.

> **Theorem K.** Let a circle for the slip S have waits that end, but are as long as one likes. Then for the same S there is a finite circle that is not frozen, and numbers P ≥ 1 and G ≥ 1, with N_{t+P} = N_t + G for all t ≥ 0.

> **Corollary.** If for a slip S no circle grows linearly in this way, then every circle for S follows a linear recurrence.

*Proof of the corollary.* Then for each circle there is a C such that a run that makes C wait steps in a row goes on for ever. This is all that FAST_WAITS.md needs in place of Lemma 5, circle by circle (CHAINS_OF_WAITS.md, section 3). ∎

So one simple question is left: **is there a circle whose number of runs grows linearly?** For S ≤ 34 there is none, as it would contain endless waits.

**Later (27 December 2026):** [one can take P = 2](TWO_PHASES.md), by a draft proof of ChatGPT.

Such a circle would itself follow a recurrence. It is not the counterexample. But if there is none, there is no counterexample either.

## 2. Words

J is a frozen stretch that keeps at least S + 2 frozen runs during the time considered. Then everything to its left goes on as in front of an endless wall. Call this the *protected* row: what is left of J, and the first S + 2 runs of J. Distances are counted from the left end of J, which moves. The *parent* of an inserted run is the run it was inserted behind. Every other run is its own parent.

> **Lemma 19 (ChatGPT).** The left end of J gains at least ⌊T/2⌋ runs in T steps. The same holds for the stretch right before a run p that makes only wait steps, also if it is empty at first.

*Proof.* Let q be the run right before the stretch. What it sees does not change: for p, the lengths at the places 0 to S stay the same. If nothing is inserted behind q, its new length was computed from what it still sees, so it is frozen after the step. If (d, 1) is inserted, this run sees d at distance S + 1. So nothing is inserted behind it in the next step, and after that step its length is right. So it is frozen after two steps. ∎

## 3. No late arrivals

> **Theorem I (ChatGPT's idea).** For each S and d there is a number L = L(S, d) such that the following holds. Let J be long from time s to time t. Then every run that is not frozen and at most d places before J at time t comes from one of the L runs before J at time s.

There may be any number of other long stretches before J, which grow and melt.

*Proof.* Suppose not. Then for each m > d there is an example in which a line of parents and children starts more than 2m places before J and ends, not frozen, at most d places before J.

1. *Few insertions.* Let g be the distance of this line. Take the time from the last moment with g ≥ 2m to the first one after it with g ≤ m. Let it have T steps. J takes in at most ST + 1 runs in T steps, so T ≥ (m − 1)/S. The insertions between the line and J number at most ST + 1, as g has become smaller. If the line goes on in an inserted run, that run was not between the line and J, so nothing is counted wrongly.
2. *A limit.* Let X be the set of all rows that are endless to the left and end with S + 2 runs, the *wall*, of which the first is frozen and the run before it is not. (The first one asks only for lengths among these S + 2.) In a step on X the lengths in the wall are kept as they are, and all runs before it follow the rule. They ask only for lengths up to the (S + 1)-st run of the wall, so these are known. Then the first run of the wall is still frozen. By MELTING.md at most S + 1 runs before it are gained, and which ones depends only on runs nearby. Look at the new row from its new left end, up to S + 2 runs on. It is in X again. So X is compact, and one step is a continuous map of X into itself. The rows of the examples are in X and follow this map, as J is long during all this time. Take the average over the T moments, and a limit for m → ∞. This gives a probability on X that one step does not change. The mean number of insertions within R places of the wall is at most S for every R, so also on the whole row. So with probability 1 only finitely many runs are inserted in the next five steps.
3. *Frozen on the left.* So by fact 1 for finite rows, the row is frozen from some place on to the left. With probability 1 it looks like this: an endless frozen stretch P, then the first run p behind P that is not frozen, then finitely many runs, then the wall.
4. *P does not melt.* What MELTING.md says of the right end also holds for a stretch without a left end, as its proof only looks at runs near the right end. If P ever loses a run at its right end, it loses at least ST + ⌊T/(n + 1)⌋ in the next T steps. The wall gains at most ST + 1. So the gap between them would tend to infinity. That has probability 0, as the gap is finite and its distribution does not change in time. If a wait of p ended, the next step would be a loss. So p waits for ever, with probability 1.
5. *Back to the examples.* So for some b there is a row z of at most b runs and a wall, beginning with a run p that waits for ever, that has positive probability. Whether p waits depends only on z. So z occurs in the examples for all large m, at a moment when g ≥ m > b.
6. *The end.* From then on p waits as long as J is long, and our line is before p. Until the line comes within d places of J at least (m − d − 1)/S steps go by. By Lemma 19 the stretch before p then has at least (m − d − 1)/(2S) − 1 runs, and a run before p that is not frozen is before all of these. For large m that is more than d, a contradiction. ∎

The proof gives no value for L.

## 4. What a very long wait looks like

> **Lemma 20.** Take waits that end, of runs p in rows for the slip S, and in each a part of the wait, so that the lengths of these parts tend to infinity. Then, for a suitable subsequence, there are a finite row z, which begins with p and ends with the first S + 2 runs of a wall, and numbers b and δ > 0 such that:
>
> - in front of a wall, z comes back exactly after some steps, p waits for ever, and p is never more than b places before the wall;
> - for each B, for all late enough members of the subsequence, z followed by B more frozen runs stands at p at a fraction of at least δ of the moments in the part.

*Proof.* Look at the row from p on, as place 0, 1, 2, … . During the wait one step is a continuous map F on such rows. Average over the moments of the part, and take a limit. This gives a probability μ that F does not change, and with probability 1 all steps are wait steps. Let f_n be the number of runs inserted behind the places 0 to n in the next step, and f the number in the whole row.

*The mean of f_n is at most S + 1, for every n (in this form by ChatGPT).* Suppose it is more. By Birkhoff's theorem there is a set of rows with positive probability on whose orbits the average of f_n is more than S + 1. So the sums of f_n − (S + 1) along such an orbit tend to infinity, and never fall below some −c. Take a row that agrees with this one at the places 0 to n + S + 1 + c. By Lemma 4 (agreement), a step takes away at most S + 1 known places and gives back at least f_n. So at least the places 0 to n + S + 1 stay known for ever. So p waits for ever in *every* row with this beginning. There are countably many finite beginnings, so one of them has positive probability. So it occurs in our waits. But they end. Contradiction.

*So there is a wall.* So the mean of f is at most S + 1 too. So with probability 1 f is finite, also over five steps. By fact 1 the row is frozen from some place on, without an end. That is a wall for ever. What stands between p and the wall, together with the first S + 2 runs of the wall, decides its own future. These are countably many states, and the map keeps a probability on them. So with probability 1 the state lies on a cycle. Let z be one with positive probability δ′, let b be the largest distance on its cycle, and δ = δ′/2. ∎

## 5. When p began to wait

> **Lemma 21.** Let z and b be as in Lemma 20. There is a T such that the following holds. Let J be long from time s to time u, and let z stand at p, with J as its wall, at time u. Then p began to wait before s + T.

*Proof.* Let Z_t be the L(S, b) runs before J and the first S + 2 runs of J. By Theorem I, Z_t decides for all later times what is not frozen within b places of J, and all behind it. There are finitely many such Z, say N. If u < s + N, any T ≥ N will do. If not, there are times s ≤ a < a + P ≤ s + N with the same Z, and what we see within b places of J repeats with the period P from time a on. So at the times u − P, u − 2P, … ≥ a also z stands before J. Let p₁, p₂, … be its first runs. Where p_{j+1} stands after P steps depends only on z. So p_j is always the same run as p_{j+1}, or always further left, or always further right. So they are all the same run, or all different.

- *The same:* then p has waited since before a + P.
- *All different:* each waits from its own time on, and is never more than b places before J. So at time u all of them stand within b places of J. So there are at most b of them, and u ≤ a + (b + 1)P. ∎

This is where staircases vanish: in a staircase the old waiting places must move away from the wall, but z never does.

## 6. The chain

Fix a circle whose waits that end are as long as one likes. Its stretches at the start have bounded length. We look at a sequence of such waits, of p_0, with lengths tending to infinity, and pass to subsequences. "Bounded" means the same bound for the whole sequence, and "large" means that it tends to infinity.

For the right end p_i of a stretch J_i let the wait go from σ_i to φ_i, its last wait step. *Birth* of a long stretch is the last time at which its ancestor had fewer than H runs, or the start of the circle. From its birth on it only waits until φ_i, and then melts.

> **Lemma 22.** For each s there are p_0, …, p_s and J_1, …, J_s, times u_i and τ_i, such that J_{i+1} begins at a bounded distance behind p_i at time u_{i+1}, τ_0 > τ_1 > … > τ_s, τ_i ≤ φ_i, τ_i ≤ u_i for i ≥ 1, and τ_s − σ_i is large for all i ≤ s.

*Proof.* Start with τ_0 = φ_0 − 1, which is below φ_0. Let p_0, …, p_l be found, and let D be the smallest of the numbers τ_l − σ_i, i ≤ l. It is large. Use Lemma 20 for p_l, with the last D/2 steps before τ_l. It gives z, b and a time u_{l+1} in this part, not among the last δD/8 steps, at which z stands at p_l, followed by a large number of frozen runs. They belong to a stretch J_{l+1}.

- *It is temporary.* Otherwise p_l would wait for ever.
- *It is large.* At the start of the circle, and at its birth, it was bounded. It gains at most S(steps) + 1 runs. So p_{l+1} waited for a large number W of steps.
- *τ_{l+1}.* If p_{l+1} still waits at time u_{l+1}, put τ_{l+1} = u_{l+1}. If J_{l+1} melts already, put τ_{l+1} = φ_{l+1}.

In the first case τ_{l+1} − σ_i ≥ D/2 for i ≤ l, and τ_{l+1} − σ_{l+1} is large. In the second case τ_{l+1} − σ_{l+1} = W. By Lemma 21, σ_l is at most T after the birth of J_{l+1}. By Lemma 19 this birth is at most 2H + 2 steps after σ_{l+1}. (If the birth is the start of the circle, it is not after σ_{l+1} at all.) So σ_l ≤ σ_{l+1} + bounded. The same holds for each earlier link, so σ_i ≤ σ_{l+1} + bounded for all i ≤ l. So τ_{l+1} − σ_i ≥ W − bounded, which is large. ∎

*The gaps are bounded.* Let I be the time from 2H + 2 steps after the last of the σ_i up to τ_s. It is large. During I all J_1, …, J_s are long, and p_0, …, p_{s−1} wait. As τ_s ≤ u_{i+1}, Theorem I says: during I, p_i was always one of the first L(S, b_i) runs before J_{i+1}. This closes gap 2.

## 7. The circle

Take s = 3^{S+2} + 1. During I the state of the *active part* number i is what stands from p_i to J_{i+1}, with the first S + 2 runs of J_{i+1}. As the gaps are bounded and I is large, there are two times t and t + P in I at which all active parts are the same as before.

The digit of p_i and the lengths at the places 0 to S from it never change during its wait. There are at most 3^{S+2} possibilities. So two of p_0, …, p_{s−1}, say p_i and p_l with i < l, have the same ones.

**Glue (ChatGPT).** Read the first circle as an endless repeated row. At time t take the runs behind p_i up to p_l, and close them to a circle. So p_l is now followed by what followed p_i. The digits fit, as p_i and p_l have the same one.

*It goes on as it did in the row.* As long as all the stretches J_{i+1}, …, J_l in it are long, each active part decides its own next state, and its first run waits. This holds for p_l too, as what follows it is the active part of p_i. As each p waits, the stretch right before it stays frozen: it only asks for the digit of p and the lengths at its places 0 to S. For J_l these are the same as in the row. So all this stays true in the next step, and so for ever.

After P steps all active parts are the same again, and the stretches have grown. So N_{t+P} = N_t + G with a fixed G. The same holds from each later time on, as the growth at the left end of a stretch depends only on the active part before it. Each p inserts a run in every step, so G ≥ P ≥ 1. ∎

## 8. How much this helps

It replaces long temporary waits, which are hard to describe, by one finite circle that comes back to itself but for longer frozen stretches. ChatGPT's remark: it would be enough to show that every circle that is not frozen grows *faster than linearly*. We know that it grows at least linearly, as it makes a new run in any five steps.

But the question is probably about as hard as before:

> **Lemma 23.** Take a slow endless wait that comes back exactly (Theorem C): a run p, a finite active part, a wall. Read a frozen stretch from right to left. Its *state* is the first digit and the first S + 1 lengths, and it decides which frozen runs can be put before it. If one can get from the state of p (its digit and the lengths at the places 0 to S) to the state of the wall, then there is a circle that grows linearly, with only one active part.

*Proof.* Put p, its active part, and then the frozen runs of this path, which end right before p again. Now the wall is followed by p itself. If the path is short, make it longer: the wall grows and comes back to its state, so its state lies on a cycle. The rest is as in section 7. ∎

**[Finite]** For S = 1 to 11 a program looked at all states. "Waiting ends" are the states with digit 1 or 3 that satisfy the two conditions on k₀ and k₁ in the proof of Lemma 18. Most of them do not occur in real waits. "Closed" means that one cannot leave the part to the left.

| S | Parts of the graph with cycles | Waiting ends | Of these, can reach each part |
|---|---|---|---|
| 1, 3, 5 | one | 2, 18, 162 | all |
| 2 | 6; 6 closed | 6 | 4; 6 |
| 4 | 31; 11 closed | 54 | 49; 54 |
| 6 | 171; 16 closed | 486 | 462; 486 |
| 7 | 533; 6 closed | 1,458 | 1,442; 1,458 |
| 8 | 820; 21 closed | 4,374 | 4,259; 4,374 |
| 9 | 2,095; 23 closed | 13,122 | 13,005; 13,122 |
| 10 | 3,647; 26 closed | 39,366 | 38,885; 39,366 |
| 11 | 8,323; 28 closed; 28 closed | 118,098 | 117,390; 117,640; 117,848 |

So nearly every waiting end can be joined to every kind of wall. These slips have no endless waits, so this only shows a pattern. If it goes on, a circle that grows linearly exists about exactly when a slow endless wait exists. ChatGPT found the same parts with its own program, and went on to S = 15.

**What an active part leaves behind (ChatGPT).** Let an active part come back after P steps, and let the wall behind it have grown by G runs. Each time the same G runs are added. So these G runs, closed to a circle, are a frozen circle for the slip S mod G. By Lemma 19, G is at least ⌊P/2⌋. **[Finite]** Frozen circles with G runs exist only for these slips:

| G | 2, 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|
| S mod G | none | 1, 2 | 1, 2, 3 | 1, 4 | none | 1 to 6 | 1 to 7 | 1, 2, 3, 6, 7, 8 | 1, 5, 9 |

So G is at least 4, and not 7.

## 9. The checks

[linear_circle.py](code/melting/linear_circle.py) has three parts. CI runs it as `slipped-digits-linear-circle`, with the first table up to S = 8; the output is in [data/linear_circle.txt](data/linear_circle.txt).

- It makes the two tables of section 8.
- **[Empirical]** It puts random rows, half of them made of frozen pieces, in front of a wall, for ten slips from 1 to 30. The left end always gained at least one run in two steps (Lemma 19), and never more than ST + 1 in T steps. Runs that were not frozen and stood near the wall never came from far away (Theorem I).

This cannot test the hard case, as no endless wait exists for S ≤ 34. Lemmas 20 to 22 and Theorem K have no computer check. The other Claude session tried the cut of section 7 on waits that end: 514 times, in 1,063 steps, nearly all for S = 1 to 4. The glued row always went on as before, as long as the waits lasted. (Its program is not kept here.)

## 10. Where to look for a mistake

1. Theorem I, step 2: does one step really take X into itself, and is it continuous, seen from the moving end?
2. Lemma 20: z has positive probability, but walls in the examples are finite. Is "for each B" used correctly?
3. Lemma 21: is the state z at time u − kP really in front of the same J, and is it decided by Z?
4. Lemma 22: each new link of the chain passes to a subsequence. The other Claude session trusts this step least, though it found nothing wrong.
5. Section 7: the glued circle when i and l are neighbours, so that it has only one active part.

[Long temporary stretches need long chains of waits](CHAINS_OF_WAITS.md) · [Slow endless waits](REPEATING_WAITS.md) · [Slipped look-and-say](README.md)