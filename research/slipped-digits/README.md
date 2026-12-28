# Slipped look-and-say

*Look-and-say, with the digits said late.*

A **run** is a block of equal symbols. Its **count** is how many there are, and its **digit** is the symbol itself. Look-and-say names them together: `11` is "two ones", written 21.

> **The rule.** Walk along the runs. Say each count right away, but its digit S runs late. When the runs are over, say the digits that are left. Start from 1 and repeat.

*Slipped look-and-say* is the name of the whole family. *Slipped digits* is the short name on these pages, and says how it is done. Slipping the counts instead gives nothing new: only the gap between a count and its digit matters, apart from the ends of the word.

For `1123334444` the runs are 11, 2, 333, 4444. With S = 1:

```
counts     2   1   3   4
digits         1   2   3   4

say        2   11  32  43  4        so 1123334444 becomes 21132434
```

In the picture the digits are moved S places to the right, and the columns are read from left to right. Before each digit now stands the count of the *next* run. At the ends the rows stick out: the first S counts and the last S digits stand alone. Nothing is lost or added. With S = 0 nothing is late, and this is exactly Conway's look-and-say.

(Until December 2026 this project was called *slipped counts*, a name that one early program, `slipped_counts.py`, still carries. The rule and the meaning of S are the same.)

| S | Before each digit stands the count of | From 1 | Growth constant | Algebraic degree |
|---|---|---|---|---|
| 0 | this run | 1, 11, 21, 1211, 111221, 312211, … | 1.3035772690 | 71 (Conway) |
| 1 | the next run | 1, 11, 21, 1121, 211121, 13211121, … | 1.2124522620 | **1,757** |
| 2 | the run after next | 1, 11, 21, 1121, 211121, 13121121, … | 1.2647670448 | **13,697** |
| 3 | the run three ahead | 1, 11, 21, 1121, 211121, 13112121, … | 1.2507171397 | 618,365 (computed, not proved) |

![Tree rings: a disc of 41 rings in cream, orange and teal. The rings in the centre are all cream. Further out, wide blocks of colour split into finer and finer slivers.](media/tree_rings.svg)

