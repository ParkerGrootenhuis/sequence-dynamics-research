# NC Max

Each run emits the largest of its own and its neighbours' lengths. **Status: proved**: cubic growth with a periodic correction.

| File | Contents |
|---|---|
| [NC_Max_START_HERE.md](NC_Max_START_HERE.md) | Population theorem (start here) |
| [NC_Max.csv](NC_Max.csv) | Growth polynomial |
| [code/verify_exact.py](code/verify_exact.py) | Rebuilds the 64-state graph, checks cut conditions and direct word equality through generation 80, recurrence residuals, gcd and leading coefficient |
| [code/stable.py](code/stable.py), [code/explore.py](code/explore.py) | Graph construction and the direct word evolution it is checked against |
| [data/verification.txt](data/verification.txt) | Expected output of `verify_exact.py` |
| [data/prior_maximum.csv](data/prior_maximum.csv) | Independent earlier census the counts are compared with (input) |
| [data/population.csv](data/population.csv), [data/polynomial.csv](data/polynomial.csv), [data/stable_graph.json](data/stable_graph.json), [data/generating_function.txt](data/generating_function.txt) | Outputs of `verify_exact.py`, committed for comparison |
| [NC_Max_exact_growth_handoff.zip](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/releases/download/v0.1.0-rg44-nc2/NC_Max_exact_growth_handoff.zip) | Original exact-growth archive (download from the [release](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/releases/tag/v0.1.0-rg44-nc2)) |

## Checking

The programs in `code/` are byte-identical to the archive, where they sat beside their inputs and wrote outputs next to themselves. To check without modifying them or writing into the checkout, run from this folder (needs sympy and scipy; see [scripts/requirements-checks.txt](../../scripts/requirements-checks.txt)):

```sh
../../scripts/scratch_run.sh -c "code/explore.py code/stable.py code/verify_exact.py data/prior_maximum.csv" \
  -r "python3 verify_exact.py" -e data \
  -o "population.csv polynomial.csv stable_graph.json generating_function.txt" -s data/verification.txt
```

This runs the checker in a temporary copy, requires its output to equal `data/verification.txt`, and requires each regenerated file to equal its committed copy byte for byte. About two seconds. It also runs in CI as `nc-max` ([checks](../../scripts/checks.tsv)).

Archives (`.zip`) are the original working packages, attached to the [v0.1.0-rg44-nc2 release](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/releases/tag/v0.1.0-rg44-nc2). [Back to the research index](../README.md)
