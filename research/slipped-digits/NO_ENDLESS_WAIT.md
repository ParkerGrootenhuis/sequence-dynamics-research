# For slips 1 to 32, every circle follows a recurrence

**Status: draft proof, computer-assisted.** Written by Claude, asked by Parker, 26 December 2026. ChatGPT read it and found no gap. Another Claude session then read everything as a third reader. It found that "frozen piece" was used in two meanings, and the [proof of the theorem](#proof-of-the-theorem) has been written out again since; nobody else has read that new text yet. For S = 18 and S = 20 to 32 the search was done [with one program only](#the-checks). No person has read it yet. It puts together [FROZEN_PIECES.md](FROZEN_PIECES.md), [MELTING.md](MELTING.md) and [EVERY_SLIP_FACTS.md](EVERY_SLIP_FACTS.md), parts of which are ChatGPT's, and closes the last gap for these slips.

> **Theorem.** Let S be one of the slips 1 to 32. Take any circle of at least two runs, with digits 1, 2 and 3 and no run longer than 3. Its lengths satisfy a linear recurrence with integer coefficients and leading coefficient 1 from some generation on. One recurrence serves all circles of the same slip, and there are only finitely many growth rates.

Until now this was known for S = 1 to 5. For larger slips one thing is missing, the same for all of them: that the search below always ends without a find.

## What was missing

Long frozen pieces melt if the right end cannot *wait* for ever. During a wait ([MELTING.md](MELTING.md#the-wait-at-the-start)) let place 0 be the first run that is not frozen. In every step a run is inserted behind it, and the lengths at the places 0 to S do not change. Suppose that for some slip S there are waits of any length. Then there is an endless one, in both directions of time: take longer and longer waits, look at them from their middle step, and take a limit. We show that this is impossible for S = 7 to 32. For S = 1 to 6 the exact search in MELTING.md gives the longest wait.

## An endless wait repeats every two steps

Let v_i(t) and λ_i(t) be the digit and the length at place i at time t. Write the counts and digits in one line, as a *text*:

> c_0 v_0 c_1 v_1 c_2 v_2 …, with c_i = λ_{i+S}.

Its groups of equal symbols are the runs at time t + 1. (If c_0 is not v_0, it belongs to a run further left. As λ_S is constant, that is the same at all times.) The run at place i goes to a place further right, or stays if i = 0. For i ≥ 1 it moves by at least 1, because of the run inserted behind place 0. Any further insertion before it moves it by one more.

> **Lemma.** Let i ≥ 1, and let no run at the places 0 to i − 1 ever move by S places or more in a step. Then the lengths at all places up to S + i, and the digits at all places up to S + i − 1, are the same at time t and t + 2.

*Proof.* By induction on i.

*i = 1.* The lengths up to place S are constant. The length at S + 1 is the digit d_t inserted at time t. It is neither v_0, which is constant, nor the digit at place 1, which is d_{t−1}. So d_t is always the third one, and alternates between two values. The digits are treated below.

*The digits.* Let the lengths up to place L repeat every two steps. Then so do the ends of the first L groups in the text. Number the groups from 0, for the group of v_0. The lengths up to L fix where the groups 0 to L end. Take a place p ≤ L. If its group contains the digit of a run j, then j < p, or p = 0, and by induction on p that digit repeats. If not, then the group is a single inserted count c_j. For j = 1 this is d_t. For j > 1 it is the third digit besides v_{j−1} and v_j, and j < p.

*From i − 1 to i.* Let the lengths up to L = S + i − 1 repeat. We need c_i, the length at L + 1. The run i − 1 goes to a place of at most L − 1. So the ends of its group and of the next one are known, and repeat. The count c_i comes right after the digit v_{i−1}. If it is still in the same group, it is equal to v_{i−1}. If not, it begins the next group, and it is the digit of that place, which is at most L. In both cases it repeats. ∎

## The search

So an endless wait gives a pair of rows, one for even and one for odd times, each made from the other, as far as the lemma reaches: up to the first *crossing* (see below). Read both texts from left to right, i = 0, 1, 2, … . For each i try all values of c_i in both rows. The digits come out of the groups that have been read. Drop a case as soon as

- a run is longer than 3,
- a length at the places 0 to S is not the same in both rows, or
- a length at a place i + S is not the count c_i that was tried before.

At i = 1 the two values differ, and as the names "even" and "odd" can be exchanged, only one order is needed.

*The crossing.* The lemma allows this only as long as the run i − 1 moves by at most S − 1 places. If it moves further, the program looks at each text alone, at a single time, and tests whether any value of c_i is left at all. If not, the case is impossible without the lemma. For S = 7 to 32 this was needed once, for S = 11, and there was no value left.

*That one case,* found by ChatGPT and seen again by Claude: it is at i = 18. In one of the rows the run at place 28 has begun with a single 3, and its length has to be 3, as it was read as c_17. The next two symbols are the unknown count c_18 and then the digit 1. Even if the count is a 3, the run has only length 2 when the 1 ends it. This does not use that c_18 repeats.

**[Finite]** *For S = 7 to 32 every case ends.* The number of cases grows by a factor of about 2.41 for each slip.

| S | 7 | 10 | 13 | 16 | 19 | 22 | 24 | 28 | 32 |
|---|---|---|---|---|---|---|---|---|---|
| Cases | 2,543 | 36,453 | 519,059 | 7,358,664 | 103,942,063 | 1,466,231,618 | 8,554,276,394 | 290,923,792,577 | 9,888,220,161,042 |
| Read up to i = | 22 | 34 | 42 | 49 | 60 | 72 | 75 | 90 | 102 |

So for these slips there is no endless wait, and for each of them a number W such that no wait is longer than W steps. The search does not give W. ∎

## Proof of the theorem

It follows the plan of [FROZEN_PIECES.md](FROZEN_PIECES.md#slips-2-to-5), slips 2 to 5.

**Words.** *Frozen* always has the meaning of [MELTING.md](MELTING.md#words) here: a run is frozen if this one step leaves it as it is and inserts nothing behind it. A *stretch* is a row of neighbouring frozen runs that cannot be made longer, and its size is the number of its runs. FROZEN_PIECES.md uses a [stricter meaning](MELTING.md#two-meanings-of-frozen-piece). So steps 1 to 5 are written out again here, and no bound is taken from there. An earlier version of this page mixed the two; the third reader found this. The circle is not frozen, so all its stretches are finite.

**Facts 1 and 2 for finite stretches.** By [EVERY_SLIP_FACTS.md](EVERY_SLIP_FACTS.md) they hold for endless rows. So for each S there is a number A with these two properties:

- *Fact 1.* If a row of neighbouring runs makes no new run in five steps, then all of them but at most A at each end are frozen at the start.
- *Fact 2.* Take a stretch after a step, and leave out A runs at each end. Every other run in it comes from a run that was frozen before the step.

Suppose there is no such A for one of them. Then there are examples in which the run that breaks the fact is as far from both ends as we like. Put these runs at the same place and take a limit. That is an endless row with a run that is not frozen at that place. But it makes no new run in five steps, or all its runs are frozen after the step (no run disappears, so the known part grows without end on both sides there too). An endless row in which every run is frozen is a frozen row. So this contradicts the fact for endless rows.

**The parent.** Let J be a stretch after a step, of at least 2A + S + 2 runs. *Then there is a stretch P = a to b before the step, such that the runs a to b − S − 1 are still there and J is the stretch around them.*

- Leave out A runs at each end of J. The others, at least S + 2, come from frozen runs, by fact 2. A frozen run becomes just itself. So these runs were there before the step, next to each other and frozen. Let P = a to b be the stretch around them.
- In the step the runs a to b stay, and a to b − S − 1 are still frozen after it. Of the S + 2 runs or more that we started with, the first one is at most at b − S − 1. So it lies in J and among the runs a to b − S − 1.
- Two rows of neighbouring frozen runs that share a run are together one such row. J cannot be made longer, so it contains all the runs a to b − S − 1. ∎

So the ends of J come from the ends of P exactly as MELTING.md follows them.

**The ends.** Let n be the bound for neutral steps in a row. In T steps the left end gains at most ST + 1 runs. The right end waits for at most W steps and gains at most 1 run in that time, which the first loss makes up for. After the first loss it loses at least S runs in each step, and at least S + 1 in one of every n + 1 steps. So T − W − 1 steps after it lose at least S(T − W − 1) + ⌊(T − W − 1)/(n + 1)⌋ runs. For T = W + 1 + (n + 1)(S(W + 1) + 2) this is ST + 2, one more than the left end can gain.

**Long stretches get shorter.** Let m(t) be the size of the longest stretch at time t, and T as above. Let H be a size that is enough for the parent and for all statements of MELTING.md that are used. *If m(t + T) ≥ H + ST + 2, then m(t) > m(t + T).* Go back from a longest stretch at time t + T from parent to parent. Going back, a stretch is shorter by at most ST + 1 runs from the left end and 1 from the right. So all its ancestors have at least H runs, and all T parents exist. Over the T steps more is lost than gained, so the ancestor at time t was longer.

**The end.** Follow m(t), m(t + T), m(t + 2T), … . While a value is at least H + ST + 2, the one before it was larger, so there are finitely many such values, and after a smaller one there is none. So from some time on all stretches are smaller than a fixed number. By fact 1 there is then an M such that every M neighbouring runs make a new run within five steps. From here on frozen runs play no part any more, and steps 5 and 6 and the corollary of [FROZEN_PIECES.md](FROZEN_PIECES.md#slips-2-to-5) apply word for word. ∎

**[Empirical]** The parent was tried on random circles with a frozen part put in, for S = 1 to 5, with every step written out as text. All of the nearly 600,000 stretches of at least 4S + 8 runs had one. The longest without one had 5, 7, 9, 10 and 11 runs. (A quick test; its program is not kept here.)

## The checks

- [endless.cpp](code/melting/endless.cpp) makes the table. [endless_second.py](code/melting/endless_second.py) does the same search for small slips in a simpler way: it writes both texts out again for every case. For S = 3 to 12 it also finds that every case ends, at the same i. It drops some cases later, so it counts a few more. At a crossing it also tests each text alone.
- **One program only from S = 18 on, but for S = 19.** The third reader wrote a third program (not kept here). For S = 7 to 17 and S = 19 it found the same numbers of cases as endless.cpp. S = 18 and S = 20 to 32 rest on endless.cpp alone. The third reader read it and found no error.
- The method agrees with the exact search over all waits for S = 3 to 6, where both say that a wait ends. For S = 1 and 2 this method does not decide, and the exact search does.

CI runs both for small slips, as `slipped-digits-no-endless-wait` and `slipped-digits-no-endless-wait-second`. The slow check `slipped-digits-no-endless-wait-24` does S = 7 to 24. S = 25 to 32 took one night, about 9 hours with 28 threads on a 16-core PC, more than half of it for S = 32. The program has been run once for them; to repeat it there is the manual check `slipped-digits-no-endless-wait-32`. The output is in [data/no_endless_wait.txt](data/no_endless_wait.txt).

## What is missing for every slip

A reason why the search always ends. The cases that last longest end at about i = 3S, so the reason cannot lie in a few places next to the end alone.

[Back to slipped look-and-say](README.md)
