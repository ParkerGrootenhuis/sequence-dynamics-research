# Solving rules by cutting

Many of the rules in this repository can be solved exactly by one method: find places where the word splits for good into independent pieces, and list all the pieces that ever occur. If the list is finite, the growth constant follows from it. This page asks **which rules the method solves, and why some answers are so much larger than others.**

The main example is **[slipped digits](../slipped-digits/README.md)**: look-and-say in which each digit is said S runs late. That page has the results and its own proofs. This page explains the cuts behind them and compares other rules.

**What we know**

- **Distance matters** [Empirical]. A count written beside the run it describes gives a small answer. A count that lands one run away gives a large one: degree 71 becomes 1,757.
- **Ordinary cuts fail in frozen regions** [Finite and Empirical]. Some rules grow stretches of the word that map to themselves. The usual test for a cut needs the pieces around it to grow, so it can never confirm a cut there.
- **A self-consistent cut works there** [Theorem, computer-assisted]. It solved slipped digits for S = 1, 2 and 3, and [NC Range](../nc-variants/README.md#nc-range).

| Page | Contents |
|---|---|
| **[Slipped look-and-say](../slipped-digits/README.md)** | The rule, the growth constants and degrees, line and circle |
| [Very large slips](../slipped-digits/LARGE_SLIPS.md) | What happens as the slip grows |
| [Conway's theorem on a circle](../slipped-digits/CIRCLE_THEOREM.md) | Slip 0 when the ends are joined |
| [Rules on a circle](CIRCLES.md) | Other neighbour-count rules without ends |
| [The first searches](FIRST_SEARCHES.md) | Why the earlier method failed, in detail |

## Cuts

A **cut** is a place where the word can be split for good: from then on the two sides evolve independently. Conway used such places to split look-and-say into his 92 elements. Here a program finds them ([`../nc4/code/ncgen2.py`](../nc4/code/ncgen2.py) for the older rules, [code/slip_search.cpp](../slipped-digits/code/slip_search.cpp) for slips).

To prove an ordinary cut, evolve a window around it until the same window appears again on both sides. From then on everything repeats. That needs the word around the cut to grow.

## Self-consistent cuts

Take slipped digits with S = 1: before each digit stands the count of the *next* run. The block `2221122133` repeats itself:

```
counts     3   2   2   1   2   3   …          the block's runs 222 11 22 1 33, over and over
digits         2   1   2   1   3   …

read       …   22  21  12  21  33  …          which is 2221122133 again
```

In a long stretch of these blocks nothing moves. Such a **frozen region** appears in the growing words and gets longer for ever, and an ordinary cut inside it can never be confirmed. But two of the block's five boundaries, after the single 1 and after 33, map to themselves at every step. They are permanent.

A self-consistent cut uses this in two moves:

1. **Assume** that the run next to the boundary on each side stays the block's run. Then each side always passes the other the same length, and the two sides can be followed separately.
2. **Check** the assumption on the finished list of pieces: every piece beside such a cut must end, or begin, with exactly that run.

If every piece passes, induction on time shows that the assumption holds for ever: the pieces really pass each other the assumed lengths, the digits at the boundary differ, so the pieces never merge, and their descendants are again checked pieces. If any piece fails, nothing is claimed. This is the standard method of proof by an inductive invariant.

### What it proves for S = 1

[Theorem, computer-assisted; Finite for the degree]

- The list of pieces is finite: 4,528 states. Of these, 31 have a self-consistent cut on one side and 1 on both sides (two copies of the block, which maps to itself). All 33 piece ends beside the cuts pass the check.
- The lengths agree with the real sequence through generation 60.
- The growing part has 4,271 states and period 1, with growth constant 1.2124522620.
- Its length sequence has minimal recurrence of degree exactly 1,761. The recurrence polynomial P has integer coefficients of at most 23 digits; it is Φ₅ (the 5th cyclotomic polynomial) times an irreducible polynomial H of degree 1,757. The factor Φ₅ comes from [a single 3 between two cuts](../slipped-digits/README.md#the-circle-shows-the-degree-without-extras). So **the growth constant is an algebraic number of degree 1,757**, with minimal polynomial H. The argument is the one used for NC4 and the NC variants (see [`scripts/checks/exact_recurrence.py`](../../scripts/checks/exact_recurrence.py)):
  - modular minimal polynomials at 12 primes ([data/bm_right_only.txt](../slipped-digits/data/bm_right_only.txt)) show no shorter recurrence exists;
  - P, found by CRT over 40 primes ([data/exact/](../slipped-digits/data/exact/)), annihilates the sequence for every t, checked in exact arithmetic by Cayley–Hamilton;
  - P divides exactly by Φ₅, and the factor degrees of H modulo 10 primes ([data/factorisations/](../slipped-digits/data/factorisations/)) leave no possible degree for a proper factor ([data/certificate_right_only.json](../slipped-digits/data/certificate_right_only.json)).
- The mirror rule gives identical numbers. So do rebuilds with a different sampling seed, a larger sample, or 20 instead of 10 runs recognised on each side of a cut; the last adds 10 states, all outside the growing part. The total number of states depends on such choices. The growing part, growth constant and degree did not.

This first proof used an older form of the rule at the ends of the word. The [slipped digits page](../slipped-digits/README.md#on-a-circle) carries the growth constant over to the overhang rule from 1, to circles and to thousands of other starts. Output of the runs: [data/self_consistent_cuts.txt](../slipped-digits/data/self_consistent_cuts.txt).

### Other rules

**S = 2 and S = 3** close in the same way, with one self-consistent cut each: see [the proofs](../slipped-digits/README.md#the-proofs-for-s--1-2-and-3).

**NC Range** resisted at first, because its frozen stretches repeat in length but not in value: runs 222 separated by single markers in an order that does not repeat. Cutting on the lengths alone closes it, with a growth constant of degree 73. See [NC variants](../nc-variants/README.md#nc-range).

## Beside the run, or a run further [Empirical]

Six rules, each writing a number before every digit. The number then stands between two runs. In the middle column it describes only those two. In the right-hand column it also describes, or only describes, the run one place further on.

| The number is | Describes only the runs beside it | Reaches one run further |
|---|---|---|
| one neighbour's length | degree **71**, growth 1.3035772690: this is [look-and-say](#look-and-say-in-disguise) | degree **1,757**, growth 1.2124522620: slipped digits with S = 1 |
| that length + the run's own | degree **69**, growth 1.4415083428 | degree **752**, growth 1.4229287787: [NC1](../nc1-nc2/README.md) |
| both neighbours' lengths | | degree **7,506**: [blind sum](../nc-variants/README.md) |
| both neighbours' + the run's own | | degree **1,533**: [NC2](../nc1-nc2/README.md) |

So the same information gives a far larger answer when it is written further from where it was read. Adding the run's own length makes the answer smaller in the right-hand column, and changes little in the middle one.

Reversing a word swaps left and right, so every rule has a mirror image with the same growth constant. All mirror pairs were computed separately and agree to about 13 digits. All six rules and their mirrors are in [data/family.tsv](data/family.tsv). The recurrence degrees listed there are upper bounds; the degrees above are the proved ones.

An earlier idea, that a count landing a run away passes information across every boundary and so ties all pieces together, did not survive: the frozen regions contradict it. Why distance matters so much is open.

### Look-and-say in disguise

**[Theorem, computer-assisted]** The two rules in the middle column have growth constants of degree 71 and 69.

*Degree 71.* Write before each digit the length of the *previous* run. A word with runs v₁^k₁ v₂^k₂ … vₙ^kₙ becomes

    0 v₁ k₁ v₂ k₂ v₃ … kₙ₋₁ vₙ

Each count stands right after the run it describes. Apart from the ends this is look-and-say with the digit written first, and its constant is Conway's. In the language of slipped digits it is slip −1, with the digits one run *early*, which is [the mirror of slip 0](../slipped-digits/README.md#what-matters-is-the-distance).

*Degree 69.* Add the run's own length: k₁ v₁ (k₁+k₂) v₂ (k₂+k₃) v₃ …. Each number stands between the two runs whose lengths it adds.

[code/toward_side.py](code/toward_side.py) proves the degrees from two starts each and checks the word identities; the polynomials are in [data/toward/](data/toward/). Both have the full symmetric group as Galois group, and each has 47 roots outside the unit circle, so neither constant is a Pisot or Salem number [Finite, from the algebraic-profile programs].

## Rules that look two runs away [Empirical]

Growth estimates from words of about 150 million symbols ([code/two_away_growth.cpp](code/two_away_growth.cpp)). Except for slipped digits, none has a finite list of pieces yet. An early search with one-sided cuts failed, but it also failed on a control that is known to work, so it says little. The [flexible search](../slipped-digits/code/slip_search.cpp) has not been tried on them.

| Before each digit, write | Growth per step |
|---|---|
| Previous run + run after next | about 1.4032 |
| Runs two away on each side, added | about 1.3827 |
| Run two back + next run | about 1.3814 |
| Difference between the two neighbours (one run away) | about 1.2793 |
| Largest of the four nearest runs, not counting this one | about 1.155 |

**Open:** why the answer grows so fast with the distance between a count and the run it describes, and the rules in this table.

## Older names in the programs

The first programs were written before the overhang rule was chosen. They call the rules by which neighbour they read, and they add 1 to every count of a one-neighbour rule so that no digit is 0. That [only renames the digits](../slipped-digits/README.md#older-files): subtract 1 from every symbol to get the words on this page.

| In code and data | On this page |
|---|---|
| `right-only`, count first; or `f = l + 1` | Slipped digits, S = 1, with the older rule for the ends |
| `run after next` | Slipped digits, S = 2, with the older rule for the ends |
| `left-only`, count first; or `f = p + 1` | Slip of one back: look-and-say in disguise |
| `left+self` | The degree-69 rule |
| value first (`vf`) | The digit is written before the number; this gives the mirror rules |
| `3^3 2^2 3^2 2^1 4^2` | The frozen block `2221122133` |
| seed `(1, 2, 1)` for a one-neighbour rule | The start 010 |

## Reproducing

| Script | What it shows | Time |
|---|---|---|
| [code/self_consistent_cuts.py](../slipped-digits/code/self_consistent_cuts.py) | S = 1 and its mirror by self-consistent cuts, with the check (`right-only`, `left-only-vf`); `range` is an early attempt at NC Range, kept for the record | 7 min each |
| [code/build_component.py](../slipped-digits/code/build_component.py) | Rebuilds the S = 1 grammar and writes its growing part for the exact-recurrence checks | 6 min |
| [code/toward_side.py](code/toward_side.py) | Exact growth polynomials of degrees 71 and 69 | 3–6 min |
| [code/family.py](code/family.py) | The six rules and their mirrors | 30 min |
| [code/two_away_growth.cpp](code/two_away_growth.cpp) | Growth estimates for rules that look two runs away | 2 min |

The programs for slipped digits are listed on [their page](../slipped-digits/README.md#reproducing), and those for frozen regions with [the first searches](FIRST_SEARCHES.md#reproducing).

[code/seeded.py](code/seeded.py) loads the NC4 pipeline with a chosen seed (it patches the three hard-coded seeds in memory; `../nc4/code/ncgen2.py` is unchanged on disk). `family.py`, `escalate.py` and the programs for S = 1 need a compiled `research/nc4/code/bm.cpp` as `./bm` in the directory they run from.

The S = 1 proof is the manual-run check `slipped-digits-self-consistent-cuts`. Its exact recurrence is checked by `slipped-digits-exact-factor` (every push) and `slipped-digits-exact-inputs`, `-recurrence`, `-rederive` and `-rebuild` (manual).

[Back to the research index](../README.md)
