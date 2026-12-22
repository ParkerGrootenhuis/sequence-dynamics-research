# Neighbour-Sum

**Status: proved**: exponential growth with factor 2.

| File | Contents |
|---|---|
| [Neighbour_sum_START_HERE.md](Neighbour_sum_START_HERE.md) | Growth theorem (start here) |
| [Neighbour_sum.csv](Neighbour_sum.csv) | Growth polynomial |
| [code/verify.py](code/verify.py) | Finite checks supporting the proof: the generation-14 seed and generation-15 anchor, 13,122 anchored parent-child contexts, 882 preparation-macro parameters, and exact enumeration of 65,536 ideal paths |
| [data/verification.txt](data/verification.txt) | Expected output of `verify.py` |
| [data/path_moments.csv](data/path_moments.csv) | Exact-enumeration averages written by `verify.py`, committed for comparison |
| [Neighbour_sum_exact_growth_handoff.zip](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/releases/download/v0.1.0-rg44-nc2/Neighbour_sum_exact_growth_handoff.zip) | Original exact-growth archive, including the earlier research it builds on (download from the [release](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/releases/tag/v0.1.0-rg44-nc2)) |

## Checking

The theorem is proved by hand in the report. `verify.py` checks the finite calculations the proof uses; as the report says, these support but do not replace the general argument. Standard library only, under a second. The program is byte-identical to the archive and writes `path_moments.csv` beside itself, so run it in a temporary copy from this folder:

```sh
../../scripts/scratch_run.sh -c "code/verify.py" -r "python3 verify.py" \
  -e data -o "path_moments.csv" -s data/verification.txt
```

It also runs in CI as `neighbour-sum` ([checks](../../scripts/checks.tsv)).

Archives (`.zip`) are the original working packages, attached to the [v0.1.0-rg44-nc2 release](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/releases/tag/v0.1.0-rg44-nc2). [Back to the research index](../README.md)
