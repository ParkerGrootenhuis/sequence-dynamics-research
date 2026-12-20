# Extended NC Max

For each maximal run, emit the largest run length among the current run, up to L previous runs and up to R following runs, then emit the original symbol. Update simultaneously from seed 1. At L = R = 1 this is [NC Max](../nc-max/).

**Proved** for every finite pair of nonnegative integer radii from seed 1. The [growth map](REPORT.md) identifies five exponential cases, one quadratic case and one cubic case. The rest grow linearly, become fixed or alternate between two words.

**Open** for arbitrary seeds. The classification does not determine every exponential growth constant.

| File | Contents |
|---|---|
| [REPORT.md](REPORT.md) | Growth map, proofs and exact population formulas for selected radii |
| [code/verify.py](code/verify.py) | Fragment graphs, substring certificates, insertion checks and cycle checks |

From the repository root run the checker with standard Python 3.10 or later and assertions enabled.

```sh
python3 research/extended-nc-max/code/verify.py
```

The output uses E for exponential, C for cubic, Q for quadratic, L for linear, F for fixed and T for a two-cycle. Check for the final success message after all certificates run.

[Research index](../README.md)
