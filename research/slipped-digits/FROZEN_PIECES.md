# For slips 1 to 5, every circle follows a recurrence

**Status: draft proof, computer-assisted.** Written by Claude and not yet read by a person. The proof is written out for slip 1 and has been reviewed as described here. [Slips 2 to 5](#slips-2-to-5) were added later. ChatGPT read that part for S = 2 to 4 and found no gap. S = 5 uses the same argument with new certificates. Another Claude session reviewed that, found no gap, and confirmed facts 1 and 2 for S = 5 and 6 with a solver. It also made the certificates for both ends at S = 5 again and checked them, with the same results. Every finite check was done with two different programs. ChatGPT and another Claude session read the argument in its first form. Both found the same gap in step 2 and nothing else wrong, and both made finite checks again with programs of their own. The step now follows ChatGPT's repair, and the [common recurrence](#one-recurrence-for-all) is ChatGPT's too. The other Claude session then read these two new parts and found no gap.

> **Theorem (slip 1).** Take any circle of at least two runs, with digits 1, 2 and 3 and no run longer than 3. Either one step does not change it, or it grows for ever, at least exponentially. In both cases its lengths satisfy a linear recurrence with integer coefficients and leading coefficient 1 from some generation on.

So the growth rate of every such circle is an algebraic integer ([step 8 there](CLOSED_WALKS.md#theorem); that the rate exists as a limit is shown [below](#one-recurrence-for-all)). Until now this was known [start by start](CLOSED_WALKS.md#a-finite-certificate). In short: only long *frozen pieces* could prevent a recurrence. Long ones cannot appear from nothing (short ones can), and those that are there melt faster than they grow.

**What it does not say.** It does not say that all circles grow at the same rate, gives no useful bound for the order of the recurrence, and does not cover other digits, longer runs, lines, or slips from 6 on. (Slips 6 to 34 [came later](NO_ENDLESS_WAIT.md).)

## Setting

A row is a sequence of runs (digit, length); neighbouring digits differ. A circle is read as a row that repeats for ever both ways. One step of slip 1 turns run i, with digit v, into a run of v of length 1 + [c = v] + [d = v], where c and d are the lengths of runs i + 1 and i + 2. If d is neither v nor the digit of run i + 1, a **new run** (d, 1) follows it. So what becomes of a run depends only on itself and the two runs to its right.

A row is *frozen* if a step does not change it. The windows of three runs that occur in frozen rows are the *frozen windows*; there are 15. A row is frozen exactly if all its windows are, and the frozen rows are the chains, in any order, of the four blocks

`11331222` · `1122133222` · `112212233222` · `112232233222`

A *frozen piece* is a stretch all of whose windows are frozen. In a circle that is not frozen every frozen piece is finite, and has a longest extension.

## Four finite facts

**Fact 1. A stretch that makes no new run in five steps is frozen, but for at most 7 runs at its left end and 9 at its right end.** Four steps are not enough.

**Fact 2. A stretch that is a frozen piece after one step was one before, but for at most 2 runs at its left end and 4 at its right end.** So long frozen pieces do not appear from nothing. Short ones do.

**Fact 3. The left end of a long frozen piece gains at most 71 runs in 70 steps.** In T steps it gains at most T + 1, for every T up to 70.

**Fact 4. The right end of a long frozen piece loses at least 98 runs in 70 steps.** In a single step it can stay where it is, but it never gains.

Facts 1 and 2 are found by building all such stretches from right to left. Only the first few runs matter for what can stand further left, so this ends: there are at most 33,696 different beginnings.

For facts 3 and 4 a *state* holds the end of the piece and the next W runs outside it. One step decides the new end and some of the runs outside it; runs that are not decided may be **anything**. So every real course of events is a path between states, and the least loss over all paths of T steps is a lower bound for the real one. With W = 7 this gives nothing for fact 4, as an end that never moves cannot be ruled out. With W = 8 it does, over 41,990,400 states:

| Steps | 1 | 8 | 9 | 10 | 20 | 40 | 70 | 100 |
|---|---|---|---|---|---|---|---|---|
| Right end loses at least | 0 | 0 | 1 | 3 | 19 | 53 | 98 | 143 |
| Left end gains at most | 2 | 9 | 10 | 11 | 21 | 41 | 71 | 101 |

## Proof

**1. A circle that is not frozen never becomes frozen.** If the whole row is frozen after a step, fact 2, used for longer and longer stretches of the repeated row, says that the whole row was frozen before.

**2. Every long frozen piece has a parent.** Read the circle as an endless repeated row. The *block* of a run is what it becomes in one step: one or two runs. Call a frozen piece *maximal* if it cannot be extended at either end. Let J be a maximal frozen piece after the step, of at least 45 runs. *Then there is a maximal frozen piece P before the step, all of whose runs but the last two stay as they are, and J is the maximal frozen piece around them.*

- J may cut through a block at each end. Leave those out: the other blocks in J come from a stretch I of at least (45 − 2)/2, so at least 22 runs.
- What I decides by itself lies in J, so it is frozen. By fact 2, I without 2 runs on the left and 4 on the right was a frozen piece, of at least 16 runs. Let P be its maximal extension.
- All runs of P but the last two stay as they are and make no new run. So at least 14 of the 16 runs are still there and lie in J.
- What stays of P is frozen and shares these runs with J. Two frozen pieces that share two runs or more form one frozen piece, as frozen is decided by windows of three. So J, being maximal, contains all that stays of P. ∎

So J and P differ only at their ends: the left end is where fact 3 follows it, and the right end where fact 4 does.

**3. Long frozen pieces get shorter.** Let the circle not be frozen, and let m(t) be the number of runs of its longest frozen piece in generation t. *If m(t + 70) ≥ 150, then m(t) ≥ m(t + 70) + 27.*

- Take a longest frozen piece of generation t + 70 and go back from parent to parent. Over any number of steps up to 70 the left end gains at most 71 runs and the right end gains nothing. So every ancestor has at least 150 − 71 = 79 runs. That is more than 45, so the next parent exists, and all 70 of them do.
- Over the 70 steps the piece gained at most 71 runs at the left and lost at least 98 at the right. So its ancestor in generation t was at least 27 runs longer.

**4. They end up short.** Follow m(t), m(t + 70), m(t + 140), … . While a value is 150 or more, the one before it was at least 27 larger, so there are finitely many such values. After a value below 150 none of 150 or more can follow. So from some generation T on, all frozen pieces have fewer than 150 runs.

**5. New runs appear everywhere.** Let t ≥ T. By fact 1 a stretch that makes no new run in five steps has at most 149 + 7 + 9 = 165 runs. So every stretch of 166 runs makes at least one new run in the next five steps. Let the circle have N runs, and add up what the N stretches of 166 runs beginning at each of them make. Each run is counted 166 times, also if N is below 166 and the stretches go round more than once. So the number of runs after five steps is at least 167/166 · N, and it grows at least exponentially.

**6. A certificate.** Take five steps as one. That is again a [local rule](CLOSED_WALKS.md#setting), with k = 10: a new run counts as made by the run it follows, so the images of separate stretches are separate, and as no image is empty, each step looks at most two runs further. A stretch of 1,660 runs contains ten separate stretches of 166, so it makes at least 1,670 runs. Let r = 1,671 and let E be the set of all stretches of r runs in the generations from T on. It is finite. Take e in E. Its first r − 10 runs decide their own images. The runs from the second to the (r − 10)-th are 1,660, so they make at least 1,670 runs. So e alone determines every stretch of r runs that begins in the image of its first run, even at the last run of that image, where 1 + 1,670 = r runs are needed. Those stretches occur five generations later, so they are in E.

This is what the [finite certificate](CLOSED_WALKS.md#a-finite-certificate) asks for. So there is one polynomial P, with integer coefficients and leading coefficient 1, whose recurrence holds along t, t + 5, t + 10, … for every t ≥ T. Then the lengths satisfy the recurrence with polynomial P(x⁵). ∎

E is not computed, and need not be: that it is finite is enough. The number T depends on the start, since a circle can begin with a frozen piece of any length.

## One recurrence for all

This is ChatGPT's addition.

> **Corollary.** There is **one** linear recurrence that the lengths of *every* circle of the theorem satisfy from some generation on. Only the generation from which it holds depends on the start. And there are only finitely many growth rates.

*Proof.* Let E now be the union of the sets E of all circles that are not frozen, each from its own generation T on. It still consists of stretches of 1,671 runs, so it is finite. What follows from a stretch depends on that stretch only, so E is again a certificate, with one matrix M for all of them. If P is its characteristic polynomial, every growing circle follows the recurrence with P(x⁵) in the end, and with the factor x − 1 the frozen ones do too.

For the rates, let v be the vector of counts of one circle. The entries of Mʲv add up to a number whose j-th root tends to the largest spectral radius ρ among the strongly connected parts of M that can be reached from v. It cannot be more, and by going to that part along a fixed path and using its positive left eigenvector it is not less, for every j, also if the part is periodic. The number of runs never falls, which takes care of the four generations in between, and the length is between one and three times the number of runs. So the lengths grow at the rate ρ^(1/5), and M has finitely many strongly connected parts. ∎

For slips 1 and 2 there is only one rate, by a later [draft proof](GROWTH_RATE.md). For the other slips it is not known whether there is more than one; all circles that were computed have the same one.

## Slips 2 to 5

> **Theorem.** For S = 2, 3, 4 and 5 the theorem and the corollary hold as well, with a recurrence of its own for each slip.

Now a run depends on itself and the S + 1 runs to its right, the frozen windows have S + 2 runs, and the last S + 1 runs of a frozen piece can change.

**The two ends, for any number of steps T.** Here the bounds are not for one fixed number of steps. A certificate gives them for all T at once:

| S | In T steps the left end gains at most | In T steps the right end loses at least | More is lost than gained from T = | Lines in the certificates (left, right) |
|---|---|---|---|---|
| 1 | T + 1 | (5T − 46)/4 | 51 | 417; 1,519 |
| 2 | 2T + 1 | (9T − 86)/4 | 91 | 4,123; 23,369 |
| 3 | 3T + 1 | (13T − 157)/4 | 162 | 39,700; 313,402 |
| 4 | 4T + 1 | (33T − 541)/8 | 550 | 413,146; 4,648,752 |
| 5 | 5T + 1 | (41T − 929)/8 | 938 | 4,076,350; 61,800,916 |

*What a certificate is.* For the right end a state x consists of the last 2(S + 1) runs of the piece and some runs outside it, as many as are needed: up to 22 for S = 4 and 29 for S = 5. The rates 5/4, 9/4, 13/4, 33/8 and 41/8 were chosen, a little above S; the true worst rates may be higher. Every state gets a whole number h(x) ≤ 0, such that for every state y that can follow x

q · (runs lost in x) − p + h(y) ≥ h(x).

Add this up along any course of T steps. The numbers h cancel except for the first and the last, so q times the loss is at least pT + h(first) − h(last) ≥ pT + min h. The left end works in the same way, with S − (runs gained in x) + h(y) ≥ h(x). A program finds the numbers h. To believe the bound one only has to check the inequality line by line, and that the states cover every possible neighbourhood once.

*Proof of the theorem.* It follows the proof above, with these changes.

- **Facts 1 and 2** are used in the form that some bounds exist. The [table below](#other-slips) gives them for endless rows. For finite stretches there are then bounds too. Suppose not. Then for every j there is a stretch as in the fact with a window that is not frozen, at least j runs from both ends. Put these windows at the same place and take a limit: an endless row that has for every j the same middle part as infinitely many of the stretches. Its middle window is not frozen, but every part of it lies well inside such stretches. So it makes no new run in five steps, or it is frozen after one step (no image is empty, so the known part of the image also grows without end on both sides). That contradicts the table. Let a be the total margin (left and right) of fact 2.
- **Step 2, the parent.** Let J have at least 2(a + 3(S + 1)) + 2 runs. The complete blocks in J come from at least a + 3(S + 1) runs, so P contains at least 3(S + 1) of them, of which at least 2(S + 1) stay and lie in J. Two frozen pieces that share S + 1 runs or more form one frozen piece. So J contains all that stays of P.
- **Step 3.** Take T from the table. Over T steps a long frozen piece loses at least one run more than it gains, and an ancestor is at most ST + 1 runs shorter. So if m(t + T) is at least the bound of step 2 plus ST + 1, then all T parents exist, their ends are covered by the states, and m(t) > m(t + T).
- **Steps 4 and 5.** So from some generation on all frozen pieces are shorter than a fixed number, and with fact 1 there is an M such that every stretch of M runs makes a new run within five steps.
- **Step 6.** Five steps are a local rule with k = 5(S + 1). Take r = kM + k + 1. The runs from the second to the (r − k)-th are kM, so they make at least kM + k = r − 1 runs, as is needed. The corollary follows as before. ∎

This covers S = 1 again, with other numbers. How the bounds go on is a natural question: at the left the gain is at most ST + 1 each time.

## Other slips

[code/frozen/machine.py](code/frozen/machine.py) answers two of the questions for rows that are endless both ways:

| S | No new run in five steps: frozen? | Frozen after a step: frozen before? | Frozen rows |
|---|---|---|---|
| 0 | yes | | none |
| 1, 2, 3, 4 | yes | yes | yes |
| 5, 6 | yes, by [frozen_rows.cpp](code/frozen/frozen_rows.cpp) and [facts_sat.py](code/frozen/facts_sat.py) | yes, likewise | yes |

In each case four steps are not enough. So **for S = 1 to 6 a circle as in the theorem is either frozen from the start or grows for ever**: there are no longer cycles, and no circle settles down later. For S = 0 there is nothing to melt. No endless row goes five steps without a new run, so there is also a bound for how long a finite stretch without one can be: if there were such stretches of every length, there would be an endless row too, by taking a limit of them. With that bound steps 5 and 6 give a recurrence for every such circle, which [Conway's theorem on a circle](CIRCLE_THEOREM.md) says more precisely.

**Open:**

- S = 6 and beyond. (Up to S = 34 there is now a [draft proof](NO_ENDLESS_WAIT.md) of the theorem.) Does the right end always lose more than S runs per step in the long run, and does the left end always gain at most ST + 1? The second is answered by a [draft proof by hand](MELTING.md), the first in part.
- Why five steps, for each of these slips? Five are enough for every slip, by a [draft proof](EVERY_SLIP_FACTS.md) of ChatGPT's, and four are too few for every slip, by [four small circles](EVERY_SLIP_FACTS.md#four-steps-are-never-enough). A reason without a list of cases is not known.
- In frozen_rows.cpp the graph of the frozen rows has 17 · 2^(S − 2) states and 22 · 2^(S − 2) arrows for S = 2 to 6. Why does it double?
- Do all growing circles of one slip grow at the same rate? For slips 1 and 2 they do, by a [draft proof](GROWTH_RATE.md).

## Checks

- **Two programs for each fact.** Facts 1 to 3 by [listing.py](code/frozen/listing.py), which lists stretches. The two-way endless forms of facts 1 and 2 also by [machine.py](code/frozen/machine.py), which uses finite automata. Fact 4 by [melt.cpp](code/frozen/melt.cpp). Facts 3 and 4 also by [melt_second.py](code/frozen/melt_second.py), written separately for a graphics card. All numbers that can be compared agree. The programs are by the same author, so a shared mistake in the reasoning is possible.
- **By ChatGPT.** Its program builds whole stretches and writes the counts and digits out. It found 240,480 stretches of 19 runs that make no new run in five steps, all frozen at runs 8 to 10, and 924 stretches of 9 runs that are frozen after one step, all frozen before at runs 3 to 5. As 19 = 7 + 3 + 9 and 9 = 2 + 3 + 4, these are facts 1 and 2. `listing.py words` gives the same two numbers.
- **By the other Claude session.** It confirmed the margins of facts 1 and 2 with the same two numbers, 240,480 and 924, and the bounds of facts 3 and 4 with states of other sizes. It also listed all frozen words of 8, 10, 11, 12, 13, 14, 16 and 20 runs and every way in which a step can make them: each has a parent as in step 2, already from 8 runs on. For 6 runs 126 of 996 ways have none. That list was not repeated here, and the proof does not use it.
- **The parent (step 2) [Empirical].** It was as stated for all of 83,938 long frozen pieces in random rows.
- **The rule.** listing.py compares the run form with writing out the words, on 3,638 random circles.
- **Real rows [Empirical].** About 70,000 neighbours were tried on each side of real frozen pieces, changed step by step to make the melting slow or the gain large. None broke a bound. The largest gains found were 2, 3, 11 and 21 runs in 1, 2, 10 and 20 steps, which is the bound. The least loss found in 70 steps was 101 runs; the bound is 98.

- **Slips 2 to 5.** The certificates are made by [ends.cpp](code/frozen/ends.cpp) and checked by [check_ends.py](code/frozen/check_ends.py), which shares no code with it. It works out the frozen windows itself, takes every step by writing out the counts and digits, and compares numbers exactly. It rejected a certificate in which the lowest h had been raised. Python leaves out such checks when it is started with -O; the program then refuses to run (ChatGPT found that it did not).
- **Facts 1 and 2 for S = 1 to 6** also by [frozen_rows.cpp](code/frozen/frozen_rows.cpp), which is ChatGPT's. It follows every row through five steps with the lengths it had on the way, marks the runs that the first step changes, and finds none left. It uses none of the methods of machine.py for simplifying or comparing machines. Claude read it and got the same output. For S = 5 machine.py was stopped at 18 GB of memory, without a result.
- **Facts 1 and 2 as finite questions** by [facts_sat.py](code/frozen/facts_sat.py), written by the other Claude session. It asks a solver (CaDiCaL) for a finite stretch that breaks the fact at one run, with A runs known to its left and B to its right. It found none from these sizes on, and the same answers were obtained again here:

  | S | Fact 1 | Fact 2 |
  |---|---|---|
  | 1 | (7, 6) | (2, 3) |
  | 2 | (12, 7) | (3, 4) |
  | 5 | (27, 12) | (6, 7) |
  | 6 | (60, 40), not the smallest | (14, 14), not the smallest |

  In an endless row every run has such surroundings, so both facts follow. With four steps in place of five the solver finds examples for S = 1, 2, 5 and 6. The sizes speak of a run that does not change, not of the frozen windows used above, so they are not the margins of facts 1 and 2.
- **The right ends once more** by [check_right.cpp](code/frozen/check_right.cpp), a second checker for the certificates of the right end. It shares no code with ends.cpp or check_ends.py and keeps about 20 bytes for a line, so S = 5 takes 11 seconds and 1.6 GB instead of 12 minutes and 11 GB. It rejected four certificates that had been spoiled: a raised h, a missing line, a doubled line and a false rate.

## Reproducing

`python3 code/frozen/listing.py` takes about 12 seconds. `g++ -O3 -march=native -fopenmp -std=c++17 -o melt code/frozen/melt.cpp && ./melt 8 70` takes about 10 seconds and 800 MB. `python3 code/frozen/machine.py S` takes seconds for S up to 3 and half a minute for S = 4. `python3 code/frozen/listing.py words` repeats ChatGPT's two counts in half a minute; it is a slow check, `slipped-digits-frozen-words`. CI runs the others, except S = 4, as `slipped-digits-frozen-pieces` and `slipped-digits-frozen-melt`. `python3 code/frozen/melt_second.py 100` needs PyTorch and is run by hand. The certificates are made again and checked by CI for S = 1 to 3, as `slipped-digits-frozen-ends`, in a few seconds. CI also runs `frozen_rows.cpp` for S = 1 to 6, as `slipped-digits-frozen-rows`. S = 4 takes about a minute and 130 MB of disk; it is a slow check, `slipped-digits-frozen-ends-4`. S = 5 is run by hand, as `slipped-digits-frozen-ends-5`: 3 minutes on 24 threads and 5 GB to find the certificates, then 13 minutes and 11 GB to check them, and 2 GB of disk. `slipped-digits-frozen-right-5` makes the right end's certificate and checks it with `check_right.cpp` only, in about 4 minutes and 5 GB; CI runs that checker for S = 1 to 3, as `slipped-digits-frozen-right`. `pip install python-sat` and `python3 code/frozen/facts_sat.py 5 90` repeat the solver's answers for S = 5 in about a minute; that is `slipped-digits-frozen-facts-sat`, run by hand. The outputs are in [data/frozen/results.txt](data/frozen/results.txt).

[Slipped look-and-say](README.md) · [Few stretches force a recurrence](CLOSED_WALKS.md) · [Conway's theorem on a circle](CIRCLE_THEOREM.md) · [Research index](../README.md)
