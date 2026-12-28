# Rule 30: which centre columns are possible?

**Status: Exploratory.** Nothing here has been peer reviewed, and nothing here settles whether the centre column repeats. The main finding is certified by computer for many cases, and is a **Conjecture** in general. A few searches found no earlier work on period 4, but they were not thorough, so none of this is claimed to be new.

Rule 30 updates a row of white (0) and black (1) cells: new cell = left XOR (centre OR right). From one black cell, the centre column begins 1, 1, 0, 1, 1, 1, 0, 0, … Whether it ever settles into repeating is the first of [Wolfram's Rule 30 prize problems](https://writings.stephenwolfram.com/2019/10/announ), and it is open.

## The question, turned around

The rule can be run sideways: left = new XOR (centre OR right). So if the centre column and the right side of the starting row are chosen, the left side is forced. "The centre never settles into repeating" then says: no column that ends up repeating, with a white right side, leads back to a white left side.

**Known.** We take these statements from [Condrey, arXiv:2609.09431](https://arxiv.org/abs/2609.09431) (2026, a preprint). We read it only through an AI-made summary, and have not checked its proofs.

- Jen: in the orbit of a finite starting row, at most one column ends up repeating.
- Condrey: no column of a non-empty finite row ends up constant. Every longer period is left open.

## Main finding: a centre of period 4 seems to be impossible

Let the centre repeat every 4 steps: 0001, 0011 or 0111, from any starting point. In every case tried, column 1, just right of the centre, then ends up repeating too. If that always happens for finite right sides, two columns repeat, and Jen's theorem excludes period 4 for every finite starting row.

**Why it happens.** The right side organises itself into three parts:

> centre · a regular **strip** · a **wall** of 8 columns · disorder

- **The wall** repeats every 8 steps. It stands to the right of a column 0111.
- **The strip** repeats every 4 steps. Leftwards from the wall its columns are 0111, 1001, 1100, 0100, 0100, 1100, 0101, 0111, …, and the last seven of these come back for ever. It is forced: two neighbouring columns decide everything to their left. Its width depends on the right side, and may be 0.
- **Nothing gets through** once the 5 cells behind the wall are in a suitable state.

**Wall lemma [Theorem, computer-assisted].** Let a column repeat 0111, and let the 8 cells to its right be the wall at the right moment. Call a choice of the next 5 cells *safe* if it is in the lists that [wall_lemma.py](code/wall_lemma.py) computes: 14 to 30 of the 32 choices, depending on the moment. Then the wall stays for ever, whatever lies further right. *Proof:* one step takes every safe choice to a safe choice at the next moment, for both values of the next cell. The program checks all of them.

**[Finite, computer-assisted]** For all 30,576 cases tried, column 1 repeats for ever, every 4 or 8 steps. These are the three patterns from every starting point, with all right sides of up to 11 cells and 500 random ones of 200 cells for each pattern. There are two certificates, by separate programs:

1. The run reaches a strip, a wall and a safe choice, so the lemma applies. The widest strip had 17 columns. [Output](data/wall_lemma.txt)
2. Keep the first m cells, let the cells beyond do anything, and follow the set of all possible states until it returns. Here m = 14 to 30 was enough. [Output](data/certify_all.txt)

**[Conjecture]** For a centre of period 4, column 1 ends up repeating for every finite right side.

### Looking for an exception

- **Finite right sides [Empirical].** All 196,608 cases with up to 14 cells settled within 4,000 steps, the slowest at step 1,340. After 500 steps fewer than 1% were left. [Output](data/slowest.txt)
- **Infinite right sides without a wall [Finite].** If every column repeats within 4, 8, 12 or 16 steps, there are only two kinds: the strip going on for ever, and, for the centre 0001, a pattern that comes back every 80 columns. In both, column 1 repeats, so neither is an exception. [Output](data/cycles.txt)
- **Few possibilities [Finite].** Over every right side, column 1 can show only 72 to 166 different sequences in its first 26 steps, depending on the pattern and its starting point. [Output](data/words.txt)

**What is missing.** A proof that a finite right side cannot keep column 1 irregular for ever. An exception would have to be irregular, or have a period that was not checked.

**Periods 2 and 3 are different.** With 6,000 steps, column 1 was seen to repeat in 6 of 104 cases for the centre 01, and in 28 of 312 for 001 and 011. [Output](data/settle.txt)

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
| [code/wall_lemma.py](code/wall_lemma.py) | The wall lemma, and the first certificate |
| [code/walls.py](code/walls.py), [code/certify_all.py](code/certify_all.py) | The second certificate; the columns between centre and wall, for a sample of 3,822 cases |
| [code/slowest.cpp](code/slowest.cpp) | The finite right sides that take longest to settle |
| [code/cycles.cpp](code/cycles.cpp) | Right sides in which every column repeats |
| [code/words.cpp](code/words.cpp) | How many sequences column 1 can show |
| [code/settle.py](code/settle.py), [code/leftovers.py](code/leftovers.py) | Plain runs of 6,000 steps, also for periods 2 and 3 |
| [code/sideways.py](code/sideways.py) | Forced left sides |
| [code/reach.py](code/reach.py) | How far away a cell matters |
| [code/jump.cpp](code/jump.cpp), [code/check_jump.py](code/check_jump.py), [code/fit.py](code/fit.py) | Jump sizes, a slow independent check for k up to 5, and the search for a recurrence |
| [code/constant.py](code/constant.py) | The column as a number |
| [code/check.sh](code/check.sh) | The checks |

## Reproducing

From this folder, with g++ and Python 3 (standard library only):

```sh
bash code/check.sh wall       # the wall lemma and the first certificate
bash code/check.sh sets       # the second certificate
bash code/check.sh cycles     # right sides in which every column repeats
bash code/check.sh slowest    # the slowest finite right sides
bash code/check.sh sideways   # the forced left sides
bash code/check.sh jump       # jump sizes up to k = 12, and a slow comparison
```

Each takes seconds on 8 processors. Without a check: `settle.py`, `reach.py`, `constant.py`, `words 26 PATTERN…`, and `jump 30 16`, which gives the full table of jump sizes in about 5 minutes.

*Made on 28 December 2026 by Claude, from Parker Grootenhuis's questions.*

[Back to the research index](../README.md)
