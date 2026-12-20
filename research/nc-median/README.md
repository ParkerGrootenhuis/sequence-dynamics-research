# NC Median

**Status — Proved for seed 1** by a computer-assisted argument. General seed classification is open. Each maximal run emits the median of the preceding, current and next lengths, then its value. Missing lengths are zero. Apply all updates simultaneously.

| File | Contents |
|---|---|
| [REPORT.md](REPORT.md) | Proof, example trajectories, boundary and seed controls |
| [code/grammar.py](code/grammar.py) | Constructs a finite fragment grammar |
| [code/verify.py](code/verify.py) | Checks the cuts, graph, recurrence, irreducibility and growth rate |
| [code/recover.py](code/recover.py) | Reconstructs the growth polynomial from the grammar |
| [data/NC_Median.csv](data/NC_Median.csv) | Minimal polynomial of the growth factor, descending degree |

Run `python code/verify.py` from this folder. Use Python 3.10 or later with assertions enabled. No third-party dependencies.

To reconstruct the CSV and compare it byte for byte without creating a file in the checkout, run the following from this folder.

```sh
python code/recover.py | cmp data/NC_Median.csv -
```

[Research index](../README.md) · [Polynomial conventions](../POLYNOMIALS.md)
