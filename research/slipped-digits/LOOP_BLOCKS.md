# How many building blocks do the loops have?

**Status: draft proof, computer-assisted.** Written by Claude (Opus 5.6) and not yet read by anyone else. The counts for S = 1 to 6 come from two programs, the one for S = 7 from one program run in two search orders. The question is Parker Grootenhuis's. This is a side result: nothing else in this repository depends on it.

A *loop* is a circle that one step of [slipped look-and-say](README.md#loops) does not change. A loop that can be cut into two shorter loops is made of them. The ones that cannot be cut are the *building blocks*. With digits 1 to 3:

| Slip S | Building blocks | Families | Runs in the longest |
|---|---|---|---|
| 1 | 4 | 3 | 6 |
| 2 | 5 | 3 | 5 |
| 3 | 33 | 9 | 19 |
| 4 | 26 | 10 | 18 |
| 5 | 4,529 | 121 | 60 |
| 6 | 288,176 | 1,008 | 85 |
| 7 | 568,943,081,113 | 3,502,053 | 188 |

The number is finite for every S (part 2). Apart from the dip at S = 4 it grows very fast. This does not contradict that the number of loops *of a given size* [only repeats as S grows](README.md#loops): with a larger slip a loop must agree over a longer stretch before it can be cut, so longer loops stay whole.

## 1. The rule for a loop

Let the runs have lengths c_j and digits d_j, in a circle of n ≥ 2 runs. The count written between runs j − 1 and j is c_{j+S}. The circle stays in place when, for every j,

1. d_j ≠ d_{j−1},
2. c_{j+S} is d_{j−1} or d_j, so that no new run is made,
3. c_j = 1 + [c_{j+S} = d_j] + [c_{j+S+1} = d_j].

So all lengths are at most 3. (A loop that turns round instead is excluded by the draft proof that a circle [is frozen or makes a new run](EVERY_SLIP_FACTS.md).) Each condition looks at S + 3 neighbouring runs at most. An endless row follows the rules if every S + 3 neighbours do, and a circle is a loop if its endless repetition follows them.

## 2. When a loop can be cut

At a boundary between two runs, the runs before it have a *past class*: the set of all futures that may follow. The runs after it have a *future class*: the set of all pasts that may come before. Both depend on S + 2 runs only, so there are finitely many.

**Same past class twice: the loop can be cut there.** Let u be the runs from the first boundary to the second and v the rest. Reading u leads from the class back to itself, so u can be read again and again. So u is a loop, and so is v. ∎

So a building block never has the same past class twice. **There are finitely many for every S**, and none has more runs than there are past classes.

**Long parts.** If u and v both have at least S + 2 runs, then they are loops exactly when the past of each boundary may be followed by the future of the other. For a shorter part the rule of part 1 is tested directly.

## 3. Families

**A free run** has length 1 and the same digit p on both sides. **Its digit can be changed to the other digit that is not p, and the circle stays a loop.** *Proof.* By condition 3 the count before the run is not its digit, so it is p, and the count after it is p too. The digit of a run is used in no other condition, except that it differs from its neighbours. ∎

Two free runs are never neighbours: by condition 3 the count between them would have to be the digit of the second, and also not. So all free runs can be changed independently. The loops obtained from one another in this way are a *family*. The program follows only the member in which each free run has the smaller digit, the *representative*.

**If the representative has the same past class twice, no member is a building block.** *Proof.* Let the boundaries be before runs i and k. By part 2 the representative can be cut there. Changing a free run inside a part does no harm: after the cut its neighbours have the same digits as before. For a free run at the start of a part this is so because the count before it must still be the digit on its left. What can go wrong is only that a changed run i − 1 or k − 1 meets an equal digit after the cut.

Let run i − 1 be free, with neighbours p; the case of run k − 1 is the same. The actual future of i may also follow the past of k. In it the count c_{i−1+S} is p (here S ≥ 1 is used) and run i has digit p. So run k − 1 has a digit other than p, it has length 1, and the run before it has digit p.

- *If d_k = p,* both runs are free. After the cut each of them stands before a run of digit p. So the cut is always allowed.
- *If d_k = q ≠ p,* then d_{k−1} is the third digit r, and it is fixed. In the representative run i − 1 must differ from d_k = q, so it is r too, and the cut works. In the member where it is q, cut one run earlier, before i − 1 and before k − 1. Compared with the parts of the representative, the two runs have changed places. One part is then the same circle as before. In the other the q stands between two runs of digit p, where a run of length 1 is free. So both parts are loops. ∎

## 4. The search

The program walks from past class to past class, starting from the class with the lowest number, and never enters a class with a lower number or one used before. So each representative is found once. It gives up a path only when

- no way back to the start through unused classes is left, or
- every future still possible leads to a cut that works for *all* choices of the free runs. When it is not sure that a run is free, it demands both digits. When it is not sure that the rest of the loop is long enough, it waits.

At the end every pair of boundaries is tested, with all choices of the free runs beside them. This gives a list of forbidden choices for the family, and the program counts the choices that avoid them all. If a pattern looks the same after a turn, the number is divided by the number of such turns, since a building block itself never repeats.

In all seven cases no cut depended on two free runs at once. So the number of building blocks in each family is a power of 2, before that division.

## 5. The checks

| Program | What it does | Slips | Time |
|---|---|---|---|
| [loops.py](code/loops.py) | Lists all loops that do not pass a window twice, then drops those that can be cut | 1 to 3 (4 with a small change) | seconds |
| [one_by_one.cpp](code/loop-blocks/one_by_one.cpp) | Finds every building block by itself, without families, comparing runs directly | 1 to 6 | up to half a minute, 12 threads |
| [families.cpp](code/loop-blocks/families.cpp) | The method of part 4 | 1 to 7 | S = 7: two minutes, 15 threads |

- For S = 1 to 6 the two C++ programs agree in the number of building blocks of every length.
- For S = 7 families.cpp was run with two orders of the classes, so with different starts and different paths (1.02 and 0.37 billion steps). Total, families and the number for every length are the same. A mistake in the method itself could still appear in both.

All numbers by length are in [data/loop_blocks.txt](data/loop_blocks.txt). CI checks S = 1 to 6 with families.cpp and 1 to 5 with one_by_one.cpp (`slipped-digits-loop-blocks`); the slow checks are `slipped-digits-loop-blocks-6` and `slipped-digits-loop-blocks-7`.

[Slipped look-and-say](README.md) · [Frozen pieces](FROZEN_PIECES.md)
