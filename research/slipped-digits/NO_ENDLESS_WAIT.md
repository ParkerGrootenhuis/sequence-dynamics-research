# For slips 1 to 32, every circle follows a recurrence

**Status: draft proof, computer-assisted.** Written by Claude, asked by Parker, 26 December 2026. ChatGPT read it and found no gap; it did not repeat the long searches, from S = 18 on. No person has read it yet. It puts together [FROZEN_PIECES.md](FROZEN_PIECES.md), [MELTING.md](MELTING.md) and [EVERY_SLIP_FACTS.md](EVERY_SLIP_FACTS.md), parts of which are ChatGPT's, and closes the last gap for these slips.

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

It follows [FROZEN_PIECES.md](FROZEN_PIECES.md#slips-2-to-5), slips 2 to 5, with these changes.

- **Facts 1 and 2** hold for every slip by [EVERY_SLIP_FACTS.md](EVERY_SLIP_FACTS.md), with five steps as there. By taking limits, they give bounds for finite stretches.
- **The ends.** The certificates are replaced by MELTING.md. In T steps the left end gains at most ST + 1 runs. The right end waits for at most W steps and gains at most 1 run in that time, which the first loss makes up for. After the first loss it loses at least S runs in each step, and at least S + 1 in one of every n + 1 steps, where n is the bound for neutral steps. So T − W − 1 steps after it lose at least S(T − W − 1) + ⌊(T − W − 1)/(n + 1)⌋ runs. For T = W + 1 + (n + 1)(S(W + 1) + 2) this is ST + 2, one more than the left end can gain.
- **Step 3** then works with this T. All pieces it speaks of have to be long enough for the statements in MELTING.md to apply all the way through T steps. If H runs are enough for that and for the parent in step 2, take H + ST + 2 as the bound for the piece at the end: going back, an ancestor is shorter by at most ST + 1 runs from the left end and 1 from the right. ∎

## The checks

- [endless.cpp](code/melting/endless.cpp) makes the table. [endless_second.py](code/melting/endless_second.py) does the same search for small slips in a simpler way: it writes both texts out again for every case. For S = 3 to 12 it also finds that every case ends, at the same i. It drops some cases later, so it counts a few more. At a crossing it also tests each text alone.
- The method agrees with the exact search over all waits for S = 3 to 6, where both say that a wait ends. For S = 1 and 2 this method does not decide, and the exact search does.

CI runs both for small slips, as `slipped-digits-no-endless-wait` and `slipped-digits-no-endless-wait-second`. The slow check `slipped-digits-no-endless-wait-24` does S = 7 to 24. S = 25 to 32 took one night, about 9 hours with 28 threads on a 16-core PC, more than half of it for S = 32. The program has been run once for them; to repeat it there is the manual check `slipped-digits-no-endless-wait-32`. The output is in [data/no_endless_wait.txt](data/no_endless_wait.txt).

## What is missing for every slip

A reason why the search always ends. The cases that last longest end at about i = 3S, so the reason cannot lie in a few places next to the end alone.

[Back to slipped look-and-say](README.md)
