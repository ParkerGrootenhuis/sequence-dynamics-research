# Slipped counts

> **The rule.** Write the runs around a circle. Before each run's digit, write the length of the run S places ahead. Start from 1 and repeat.

With S = 0 this is look-and-say, on a circle. For example, take the circle `1222332`, whose runs are 1, 222, 33, 2:

| S | Before each digit, write the length of | `1222332` becomes | Growth constant | Algebraic degree |
|---|---|---|---|---|
| 0 | this run | `11322312` | 1.3035772690 | 71 (Conway) |
| 1 | the next run | `31221312` | 1.2124522620 | **1,757** |
| 2 | the run after next | `21121332` | 1.2647670448 | **13,697** |
| 3 | the run three ahead | `11123322` | 1.2507171397 | about 618,400 (estimate, not proved) |

## Where things stand

| Claim | Status |
|---|---|
| Growth constants for S = 0 to 3, and degrees for S = 0, 1, 2 | **Theorem**, computer-assisted |
| The circle and the line have the same constants, for 3,681 starting circles | **Theorem**, computer-assisted |
| Slipping back S is slipping ahead S − 1 in a mirror | **Theorem** |
| Degree about 618,400 for S = 3 | **Empirical** |
| S = 0: every circle except `22` splits into Conway's elements and grows at his rate | **Theorem**, [draft proof](CIRCLE_THEOREM.md) |
| S ≥ 1: every circle either grows at the usual rate or becomes a loop | **Conjecture** |
| Why the degree grows so fast; S = 4 and beyond | **Open** |

The line-version proofs came first, so the programs use a line, and add 1 to every count so that no digit is 0. The next section shows why neither matters.

## Circle or line?

**[Theorem] Adding 1 to every count only renames digits.** Let τ add 1 to every digit, F be the rule and F₊ the rule that also adds 1 to each count. Then F₊(τw) = τF(w), on a circle, and also on a line if a run that does not exist has length 0. *Proof.* w and τw have the same run lengths k and values v and v + 1. F₊ writes k + 1 and v + 1 where F writes k and v. ∎

So the programs' starting word 1211312 is 0100201 here. Other conventions at the ends are different rules. If a missing run counted as 1, the line 010 with S = 1 would stop at 12 symbols instead of growing.

**[Theorem, computer-assisted] The circle has the line's growth constants.** For S = 0, 1, 2 and 3, take the 3,681 circles in [data/slips/circles.txt](data/slips/circles.txt): all circles of up to 8 symbols from three digits and up to 6 from four, and about 1,500 larger ones, mostly random. Each is either a loop that maps to itself, or grows with exactly the constant in the table above.

| S | Loops | Circles that grow | Of these, with the line's constant |
|---|---|---|---|
| 0 | 1 | 3,680 | all |
| 1 | 8 | 3,673 | all |
| 2 | 8 | 3,673 | all |
| 3 | 4 | 3,677 | all |

*Proof.* A certified cut depends only on the symbols near it. Read a circle as an endless periodic word: if a cut's pattern occurs in it, the word can be cut at every copy, for ever, so the circle opened there evolves like an ordinary piece between two such cuts. [code/slip_verify.cpp](code/slip_verify.cpp) follows each circle until it repeats or contains an ordinary cut (at most 27 steps), adds the opened circles to the line's starting word, and builds one finite grammar for all of them. It checks that exactly one component of that grammar grows exponentially, and that the line's word and every opened circle lead to it. So all of them have the growth constant of that component. As a test, it compares every circle's lengths with a direct simulation up to 20,000 symbols. ∎

The outputs are in [data/slips/circle_results.txt](data/slips/circle_results.txt).

**Why prefer the circle?** All slips can start from 1. On a line, counts run off the end, and the start 1 stops growing at length 8, 4 and 4 for S = 1, 2 and 3. The mirror rule below becomes exact, and frozen regions become loops. The price: at S = 0 the constant is Conway's but the words are not, since on a circle the first and last run may join (1211 gives 3112, not 111221). A circle also has no first digit, so words are defined up to rotation; the lengths are not affected.

