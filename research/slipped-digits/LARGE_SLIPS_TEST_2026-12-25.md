# How large slips approach the constant: a test planned in advance

**Plan written on 25 December 2026, before any of its runs.** The question and the design are Parker Grootenhuis's. The rules for judging and the program are by Claude (Opus 5.6). Status of the result: **Empirical**, see [Results](#results). Everything above that part is the plan as it stood before the runs.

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

**The prediction passes the test, but only just. There is a real excess, and the guess of f ≈ 1.5 was wrong.** [Empirical]

All 8,000 planned runs were done on 25 December 2026, in one go and with no seed left out. The averages were first looked at after the last run. Units 10⁻⁵, standard error in brackets:

| Slip S | Runs | Measured growth − λ* | Predicted | Distance from zero | Distance from the prediction |
|---|---|---|---|---|---|
| 80 | 2,000 | **+0.353** (0.031) | +0.28 | 11.3 errors | 2.3 errors above |
| 96 | 2,000 | **+0.203** (0.030) | +0.20 | 6.7 errors | 0.1 errors above |
| 128 | 2,000 | **+0.055** (0.030) | +0.12 | 1.8 errors | 2.2 errors below |
| control | 2,000 | **+0.025** (0.031) | 0 | 0.8 errors | |

**The control agrees with zero**, so there is a verdict:

| | Explanation | χ² | Chance of data at least this far off | Verdict (1% rule) |
|---|---|---|---|---|
| (a) | No excess | 175.24 | 9.4·10⁻³⁸ | **does not fit** |
| (b) | The prediction | 10.05 | 1.8% | **fits** |
| (c) | f times the prediction, f = 1.093 ± 0.085 | 8.83 | 1.2% | **fits** |

- Both (b) and (c) fit, and f is 1.1 standard errors from 1. So by rule 3, (b) is preferred: the calculation needs no correction factor.
- The second look, against the control instead of λ*, gives the same three verdicts, with chances of 12% for (b) and 5.7% for (c).

**What this does not show.**
- 1.8% and 1.2% are close to the limit of 1%. With the common limit of 5%, neither (b) nor (c) would have fitted.
- The misfit has a pattern: too high at S = 80, too low at S = 128. The excess may fall faster with S than calculated. From the value at S = 80 and the predicted ratio, +0.151 would be expected at S = 128. The measured value is 2.9 standard errors lower. This was noticed after seeing the data, so it is a hint for a new test and not a result.
- At S = 128 alone, no excess is shown.
- The calculation was two to four times too small for the direct effect at S = 60. Why it does so much better here is not known.

The comparison as printed is in [data/large_slips_report.txt](data/large_slips_report.txt), and the value of every run in [data/large_slips_runs.txt](data/large_slips_runs.txt). The averages and χ² were also computed a second time from that file by a separate short script, with the same result. The runs took 1 h 50 min, six at a time.

[One step would be enough](ONE_STEP.md) · [Slipped look-and-say](README.md)