*Slip 1 as tree rings, from 1 [on a circle](#on-a-circle). Each ring is one step, and each arc is one run: cream for 1, orange for 2, teal for 3, and lighter if the run is longer. No run ever disappears, and new runs only appear between two neighbours. An arc is as wide as its run plus everything that appears between it and the next run clockwise, by step 66. The thin orange line at the top is the first 2: hardly anything ever appears just after it. The last ring has 3,081 runs. ([Program](code/tree_rings.py))*

**Where to start**

- [Where things stand](#where-things-stand): the main results in one table, proved or not.
- [A two-page summary for a mathematician](SUMMARY.md): the main open question. Does every circle follow a recurrence, for every slip?
- [One theory for every slip](EVERY_SLIP.md): the proof so far, step by step, and the one step that is missing. [The proof in one piece](PROOF.md) has all the arguments.
- [Very large slips](LARGE_SLIPS.md): what happens as S grows.
- [All pages, by topic](#all-pages).

## Where things stand

| Claim | Status |
|---|---|
| From 1, the lengths grow like a constant times ρᵗ, with ρ as in the table, for S = 0 to 3 | **Theorem**, computer-assisted |
| The degrees for S = 0, 1, 2 | **Theorem**, computer-assisted |
| The same ρ on a circle, and from thousands of other starts | **Theorem**, computer-assisted |
| On a circle, few different stretches (fewer than quadratically many) force a recurrence | **Theorem**, [draft proof](CLOSED_WALKS.md) |
| From 132 on a circle, the order is at most 169, 4,498, 35,781 and 1,778,673 for S = 0 to 3 | **Theorem**, [computer-assisted](CLOSED_WALKS.md#a-finite-certificate), draft proof |
| Slip −1 − S is slip S in a mirror; slip −1 is the [reflection of look-and-say](#the-reflection-of-look-and-say) | **Theorem** |
| Degree 618,365 for S = 3 | **Finite**: computed twice, [not proved](#the-proofs-for-s--1-2-and-3) |
| S = 0: every circle except `22` splits into Conway's elements and grows at his rate | **Theorem**, [draft proof](CIRCLE_THEOREM.md) |
| S = 1 to 34: the lengths of every circle of 1s, 2s and 3s without longer runs follow a linear recurrence | **Theorem**, [computer-assisted](NO_ENDLESS_WAIT.md), draft proof |
| S = 1 to 34: for each slip one recurrence serves all these circles, and they have finitely many growth rates | **Theorem**, [computer-assisted](NO_ENDLESS_WAIT.md), draft proof |
| S = 0 to 3, from 132 and 1232 on a circle: the number of different stretches of n runs grows in proportion to n | **Theorem**, [computer-assisted](LINEAR_STRETCHES.md), draft proof |
| Every S ≥ 1: every such circle is frozen from the start or makes a new run at least once in every five steps, and four are not enough | **Theorem**, [computer-assisted](EVERY_SLIP_FACTS.md), draft proof |
| Every S ≥ 1: if some such circle follows no recurrence, then for the same S there is one whose number of runs grows linearly | **Theorem**, [draft proof](LINEAR_CIRCLE.md) |
| Every S ≥ 1: if there are no two rows that make each other in wait steps and end in a frozen tail, then one recurrence serves all such circles | **Theorem**, [draft proof](PROOF.md) |
| There are no two such rows, and no circle that grows linearly, for S ≥ 35. Either would give the recurrence for every slip | **Open**, [what blocks it](EVERY_SLIP.md#3-what-blocks-it) |
| S = 1 and 2: every circle of 1s, 2s and 3s without longer runs is a loop from the start or grows at the usual rate | **Theorem**, [computer-assisted](GROWTH_RATE.md), draft proof |
| S ≥ 1: every circle either grows at the usual rate or becomes a loop | **Conjecture** beyond that |
| Infinite slip: every start except `22` ends up growing by exactly 6 per step | **Theorem**, [very large slips](LARGE_SLIPS.md) |
| Very large slips share one growth constant, about 1.26541030380713 | **Conjecture**, [the limit rule](SLIP_LIMIT.md) |
| They do if a [single step](ONE_STEP.md) of a large slip cannot tell its counts and digits from independent ones | **Theorem**, using the draft proof that the limit rule has one steady state |
| The growth approaches the constant in a damped wave: below it near S = 30, above it near S = 56 | **Empirical** |
| Every S ≥ 1 has a [loop](ONE_STEP.md#3-which-steady-state) | **Theorem** |
| The [loops that survive](SURVIVING_LOOPS.md) bound the degree of the growth constant | **Theorem**, draft proof |
| In 14 of 15 rules tested, the degree is exactly the number of surviving loops without those that only repeat | **Finite**, for S = 1 and 2 in base 10 modulo one prime |
| The number of [different neighbourhoods](NEIGHBOURHOODS.md) predicts the degree within a small factor | **Empirical** |
| For S = 4 the lengths from 132 on a circle follow a linear recurrence ([complete list](DISTINCT_STRETCHES.md#the-complete-list-for-slip-4), small chance of a mix-up) | **Empirical** |
| Slip 4 has degree about 8 million ([predicted before as 7.5](DISTINCT_STRETCHES.md)) | **Conjecture** |
| Why the degree grows so fast; S = 4 and beyond | **Open**, with [part of an answer](SURVIVING_LOOPS.md) |

## Simple facts

- **[Theorem] Slip 0 is look-and-say**, digit for digit: the columns are then the pairs (count, digit).
- **[Theorem] Every count and every digit is written exactly once**, whatever S is. So for one given word all slips write the same symbols, only arranged differently. This holds for one step; after that the words differ.
- **[Theorem] No run is longer than S + 3 after one step.** *Proof.* At most S counts stand alone in front. After them counts and digits alternate, until only digits are left, and any two digits that follow each other in the lower row differ. A run cannot contain two of them, so it has at most S + 3 symbols. ∎

[code/slip_rule.py](code/slip_rule.py) tests these and the mirror rule below on 24,000 words.

## What matters is the distance

The digits can also come **early**: the lower row then moves to the left. Call that a negative slip: S = −1 is one run early. The slips then form mirror pairs around the point **−½**:

![A number line of slips from −3 to 2 with a mirror at −½. Arcs join 0 with −1 (look-and-say), 1 with −2 (degree 1,757) and 2 with −3 (degree 13,697).](media/mirror.svg)

**Slip S and slip −1 − S are the same rule in a mirror.** From 1, one gives the other's words written backwards, at every step. So they share their growth constant and degree, and negative slips bring no new constants.

### The reflection of look-and-say

Slip 0 is look-and-say. Its mirror image is slip −1, where each digit comes one run early:

| Step | Slip 0: look-and-say | Slip −1: its reflection |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 11 | 11 |
| 3 | 21 | 12 |
| 4 | 1211 | 1121 |
| 5 | 111221 | 122111 |
| 6 | 312211 | 112213 |
| 7 | 13112221 | 12221131 |

The reflection has a simple meaning of its own: **say the digit first, then how many.** For `11`, look-and-say says "two ones" and writes 21. The reflection says "one, twice" and writes 12. In a longer word, look-and-say reads 111221 as three 1s, two 2s, one 1: `31 22 11`. The reflection reads 122111 as 1 once, 2 twice, 1 three times: `11 22 13`. It grows by Conway's constant too. This sequence is not new: it is [A007651](https://oeis.org/A007651) in the OEIS, which reads 1121 as "1 twice, 2 once, 1 once".

### Why −½

Write a step as one line and give digit j the position j. Look-and-say puts each count half a place *before* its digit, the reflection half a place *after* it. In general slip S puts the count of run j at position j − (S + ½). The mirror turns before into after, so it changes the sign of S + ½, and S becomes −1 − S. The centre is S = −½, where each count would sit exactly on its own digit. No whole number of steps lands there, so every slip has a partner and none is its own mirror image.

| Distance of a count from its digit | Slips | Before each digit stands the count of | Degree |
|---|---|---|---|
| ½ | 0 and −1 | this run, or 1 back | 71 |
| 1½ | 1 and −2 | 1 ahead, or 2 back | 1,757 |
| 2½ | 2 and −3 | 2 ahead, or 3 back | 13,697 |
| 3½ | 3 and −4 | 3 ahead, or 4 back | 618,365 (computed) |

**[Theorem]** For S ≥ 0 and every word w, saying the digits S + 1 runs early (slip −1 − S) on w gives the reversal of saying them S runs late on the reversal of w. The word 1 is its own reversal, so from 1 the two slips give mirrored words for ever.

*Proof.* Look at the output as one line in which the digits stand in order and the counts stand in order. With the digits S runs late, count j + S stands directly before digit j. With the digits S + 1 runs early, count j − S stands directly after digit j, since it stands directly before digit j + 1. Reversing the word reverses both orders and turns "before" into "after" and j + S into j − S. ∎

## On a circle

There is a second natural way to treat the ends: join them.

> **Circle version.** Write the runs around a circle and go round once. Say each count right away, but its digit S runs late.

Now no digit is left over at the end: the late digits of the last runs land beside the counts of the first ones. So before each digit stands the count of the run S places ahead, every digit gets exactly one count, and nothing sticks out. The price is that a word has no first digit, and that S = 0 is no longer quite look-and-say: when 1211 is a circle its two ends join, and it gives 3112 instead of 111221.

**[Theorem, computer-assisted] Line and circle grow alike.** Take the 3,681 words in [data/slips/words.txt](data/slips/words.txt): up to rotation, all words of up to 8 symbols from three digits and up to 6 from four, and about 1,500 longer ones, mostly random.

| S | On a line: growing | On a circle: growing | Loops on a circle |
|---|---|---|---|
| 0 | 3,680 of 3,681 | 3,680 | 1 |
| 1 | 3,680 of 3,681 | 3,673 | 8 |
| 2 | 3,680 of 3,681 | 3,673 | 8 |
| 3 | 59 of the first 60 | 3,677 | 4 |

Every word that grows does so with the constant ρ in the first table, and the ratio of consecutive lengths tends to ρ. All the others repeat for ever. On a line the only one is `22`.

*Proof.* The rule in the interior of a word is the same in both versions. A certified cut depends only on the symbols near it, so it holds in both. A circle that contains one can be opened there, and then evolves like an ordinary piece of a line. [code/slip_verify.cpp](code/slip_verify.cpp) puts all starts of one slip, on lines and on circles, into **one** finite grammar. The two ends of a line are pieces with special behaviour: the left one writes the first S counts in front, and the right one leaves out counts that do not exist. The program checks that exactly one component of the grammar grows exponentially, that its period is 1, and that every start that is not a loop leads to it. All other components are single cycles or single states. By the Perron–Frobenius theorem each such length is asymptotic to a positive constant times ρᵗ, with ρ the growth constant of that component. The lengths are also compared with a separate direct implementation. ∎

**The rule as a substitution.** The grammar gives the words themselves, not only their lengths. Let σ(p) be the list of pieces, in order, that the piece p becomes in one step, and π(p) the word of p. Then for S = 0 to 3 the word after t steps from 1 is

> wₜ = π(σᵗ(p₀)),

where p₀ is the first piece, the whole line 1. Each piece is always replaced by the same list, whatever stands beside it. The same holds on a circle, up to where one starts reading, for all the circles in the table above: from the step where a circle is opened at a cut, or from the start if it is a loop. In the usual words this is a *D0L system*, a Lindenmayer system without context, followed by a fixed translation into digits. *Proof:* this is what the certified cuts say, step by step. The program also compares the words symbol by symbol, as far as it compares lengths. The question is ChatGPT's, from [issue 134](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/issues/134).

Other cuts give another σ for the same words, with [another number of pieces](#the-number-of-states-is-not-a-measure-of-the-rule). The words, the growth constant and its polynomial do not depend on that choice. Whether there is such a finite σ for every slip is open, on a line and on a circle.

The outputs are in [data/slips/slip_results.txt](data/slips/slip_results.txt). For S = 3 a grammar for all the lines was not found with the present cuts. ChatGPT made a parallel version from the same verifier in [issue 62](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/issues/62), which added the check of the period. The overhang version was proposed in [issue 53](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/issues/53).

### Loops

Some circles map to themselves. Besides 22, these are the building blocks with digits 1 to 3. Each is a loop, and so is each repeated any number of times:

| S | Building blocks |
|---|---|
| 1 | `11331222`, `1122133222`, `112212233222`, `112232233222` |
| 2 | `11222133`, `1122212233`, `1122232233`, `1133221222`, `1133223222` |
| 3 | 33 blocks. The shortest are `1122233122`, `1133113312221222`, `1133113312223222`, `112233112332221222`, `112233112332223222` ([all 33](data/loops.txt)) |

**[Finite]** The lists are complete: any other loop can be cut into two shorter loops, again and again, until only these are left. For S = 1 the blocks can follow each other in any order ([proof](FROZEN_PIECES.md)). For S = 2 and 3 only some can be joined. The search follows all rows that one step leaves in place ([code/loops.py](code/loops.py)). A loop that turns round instead is excluded by the draft proof that a circle [is frozen or makes a new run](EVERY_SLIP_FACTS.md). With a digit 4 there are more, such as `11334222` for S = 1. (An earlier version of this table had only two blocks for S = 2 and one for S = 3.)

*An example to check by hand,* S = 3: the runs of `1122233122` are 11, 222, 33, 1, 22, with counts 2, 3, 2, 1, 2. Each digit gets the count from three runs ahead, which gives 11, 22, 23, 31, 22: the same circle.

**Does a larger slip have more loops?** Not in general. On a circle of n runs, slip S does the same as slip S + n, so the number of loops with n runs repeats for ever as S grows. With 5 runs it is 1, 4, 1, 0, 0 for S = 1 to 5, and then the same again. For each extra run, the number of rows that stay as they are is multiplied by about 1.309, 1.267, 1.305, 1.293, 1.304 for S = 1 to 5, and it seems to settle near 1.30 **[Numerical]**. The number of *building blocks* does grow, and very fast: 4, 5, 33, 26, 4,529, 288,176 and 568,943,081,113 for S = 1 to 7 ([draft proof, computer-assisted](LOOP_BLOCKS.md)). With a larger slip a loop must agree over a longer stretch before it can be cut.

So line and circle do not always agree: `11331222` is a loop on a circle for S = 1, but grows on a line.

**Frozen stretches melt.** A loop is frozen because the whole circle repeats its block. What if a long stretch of the blocks sits in a circle that also contains something else? **[Finite]** Then the rest grows and the stretch melts, at a steady rate on average:

| S | Block | Symbols lost per step, depending on the rest |
|---|---|---|
| 1 | `11331222` | 2 or 4 |
| 1 | `1122133222` | 1.3 or 3.3 |
| 2 | `11222133` | about 5.3 |
| 2 | `1133221222` | 2 to 2.4 |
| 2 | `1122212233`, `1122232233`, `1133223222` | 5 |
| 3 | `1133113312221222` | 2.4 to 8 |
| 3 | `1122233122` | about 7.5 |
| 3 | `1133113312223222` | 8 |
| 3 | `112233112332221222` | 3.2 to 7.7 |
| 3 | `112233112332223222` | 7.2 |

All 1,200 stretches tested, 60 blocks long, melted down to 5 blocks: 100 random words beside each of these twelve blocks ([code/thaw.py](code/thaw.py), [data/slips/thaw.txt](data/slips/thaw.txt)). For S = 1 to 34 there is now a [draft proof](NO_ENDLESS_WAIT.md). It agrees with the [clean recurrences on a circle](#the-circle-shows-the-degree-without-extras): a stretch that lasted would leave a trace in the length. Conway's 22 is different. It is a piece that never changes and that keeps being made.

This is where the circle explains something the line hides. On a line, growing words contain ever longer *frozen regions* that map to themselves, and the frozen regions met in the proofs are these loops, unrolled. They are why ordinary cuts were not enough, and why [self-consistent cuts](../nc-closure/README.md#self-consistent-cuts) were needed.

### The circle shows the degree without extras

The length of the word follows a linear recurrence. On a line the shortest one is longer than the degree of the growth constant, and on a circle it is not:

| S | Degree of the growth constant | Shortest recurrence on a circle | On a line, from 1 |
|---|---|---|---|
| 1 | 1,757 | **1,757** | 1,886 |
| 2 | 13,697 | **13,697** | 13,822 |
| 3 | not proved | **618,365** | not computed |

**[Finite, modulo one prime]** Tested on 10 circles for S = 1, 5 for S = 2 and 2 for S = 3, leaving out the first 400 steps. The extra part on the line comes from the two ends. It is a product of cyclotomic polynomials, so it only makes the length wobble in a fixed rhythm, or grow steadily: it cannot change the growth constant. For example, the first 300 symbols of the word from 1 end up repeating every 9 steps for S = 1 and every 41 steps for S = 2, and both numbers show up among the factors.

Look-and-say itself, S = 0, keeps one factor x − 1 even on a circle: 72 instead of 71. A likely reason **[Heuristic]**: it is the only one of these rules whose growing words keep making pieces that never change again, such as 22.

**The lone 3.** The exact proofs for S = 1 and 2 both met an extra factor Φ₅, and we did not know why. It comes from the smallest piece that the cuts make: a single 3 between two cuts. Step by step it reads

```
3, 3, 3, 3, 33, 3, 3, 3, 3, 33, …
```

because every fifth step the count written beside it is also a 3. The exact proofs follow only the growing part of the list of pieces, and that leaves these crumbs out. On a circle:

| What is counted | S = 1 | S = 2 |
|---|---|---|
| The growing part alone | 1,762, with Φ₅ | 13,727, with Φ₅ |
| The crumbs alone | 1,762, with Φ₅ | 13,727, with Φ₅ |
| Both together | 1,757 | 13,697 |

So Φ₅ comes from where the word is cut, and it cancels when nothing is left out. (For S = 2 the first two rows also have a few other cyclotomic factors. Which ones there are depends on the choice of cuts.) The idea is Matiychenko's: he explains the cyclotomic factor of the stuttering rule by a cycle of pieces (see [earlier work](#earlier-work)). [code/word_recurrence.cpp](code/word_recurrence.cpp) does the counting; its output is in [data/word_recurrence.txt](data/word_recurrence.txt).

## Why does the degree grow so fast?

Open, but there is [part of an answer](SURVIVING_LOOPS.md). Write down all stretches of a fixed number of neighbouring runs. New stretches make loops, and the rule wipes many of them out. Those that survive bound the degree (draft proof). In 14 of 15 rules tested, the degree was exactly the number of loops left, without those that only repeat. Why the rule leaves as many as it does is not known.

This needs the complete list of stretches, so it is no shortcut. To *predict* a degree, the simple formula in [PREDICTIONS_2.md](PREDICTIONS_2.md) is still the one to use: the number of new stretches per extra run, divided by 2.19. For all twelve rules it was tried on, it came within a factor of 1.5 of the length of the shortest recurrence. (For negabinary that length is 23, but the degree is 20.)

The earlier version counted [how many different neighbourhoods](NEIGHBOURHOODS.md) of the size of the reach occur in the words. Fitted on 27 slipped rules, it gave the degrees of 13 others within a factor of 2.6, and then [six more, predicted first](PREDICTIONS.md), within a factor of 1.9. The much smaller degrees in [bases 2 and 3](BASES.md) and in [slipped stuttering](STUTTER.md) may be a good place to look for the reason.

**Reach [Empirical].** Join a typical stretch of the word to two different neighbours, let both evolve, and count how many runs back from the join ever have different descendants. This *reach* uses no grammar and no cuts.

| S | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| Mean reach in runs | 2.5 | 9.3 | 12.5 | 17.9 | 21.9 | 26.6 | 31.2 |
| Degree | 71 | 1,757 | 13,697 | 618,365 (computed) | ? | ? | ? |

- Over fifteen rules with known degree (slip 3's estimated), the order by reach is close to the order by degree: rank correlation 0.90.
- The *time* the effect needs to finish spreading says much less: 0.45 for the mean and 0.17 for the slowest tenth.
- Within the slips, each further run of reach roughly doubles the degree. Across rules that fails: Consensus and blind sum both reach about 6 runs, with degrees 127 and 7,506.
- **A prediction to test:** extending the trend gives slip 4 a degree of roughly 5 to 25 million. It rests on four points, one of them an estimate. Counting stretches gives a narrower one, [about 8 million](DISTINCT_STRETCHES.md).

### The number of states is not a measure of the rule

The published grammars for S = 1, 2 and 3 have 2.58, 2.60 and about 2.56 states per degree. That looks like a law, but it is not one. [Finite] Thirty random choices of cuts for S = 1, all valid, gave 5,064 to 7,731 states for the same constant, and a search for small grammars did better than the published ones:

| S | Degree | States as published | Fewest found |
|---|---|---|---|
| 1 | 1,757 | 4,528 (2.58 per degree) | 3,670 (2.09), in [cuts_1_small.txt](data/slips/cuts_1_small.txt) |
| 2 | 13,697 | 35,644 (2.60 per degree) | 27,098 (1.98), in [cuts_2_small.txt](data/slips/cuts_2_small.txt) |

Other rules range from 1.3 states per degree (look-and-say, Conway's 92 elements) to 6.9 ([NC Range](../nc-variants/README.md#nc-range)). In one S = 1 grammar the 4,238 states of the main component split into 1,757 that belong to the growth constant, about 33 that record where cuts are in their cycles, and some 2,450 that only record differences which die out (computed modulo one prime). The steady ratio probably comes from using the same kind of search each time. So it is only weak support for the slip 3 estimate. ([data/slips/cut_choice.txt](data/slips/cut_choice.txt))

No grammar can have fewer states than the degree.

**Why 434 pieces and not Conway's 92 elements?** From 1, our grammar for S = 0 has 434 pieces. Both lists rebuild the same words. Conway cuts wherever the two sides never affect each other, and never between a count and its digit. Our program cuts only at the 129 patterns it is given. It may cut between a count and its digit, and it lists the same word again if a cut beside it is at another point of its cycle. So the extra pieces come from our program, not from the rule: it was made for every slip, and does not look for the tidiest cuts. For S = 0 Conway's elements are the natural list, and [another program](CIRCLE_THEOREM.md) here finds them by itself.

*The simplest example is hydrogen*, Conway's element `22`, which says itself again: "two 2s". In our list four different pieces have the word `22`:

| Piece | Its future | What crosses the cuts at its ends |
|---|---|---|
| Hydrogen | 22 → 22 → … | Nothing |
| One in a cycle of 2 | 22 → 222 → 22 → … | 22 receives a 2 from the right. 222 becomes 32, gives the 3 to the left and receives a 2 |
| Two in a cycle of 4 | 22 → 22 → 222 → 2 → 22 → … | The second 22 receives a 2. 222 gives its 3 away. 2 becomes 12, gives the 1 away and receives a 2 |

**Why not use elements for every slip?** Because for S ≥ 1 no cut leaves the two sides quite independent. The count in front of a digit is the length of the run S places further on. So the last runs of a piece need lengths from beyond its end, however the word is cut. Our pieces allow for this: a piece is a word *together with* what it will be told at its two ends, step by step, which repeats in a cycle. With that included, each piece again decides its own future, as an element does. For S = 0 nothing has to be told, if a count always stays with its digit, and then the word alone is enough. That is Conway's case.

## Slipping further [Empirical]

The growth constant does not follow the degree. Simulated on a circle, where no ends disturb it, from two random starts each, it swings for small slips and then levels off:

| S | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 10 | 20 | 30–200 | counts shuffled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Growth per step | 1.3037 | 1.2125 | 1.2650 | 1.2507 | 1.2655 | 1.2654 | 1.2671 | 1.2666 | 1.2656 | 1.2653–1.2655 | 1.2675 |

The last column replaces the slip by a random shuffle of all the counts at every step. A model without fitted numbers gives 1.26541 for large slips and 1.26749 for shuffled counts, and explains the difference: counts from far away are independent of the digits they land beside, but keep their own order. If the slip is infinite from the start, the word instead grows by exactly 6 symbols per step. See **[very large slips](LARGE_SLIPS.md)**.

The values are read from [data/slip_growth.txt](data/slip_growth.txt), made with [code/slip_growth.cpp](code/slip_growth.cpp); the two starts agree to about 0.0002.

## The proofs for S = 1, 2 and 3

**How the degrees reach the rule above.** They were first proved for an older version on a line, called *padded* here: nothing sticks out on the left, and a count that does not exist is written as 0. From most short starts it stops growing, so it was started from 010 (S = 1) and 0100201 (S = 2). Both are among the starts of the grammars above, and they lead to the same growing component as the line 1. So the growth constant is the same number, and has the same degree.

**S = 1** is the worked example on the page about [self-consistent cuts](../nc-closure/README.md#self-consistent-cuts), where its proof is described.

**S = 2, the run after next** (padded start 0100201) [Theorem, computer-assisted]:

- It has a frozen region too: the block 2³ 1² 3² 2² 1¹ covers 18,714 of the 20,350 runs of the ordinary grammar's largest piece. A self-consistent cut after 1¹ closes the grammar with 35,644 states. Two runs of information cross each cut, so the check covers two runs on the right of it; all 29 state ends pass. Lengths agree with the real sequence through generation 45.
- The dominant component has 35,437 states. Its minimal recurrence has degree exactly 13,701 and factors as Φ₅ times an irreducible polynomial H of degree 13,697, the minimal polynomial of the growth constant. The recurrence for S = 1 has the same extra factor Φ₅. The argument is the one used for [S = 1](../nc-closure/README.md#what-it-proves-for-s--1), with coefficients of at most 191 digits.
- Factorisations of H modulo 7, 11, 13, 17 and 19 ([data/factorisations/](data/factorisations/)) leave no degree for a proper factor. They come from [code/ddf_small.cpp](code/ddf_small.cpp), a version of `research/nc4/code/ddf.c` for small primes. It agreed with sympy on 23 smaller cases.
- As a control, the same program run for S = 1 gives the growth constant 1.2124522620 again and, from a different set of cuts, the same modular recurrence degree 1,761.

This is the highest proved degree in the repository, from one of its simplest rules. The Galois group of H is the full symmetric group S₁₃₆₉₇: the saved factorisations also pass the test used in the [algebraic profile](../algebraic-profile/README.md). That page also has [pictures of the roots](../algebraic-profile/README.md#the-roots-of-slips-0-1-and-2) for slips 0, 1 and 2.

**S = 3, three runs ahead** (same start):

- [Theorem, computer-assisted] The grammar closes, with 1,585,510 states. It uses 2,598 ordinary cuts and one self-consistent cut, in a frozen region with block 2³ 1² 3² 1² 3² 1¹ 2³ 1¹. All 15 piece ends beside that cut pass the check. Lengths agree with the real sequence through generation 65. Growth constant 1.2507171397.
- [Finite] **On a circle the word length has a recurrence of degree 618,365**, from two different circles modulo two different primes, with no cyclotomic factor ([data/slips/slip3_circle.txt](data/slips/slip3_circle.txt); computed by Parker Grootenhuis). For S = 1 and 2 this number is the degree of the growth constant. It is not proved for S = 3: the polynomial has not been found over the integers or shown to be irreducible, and if it factors, the growth constant's degree is lower. An older estimate, about 618,400, came from the growing part alone ([data/slips/slip3_degree.txt](data/slips/slip3_degree.txt)).
- The method used for S = 1 and 2 will not prove it. If coefficients keep growing in proportion to the degree, the integer polynomial would take several gigabytes, and factoring it modulo primes is far out of reach of the programs here.

The proof has two separate programs. [code/slip_search.cpp](code/slip_search.cpp) looks for cuts, and [code/slip_verify.cpp](code/slip_verify.cpp), written independently, trusts nothing it is given: it proves every cut again, rebuilds the grammar and checks it. It needs one minute and about 1 GB of memory for S = 3. It also verifies S = 0, 1 and 2. [code/slip_reject.py](code/slip_reject.py) checks that it refuses bad certificates.

The search finds cuts the earlier one could not, for two reasons. Each step writes a new count between the two sides of a cut, and it may go to **either** side; the earlier search always gave it to the right. And only the right side of the window has to recur, because these rules never read left. The same idea may help with the rules that are still open.

The frozen region depends on the start. For S = 1 it has the block 2³ 1² 2² 1¹ 3² from the padded start 010 and 3² 1¹ 2³ 1² from 0100201. With all the other starts, a frozen cut must recognise three repeats of its block for S = 1 and 2; two are not always enough, and the check then refuses them.

## All pages

**Every circle and every slip.** Does every circle follow a recurrence? The first two pages are the overview, and the third is the proof as one text. The others are where its parts were found, in the order of the argument.

| Page | What it shows |
|---|---|
| [A two-page summary for a mathematician](SUMMARY.md) | **Start here for the open question:** does every circle follow a recurrence, for every slip? |
| [One theory for every slip](EVERY_SLIP.md) | The proof so far, step by step: what holds for all slips at once, how it came about, and the one step that is missing |
| [The proof for every slip, in one piece](PROOF.md) | Everything but the last step, as one text that needs no other page. A draft proof, read by both AIs |
| [For every slip, a circle is frozen or grows for ever](EVERY_SLIP_FACTS.md) | It makes a new run at least once in every five steps. A draft proof for all slips at once, with a small graph found by ChatGPT |
| [Why frozen pieces melt: an argument for every slip](MELTING.md) | Draft proofs by hand for every slip. How long the right end can wait before it melts is left open there |
| [For slips 1 to 5, every circle follows a recurrence](FROZEN_PIECES.md) | Frozen pieces melt faster than they grow: a draft proof, computer-assisted |
| [For slips 1 to 34, every circle follows a recurrence](NO_ENDLESS_WAIT.md) | A draft proof, computer-assisted. For larger slips one question is left, and a third of it is settled |
| [What an endless wait must look like](WAIT_STRUCTURE.md) | Partial answers to that question, for every slip: draft proofs by ChatGPT and Claude |
| [Fast endless waits do no harm](FAST_WAITS.md) | A way round most of that question: only endless waits that make few new runs still have to be excluded. A draft proof |
| [Long temporary stretches need long chains of waits](CHAINS_OF_WAITS.md) | Slow endless waits may be harmless even if they exist: it is enough that such chains are bounded, which is open. Draft proofs |
| [Only a circle that grows linearly can be in the way](LINEAR_CIRCLE.md) | If a slip has no circle whose number of runs grows linearly, all its circles follow a recurrence. Whether there is one is open. Draft proofs |
| [Slow endless waits: what is left of them](REPEATING_WAITS.md) | If there is one, there is one that repeats exactly, and some of its new runs land beyond place S. Draft proofs |
| [A repeating wait flips between two rows](TWO_PHASES.md) | ChatGPT's proof that such a wait repeats every two steps, for every slip. So a circle grows faster than linearly, or in the end by the same number of runs every two steps. Draft proofs |
| [A repeating wait needs more than a few insertions](FEW_INSERTIONS.md) | For no slip is there one with at most 12 insertions in two steps (digit 1) or at most 8 (digit 3). A draft proof, computer-assisted. More insertions are still possible |
| [Rows that make each other: nine pairs, and a guess](PAIRS.md) | All pairs of rows that come close to a repeating wait, up to slip 28. What they have in common would close the open step, if it holds for every slip. A search and a conjecture |
| [Three facts about pairs, with proofs](PAIRS_PROOFS.md) | ChatGPT's proofs: at which slips such a pair occurs, how far a repeating wait would have to change, and why there are fewer than 2S new runs. Draft proofs |
| [Tails that repeat every five runs](FIVE_RUN_TAILS.md) | ChatGPT's exact limit for one kind of frozen tail, at infinitely many slips: two rows built from it break down after S + 8 places at the latest. A draft proof with a computer part |
| [Tails that repeat within 20 runs](SHORT_TAILS.md) | The same method for other tails: no slip has a repeating wait with such a tail, except perhaps for one kind. Also a conjecture about every tail. A draft proof with a large computer part |
| [A row that reads only frozen runs](READING_FROZEN_RUNS.md) | Can such a row insert new runs for ever? A conjecture says no, for every tail. Draft proofs by ChatGPT for two endless kinds of tails |
| [Tails whose lengths repeat within 20 runs](FREE_DIGITS.md) | No repeating wait there, whatever the digits, at any slip, but for three open cases. An exact search for all digits at once. A draft proof with a large computer part, not reviewed yet |
| [Six quiet windows make a run frozen](SIX_WINDOWS.md) | ChatGPT's bound for the part of a repeating wait that is not frozen: at most (21S² + 35S − 44)/2 runs. A draft proof, computer-assisted |

**Growth and stretches on a circle.**

| Page | What it shows |
|---|---|
| [Conway's theorem on a circle](CIRCLE_THEOREM.md) | S = 0 when the ends are joined |
| [Few stretches force a recurrence](CLOSED_WALKS.md) | A short draft proof, and what could stop it for larger slips |
| [The number of different stretches grows linearly](LINEAR_STRETCHES.md) | ChatGPT's draft proof for S = 0 to 3 and two starts, computer-assisted |
| [Listing the different stretches](DISTINCT_STRETCHES.md) | Complete lists for slips 0 to 4, and a degree of about 8 million suggested for slip 4 |
| [For slips 1 and 2, all growing circles grow at the same rate](GROWTH_RATE.md) | Places that do not fit the usual words multiply too slowly to matter: a draft proof, computer-assisted |
| [How many building blocks do the loops have?](LOOP_BLOCKS.md) | Circles that never change, cut into parts: the number of parts for slips 1 to 7, a draft proof, computer-assisted |
| [What is left of the start: pulses](PULSES.md) | In 2.8 million random circles, slips 1 to 4, all that does not fit disappears or becomes one of very few small cycles that never multiply |

**Why the degrees are so large.**

| Page | What it shows |
|---|---|
| [Why the degree is smaller than the number of new stretches](SURVIVING_LOOPS.md) | Each new stretch makes a loop, and the rule wipes out many of them. Those that survive bound the degree: a draft proof |
| [How many neighbourhoods?](NEIGHBOURHOODS.md) | The earlier version: a measurement on the words that predicts the degree within a small factor |
| [Six degrees, predicted](PREDICTIONS.md) | Written down before the degrees were computed, to test that measurement. All were within a factor of 1.9 |
| [Twelve degrees, predicted first](PREDICTIONS_2.md) | A harder test with other ways of writing the counts. A new, simpler formula came within a factor of 1.5 every time |

**Very large slips and the limit rule.**

| Page | What it shows |
|---|---|
| [Very large slips](LARGE_SLIPS.md) | What happens as S grows |
| [The limit rule](SLIP_LIMIT.md) | The constant that very large slips seem to share |
| [Exactly one steady state](ONE_STATE.md) | The limit rule has exactly one steady state, so its growth constant is one well-defined number |
| [Review of that proof](ONE_STATE_REVIEW.md) | What an independent check by another Claude session found, and what was repaired |
| [The first digits, proved](PROVEN_DIGITS.md) | A true steady state lies there, and its growth is 1.26541 to five decimals |
| [Trapped range](TRAPPED.md) | Every steady state of the limit rule grows by a factor between 1.2644 and 1.2662 |
| [The ladder](LADDER.md) | No second steady state is close to the computed one |
| [No finite description](INFINITE_RANK.md) | No finite machine produces the limit rule's digit patterns |
| [What kind of number is it?](WHAT_KIND_OF_NUMBER.md) | Whether that constant is algebraic: open, with what is known |
| [One step would be enough](ONE_STEP.md) | What is missing to prove that large slips approach the constant, and the damped wave in which they do |
| [Any fixed number of steps](FIXED_STEPS.md) | A proof that the first steps of a large slip follow the limit rule, from random rows and if no two ancestors meet. Checked for the fourth step from uniform rows |
| [The growth at slips 80, 96 and 128](LARGE_SLIPS_TEST_2026-12-25.md) | A test planned in advance: a small excess is left there, and a calculation of it passes narrowly |
| [Is the calculated echo too small?](LARGE_SLIPS_TEST_2.md) | A second test, at slips 72, 88 and 112: yes, by about 20%; how it fades with the slip looks right |

**Related rules, and the method.**

| Page | What it shows |
|---|---|
| [Slips between whole numbers](HALF_SLIPS.md) | Mixing two slips: taking turns between −1 and 0 gives growth √2 (draft proof), and the growth as a curve |
| [Other bases](BASES.md) | Counts written in base 2 or 3: much smaller degrees, and a hint why they grow |
| [Slipped stuttering](STUTTER.md) | Each count said that many times, and the digit late. Base 3 with S = 1 needs only 18 pieces |
| [Solving rules by cutting](../nc-closure/README.md) | The method, with S = 1 as the worked example |

## Older files

Until December 2026 this project added 1 to every count, so that no digit was 0. That only renames the digits: adding 1 to every symbol of a word, applying the old padded rule and subtracting 1 again gives the padded rule used here (*proof:* the run lengths are the same, and both the counts and the digits go up by 1). The old start 1211312 is 0100201 here, and 121 is 010.

The rule, the certificates, the search and the verifier now use plain counts. After the change, the verifier rebuilt the five old grammars, for S = 1, 2 and 3, with exactly the same states and arrows. Still in the old encoding are the first closed grammars for S = 1 and 2 and the exact calculations made from them: [code/slipped_counts.py](code/slipped_counts.py), [code/self_consistent_cuts.py](code/self_consistent_cuts.py), [code/build_component.py](code/build_component.py), and the programs for the six-rule comparison in [solving rules by cutting](../nc-closure/README.md#older-names-in-the-programs), which lists the older names. The matrices and polynomials in [data/exact/](data/exact/) contain no digits of the words, so they are the same either way. The last version entirely in the old encoding is commit `93afb88`.

## Earlier work

A first search of the web, arXiv and the OEIS, on 24 December 2026, found no earlier study of the slips S ≥ 1, of the limit rule, or of its constant 1.26541. That does not show that there is none: journals behind a paywall were not searched, and no expert has been asked. No claim of priority is made.

A second search, on 26 December 2026, was about the newer results. It found no look-and-say rule that writes a count next to the digit of another run, none on a circle, and no theorem like [frozen, or a new run in every five steps](EVERY_SLIP_FACTS.md). It has the same limits, and most papers were judged by their abstracts only.

**What is known already**

- S = 0 is Conway's look-and-say, [A005150](https://oeis.org/A005150). S = −1 is [A007651](https://oeis.org/A007651).
- The sequence for S = 1, which begins 1, 11, 21, 1121, 211121, was not in the OEIS (searched by Parker Grootenhuis).

**Large degrees from small changes.** Comes proved degree 415 for *stuttering* look-and-say ([arXiv:2206.11991](https://arxiv.org/abs/2206.11991), 2022). Matiychenko continues this in *A universal cyclotomic factor in stuttering look-and-say sequences* ([preprint, December 2026](https://github.com/Mikeblackbelt/stuttering-look-and-say-sequences-in-other-bases)). His degrees for bases 12 to 20 run from 584 to 1,677, each with the full symmetric group. The degree 13,697 of slip 2 is the highest that this search met for a rule of this kind.

Two ideas in that paper are close to ones used here:

- *Splitting.* He cuts between two pieces when their touching digits can never become equal, and certifies the cuts by following every pair of touching pieces until no new pair appears. [Self-consistent cuts](../nc-closure/README.md#self-consistent-cuts) also check an assumption on a finished list of pieces. The two were found separately.
- *The extra factor.* He explains why his recurrences have an extra cyclotomic factor: it comes from where the words are cut, through the cycles of the map from a piece to its first descendant. The recurrences for S = 1 and 2 have the extra factor Φ₅, and a cycle of 5 pieces explains it in the same way: [the lone 3](#the-circle-shows-the-degree-without-extras).

**Other look-and-say rules.** None of these abstracts mentions a slip or a circle.

- Brier, Géraud-Stewart, Naccache, Pacco and Troiani repeat every digit twice ([arXiv:2006.06837](https://arxiv.org/abs/2006.06837), 2020). The ratio of successive lengths still tends to Conway's constant.
- The same authors write the larger of the count and the digit in place of the count ([arXiv:2006.07246](https://arxiv.org/abs/2006.07246), 2020). There every start ends in a cycle, of period at most 9.
- Dresden and Siehler study Conway's rule in base 3 ([arXiv:2405.11103](https://arxiv.org/abs/2405.11103), 2024).

**Growing strings in general.** In a *Lindenmayer system* all letters of a string are rewritten at the same time. In the kind *with context* the result may depend on a fixed number of neighbours. On a circle with digits and run lengths up to 3, each slip S ≥ 0 is a rule of this kind: the letters are the runs, and a run looks at the S + 1 runs after it and becomes one run or two.

Vitányi showed that no algorithm can tell for every system with context how fast its strings grow, not even if no letter ever disappears ([*Growth of strings in context dependent Lindenmayer systems*](https://ir.cwi.nl/pub/9482/9482D.pdf), 1974). His strings have ends and are not circles. The theorem says nothing against a proof for one family such as the slips. But it suggests that such a proof has to use what is special about look-and-say. The proofs here do. For S = 0 to 3 the context can even be [removed](#on-a-circle), by taking larger pieces as letters.

In *expanding cellular automata* new cells appear between old ones, as new runs do here. Modanese ([arXiv:1902.05487](https://arxiv.org/abs/1902.05487), 2019) asks what they can compute quickly, not how given rows grow.

**Relatives of the limit rule**

- *Quadratic dynamical systems* make each new sample from two independent draws of the present distribution ([Arora, Rabani and Vazirani, 1994](https://www.cs.berkeley.edu/%7Evazirani/pubs/qds.pdf)). They report a theorem of Rabinovich, Sinclair and Wigderson that such systems settle down when the two draws play symmetric parts. In the limit rule one draw gives the counts and the other the digits, so the parts are not symmetric, and the theorem does not seem to apply directly. Whether its method helps with the open question, does every start converge, has not been looked at.
- Boisson, Jamet and Marcovici study a Kolakoski sequence with random letters ([arXiv:2301.01116](https://arxiv.org/abs/2301.01116), 2023). There the run lengths come from the sequence itself, not from an independent draw.

## Next steps

The main one is the [missing step](EVERY_SLIP.md#3-what-blocks-it) for every slip. Others:

1. Predict the degree of an unsolved rule of another kind. For [six stuttering rules](PREDICTIONS.md) and [twelve rules with other numerals](PREDICTIONS_2.md) this has worked. Explain why the words usually gain about two new stretches per run for each degree, though not always. [Part of the answer](SURVIVING_LOOPS.md): the rule wipes out about half of the loops that they make. Why half is open.
2. Explain why the number of neighbourhoods follows the degree so closely.
3. Prove a counterpart of Conway's "Cosmological Theorem" for S = 1 on a line. The argument that [carries Conway's theorem to the circle](CIRCLE_THEOREM.md) for S = 0 might then settle the conjecture about circles.

## Reproducing

| Script | What it shows | Time |
|---|---|---|
| [code/slip_rule.py](code/slip_rule.py) | The rule in all three versions, and the simple facts | 2 s |
| [code/slip_verify.cpp](code/slip_verify.cpp), with starts from [code/slip_starts.py](code/slip_starts.py) | Proves the lists of cuts in [data/slips/](data/slips/), rebuilds the grammars and checks line and circle | seconds; 2 min for slip 3 |
| [code/slip_reject.py](code/slip_reject.py) | Bad certificates are refused, and so is the older encoding | 1 min |
| [code/circle_elements.cpp](code/circle_elements.cpp) | S = 0: circles split into Conway's elements | 3 min |
| [code/loops.py](code/loops.py) | All loops for S = 1 to 3, and how many there are for other slips ([output](data/loops.txt)) | a few seconds |
| [code/thaw.py](code/thaw.py) | Frozen stretches in growing circles melt; `thaw.py 100 more` tests the other seven blocks | 10 s; 1 min with 100 words per block |
| [code/word_recurrence.cpp](code/word_recurrence.cpp) | The shortest recurrence of the word lengths on lines and circles, and the lone 3 | seconds |
| [code/pack_graph.py](code/pack_graph.py), [code/circle_recurrence_gpu.py](code/circle_recurrence_gpu.py) | The same for slip 3, on a graphics card | minutes |
| [code/reach.cpp](code/reach.cpp), [code/reach_table.py](code/reach_table.py) | The reach of a rule ([data/reach.txt](data/reach.txt)), and its comparison with degrees | 5 min; 1 s |
| [code/cut_choice.py](code/cut_choice.py), [code/graph_degree.cpp](code/graph_degree.cpp) | States and recurrence degrees for thirty choices of cuts | 1 min |
| [code/slip_growth.cpp](code/slip_growth.cpp) | Growth rates for any slip | minutes |
| [code/slip_search.cpp](code/slip_search.cpp) | Finds the cuts | 2 min; 25 min for slip 3 |
| [code/slipped_counts.py](code/slipped_counts.py) | The first closed grammars for S = 1 and 2, used by the exact proofs (older encoding) | 4–9 min |
| [code/self_consistent_cuts.py](code/self_consistent_cuts.py), [code/build_component.py](code/build_component.py) | The first proof for S = 1, and its growing part for the exact proof (older encoding) | 6–7 min each |
| [code/dominant_component.py](code/dominant_component.py), [merge_states.cpp](code/merge_states.cpp), [sequence_mod.cpp](code/sequence_mod.cpp), [berlekamp_massey_31.cpp](code/berlekamp_massey_31.cpp), [strip_cyclotomic_31.py](code/strip_cyclotomic_31.py) | In this order: the modular recurrence degree from a graph written by `slip_verify` | seconds; 2 h for slip 3 |

On every push, CI runs the fast checks. Those of this project have names that begin with `slipped-digits`; `bash scripts/check_all.sh --list` shows them all, with the slower ones that are run by hand, such as `slipped-digits-slip-3`.

[Solving rules by cutting](../nc-closure/README.md) · [Research index](../README.md)