**One step, the same symbols.** For a given circle, every slip writes the same symbols, only arranged differently: all the lengths and all the values. This holds for one step. After three steps the symbols usually differ.

### Loops

Some circles map to themselves. Besides 22, the ones found are these blocks, repeated any number of times:

| S | Blocks |
|---|---|
| 1 | `11331222`, `1122133222` |
| 2 | `11222133`, `1133221222` |
| 3 | `1133113312221222` |

They are not only curiosities. On a line, growing words contain ever longer *frozen regions* that map to themselves, and the frozen regions met in the proofs are such loops unrolled. They were the reason ordinary cuts were not enough, and why [self-consistent cuts](README.md#self-consistent-cuts) were needed.

## What matters is the distance

Slipping the count **back** gives nothing new. It is the mirror image of slipping ahead, one step shorter:

| How far the count lands from the run it describes | Slipping ahead | Slipping back | Algebraic degree |
|---|---|---|---|
| 0 (right beside it) | this run | 1 back | 71 |
| 1 run away | 1 ahead | 2 back | 1,757 |
| 2 runs away | 2 ahead | 3 back | 13,697 |
| 3 runs away | 3 ahead | 4 back | about 618,400 (estimate) |

**[Theorem]** On a circle, for S ≥ 1, the S-back rule is exactly the mirror image of the (S−1)-ahead rule.

*Proof.* The values of the runs stay in order, with one count in each gap between neighbouring values. The S-back rule writes the length of the S-th run to the left of the gap, and the (S−1)-ahead rule the length of the S-th run to its right. A mirror swaps left and right. ∎

On a line the same holds except for the first symbol of each word, which stands in no gap. [code/slip_mirror.py](code/slip_mirror.py) tests the line version and [code/slip_circle.py](code/slip_circle.py) the circle.

## Why does the degree grow so fast?

Open. Here is what the measurements say.

**Reach [Empirical].** Join a typical stretch of the word to two different neighbours, let both evolve, and count how many runs back from the join ever have different descendants. This *reach* uses no grammar and no cuts.

| S | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| Mean reach in runs | 2.5 | 9.3 | 12.5 | 17.9 | 21.9 | 26.6 | 31.2 |
| Degree | 71 | 1,757 | 13,697 | ~618,400 | ? | ? | ? |

- Over fifteen rules with known degree (slip 3's estimated), the order by reach is close to the order by degree: rank correlation 0.90.
- The *time* the effect needs to finish spreading says much less: 0.45 for the mean and 0.17 for the slowest tenth.
- Within the slips, each further run of reach roughly doubles the degree. Across rules that fails: Consensus and blind sum both reach about 6 runs, with degrees 127 and 7,506.
- **A prediction to test:** extending the trend gives slip 4 a degree of roughly 5 to 25 million. It rests on four points, one of them an estimate.

### The number of states is not a measure of the rule

The published grammars for S = 1, 2 and 3 have 2.58, 2.60 and about 2.56 states per degree. That looks like a law, but it is not one. [Finite] Thirty random choices of cuts for S = 1, all valid, gave 5,153 to 7,810 states for the same constant, and a search for small grammars did better than the published ones:

| S | Degree | States as published | Fewest found |
|---|---|---|---|
| 1 | 1,757 | 4,528 (2.58 per degree) | 3,670 (2.09), in [cuts_1_small.txt](data/slips/cuts_1_small.txt) |
| 2 | 13,697 | 35,644 (2.60 per degree) | 27,098 (1.98), in [cuts_2_small.txt](data/slips/cuts_2_small.txt) |

Other rules range from 1.3 states per degree (look-and-say, Conway's 92 elements) to 6.9 ([NC Range](../nc-variants/README.md#nc-range)). In one S = 1 grammar the 4,238 states of the main component split into 1,757 that belong to the growth constant, about 33 that record where cuts are in their cycles, and some 2,450 that only record differences which die out (computed modulo one prime). The steady ratio probably comes from using the same kind of search each time. So it is only weak support for the slip 3 estimate. ([data/slips/cut_choice.txt](data/slips/cut_choice.txt))

No grammar can have fewer states than the degree.

## Slipping further [Empirical]

The growth constant does not follow the degree. Simulated on a circle, from two random starts each, it swings for small slips and then levels off:

| S | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 10 | 20 | 30–200 | counts shuffled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Growth per step | 1.3037 | 1.2125 | 1.2650 | 1.2507 | 1.2655 | 1.2654 | 1.2671 | 1.2666 | 1.2656 | 1.2653–1.2655 | 1.2675 |

The last column replaces the slip by a random shuffle of all the counts at every step. The limit for large slips, about 1.2654, is close to it but lower. A possible reason [Heuristic]: counts from far away still arrive in their original order, and that order is not random. The values are read from [data/slip_growth.txt](data/slip_growth.txt), made with [code/slip_growth.cpp](code/slip_growth.cpp); the two starts agree to about 0.0002.

## The proofs for S = 1, 2 and 3

These were done on a line, with 1 added to every count. **S = 1** is the right-only rule of [NC closure](README.md#self-consistent-cuts), where its proof is described.

**The run after next** (f = length two runs ahead + 1, count first, seed 1211312) [Theorem, computer-assisted]:

- It has a frozen region too: the block 3³ 2² 4² 3² 2¹ covers 18,714 of the 20,350 runs of the ordinary grammar's largest piece. A self-consistent cut after 2¹ closes the grammar with 35,644 states. Two runs of information cross each cut, so the check covers two runs on the right of it; all 29 state ends pass. Lengths agree with the real sequence through generation 45.
- The dominant component has 35,437 states. Its minimal recurrence has degree exactly 13,701 and factors as Φ₅ times an irreducible polynomial H of degree 13,697, the minimal polynomial of the growth constant. Right-only's recurrence has the same extra factor Φ₅. The argument is the one used for [right-only](README.md#self-consistent-cuts), with coefficients of at most 191 digits.
- Factorisations of H modulo 7, 11, 13, 17 and 19 ([data/factorisations/](data/factorisations/)) leave no degree for a proper factor. They come from [code/ddf_small.cpp](code/ddf_small.cpp), a version of `research/nc4/code/ddf.c` for small primes. It agreed with sympy on 23 smaller cases.
- As a control, the same program run for S = 1 gives right-only's growth constant 1.2124522620 and, from a different set of cuts, the same modular recurrence degree 1,761.

This is the highest proved degree in the repository, from one of its simplest rules. The Galois group of H is the full symmetric group S₁₃₆₉₇: the saved factorisations also pass the test used in the [algebraic profile](../algebraic-profile/README.md).

**Three runs ahead** (S = 3, same seed):

- [Theorem, computer-assisted] The grammar closes, with 1,585,510 states. It uses 2,598 ordinary cuts and one self-consistent cut, in a frozen region with block 3³ 2² 4² 2² 4² 2¹ 3³ 2¹. All 15 piece ends beside that cut pass the check. Lengths agree with the real sequence through generation 65. Growth constant 1.2507171397.
- [Empirical] The recurrence degree of the dominant component is 618,502 modulo one prime, or 618,408 without cyclotomic factors. For S = 1 and 2 the same computation lands 5 and 4 above the proved algebraic degree, so about 618,400 is expected here. This is an extrapolation: part of any recurrence degree comes from the choice of cuts (see [below](#the-number-of-states-is-not-a-measure-of-the-rule)). It is not proved: the polynomial has not been found over the integers or shown to be irreducible, and if it factors, the growth constant's degree is lower. Details: [data/slips/slip3_degree.txt](data/slips/slip3_degree.txt).
- The method used for S = 1 and 2 will not prove it. If coefficients keep growing in proportion to the degree, the integer polynomial would take several gigabytes, and factoring it modulo primes is far out of reach of the programs here.

The proof has two separate programs. [code/slip_search.cpp](code/slip_search.cpp) looks for cuts, and [code/slip_verify.cpp](code/slip_verify.cpp), written independently, trusts nothing it is given: it proves every cut again, rebuilds the grammar and checks it. It needs one minute and about 1 GB of memory for S = 3. It also verifies S = 1 and 2, and it rejected four deliberately damaged lists of cuts.

The search finds cuts the earlier one could not, for two reasons. Each step writes a new count between the two sides of a cut, and it may go to **either** side; the earlier search always gave it to the right. And only the right side of the window has to recur, because these rules never read left. The same idea may help with the rules that are still open.

The frozen region depends on the start. For S = 1 it has the block 3³ 2² 3² 2¹ 4² from 121 and 4² 2¹ 3³ 2² from 1211312. The growth constant is the same. The circle check for S = 2 asks for three repeats of the frozen block before cutting, because two are not always enough from other starts; the check rejects them. From 1211312 two are enough.

## Next steps

1. Measure the reach of a rule that is still unsolved, write down the degree it suggests, then solve it.
2. Explain why Consensus and blind sum, with the same reach, differ so much in degree.
3. Prove a counterpart of Conway's "Cosmological Theorem" for S = 1 on a line. The argument that [carries Conway's theorem to the circle](CIRCLE_THEOREM.md) for S = 0 might then settle the conjecture that every circle grows at the usual rate or becomes a loop.

## Reproducing

| Script | What it shows | Time |
|---|---|---|
| [code/slip_verify.cpp](code/slip_verify.cpp) | Proves the lists of cuts in [data/slips/](data/slips/) and rebuilds the grammars. With `--circles`, the circle theorem | seconds; 2 min for slip 3 |
| [code/slip_circle.py](code/slip_circle.py) | The renaming, the mirror, the start 1, the loops | 1 s |
| [code/slip_mirror.py](code/slip_mirror.py) | The mirror rule on a line | 1 s |
| [code/circle_elements.cpp](code/circle_elements.cpp) | S = 0: circles split into Conway's elements | 3 min |
| [code/reach.cpp](code/reach.cpp), [code/reach_table.py](code/reach_table.py) | The reach of a rule ([data/reach.txt](data/reach.txt)), and its comparison with degrees | 5 min; 1 s |
| [code/cut_choice.py](code/cut_choice.py), [code/graph_degree.cpp](code/graph_degree.cpp) | States and recurrence degrees for thirty choices of cuts | 1 min |
| [code/slip_growth.cpp](code/slip_growth.cpp) | Growth rates for any slip | minutes |
| [code/slip_search.cpp](code/slip_search.cpp) | Finds the cuts | 2 min; 25 min for slip 3 |
| [code/slipped_counts.py](code/slipped_counts.py) | The first closed grammars for S = 1 and 2, used by the exact proofs | 4–9 min |
| [code/dominant_component.py](code/dominant_component.py), [merge_states.cpp](code/merge_states.cpp), [sequence_mod.cpp](code/sequence_mod.cpp), [berlekamp_massey_31.cpp](code/berlekamp_massey_31.cpp), [strip_cyclotomic_31.py](code/strip_cyclotomic_31.py) | In this order: the modular recurrence degree from a graph written by `slip_verify` | seconds; 2 h for slip 3 |

On every push, CI runs `nc-closure-slips-1-2`, `nc-closure-slip-circles` (S = 0, 1, 2), `nc-closure-slip-circle-claims`, `nc-closure-circle-elements` and `nc-closure-slip-mirror`. `nc-closure-slip-3`, which includes its circles, is run by hand.

[Back to NC closure](README.md) · [Research index](../README.md)
