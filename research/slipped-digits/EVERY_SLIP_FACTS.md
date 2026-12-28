# For every slip, a circle is frozen or grows for ever

**Status: the theorem is [checked in Lean](lean/README.md), for every whole number as a slip. Facts 1 and 2 for endless rows are a draft proof, computer-assisted.** Lean has the two facts for circles only, which is all the theorem needs. Asked by Parker, 26 December 2026. The proof of fact 1 is ChatGPT's. Claude checked it by hand against the rule and wrote a second program for its graph. Fact 2 and an [earlier proof](#an-earlier-proof-with-nine-steps) of fact 1 with nine steps are Claude's. ChatGPT read both and found no gap. Another Claude session then read everything as a third reader. It found no gap either, and got the same graph with a program of its own. No person has read it yet. How it came about is under [History](#history).

> **Theorem.** Take any slip S ≥ 1 and any circle of at least two runs, with digits 1, 2 and 3 and no run longer than 3. Either no step ever changes it, or it makes a new run at least once in every five steps, for ever.

The proof never uses S ≥ 1, so S = 0 is included. Negative slips are [mirror images](README.md#what-matters-is-the-distance) of these, so the theorem holds for every whole number.

So there are no longer cycles, and no circle settles down later. Until now this was known for S = 1 to 6, one slip at a time. Five is the best possible number: [four steps are not enough](#four-steps-are-never-enough), for any slip.

It rests on two facts about rows that are endless both ways. They are facts 1 and 2 of [FROZEN_PIECES.md](FROZEN_PIECES.md), now for every slip:

- **Fact 1.** A row that makes no new run in five steps is frozen.
- **Fact 2.** A row that is frozen after a step was frozen before it.

*Proof of the theorem.* Read the circle as an endless repeated row. If it is not frozen, it is never frozen later, by fact 2. So by fact 1 it makes a new run in any five steps. ∎

## Words

They are those of [MELTING.md](MELTING.md#words). Run i has the digit v_i and the length k_i. If no new run is made, the digits and places stay, and

> k_i becomes 1 + [k_{i+S} = v_i] + [k_{i+S+1} = v_i].

Nothing is inserted behind run i exactly if k_{i+S+1} is v_i or v_{i+1} (F2). In that case put e_i = [k_{i+S} = v_i]. Then [k_{i+S+1} = v_i] = 1 − e_{i+1}, and

> k_i becomes 2 + e_i − e_{i+1}.

A frozen row satisfies this with the same k_i on both sides.

## Fact 2, by hand

Let the row Y after the step be frozen, with digits w_p, lengths l_p and e_p = [l_{p+S} = w_p].

**No run was inserted in the step.** Suppose Y has an inserted run at place p, behind the old run i. Its length is 1, so e_p = 0 and e_{p+1} = 1. The next run comes from the old run i + 1.

- *Run p + 1.* The inserted digit d = k_{i+S+1} is not v_{i+1}. So the near count of the old run i + 1 was not its digit, and l_{p+1} ≤ 2. But l_{p+1} = 2 + 1 − e_{p+2} ≥ 2. So l_{p+1} = 2 and e_{p+2} = 1. The far count k_{i+S+2} must have been v_{i+1}. So nothing was inserted behind run i + 1.
- *Run p + 2* comes from the old run i + 2. Its near count was k_{i+S+2} = v_{i+1}, which is not its own digit. So again l_{p+2} ≤ 2, and again it is at least 2.

This goes on for ever: all runs from p + 1 on have the length 2 and e = 1. But e_{p+1} = 1 and e_{p+2} = 1 say that w_{p+1} = l_{p+1+S} = 2 and w_{p+2} = l_{p+2+S} = 2. Neighbours differ, so this is a contradiction. (Only the equations of the runs p to p + S + 2 of Y were used. They look at runs up to p + 2S + 3.)

**So the digits and places are the same before and after.** Let e_i belong to the row before the step and e′_i to Y. Both rows make no new run, and both become Y. So e_i − e_{i+1} = e′_i − e′_{i+1} for all i, and e_i − e′_i is the same number δ everywhere.

- *δ = 0.* By (F2) for run i − 1, the length at place i + S is v_i if e_i = 1 and v_{i−1} if e_i = 0. So e gives all the lengths, and the two rows are the same.
- *δ = 1 or −1.* Then all e_i are the same, and so are all e′_i. So all lengths of Y are 2. One of e and e′ is 1 everywhere, the other 0. If e′ = 1, then all digits are the length in Y, which is 2. If e′ = 0, then by (F2) again the length at i + S is v_{i−1}, and all digits are 2. Neighbours differ, so both are impossible. ∎

This proof works for any digits.

## Fact 1, with a small graph

This proof is ChatGPT's. Let a row make no new run in the steps 0 to 4. Let k_i(t) be the lengths at time t and e_i(t) the numbers above. Two formulas hold at every step t from 0 to 4:

> (A) k_i(t + 1) = 2 + e_i(t) − e_{i+1}(t).
>
> (B) k_{i+S}(t) = v_i if e_i(t) = 1, and v_{i−1} if e_i(t) = 0. (This is (F2) for run i − 1.)

**The states.** Stand at place j and look at the three places j, j − S and j − 2S, each one step later than the one before. For r = 0, 1, 2 write down

- the pair p_r = (e_{j−rS}(r), e_{j−rS}(r + 1)), and
- the digit u_r = v_{j−(r+1)S−1}.

There are 4³ · 3³ = 1728 possible states. S is in the places, but not in the list of states.

**The arrows.** Let (p, u) belong to place j and (q, v) to place j + 1. By (A), the pair L_r = 2 + p_r − q_r (entry by entry) holds the lengths at place j − rS at the times r + 1 and r + 2. These are the counts that (B) speaks of for the run i = j − (r + 1)S, whose digit is v_r, and whose left neighbour has the digit u_r. So

- u_r and v_r differ, and both entries of L_r are u_r or v_r;
- for r = 0 and 1, the pair of the numbers [entry of L_r = v_r] is p_{r+1}, as that is the meaning of e.

For r = 2 the second entry is a length at time 4. That is where the fifth step is needed. Every row without a new run in five steps is an endless walk along these arrows, for every S. (Some places may be the same. That can only make it harder.)

**[Finite]** *The graph.* 1,628 states are touched by an arrow, and there are 5,424 arrows, none from a state to itself. Call two states *connected* if one can go from each to the other. This splits the states into 1,406 single ones, twelve groups of 4, 5 or 12 states, and one group C of 138.

- In C both entries of every pair p_r are equal.
- Each of the twelve other groups has an r for which p_r is (0, 1) in all its states, or (1, 0) in all its states.

**A row cannot stay in one of the twelve groups.** Suppose it is there for S + 3 places in a row. Then there are places i to i + S + 2 at which e(r) is constant and e(r + 1) is the other constant. By (A) the lengths at i + S and i + S + 1 are 2 at time r + 1. By (B) at time r + 1, if the constant is 1, then v_i = v_{i+1} = 2. If it is 0, then v_{i−1} = v_i = 2. But neighbours differ.

**So the whole row is in C.** Once a walk leaves a group it can never come back. So far enough to the left it stays in one group for ever, and far enough to the right too. By what was just shown, and as single states have no arrow to themselves, both are C. A walk that begins in C and ends in C has never left it. So e_i(0) = e_i(1) for *every* place i. By (B) the lengths at times 0 and 1 are the same everywhere, and no run was made. So the row is frozen. ∎

This last step is what makes the proof short. A patch of changes in the middle of the row cannot hide, because the group at its left and the group at its right are the same.

## An earlier proof with nine steps

This one is Claude's, and was found first. It is kept because it reaches fact 1 in another way. Here a row makes no new run in the steps 0 to 8. We show that the row is frozen at time 2. By fact 2 it was then frozen from the start.

**The grid.** Let the cell (y, x) stand for the place x − yS. Then cell (y, x) sees the cells (y − 1, x) and (y − 1, x + 1), and S is gone from the rule. Every row of the grid is the whole row of runs, moved by S. What is impossible in a finite part of the grid is impossible in every row, for every slip. (Some cells may be the same place. That can only make it harder.)

**Part 1. [Finite]** *The lengths at times 2 and 3 differ at finitely many places only.* Take the rows −2 to 2 of the grid and the steps 0 to 4. Along x they are a walk in a finite graph. In a finite graph, what comes back infinitely often lies on a cycle. No cycle has a change between times 2 and 3 in row 0. The graph has at most 23,328 nodes if it is built row by row and only the cycles are kept: [no_new_run.py](code/frozen/no_new_run.py). In the end 728 nodes are left on cycles. Keeping only the cycles after each row is allowed here: far enough out on either side, an endless walk uses only arrows that lie on cycles, and we ask only about what happens there.

This is not true for the changes between times 0 and 1 or 1 and 2. Those can come back for ever as far as this graph can see.

**Part 2. [Finite]** *There is no leftmost change.* Suppose the lengths at times 2 and 3 differ somewhere. By part 1 there is a leftmost such place, say 0. A change at place i needs a change one step before at i + S or i + S + 1. So t steps later nothing changes to the left of −t(S + 1). The steps 2 to 8 are seven steps without a new run. A solver finds that this is impossible:

- for S = 1 to 20, on a finite part of the row for each slip;
- for all S ≥ 12 at once, on 13 × 13 cells of the grid. Here one uses that nothing changes in cell (y, x) at the t-th of these steps, counted from 0, if t < y, or if t = y and x < −y. For |x| ≤ 6 and |y| ≤ 6 the first holds if S ≥ 12.

So the lengths at times 2 and 3 are the same everywhere. The row at time 2 makes no new run, so it is frozen. ∎

**Five steps.** For S = 1 to 20 the solver shows the same with five steps, one slip at a time. That agrees with the proof above.

## Four steps are never enough

*By Claude, 26 December 2026; [checked in Lean](lean/README.md).* The five in the theorem is the best possible number, for every slip:

> **For every S ≥ 1 there is a circle that makes no new run in four steps and makes one in the fifth.**

*Proof.* As long as a circle of N runs makes no new run, it still has N runs, with the same digits. The rule asks run i for the lengths of the runs i + S and i + S + 1, counted round the circle. So only the remainder of S by N matters. With N = 4, four circles are enough for all slips:

| S mod 4 | Digits | Lengths at the start and after 1, 2, 3 and 4 steps |
|---|---|---|
| 0 | 1 2 3 2 | 2133 → 2132 → 2123 → 2222 → 1313 |
| 1 | 2 1 2 3 | 2221 → 3221 → 3212 → 2222 → 3131 |
| 2 | 3 2 1 2 | 1222 → 1223 → 2123 → 2222 → 1313 |
| 3 | 3 2 1 2 | 3123 → 3122 → 2123 → 2222 → 1313 |

Each step can be checked by hand: run i gets the length 1, and 1 more for each of the two lengths it asks for that equals its digit. No run is made as long as the second of these lengths is the digit of run i or of run i + 1. In the fifth step this fails somewhere in each line. ∎

A solver found the circles. It tried every circle size from 2 to 24 with every remainder; 4 is the smallest size that has an example for each remainder. The fast check `slipped-digits-four-steps` runs [four_steps.py](code/frozen/four_steps.py): it goes through the table, and as a test it also writes the digits out and groups them again for S = 1 to 400.

## What follows for the recurrence

FROZEN_PIECES.md proves for S = 1 to 5 that every circle follows a recurrence. The proof uses facts 1 and 2, for which any fixed number of steps will do, and that long frozen pieces lose more runs than they gain. For the second, [MELTING.md](MELTING.md) now has everything for every slip but one thing: *that the right end cannot wait for ever before it begins to lose runs.*

> **So the theorem on the recurrence is left with one gap for all slips: the wait.** For any single slip a finite search can close it.

This is done for S = 1 to 34 in [NO_ENDLESS_WAIT.md](NO_ENDLESS_WAIT.md).

## The checks

- **Lean:** [the theorem and the four-step examples](lean/README.md), for every whole number as a slip. This is the manual check `slipped-digits-five-steps-lean`.
- The graph: [five_steps.py](code/frozen/five_steps.py) is ChatGPT's program, and [five_steps_second.py](code/frozen/five_steps_second.py) is Claude's, written from the text. They print the same numbers. They are the fast checks `slipped-digits-five-steps` and `slipped-digits-five-steps-second`.
- **[Empirical]** For S = 1 to 6 and 8 a solver made about 48,000 finite rows without a new run in five steps, with changes near their ends. Played again from the rule, their 2.5 million steps from place to place were all arrows of the graph. (A quick test; its program is not kept here.)
- The earlier proof, part 1: [no_new_run.py](code/frozen/no_new_run.py) is the fast check `slipped-digits-no-new-run`. The solver program tests the same thing in another way, for grids that repeat along x with a period of 2 to 14. It finds no change between times 2 and 3 either.
- The earlier proof, part 2: [no_new_run_sat.py](code/frozen/no_new_run_sat.py) needs the package python-sat, so it is the manual check `slipped-digits-no-new-run-sat`. One solver, one program.
- The whole of facts 1 and 2 was also confirmed directly for S = 7 with [facts_sat.py](code/frozen/facts_sat.py), and fact 1 for S = 8, with five steps in both cases.

- **[Empirical]** 104,038 random circles of 2 to 30 runs, for slips 1 to 40, up to 40 steps each, with the digits written out. The 7 that did not change were frozen from the start. No other circle went more than 4 steps without a new run. (A quick test; its program is not kept here.)

The outputs are in [data/every_slip_facts.txt](data/every_slip_facts.txt) and [data/four_steps.txt](data/four_steps.txt).

## History

In the night of 25 to 26 December 2026, ChatGPT burned its usage finding this. In Parker's words: "ChatGPT 6.3 Astra burned all it's remaining usage in one prompt". It used up its whole five-hour allowance and stopped without ever giving an answer. All that was left were two notes it had written while it was working, which Parker saved and passed on. Word for word, from a screenshot:

> "The binary encoding turns the five steps into a local constraint problem. It already rules out a changed run for slips beyond the repo’s checked range. I’m now testing whether one finite check can cover every slip by treating offsets of (S) and offsets of 1 as separate coordinates."
>
> "I found a promising all-slip proof. A single graph with 1,628 states tracks how a discrepancy propagates through five steps. Its recurrent components force the discrepancy to disappear on both tails. I’m checking the crucial remaining case, whether a finite patch of changes can survive between those tails."

Claude had to pick up the crumbs. Three of them carried the proof: the two separate directions became the grid, the "recurrent components" became part 1, and the "crucial remaining case" became part 2, where the leftmost change settles it. The graph with 1628 states was not in the notes, and the one in the earlier proof is a different one. In it the changes do not vanish at the tails right away, only from time 2 on. That is why that proof needs nine steps and not five. Fact 2 by hand was not in the notes.

**Later the same day** ChatGPT was back. It rebuilt its graph, with 1,628 states as in the note, and finished the proof. The "crucial remaining case" turned out to need no search at all: both tails lie in the same group, so the walk between them does too. It needs five steps where Claude's needed nine, and no solver, so it is now the main proof here.

Claude's check found one slip in the wording: ChatGPT wrote that S + 2 places in one of the twelve groups are already impossible, but the reason it gave needs S + 3. For endless rows that makes no difference. (For S = 1 to 6 a solver finds S + 1 places at most, so the smaller number seems to be true as well.)

[Back to slipped look-and-say](README.md)
