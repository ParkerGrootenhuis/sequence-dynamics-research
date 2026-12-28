# Rule 30: which centre columns are possible?

**Status: Exploratory.** Nothing here has been peer reviewed, and nothing here settles whether the centre column repeats. The main finding is **Empirical**, with a computer-checked part. We have made only quick searches for earlier work, so none of this is claimed to be new.

Rule 30 updates a row of white (0) and black (1) cells: new cell = left XOR (centre OR right). From one black cell, the centre column begins 1, 1, 0, 1, 1, 1, 0, 0, … Whether it ever settles into repeating is the first of [Wolfram's Rule 30 prize problems](https://writings.stephenwolfram.com/2019/10/announ), and it is open.

## The question, turned around

The rule can be run sideways: left = new XOR (centre OR right). So if the centre column and the right side of the starting row are chosen, the left side is forced. "The centre never settles into repeating" then says: no column that ends up repeating, with a white right side, leads back to a white left side.

**Known.** We take these statements from [Condrey, arXiv:2609.09431](https://arxiv.org/abs/2609.09431) (2026, a preprint). We read it only through an AI-made summary, and have not checked its proofs.

- Jen: in the orbit of a finite starting row, at most one column ends up repeating.
- Condrey: no column of a non-empty finite row ends up constant. Every longer period is left open.

## Main finding: a centre of period 4 seems to be impossible

Let the centre repeat every 4 steps: 0001, 0011 or 0111, from any starting point. Then column 1, just right of the centre, ended up repeating too, in every case tried. If that always happens for finite right sides, two columns repeat, and Jen's theorem excludes period 4 for every finite starting row.

| Centre | Runs | Column 1 seen to repeat |
|---|---|---|
| 0001, 0011, 0111 | 30,576 | **all**, every 4 or 8 steps |
| 01 | 104 | 6 |
| 001, 011 | 312 | 28 |

- **[Empirical]** The table: 6,000 steps each, judged on the second half. For period 4 the right sides are all those of up to 11 cells, and 500 random ones of 200 cells for each pattern. [Output](data/settle.txt)
- **[Finite, computer-assisted]** For 11,841 of 12,288 cases with right sides of up to 10 cells (96.4%), column 1 repeats for ever. Method: keep cells 1 to 18 and let the cells beyond do anything. This gives a finite graph. A case is certified when it reaches a node from which every loop forces column 1 to repeat. [Output](data/lock.txt)
- **[Conjecture]** For a centre of period 4, column 1 ends up repeating for every finite right side.

**What is missing.** With 18 cells, each period-4 pattern still has one group of states in which column 1 is not forced to repeat. So the certificate does not cover every right side. The other 3.6% of the cases were not certified. The runs above suggest that they repeat as well, for a reason that the certificate misses.

**Next.** Find out what holds those 3.6% in place. For periods 2 and 3 column 1 usually did not repeat, so this method does not seem to help there.

## Other observations

**The forced left sides [Empirical].** For all repeating columns of period 1 to 4, with 16 small right sides and 1,000 steps, no left side turned white except for the empty row. The longest white stretch was 13 cells. For periods 2 and 3 no period was seen in 127 of 128 cases. For period 4 most left sides repeat every 7, 14 or 28 cells. [Output](data/sideways.txt)

**The two sides differ [Empirical].** Flip one cell of a random row and look at the centre 200 steps later. A flip 100 cells to the left changes it about half the time; one 100 cells to the right never did in 400 tries. Changes from the left always move at full speed, since the left cell is XORed in. Those from the right are often blocked by the OR. This is probably well known. [Output](data/reach.txt)

**Jumping k steps [Finite].** The cell k steps ahead depends on 2k + 1 cells. The table counts the nodes of the smallest decision diagram that reads them in a fixed order. No recurrence of order 7 or less fits any of the columns in the full table. These sizes grow much faster than the k² or so cell updates of a plain run, so this is no shortcut.

| k | Left to right | Right to left | Centre first |
|---|---|---|---|
| 4 | 53 | 28 | 38 |
| 8 | 1,311 | 405 | 841 |
| 12 | 36,651 | 4,836 | 23,821 |
| 16 | 1,065,715 | 47,909 | 542,168 |

[Output for k = 1 to 16](data/jump_sizes.txt)

**The column as a number.** Read as binary digits, the column is 0.862389783947…, which is [A365254](https://oeis.org/A365254). The column ends up repeating exactly when this number is rational. From the first 20,000 digits, a fraction equal to it would need a denominator of at least about 3,000 digits. Almost any random-looking string gives a similar bound. [Output](data/constant.txt)

## Files

| File | Purpose |
|---|---|
| [code/lock.cpp](code/lock.cpp) | The graph for a repeating centre, and the certified runs |
| [code/check_lock.py](code/check_lock.py) | Independent check of the graphs up to 12 cells; needs scipy |
| [code/settle.py](code/settle.py), [code/leftovers.py](code/leftovers.py) | The 6,000-step runs of the main table |
| [code/sideways.py](code/sideways.py) | Forced left sides |
| [code/reach.py](code/reach.py) | How far away a cell matters |
| [code/jump.cpp](code/jump.cpp), [code/check_jump.py](code/check_jump.py), [code/fit.py](code/fit.py) | Jump sizes, a slow independent check for k up to 5, and the search for a recurrence |
| [code/constant.py](code/constant.py) | The column as a number |
| [code/check.sh](code/check.sh) | The checks |

## Reproducing

From this folder, with g++ and the [pinned Python packages](../../scripts/requirements-checks.txt):

```sh
bash code/check.sh jump       # jump sizes up to k = 12, and the slow comparison
bash code/check.sh lock       # the graphs and the certified runs
bash code/check.sh sideways   # the forced left sides
python3 code/settle.py        # the main table; under a minute on 8 processors
```

`jump 30 16` gives the full table of jump sizes in about 5 minutes. The graphs with 14 to 18 cells, and the certified runs, rest on `lock.cpp` alone.

*Made on 28 December 2026 by Claude, from Parker Grootenhuis's questions.*

[Back to the research index](../README.md)
