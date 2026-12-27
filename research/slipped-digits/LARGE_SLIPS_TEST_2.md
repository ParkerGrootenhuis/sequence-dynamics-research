# Is the calculated echo too small? A second test planned in advance

**Plan written on 25 December 2026, before any of its runs.** Parker Grootenhuis gave the go-ahead for the runs. The calculation, the rules for judging and the programs are by Claude (Opus 5.6). Status of the result: **Empirical**, see [Results](#results). Everything above that part is the plan as it stood before the runs.

The [first test](LARGE_SLIPS_TEST_2026-12-25.md) found a small excess of the growth over λ* = 1.26541030380713 at slips 80 and 96. The calculation of *later generations* fitted it, but narrowly. That calculation gave the limit state a memory of two runs. With a [longer memory](ONE_STEP.md#5-where-the-dependence-comes-from) of four it fits the same data better, and it looks about 20% too small: the best factor is 1.19 ± 0.09. Both were seen after the data were known. So they need new slips.

**The question:** by what common factor f must the calculation be multiplied, and is it 1?

## What is measured

| Slip S | Predicted growth − λ*, units 10⁻⁵ | With memory 2 and 3 | Known before | Seeds | Runs |
|---|---|---|---|---|---|
| 72 | **+0.336** | +0.341, +0.360 | −0.1 ± 0.7 | 500001–503000 | 3,000 |
| 88 | **+0.221** | +0.235, +0.222 | not measured | 600001–603000 | 3,000 |
| 112 | **+0.112** | +0.151, +0.123 | not measured | 700001–703000 | 3,000 |
| control: a fresh random slip at every step (S = −1) | 0 | | +0.03 ± 0.03 | 800001–803000 | 3,000 |

- The predictions are the totals after seven steps with memory 4, from [longer_memory.py](code/one-step/longer_memory.py) ([output](data/longer_memory.txt)). Nothing in them is fitted.
- One run, the statistic and the standard errors are as in the first test. An error of about 0.025 is expected for each average.
- **Why 3,000 runs:** f then gets a standard error of about 0.06. If f is really 1.2, the test notices it with a chance of about 90%. With 2,000 runs it would be about 75%.
- **What this test cannot do:** tell memory 2 from memory 4. Their predictions differ by at most 0.04 here, too little for these errors.

## How it will be judged

The explanations and χ² are those of the first test: (a) no excess, (b) the prediction, (c) f times the prediction, with f fitted to all three slips.

1. **The control comes first.** If its average is more than 3 standard errors from zero, there is no verdict.
2. An explanation **fits** if data at least this far from it would occur with a chance of 5% or more. The first test used 1%, and that turned out to be lenient.
3. If (c) does not fit, the falling off with S is not the calculated one, and f means nothing.
4. If (c) fits and f is more than 2 standard errors from 1, the calculation is **too small** (or too large) by about that factor. Otherwise **no error in its size is shown**, and the page gives the range f ± 2 standard errors.
5. If (a) fits as well, the page will say that no excess was shown.
6. The averages are compared with λ* itself. The comparison with the control, and any joining with the data of the first test, are second looks that decide nothing.

**A guess in advance:** f is about 1.2, (c) fits and (a) does not.

## Rules for the runs

They are [those of the first test](LARGE_SLIPS_TEST_2026-12-25.md#rules-for-the-runs): mixed order, no averages looked at until all 12,000 runs are done, no runs added or dropped because of how they look, and every result saved as it finishes.

| Command | What it does |
|---|---|
| `PLAN=2 python3 large_slips.py run ./slip_fast FOLDER WORKERS` | All runs, or those still missing: about 2 h 45 min, six at a time |
| `PLAN=2 python3 large_slips.py status FOLDER` | How many are done |
| `PLAN=2 python3 large_slips.py report FOLDER OUT` | The comparison, when all are done |

[large_slips.py](code/one-step/large_slips.py) was extended for this plan. Without `PLAN=2` it still gives the report of the first test, byte for byte.

## Results

**The calculation has the right shape but is too small, by a factor of about 1.21.** The guess made in advance was right. [Empirical]

All 12,000 planned runs were done on 27 December 2026, in one go and with no seed left out. The averages were first looked at after the last run. Units 10⁻⁵, standard error in brackets:

| Slip S | Runs | Measured growth − λ* | Predicted | Distance from zero | Distance from the prediction |
|---|---|---|---|---|---|
| 72 | 3,000 | **+0.398** (0.025) | +0.336 | 15.8 errors | 2.5 errors above |
| 88 | 3,000 | **+0.298** (0.026) | +0.221 | 11.6 errors | 3.0 errors above |
| 112 | 3,000 | **+0.110** (0.025) | +0.112 | 4.4 errors | 0.1 errors below |
| control | 3,000 | **+0.021** (0.025) | 0 | 0.8 errors | |

**The control agrees with zero**, so there is a verdict:

| | Explanation | χ² | Chance of data at least this far off | Verdict (5% rule) |
|---|---|---|---|---|
| (a) | No excess | 402.30 | 7·10⁻⁸⁷ | **does not fit** |
| (b) | The prediction | 14.90 | 0.19% | **does not fit** |
| (c) | f times the prediction, f = 1.213 ± 0.061 | 2.54 | 28% | **fits** |

(c) fits and f is 3.5 standard errors from 1. So by rule 4 the calculation is too small by about that factor. The range f ± 2 standard errors is 1.09 to 1.33.

**What this does not show.**
- *Why* the calculation is too small. It is a linear theory with a memory of four runs. Which of these matters, or whether something else is missing, is not known.
- That the factor is the same at every slip. One factor fits these three, but at S = 112 alone the error is too large to tell 1 from 1.2. At S = 60 the calculation misses [more than this](ONE_STEP.md#5-where-the-dependence-comes-from).
- The second look, against the control instead of λ*, is weaker. There f = 1.135 ± 0.086, and (b) fits too, with a chance of 25%. By rule 6 this decides nothing, but the factor should not be taken as exact.

The comparison as printed is in [data/large_slips_2_report.txt](data/large_slips_2_report.txt), and the value of every run in [data/large_slips_2_runs.txt](data/large_slips_2_runs.txt). The averages, χ² and f were also computed a second time by a separate short script, with the same result. The runs took 2 h 40 min, six at a time.

[The first test](LARGE_SLIPS_TEST_2026-12-25.md) · [One step would be enough](ONE_STEP.md) · [Slipped look-and-say](README.md)
