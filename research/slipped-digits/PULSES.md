# What is left of the start: pulses

**Status: [Empirical], with one finite list for S = 1 and 2.** Computed by Claude, asked by Parker, 26 December 2026. Nothing on this page is needed for the [growth rate proof](GROWTH_RATE.md). It is meant to show why that proof works, and what a proof for all slips could look like.

## The question

A growing circle consists almost only of the stretches that the usual start 132 also makes. Call these *normal*. An *odd* place is one where another stretch begins. The proofs for slips 1 and 2 show that odd places multiply at most like a straight line. What are they, and what becomes of them?

## The answer

In 2.8 million random circles, with slips 1 to 4, only two things happened. Either all odd places disappeared, or a few *pulses* were left.

A **pulse** is a place that never comes to rest and never multiplies. It runs through a fixed row of shapes for ever, and after every round it is there again, once. Here is one for slip 2. It alternates between two rows; each row is what begins at its first odd place:

    2 1 3 2 11 2 111 3 1 22 1 2 3 111 2 3 …
    2 3 11 2 11 2 3 111 2 11 3 2 1 3 11 22 …

| Slip | Circles | No odd place left | Pulses left | Anything else | Kinds of pulse | Steps in a round |
|---|---|---|---|---|---|---|
| 1 | 300,000 | 283,359 | 16,641 | 0 | 1 | 10 |
| 2 | 500,000 | 496,942 | 3,058 | 0 | 2 | 2 and 2 |
| 3 | 1,000,000 | 999,857 | 143 | 0 | 1 | 22 |
| 4 | 1,000,000 | 999,996 | 4 | 0 | 1 | 15 |

- The starts had 2 to 61 runs, each run chosen at random from the nine possible ones, and the odd stretches had 24 runs.
- Each circle first grew to 20,000 runs or a little more. From then on its odd places were followed for up to 3,000 steps. After 125 of them at the latest nothing new happened.
- A circle can hold several pulses. Up to three were seen for slip 1.
- Other kinds of pulse may exist that random starts rarely make, above all for slips 3 and 4.

## Which odd patterns can last at all

For slips 1 and 2 one can ask this of all patterns, not only of those in random circles. Take the states of step 1 of the [proof](GROWTH_RATE.md): all odd stretches of n runs, with their surroundings, that are possible after many steps. Keep those that lie on an endless course, forwards and backwards.

| S | n | States | On an endless course | Their cycles |
|---|---|---|---|---|
| 1 | 12 | 84,500 | 1,079 | 494 with frozen runs only; 9 beside a frozen stretch; 1 without one |
| 2 | 14 | 517,857 | 2,156 | 963 with frozen runs only; 2 beside a frozen stretch; 9 without one |

**[Finite, one program]** So an odd place lasts only

1. inside a [frozen piece](FROZEN_PIECES.md), where it stays as it is,
2. at the left end of a frozen piece, or
3. in a cycle with at most three frozen runs in a row beside it. These have 10 steps for slip 1 and 2 steps for slip 2, like the pulses above.

**Where the straight line comes from.** Only 27 of the 84,500 states and 16 of the 517,857 keep adding odd places. In all of them the runs to the right form a frozen stretch. So it is the left end of a frozen piece that makes new odd places, one step after the other. The frozen piece loses more at its right end, and in a growing circle it melts. After that only pulses can be left. That is what the circles show.

This is an explanation and not yet a proof that the number of odd places stays bounded.

## A conjecture for all slips

> **[Conjecture]** For every slip S ≥ 1, in every growing circle of 1s, 2s and 3s without longer runs, from some step on every odd place belongs to one of a bounded number of pulses.

Together with a main list whose core is one piece, as for slips 1 and 2, it would give one growth rate for each slip. What is missing is a reason why nothing else can last. For S = 1 and 2 it is only seen in a list.

## How it was computed

- **Only the right side counts.** The block of a run depends on the run itself and the S + 1 runs to its right. So it is enough to follow each odd place with 300 runs on each side. The program stops if that is ever too few.
- **What is normal** is defined by a set that is easy to make: the smallest [closed set](GROWTH_RATE.md#words) that contains all stretches of n runs of one long word of 132. For n = 24 it has 75,175, 504,424, 17,374,900 and 185,475,154 stretches for S = 1 to 4. For S = 1 that is the number in the table of the proof. The set can be larger than the true list, and then it hides some odd places. For slips 3 and 4 the results were the same with n = 28 and n = 27 for 20,000 circles.
- **Checks.** In each of the four runs the first 100 circles were also computed as a whole, for as long as they had fewer than 400,000 runs. The number of odd places was the same at every step. An older and slower program, without packed runs, gave the same results for 300 circles for S = 1 and for S = 2.
- **Speed.** Digits and lengths take two bits each, so a stretch of 24 runs is two numbers, and one step a few operations. The set for S = 4 takes about half a minute, with a table of 4.3 GB, and a million circles about two minutes on 16 threads.

[odd_circles.cpp](code/growth/odd_circles.cpp) follows the circles, and `endless` in [odd_slips.cpp](code/growth/odd_slips.cpp) makes the list. The outputs, with every shape of every pulse, are in [data/growth/pulses.txt](data/growth/pulses.txt). CI repeats 2,000 circles for slips 1 and 2 as `slipped-digits-pulses`; the slow checks are `slipped-digits-pulses-list` and `slipped-digits-pulses-long`.

[Back to slipped look-and-say](README.md)
