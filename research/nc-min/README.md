# NC Min

**Status — Proved** by a computer-assisted argument for finite words of nonnegative integer symbols under two boundary conventions. Independent review is welcome.

NC stands for neighbour-count. Each run emits the minimum of its own and adjacent run lengths, then its value. All runs update simultaneously. With zero padding the seed 1 reaches 0001 after two steps. The sharp worst-case settling time over all nonempty finite seeds is six steps.

| File | Contents |
|---|---|
| [REPORT.md](REPORT.md) | Proof, assumptions, bounds and examples |
| [code/verify.py](code/verify.py) | Reconstructs and checks the finite-state certificates |
| [data/NC_Min.csv](data/NC_Min.csv) | Minimal polynomial of the growth factor 1 |

Run `python code/verify.py` from this directory with Python 3.10 or later. Leave assertions enabled. No packages are required.

[Research index](../README.md) · [Polynomial conventions](../POLYNOMIALS.md)
