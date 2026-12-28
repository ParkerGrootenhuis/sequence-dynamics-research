# Rule 30: which centre columns are possible?

**Status: Exploratory.** Nothing here has been peer reviewed, and nothing here settles whether the centre column repeats. The main finding is certified by computer for many cases, and is a **Conjecture** in general. Much of the work on period 4 was already known: the strip, the wall and the missing step are all in the Wolfram Institute's [Rule30PrizeKit](https://github.com/WolframInstitute/Rule30PrizeKit). See [Earlier work on period 4](#earlier-work-on-period-4). None of this is claimed to be new.

Rule 30 updates a row of white (0) and black (1) cells: new cell = left XOR (centre OR right). From one black cell, the centre column begins 1, 1, 0, 1, 1, 1, 0, 0, … Whether it ever settles into repeating is the first of [Wolfram's Rule 30 prize problems](https://writings.stephenwolfram.com/2019/10/announ), and it is open.

## The question, turned around

The rule can be run sideways: left = new XOR (centre OR right). So if the centre column and the right side of the starting row are chosen, the left side is forced. "The centre never settles into repeating" then says: no column that ends up repeating, with a white right side, leads back to a white left side.

**Known.** Claude has read these three papers for the statements used here; no mathematician has checked the use made of them.

- [Jen 1990](https://www.osti.gov/servlets/purl/7230855), Proposition 3: for rules like Rule 30, from a finite non-empty row, at most one column ends up repeating.
- [Kopra 2023](https://arxiv.org/abs/2202.13809), Theorem 3.5: two neighbouring columns never both do, for a wider family of rules. Whether a single column can is called unsolved there.
- [Condrey 2026](https://arxiv.org/abs/2609.09431), a preprint: no column of a finite non-empty row ends up constant. It leaves every longer period open.

## Two neighbouring columns cannot both repeat

This is the only outside fact that the argument needs, and for Rule 30 it has a short proof. It is Jen's and Kopra's argument, written out for this case.

**Lemma [Theorem].** From a finite non-empty row, two neighbouring columns never both end up repeating.

*Proof.* Suppose columns 0 and 1 both have period p from step T on.

1. Column −1 at step t is cell(0, t+1) XOR (cell(0, t) OR cell(1, t)). So it has period p from step T on as well, with the same T. The same then holds for the columns −2, −3, and so on.
2. Let the leftmost black cell of the starting row be at position a. Since 001 gives 1 and 000 gives 0, it moves exactly one place left in every step.
3. Choose a step n ≥ T + p with a − n < 0. The column a − n is white before step n, which covers a whole period from step T on. So it is white from step T on. But the left edge makes it black at step n. Contradiction. ∎

## Main finding: a centre of period 4 seems to be impossible

Let the centre repeat every 4 steps: 0001, 0011 or 0111, from any starting point. In every case tried, column 1, just right of the centre, then ends up repeating too. If that always happens for finite right sides, two neighbouring columns repeat, and the lemma excludes period 4 for every finite starting row.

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

### Earlier work on period 4

The first version of this page said that a few searches had found no earlier work. They had missed the Rule30PrizeKit, a public collection of results checked in Lean. Claude has read the descriptions and main statements of its modules on period 4, not every proof, and has not searched the prize's submissions site.

**Already there:**

- **The strip and the wall.** The strip is what the kit calls the *ether*, and the wall is the same wall. The kit proves that both stay for ever, for every width of the strip. [Rule30Ether](https://github.com/WolframInstitute/Rule30PrizeKit/blob/8ef935cbb7a45834f351fdd503021870e0d94f47/lean/Ruliology/CellularAutomata/Rule30Ether.lean) Its list has 109 states of the wall and the 5 cells behind it. The safe choices above give 185, which include all 109.
- **The wall's 8-step clock.** [Rule30PeriodFourSecondary](https://github.com/WolframInstitute/Rule30PrizeKit/blob/8ef935cbb7a45834f351fdd503021870e0d94f47/lean/Ruliology/CellularAutomata/Rule30PeriodFourSecondary.lean)
- **The missing step.** It is stated there as two open conjectures, *Absorption* and the weaker *Lock*. Absorption says that every finite right side reaches the strip and the wall. Lock asks only that column 1 ends up repeating at the steps where the centre is white, or that some column to the right of the centre ends up repeating. Lock is enough to exclude period 4. The conjecture above implies Lock.
- **Some cases of Absorption**, proved for right sides with one black cell, and for those that begin with about 30 white cells. [Rule30EtherSingleCell](https://github.com/WolframInstitute/Rule30PrizeKit/blob/8ef935cbb7a45834f351fdd503021870e0d94f47/lean/Ruliology/CellularAutomata/Rule30EtherSingleCell.lean), [Rule30EtherSingleCellWords](https://github.com/WolframInstitute/Rule30PrizeKit/blob/8ef935cbb7a45834f351fdd503021870e0d94f47/lean/Ruliology/CellularAutomata/Rule30EtherSingleCellWords.lean)
- **The pattern of 80 columns** for the centre 0001, listed below. The kit also uses it to build finite right sides that take as long as one likes to settle. [Rule30CarrierAbsorption](https://github.com/WolframInstitute/Rule30PrizeKit/blob/8ef935cbb7a45834f351fdd503021870e0d94f47/lean/Ruliology/CellularAutomata/Rule30CarrierAbsorption.lean)

**Not found there**, in what was read: the bounds on the number of sequences and on the periods of column 1, and the searches for slow right sides. That does not show that they are new.

**A warning from period 3.** For the centre 001, the kit first asked whether every finite right side reaches one particular trap. That is false, because there is a second trap. [Rule30EtherThreeNotAbsorption](https://github.com/WolframInstitute/Rule30PrizeKit/blob/8ef935cbb7a45834f351fdd503021870e0d94f47/lean/Ruliology/CellularAutomata/Rule30EtherThreeNotAbsorption.lean) So for period 4 it is safer to aim for Lock than for the wall.

### Looking for an exception

- **Finite right sides [Empirical].** All 196,608 cases with up to 14 cells settled within 4,000 steps, the slowest at step 1,340. After 500 steps fewer than 1% were left. [Output](data/slowest.txt)
- **Chosen to be slow [Empirical].** A search that adds cells at the far end, two at a time, kept column 1 irregular until step 1,681 with 104 cells. Wider right sides generally lasted longer. [Output](data/stubborn.txt)
- **Infinite right sides in which every column repeats [Finite].** For every time period 4, 8, …, 28 there are only two kinds: the strip going on for ever, and, for the centre 0001, a pattern that comes back every 80 columns. In both, column 1 repeats every 4 or 8 steps. [Output](data/cycles.txt)

### How little freedom column 1 has

These two results hold for **every** right side, finite or not. They keep m cells and let the cells beyond do anything.

- **Few sequences [Finite, computer-assisted].** The number of sequences that column 1 can show in n steps grows by a factor of at most about 1.077, 1.069 and 1.067 per step, for the centres 0001, 0011 and 0111. That is with m = 18, and the bound was still falling as m grew. Full freedom would be a factor 2. [Output](data/freedom.txt) In the first 26 steps the exact number is 72 to 166, depending on the pattern and its starting point. [Output](data/words.txt)
- **Few periods [Finite, computer-assisted].** Column 1 was tested for 75,292 repeating patterns, one for each up to shifts by 4, with periods 4 to 28. All but 11 are impossible. Eight of the 11 have period 4 or 8. The other three have periods 12, 16 and 28, and may or may not occur. If they do, column 1 still repeats, so they would not be exceptions. [Output](data/periods.txt)

### What is missing

A proof that a finite right side cannot keep column 1 irregular for ever. The slow right sides suggest that some *infinite* right side may do so. If one exists, no argument about every right side can work, and a proof has to use that the row is finite. More computing alone would then not be enough. We do not know whether one exists. It would be useful to find one, or to show that the factor above falls to 1. No such right side was found in the kit either. It does prove a limit of the method: if the cells beyond the first 20 may do anything, column 1 can stay irregular. [Rule30EtherTrapWidth20](https://github.com/WolframInstitute/Rule30PrizeKit/blob/8ef935cbb7a45834f351fdd503021870e0d94f47/lean/Ruliology/CellularAutomata/Rule30EtherTrapWidth20.lean)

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
| [code/stubborn.cpp](code/stubborn.cpp) | The search for slow right sides |
| [code/cycles.cpp](code/cycles.cpp) | Right sides in which every column repeats |
| [code/freedom.cpp](code/freedom.cpp), [code/periods.cpp](code/periods.cpp) | The bound on the number of sequences, and the possible periods, of column 1 |
| [code/check_freedom.py](code/check_freedom.py) | Independent check of these two for small cases |
| [code/words.cpp](code/words.cpp) | Exact number of sequences of column 1 in the first 26 steps |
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
bash code/check.sh stubborn   # the search for slow right sides
bash code/check.sh freedom    # the bound up to m = 14, and the independent check
bash code/check.sh periods    # the possible periods of column 1, up to 20
bash code/check.sh sideways   # the forced left sides
bash code/check.sh jump       # jump sizes up to k = 12, and a slow comparison
```

Each takes seconds on 8 processors. `cycles` is checked up to period 20. Without a check: `settle.py`, `reach.py`, `constant.py`, `words 26 PATTERN…`, and `jump 30 16`, which gives the full table of jump sizes in about 5 minutes.

*Made on 28 December 2026 by Claude, from Parker Grootenhuis's questions.*

[Back to the research index](../README.md)
