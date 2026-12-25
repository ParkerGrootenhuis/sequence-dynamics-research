# Six degrees, predicted before they are computed

**Status: Empirical.** Predictions written on 25 December 2026, before any of these degrees was computed. By Claude (Opus 5.6), at Parker Grootenhuis's request.

[The number of different neighbourhoods](NEIGHBOURHOODS.md) in a rule's words seems to tell the degree of its growth constant within a small factor. So far that was only checked on degrees that were already known. This page makes the first real test: the predictions and the rules for judging them come first, the degrees later.

All six rules are [slipped stuttering](STUTTER.md), on a circle, from the start 10. No degree for them is recorded in this repository.

| Base | Runs late (S) | Reach (runs) | Neighbourhoods | **Predicted degree** | In range if between | Test |
|---|---|---|---|---|---|---|
| 4 | 2 | 5.94 | 1,865 | **529** | 204 and 1,377 | hard |
| 5 | 2 | 6.80 | 15,440 | **2,733** | 1,051 and 7,105 | hard |
| 3 | 9 | 18.90 | 77,127 | **9,530** | 3,665 and 24,777 | hard |
| 6 | 1 | 4.33 | 2,228 | **608** | 234 and 1,581 | easy |
| 7 | 1 | 4.24 | 2,196 | **601** | 231 and 1,563 | easy |
| 8 | 1 | 4.15 | 2,285 | **620** | 238 and 1,611 | easy |

The predictions use the old line unchanged: degree ≈ 1.53 × (neighbourhoods)^0.78. The range is a factor of 2.6 each way, the worst error on the 13 rules that were not used to fit it.

## How it will be judged

1. **What is compared:** the degree of the shortest recurrence of the word lengths modulo one prime, leaving out cyclotomic factors, as in the table of [slipped stuttering](STUTTER.md).
2. **It passes** only if all three hard predictions are in range *and* the three degrees come in the predicted order: base 4, then base 5, then base 3.
3. **It fails** if one hard prediction is out of range, or if two of the degrees come in the wrong order.
4. **It is undecided** if a hard degree cannot be computed and nothing else has failed. A rule that is too large counts as untested, not as a pass.
5. **The easy ones are reported but do not decide.** With S = 1 the degrees for bases 5 and 10 are known, 580 and 628, so anyone would guess about 600 for the bases between.

The results will be added below, whatever they are. The predictions and these rules stay as they are.

## A doubt, written down in advance

In base 3 the line has been too high for every stuttering slip from S = 2 to 8: the true degrees were 0.30 to 0.51 of what it gives. If that goes on, the degree for base 3, S = 9 is about 3,000 to 5,000, and the lower part of that is out of range. So this is the prediction most likely to fail.

## Base 9 was left out

In base 9 with S = 1, no run was longer than 8 in a word of 11 million runs. Counts up to 8 are written the same in base 9 as in base 10, so the words are the same, and the degree in base 10 is known: 628.

## How it was measured

With the programs and settings of the [earlier page](NEIGHBOURHOODS.md#reproducing), unchanged: `slip_reach` with 400 joins on each side, and `neighbourhoods` with a word of at least 8 million runs. Two rules measured before, base 3 with S = 8 and base 10 with S = 1, were run again as a control and gave the saved numbers exactly.

| Command | What it does | Time |
|---|---|---|
| `./slip_reach stutter 5 2 400` | One line of [data/slip_reach.txt](data/slip_reach.txt) | seconds |
| `./neighbourhoods stutter 5 2` | One line of [data/neighbourhoods.txt](data/neighbourhoods.txt) | 10 s |
| `python3 predictions.py` | The table ([data/predictions.txt](data/predictions.txt)); CI checks as `slipped-digits-predictions` that it has not changed | 1 s |

## Results

**The test passed.** Computed on 25 December 2026, after the predictions above had been merged. All three hard predictions are in range, and the degrees come in the predicted order.

| Base | S | Test | Predicted | **Computed** [Finite, modulo one prime] | Off by a factor | From reach alone |
|---|---|---|---|---|---|---|
| 4 | 2 | hard | 529 | **284** | 1.9 | 188 |
| 5 | 2 | hard | 2,733 | **3,357** | 1.2 | 286 |
| 3 | 9 | hard | 9,530 | **6,080** | 1.6 | 102,157 |
| 6 | 1 | easy | 608 | **888** | 1.5 | 86 |
| 7 | 1 | easy | 601 | **738** | 1.2 | 83 |
| 8 | 1 | easy | 620 | **644** | 1.04 | 79 |

- **How sure the degrees are.** Each rule was solved with at least two different lists of cuts, and the degrees agreed. Two rules with known degrees, base 5 with S = 1 (580) and base 3 with S = 8 (3,174), were solved again in the same way as a control. Irreducibility was not tested, so none of the six is proved to be the degree of the growth constant. For base 8 a factor x − 1 is left out.
- **The doubt about base 3 was wrong.** The degree is 0.64 of what the line gives, not 0.30 to 0.51.
- **A bump nobody predicted.** With S = 1 the degrees for bases 5 to 9 are 580, 888, 738, 644 and 628. The line gives about 600 for bases 6, 7 and 8, so it does not see the bump at base 6. Nor is the guess of about 600 from the neighbouring bases right.
- **What this does not show.** The ranges are wide, almost a factor of 7 from end to end, so this supports a rough estimate and not a formula. All six rules are of one kind. A harder test would use a rule of another kind.

The lists of cuts are in [data/stutter/](data/stutter/), and the output in [data/predicted_degrees.txt](data/predicted_degrees.txt). CI solves all six again from those lists (`slipped-digits-predicted-degrees`). For base 4 the usual search was too slow, because its words have runs of up to 190 symbols. A search that gives up sooner found the cuts, and the usual program then proved them ([code/base_cuts.cpp](code/base_cuts.cpp)).

[How many neighbourhoods?](NEIGHBOURHOODS.md) · [Slipped stuttering](STUTTER.md) · [Slipped look-and-say](README.md)
