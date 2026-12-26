# For every slip, a circle is frozen or grows for ever

**Status: draft proof, computer-assisted.** Written by Claude, asked by Parker, 26 December 2026. Not reviewed by anybody yet. The start was ChatGPT's idea: treat steps of S places and steps of 1 place as two separate directions, so that one finite check covers every slip, and use that only finitely many changes fit along a row. ChatGPT ran out of usage before it could answer, so this proof was worked out from the crumbs it left. See the [history](#history).

> **Theorem.** Take any slip S ≥ 1 and any circle of at least two runs, with digits 1, 2 and 3 and no run longer than 3. Either no step ever changes it, or it makes a new run at least once in every nine steps, for ever.

So there are no longer cycles, and no circle settles down later. Until now this was known for S = 1 to 6, one slip at a time.

It rests on two facts about rows that are endless both ways. They are facts 1 and 2 of [FROZEN_PIECES.md](FROZEN_PIECES.md), now for every slip:

- **Fact 1.** A row that makes no new run in nine steps is frozen.
- **Fact 2.** A row that is frozen after a step was frozen before it.

*Proof of the theorem.* Read the circle as an endless repeated row. If it is not frozen, it is never frozen later, by fact 2. So by fact 1 it makes a new run in any nine steps. ∎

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

This goes on for ever: all runs from p + 1 on have the length 2 and e = 1. But e_{p+1} = 1 and e_{p+2} = 1 say that w_{p+1} = l_{p+1+S} = 2 and w_{p+2} = l_{p+2+S} = 2. Neighbours differ, so this is a contradiction. (Only the runs p to p + S + 2 of Y were used.)

**So the digits and places are the same before and after.** Let e_i belong to the row before the step and e′_i to Y. Both rows make no new run, and both become Y. So e_i − e_{i+1} = e′_i − e′_{i+1} for all i, and e_i − e′_i is the same number δ everywhere.

- *δ = 0.* By (F2) for run i − 1, the length at place i + S is v_i if e_i = 1 and v_{i−1} if e_i = 0. So e gives all the lengths, and the two rows are the same.
- *δ = 1 or −1.* Then all e_i are the same, and so are all e′_i. So all lengths of Y are 2. One of e and e′ is 1 everywhere, the other 0. If e′ = 1, then all digits are the length in Y, which is 2. If e′ = 0, then by (F2) again the length at i + S is v_{i−1}, and all digits are 2. Neighbours differ, so both are impossible. ∎

This proof works for any digits.

## Fact 1, with a computer

Let a row make no new run in the steps 0 to 8. Let k_i(t) be the lengths at time t. We show that the row is frozen at time 2. By fact 2 it was then frozen from the start.

**The grid.** Let the cell (y, x) stand for the place x − yS. Then cell (y, x) sees the cells (y − 1, x) and (y − 1, x + 1), and S is gone from the rule. Every row of the grid is the whole row of runs, moved by S. What is impossible in a finite part of the grid is impossible in every row, for every slip. (Some cells may be the same place. That can only make it harder.)

**Part 1. [Finite]** *The lengths at times 2 and 3 differ at finitely many places only.* Take the rows −2 to 2 of the grid and the steps 0 to 4. Along x they are a walk in a finite graph. In a finite graph, what comes back infinitely often lies on a cycle. No cycle has a change between times 2 and 3 in row 0. The graph has at most 23,328 nodes if it is built row by row and only the cycles are kept: [no_new_run.py](code/frozen/no_new_run.py). In the end 728 nodes are left on cycles.

This is not true for the changes between times 0 and 1 or 1 and 2. Those can come back for ever as far as this graph can see.

**Part 2. [Finite]** *There is no leftmost change.* Suppose the lengths at times 2 and 3 differ somewhere. By part 1 there is a leftmost such place, say 0. A change at place i needs a change one step before at i + S or i + S + 1. So t steps later nothing changes to the left of −t(S + 1). The steps 2 to 8 are seven steps without a new run. A solver finds that this is impossible:

- for S = 1 to 20, on a finite part of the row for each slip;
- for all S ≥ 12 at once, on 13 × 13 cells of the grid. Here one uses that nothing changes in cell (y, x) at the t-th of these steps, counted from 0, if t < y, or if t = y and x < −y. For |x| ≤ 6 and |y| ≤ 6 the first holds if S ≥ 12.

So the lengths at times 2 and 3 are the same everywhere. The row at time 2 makes no new run, so it is frozen. ∎

**Nine or five?** For S = 1 to 20 five steps are enough. The solver shows that a leftmost change between times 2 and 3 is impossible in a row that makes no new run in steps 0 to 4. Four are not enough for S = 1 to 8. Whether five are enough for every slip is open here. The grid alone does not show it: it leaves out that the right end of one of its rows is the left end of another.

## What follows for the recurrence

FROZEN_PIECES.md proves for S = 1 to 5 that every circle follows a recurrence. The proof uses facts 1 and 2, for which any fixed number of steps will do, and that long frozen pieces lose more runs than they gain. For the second, [MELTING.md](MELTING.md) now has everything for every slip but one thing: *that the right end cannot wait for ever before it begins to lose runs.*

> **So the theorem on the recurrence is left with one gap for all slips: the wait.** For any single slip a finite search can close it.

For S = 6 the search is done: the wait is at most 8 steps. So the theorem and its corollary should hold for S = 6 too. That still has to be written out and reviewed.

## The checks

- Part 1: [no_new_run.py](code/frozen/no_new_run.py) is the fast check `slipped-digits-no-new-run`. The solver program tests the same thing in another way, for grids that repeat along x with a period of 2 to 14. It finds no change between times 2 and 3 either.
- Part 2: [no_new_run_sat.py](code/frozen/no_new_run_sat.py) needs the package python-sat, so it is the manual check `slipped-digits-no-new-run-sat`. One solver, one program.
- The whole of facts 1 and 2 was also confirmed directly for S = 7 with [facts_sat.py](code/frozen/facts_sat.py), and fact 1 for S = 8, with five steps in both cases.

- **[Empirical]** 104,038 random circles of 2 to 30 runs, for slips 1 to 40, up to 40 steps each, with the digits written out. The 7 that did not change were frozen from the start. No other circle went more than 4 steps without a new run. (A quick test; its program is not kept here.)

The outputs are in [data/every_slip_facts.txt](data/every_slip_facts.txt).

## History

In the night of 25 to 26 December 2026, ChatGPT burned its usage finding this. It used up its whole five-hour allowance and stopped without ever giving an answer. All that was left were two notes it had written while it was working, which Parker saved and passed on:

> "the binary encoding turns the five steps into a local constraint problem. It already rules out a changed run for slips beyond the repo's checked range. I'm now testing whether one finite check can cover every slip by treating offsets of (S) and offsets of 1 as separate coordinates.
>
> I found a promising all slip proof. A single graph with 1628 states tracks how a discrepancy propagates through 5 steps. Its recurrent components force the discrepancy to disappear at both tails. I'm checking the crutial remaining case, whether a finite patch of changes can survive between those tails."

Claude had to pick up the crumbs. Three of them carried the proof: the two separate directions became the grid, the "recurrent components" became part 1, and the "crucial remaining case" became part 2, where the leftmost change settles it. The graph with 1628 states was never seen, and the graph here is a different one. In it the changes do not vanish at the tails right away, only from time 2 on. That is why this proof needs nine steps and not five. Fact 2 by hand was not in the notes.

If ChatGPT's own proof turns up, it may well be the better one, as it was after five steps.

[Back to slipped look-and-say](README.md)
