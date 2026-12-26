# For slip 1, every circle follows a recurrence

**Status: draft proof, computer-assisted.** Written by Claude and not yet read by anyone else. The finite checks were done with two different programs each; the argument that joins them has had no independent reader.

> **Theorem (slip 1).** Take any circle of at least two runs, with digits 1, 2 and 3 and no run longer than 3. Either one step does not change it, or it grows for ever, at least exponentially. In both cases its lengths satisfy a linear recurrence with integer coefficients and leading coefficient 1 from some generation on.

So the growth rate of every such circle is an algebraic integer. Until now this was known [start by start](CLOSED_WALKS.md#a-finite-certificate). In short: only *frozen pieces* could prevent a recurrence. They cannot appear from nothing, and those that are there melt faster than they grow.

**What it does not say.** It does not say that all circles grow at the same rate, gives no useful bound for the order, and does not cover other digits, longer runs, lines, or slips from 2 on.

## Setting

A row is a sequence of runs (digit, length); neighbouring digits differ. A circle is read as a row that repeats for ever both ways. One step of slip 1 turns run i, with digit v, into a run of v of length 1 + [c = v] + [d = v], where c and d are the lengths of runs i + 1 and i + 2. If d is neither v nor the digit of run i + 1, a **new run** (d, 1) follows it. So what becomes of a run depends only on itself and the two runs to its right.

A row is *frozen* if a step does not change it. The windows of three runs that occur in frozen rows are the *frozen windows*; there are 15. A row is frozen exactly if all its windows are, and the frozen rows are the chains, in any order, of the four blocks

`11331222` · `1122133222` · `112212233222` · `112232233222`

A *frozen piece* is a stretch all of whose windows are frozen. In a circle that is not frozen every frozen piece is finite, and has a longest extension.

## Four finite facts

**Fact 1. A stretch that makes no new run in five steps is frozen, but for at most 7 runs at its left end and 9 at its right end.** Four steps are not enough.

**Fact 2. A stretch that is a frozen piece after one step was one before, but for at most 2 runs at its left end and 4 at its right end.** So frozen pieces do not appear from nothing.

**Fact 3. The left end of a long frozen piece gains at most 71 runs in 70 steps.** In one step it gains at most 2, in two steps at most 3.

**Fact 4. The right end of a long frozen piece loses at least 98 runs in 70 steps.** In a single step it can stay where it is, but it never gains.

Facts 1 and 2 are found by building all such stretches from right to left. Only the first few runs matter for what can stand further left, so this ends: there are at most 33,696 different beginnings.

For facts 3 and 4 a *state* holds the end of the piece and the next W runs outside it. One step decides the new end and some of the runs outside it; runs that are not decided may be **anything**. So every real course of events is a path between states, and the least loss over all paths of T steps is a lower bound for the real one. With W = 7 this gives nothing for fact 4, as an end that never moves cannot be ruled out. With W = 8 it does, over 41,990,400 states:

| Steps | 1 | 8 | 9 | 10 | 20 | 40 | 70 | 100 |
|---|---|---|---|---|---|---|---|---|
| Right end loses at least | 0 | 0 | 1 | 3 | 19 | 53 | 98 | 143 |
| Left end gains at most | 2 | 9 | 10 | 11 | 21 | 41 | 71 | 101 |

## Proof

**1. A circle that is not frozen never becomes frozen.** If the whole row is frozen after a step, fact 2, used for longer and longer stretches of the repeated row, says that the whole row was frozen before.

**2. Long frozen pieces get shorter.** Let the circle not be frozen, and let m(t) be the number of runs of its longest frozen piece in generation t. *If m(t + 70) ≥ 150, then m(t) ≥ m(t + 70) + 27.*

- Take a longest frozen piece of generation t + 70 and go back step by step. By fact 2 the middle of a long frozen piece was frozen before. Let its parent be the longest frozen piece around that middle.
- In the inside of the parent nothing changes, so all that happens is at its two ends, and facts 3 and 4 describe it. In one step the left end gains at most 2 and the right end gains nothing. So each parent has at most 2 runs fewer than its child, and all 70 ancestors have at least 150 − 140 = 10 runs. That is enough for the states, which look at the last 5 runs of the piece.
- Over the 70 steps the piece gained at most 71 runs at the left and lost at least 98 at the right. So its ancestor in generation t was at least 27 runs longer.

**3. They end up short.** Follow m(t), m(t + 70), m(t + 140), … . While a value is 150 or more, the one before it was at least 27 larger, so there are finitely many such values. After a value below 150 none of 150 or more can follow. So from some generation T on, all frozen pieces have fewer than 150 runs.

**4. New runs appear everywhere.** Let t ≥ T. By fact 1 a stretch that makes no new run in five steps has at most 149 + 7 + 9 = 165 runs. So every stretch of 166 runs makes at least one new run in the next five steps. In particular the number of runs grows at least exponentially.

**5. A certificate.** Take five steps as one. That is again a [local rule](CLOSED_WALKS.md#setting), with k = 10. A stretch of 1,660 runs contains ten separate stretches of 166, so it makes at least 1,670 runs. Let r = 1,671 and let E be the set of all stretches of r runs in the generations from T on. It is finite. Take e in E. Its first r − 10 runs decide their own images. The runs from the second to the (r − 10)-th are 1,660, so they make at least 1,670 runs. So e alone determines every stretch of r runs that begins in the image of its first run. Those stretches occur five generations later, so they are in E.

This is what the [finite certificate](CLOSED_WALKS.md#a-finite-certificate) asks for. So there is one polynomial P, with integer coefficients and leading coefficient 1, whose recurrence holds along t, t + 5, t + 10, … for every t ≥ T. Then the lengths satisfy the recurrence with polynomial P(x⁵). ∎

E is not computed, and need not be: that it is finite is enough. The number T depends on the start, since a circle can begin with a frozen piece of any length.

## Other slips

[code/frozen/machine.py](code/frozen/machine.py) answers two of the questions for rows that are endless both ways:

| S | No new run in five steps: frozen? | Frozen after a step: frozen before? | Frozen rows |
|---|---|---|---|
| 0 | yes | | none |
| 1, 2, 3, 4 | yes | yes | yes |

In each case four steps are not enough. So **for S = 1 to 4 a circle as in the theorem is either frozen from the start or grows for ever**: there are no longer cycles, and no circle settles down later. For S = 0 there is nothing to melt, so steps 4 and 5 give a recurrence for every such circle, which [Conway's theorem on a circle](CIRCLE_THEOREM.md) says more precisely.

**Open:**

- Facts 3 and 4 for S = 2, 3 and 4. They would give the theorem for those slips.
- Why five steps, for each of these slips? Is it five for every slip? S = 5 was too large for this program.
- Do all growing circles of slip 1 grow at the same rate?

## Checks

- **Two programs for each fact.** Facts 1 to 3 by [listing.py](code/frozen/listing.py), which lists stretches. The two-way endless forms of facts 1 and 2 also by [machine.py](code/frozen/machine.py), which uses finite automata. Fact 4 by [melt.cpp](code/frozen/melt.cpp). Facts 3 and 4 also by [melt_second.py](code/frozen/melt_second.py), written separately for a graphics card. All numbers that can be compared agree. The programs are by the same author, so a shared mistake in the reasoning is possible.
- **The rule.** listing.py compares the run form with writing out the words, on 3,638 random circles.
- **Real rows [Empirical].** About 70,000 neighbours were tried on each side of real frozen pieces, changed step by step to make the melting slow or the gain large. None broke a bound. The largest gains found were 2, 3, 11 and 21 runs in 1, 2, 10 and 20 steps, which is the bound. The least loss found in 70 steps was 101 runs; the bound is 98.

## Reproducing

`python3 code/frozen/listing.py` takes about 12 seconds. `g++ -O3 -march=native -fopenmp -std=c++17 -o melt code/frozen/melt.cpp && ./melt 8 70` takes about 10 seconds and 800 MB. `python3 code/frozen/machine.py S` takes seconds for S up to 3 and half a minute for S = 4. CI runs these, except S = 4, as `slipped-digits-frozen-pieces` and `slipped-digits-frozen-melt`. `python3 code/frozen/melt_second.py 100` needs PyTorch and is run by hand. The outputs are in [data/frozen/results.txt](data/frozen/results.txt).

[Slipped look-and-say](README.md) · [Few stretches force a recurrence](CLOSED_WALKS.md) · [Conway's theorem on a circle](CIRCLE_THEOREM.md) · [Research index](../README.md)
