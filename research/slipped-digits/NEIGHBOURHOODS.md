# How many neighbourhoods? A measure of the degree

**Status: Empirical.** Nothing on this page is proved. By Claude, from a comparison suggested by a remark of Parker Grootenhuis (stuttering in base 10 is simpler than plain look-and-say at slip 1, and more complex at slip 2).

Why is the growth constant of one simple rule a root of degree 28, and that of another of degree 618,365? The [reach](README.md#why-does-the-degree-grow-so-fast) of a rule, how many runs away a change can be felt, orders the rules roughly. It is not enough: NC Consensus and blind sum both reach about 6 runs, with degrees 127 and 7,506.

A better measure counts what can be found within that reach:

> Take a long word that the rule has produced. How many **different** stretches of runs occur in it that are as long as the reach?

This needs no list of pieces and no cuts, only long words.

## The test

A straight line was fitted to 27 slipped rules, plain and stuttered, in bases 2, 3, 4, 5 and 10, on logarithmic scales:

**degree ≈ 1.53 × (neighbourhoods)^0.78**

That line was then used unchanged on 13 rules that had no part in the fit: 11 older rules of this repository, and stuttering slips 7 and 8 in base 3.

| Rule | Degree | Reach (runs) | Different neighbourhoods | The line gives | From reach alone |
|---|---|---|---|---|---|
| NC Rebellion | 28 | 2.42 | 59 | 36 | 34 |
| own and left length | 69 | 2.74 | 214 | 98 | 40 |
| NC Range | 73 | 3.63 | 408 | 163 | 61 |
| NC Consensus | 127 | 5.93 | 493 | 188 | 188 |
| NC Median | 149 | 5.84 | 502 | 191 | 180 |
| Blind max | 476 | 6.29 | 1,665 | 485 | 223 |
| NC1 | 752 | 4.64 | 2,081 | 576 | 100 |
| stutter, base 3, S = 7 | 1,094 | 14.63 | 15,275 | 2,710 | 12,838 |
| NC2 | 1,533 | 4.76 | 3,678 | 897 | 106 |
| stutter, base 3, S = 8 | 3,174 | 17.35 | 44,205 | 6,185 | 48,116 |
| Blind sum | 7,506 | 5.97 | 16,777 | 2,915 | 191 |
| NC4 | 8,031 | 6.71 | 22,134 | 3,615 | 274 |
| NC4, own length twice | 10,895 | 6.67 | 30,564 | 4,644 | 269 |

| 13 rules not used for the fit | Rank correlation with the degree | Typical error | Worst error |
|---|---|---|---|
| Different neighbourhoods | 0.96 | factor 1.9 | factor 2.6 |
| Reach alone | 0.76 | factor 9 | factor 40 |

The 11 older rules by themselves come out in exactly the right order. That was the first test made, before slips 7 and 8 were added.

**How it was found.** Two other measures were tried first on the 27 rules, reach alone and reach times entropy per run, and were worse. So the fit to those 27 is not evidence by itself. The 13 others are.

**Tested in advance:** [six predictions](PREDICTIONS.md) were written down before the degrees were computed. All six were within a factor of 1.9. In a [second test](PREDICTIONS_2.md) on twelve rules, a simpler formula did much better than the one on this page: the number of new stretches per extra run, divided by 2.19.

## The 27 rules of the fit

| Rule | Degree | Reach (runs) | Different neighbourhoods | The line gives | From reach alone |
|---|---|---|---|---|---|
| plain, base 2, S = 0 | 3 | 0.00 | 1 | 2 | 11 |
| plain, base 3, S = 0 | 3 | 0.79 | 5 | 5 | 15 |
| stutter, base 2, S = 0 | 4 | 0.24 | 2 | 2 | 12 |
| stutter, base 3, S = 0 | 8 | 0.43 | 3 | 3 | 13 |
| stutter, base 3, S = 1 | 14 | 1.84 | 24 | 18 | 26 |
| stutter, base 3, S = 2 | 20 | 4.18 | 130 | 67 | 80 |
| stutter, base 2, S = 1 | 24 | 2.81 | 66 | 40 | 41 |
| stutter, base 4, S = 0 | 25 | 0.98 | 16 | 13 | 17 |
| stutter, base 5, S = 0 | 46 | 1.25 | 26 | 19 | 19 |
| stutter, base 3, S = 3 | 57 | 6.47 | 356 | 146 | 244 |
| plain, base 2, S = 1 | 60 | 12.59 | 711 | 250 | 4,766 |
| plain, base 10, S = 0 | 71 | 2.53 | 64 | 39 | 36 |
| plain, base 3, S = 2 | 149 | 6.81 | 649 | 233 | 288 |
| stutter, base 3, S = 4 | 175 | 8.29 | 1,162 | 367 | 590 |
| plain, base 3, S = 1 | 191 | 6.27 | 721 | 253 | 221 |
| stutter, base 4, S = 1 | 195 | 3.87 | 550 | 205 | 69 |
| stutter, base 3, S = 5 | 335 | 10.07 | 3,175 | 800 | 1,401 |
| stutter, base 10, S = 0 | 415 | 2.10 | 308 | 131 | 29 |
| stutter, base 5, S = 1 | 580 | 4.16 | 1,228 | 383 | 79 |
| stutter, base 10, S = 1 | 628 | 4.18 | 2,395 | 643 | 80 |
| stutter, base 3, S = 6 | 675 | 12.52 | 7,260 | 1,521 | 4,606 |
| plain, base 10, S = 1 | 1,757 | 9.34 | 12,568 | 2,329 | 983 |
| plain, base 3, S = 3 | 4,440 | 12.02 | 32,019 | 4,815 | 3,613 |
| plain, base 10, S = 2 | 13,697 | 12.62 | 104,717 | 12,084 | 4,836 |
| stutter, base 10, S = 2 | 17,715 | 7.38 | 88,598 | 10,613 | 379 |
| plain, base 3, S = 4 | 32,131 | 15.39 | 226,613 | 22,006 | 18,570 |
| plain, base 10, S = 3 | 618,365 | 17.87 | 2,223,977 | 129,640 | 61,942 |

It explains, or nearly explains, three things that looked odd:

- **Consensus and blind sum**: 493 against 16,777 neighbourhoods at the same reach.
- **Base 3 is simpler at S = 2 than at S = 1** (149 against 191): 649 against 721, though the reach is a little longer.
- **The crossover of stuttering in base 10**: 308 against 64 at S = 0, 2,395 against 12,568 at S = 1. At S = 2 the counts are close, 88,598 against 104,717, and in the wrong order; the degrees are 17,715 and 13,697.

## What could be behind it [Heuristic]

What a part of the word does next, for ever, depends only on what lies within its reach. So the number of different neighbourhoods says, roughly, how many kinds of behaviour the rule can tell apart. The degree counts how many independent ones there are, and many neighbourhoods behave alike. That would give a degree below the number of neighbourhoods, as it is in every row except most of those with S = 0, where the reach is short and its mean hides the longer cases. Why the ratio stays within such narrow limits is open.

## Limits

- The reach is a mean over 400 random joins on each side, and the count is interpolated between whole numbers of runs.
- The words had 8 to 20 million runs. For the largest rules that is not enough to see every neighbourhood: for plain slip 3 the number at 18 runs still grows, from 2.3 million in a word of 9 million runs to 4.9 million in one of 129 million. Its predicted degree is therefore too low.
- For plain slip 4 the count has not settled either, so no prediction is given here. A [later count](DISTINCT_STRETCHES.md) in much longer words gives one.
- The degree of plain slip 3 is computed, [not proved](README.md#the-proofs-for-s--1-2-and-3).

## Reproducing

| Program | What it does | Time |
|---|---|---|
| [code/slip_reach.cpp](code/slip_reach.cpp) | The reach of slipped rules ([data/slip_reach.txt](data/slip_reach.txt)); for the others [code/reach.cpp](code/reach.cpp) | seconds each |
| [code/neighbourhoods.cpp](code/neighbourhoods.cpp) | The numbers of neighbourhoods ([data/neighbourhoods.txt](data/neighbourhoods.txt)) | 10 s each |
| [code/neighbourhoods.py](code/neighbourhoods.py) | The line and both tables ([data/neighbourhoods_fit.txt](data/neighbourhoods_fit.txt)); run by CI as `slipped-digits-neighbourhoods` | 1 s |

[Slipped look-and-say](README.md) · [Slipped stuttering](STUTTER.md) · [Other bases](BASES.md) · [Research index](../README.md)
