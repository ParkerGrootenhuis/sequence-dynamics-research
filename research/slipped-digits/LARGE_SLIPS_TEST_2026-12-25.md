# How large slips approach the constant: a test planned in advance

**Plan written on 25 December 2026, before any of its runs.** The question and the design are Parker Grootenhuis's. The rules for judging and the program are by Claude (Opus 5.6). Status of the result: none yet.

[One step would be enough](ONE_STEP.md), parts 4 and 5, says that the growth of slip S approaches λ* = 1.26541030380713 in a damped wave. The part made by a single generation is gone at S = 72 and beyond. What is left should come from *later generations*. A crude calculation of that part ([all_generations.py](code/one-step/all_generations.py)) predicts a small excess. At S = 60 the same calculation was two to four times too small for the direct effect.

## What is measured

| Slip S | Predicted growth − λ*, units 10⁻⁵ | Known before this test | Seeds | Runs |
|---|---|---|---|---|
| 80 | +0.28 | +0.33 ± 0.14 | 100001–102000 | 2,000 |
| 96 | +0.20 | +0.9 ± 0.7 | 200001–202000 | 2,000 |
| 128 | +0.12 | +0.15 ± 0.14 | 300001–302000 | 2,000 |
| control: a fresh random slip at every step (S = −1) | 0 | +0.07 ± 0.14 | 400001–402000 | 2,000 |

- **One run** is `./slip_fast growth S SEED 2.5e8 20000`: a circle of 20,000 random runs grows to at least 2.5·10⁸ runs.
- **The statistic** is the one of ONE_STEP.md: the growth per step over the last 9 steps, minus λ*.
- The standard error of each average comes from the spread of its own 2,000 runs. About 0.031 is expected.
- Each slip has its own seeds, so that no two runs start from the same circle.

## The three explanations

For the averages m at S = 80, 96, 128 with errors e, and the predictions p in the table, let χ²(f) be the sum of ((m − f·p)/e)².

| | Explanation | Test |
|---|---|---|
| (a) | No excess | χ²(0), 3 degrees of freedom |
| (b) | The prediction | χ²(1), 3 degrees of freedom |
| (c) | The prediction times one common factor f, fitted to all three slips | the smallest χ²(f), 2 degrees of freedom |

## How it will be judged

1. **The control comes first.** If its average is more than 3 standard errors from zero, there is no verdict.
2. An explanation **fits** if data at least this far from it would occur with a chance of 1% or more. Otherwise it does not fit.
3. The factor f is reported with its standard error, about 0.08. If both (b) and (c) fit, (b) is preferred, unless f is more than 2 standard errors from 1.
4. If (a) fits as well, the page will say that no excess was shown. If none of the three fits, the falling off with S is not the calculated one, and the page will say that.
5. The averages are compared with λ* itself. A comparison with the control is also printed, as a second look that decides nothing.

**A guess in advance:** f is about 1.5, so (c) fits, and (a) and (b) do not.

## Rules for the runs

- The order is mixed: one run of each slip in turn, starting with a different one each time. If the test is stopped early, the data are still balanced.
- No averages by slip are looked at until all 8,000 runs are done. The program refuses to show them before.
- No runs are added or dropped because of how they look. Older runs are not mixed in. A run that crashes is repeated with the same seed.
- If the test is stopped for good before the end, all finished blocks of four are reported, with the number of runs, and it is said that the plan was not completed.
- Every result is saved as it finishes. After an interruption the program goes on with the seeds that are missing. How many runs go side by side does not change any result.

The program, with the comparison written before the data, is [code/one-step/large_slips.py](code/one-step/large_slips.py). It was tested on small circles and made-up data, with other seeds. The statistic gave the published +90.70 for the eight published seeds at S = 12.

| Command | What it does |
|---|---|
| `g++ -O3 -march=native -o slip_fast slip_fast.cpp`, then `./slip_fast test` | The simulator, against the literal rule |
| `python3 large_slips.py run ./slip_fast FOLDER WORKERS` | All runs, or those still missing. 1.9 GB of memory for each worker |
| `python3 large_slips.py status FOLDER` | How many are done |
| `python3 large_slips.py report FOLDER OUT` | The comparison, when all are done |

## Results

None yet.

[One step would be enough](ONE_STEP.md) · [Slipped digits](README.md)
