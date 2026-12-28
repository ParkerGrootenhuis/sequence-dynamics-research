# Slipped look-and-say in Lean: the five-step theorem, and the proof for every slip

**Status: Theorems, checked by Lean: the five-step theorem, and the Theorem of [PROOF.md](../PROOF.md), all of it.** Lean 4.35.0 without Mathlib. No person has reviewed the statements yet.

> **Theorem 1 (the recurrence).** Let s be any whole number, positive, negative or 0. Put S = s if s ≥ 0, and S = −1 − s if s < 0. If slip S has no two rows A and B that make each other in wait steps and end in a frozen tail, then one linear recurrence, with whole coefficients and leading coefficient 1, serves the word lengths of all circles of slip s, from some step on.
>
> Also, for every n, one such recurrence serves all circles of slip s that begin with at most n runs, *from the first step on*.
>
> For s = 0 and s = −1, look-and-say on a circle and its mirror image, there are no such rows, so the recurrence always holds.

**What this does not say.** It does not say that there are no such rows for S ≥ 1. For S = 1 to 34 that rests on a [computer search](../NO_ENDLESS_WAIT.md), which is not in Lean. For S ≥ 35 it is open. That also decides, or leaves open, their mirror images −1 − S.

> **Theorem 2 (five steps).** Take any whole number as a slip, and any circle of at least two runs, with digits 1, 2 and 3 and no run longer than 3. Either no step ever changes it, or it makes a new run at least once in every five steps, for ever.
>
> Five is the best possible number: for every slip, some circle makes no new run in four steps and one in the fifth.

The proof of Theorem 2 is the one in [EVERY_SLIP_FACTS.md](../EVERY_SLIP_FACTS.md): fact 2 by hand, and fact 1, ChatGPT's proof, with a graph of 1,728 states. Two things are different.

- **Every whole number.** The page asks for S ≥ 1, but the proof never uses this. So slip 0, look-and-say on a circle, is included. Negative slips follow from the [mirror](../README.md#what-matters-is-the-distance): slip −1 − S is slip S read backwards. Parker pointed this out, and it is proved here too.
- **Circles first.** The page proves facts 1 and 2 for all endless rows. `fact_one` and `fact_two` are for circles, which is what Theorem 2 needs. Theorem 1 uses `quiet_piece` for rows.

## PROOF.md, section by section

The page was brought in line with the Lean proof on 28 December 2026. Its arguments are the ones used here, but for small differences.

**Section 2, for S ≥ 0.** Lemma 3 is proved first, without taking limits, and with numbers for A: 2048(S + 4) + 4S + 4 in part (a) and 2S + 10 in part (b). The rank of the graph never rises along a row. So in every long enough piece it stands still for S + 4 places, and it can do that only in the big group. That happens near both ends, so everything between is in the big group too. Lemmas 1 and 2 follow. The number in (a) is far larger than needed: [6S + 12](../REPEATING_WAITS.md) is enough by a draft proof.

**Section 3, for S ≥ 1.** Lemmas 4 to 7, on the two ends of a frozen stretch. Lemma 6 is proved without a limit too, and with a number: after a loss, 2S + 12 steps in a row never all lose just S runs. So in T steps after the first loss the right end loses at least ST + ⌊T/(2S + 12)⌋ runs, while the left end gains at most ST + 1. The [bounds in MELTING.md](../MELTING.md#neutral-steps-in-a-row) are sharper, by a draft proof. Rows begin at a place 0 here. For the left end the stretch may not begin at that place, and for the right end place 0 lies in the stretch.

**Section 4, for S ≥ 1.** Proposition 8, on runs that wait for ever. It still takes limits of rows. But the best rate r, a real number, is not needed:

- Start with a row that inserts at most S + 1 runs a step on average, at all times.
- If its active part has some size again and again, it comes back, as in PROOF.md.
- If not, the active part runs away. Take a limit of later rows, from times after which the count never again gets further above its rate. This limit inserts at least one run fewer in every five steps.
- So the rate falls by 1/5 each time. As every step inserts a run, this ends after finitely many rounds.

**Sections 4 and 5 together** (`two_rows_or_fast`): for every S ≥ 1 there are two rows A and B as in the Theorem of PROOF.md, or there is one T such that every row that waits for ever inserts at least T(S + 1) runs in its first T steps.

**Section 5, for S ≥ 1.** Proposition 9: let every step of a row R be a wait step, let R be the same again after P steps, and let these insert at most PS runs. Then R is the same again after two steps, and not after one. Nothing is assumed about frozen runs far out. No such row is known.

**Section 6, for S ≥ 1.** Lemma 10: if there are no two rows A and B, there is a number C such that C wait steps in a row are always the beginning of an endless wait. So whether a run waits for ever depends only on it and the (C + 1)(S + 1) runs behind it. This takes limits, so C is not a number one can read off.

**Section 7, for S ≥ 1.** Lemma 11′, for circles: there is a number B, depending on S and C only, such that in every circle that is not frozen, from some time on, B frozen runs in a row always lie in a permanent stretch. B and that time are given by formulas in C. Going back from parent to parent is done with a simple bound here: a step back takes away at most S + 2 runs. In place of the longest temporary stretch at each time, a stretch that was longer and longer in the past would at last have been longer than the circle. From that time on one can see nearby whether a run is permanent.

**Section 8, for S ≥ 0.** Lemmas 12 to 14 and the Theorem. In Lean a block has one run more than M, and the lists are numbered from 0.

**Each circle, from the first step on.** This is part 1 of the Theorem. Its proof does not use Lemma 6, `few_neutral`: a temporary stretch never gets much longer than it was at the start (`back_to_start`). It was found after the rest, on 28 December 2026. So in Lean part 2 came first, and part 1 uses some of its files.

**Slip 0.** `bound_zero` and `five_frozen` are the two facts that take the place of the sections 3 to 7.

**Negative slips.** They follow from `mirror`. The proof gives no size for the recurrence, as C comes from a limit.

## The statements

| Lean name | What it says |
|---|---|
| `five_steps_all`, `four_not_enough_all` | Theorem 2, for every whole number |
| `five_steps`, `four_not_enough` | the same for S ≥ 0 |
| `fact_one`, `fact_two` | facts 1 and 2, for circles |
| `quiet_piece`, `frozen_piece` | Lemma 3 (a) and (b) of PROOF.md |
| `lemma_one`, `lemma_two` | Lemmas 1 and 2, for rows that are endless both ways |
| `left_gain` | Lemma 4 |
| `EndAt.wait`, `EndAt.loss`, `next_loss` | Lemma 5 |
| `few_neutral`, `right_loss` | Lemma 6, and what it gives in the long run |
| `parent` | Lemma 7 |
| `slow_or_fast` | Proposition 8 |
| `two_rows` | Proposition 9 |
| `long_wait`, `anchor_local` | Lemma 10, and that an anchor can be seen nearby |
| `short`, `permanent_local` | Lemma 11′, and that a permanent run can be seen nearby |
| `without_two_rows` | sections 2 to 7 together |
| `blocks_insert`, `alike_children` | Lemmas 12 and 13 |
| `combination` | Lemma 14 |
| `recurrence` | Theorem 1 for S ≥ 0 |
| `recurrence_all` | **Theorem 1**, for every whole number |
| `recurrence_each`, `recurrence_each_all` | Theorem 1 for circles of at most n runs, from the first step on: for S ≥ 0, and for every whole number |
| `Chain.bound`, `back_to_start`, `short_each` | Lemma 11 |
| `recurrence_zero` | slip 0: one recurrence for all circles, from the first step on |
| `recurrence_look_and_say`, `no_rows_zero` | slips 0 and −1, where nothing is assumed |
| `TwoRows`, `two_rows_or_fast` | the two rows A and B, and Propositions 8 and 9 together |
| `next_circle` | the rule on rows, played on a circle read round and round, is the rule on circles |
| `mirror` | slip −1 − S writes the mirror image of what slip S writes on the mirrored circle |
| `expand_stepZ`, `Good.stepZ` | the rule on runs writes the same circular word as the rule on words, and neighbours still differ after a step, so it lists the runs of that word |

A step never removes a run, so "makes a new run" is written as "has more runs afterwards".

## What is trusted

Lean's kernel, its three standard axioms (`propext`, `Classical.choice`, `Quot.sound`), and that `sayZ`, `Good` and, for rows, `next`, `Wait`, `Endless`, `TwoRows`, `Settled`, `wordLength` and `inserted` say what is meant. The table in `GraphData.lean` comes from `gen_graph.py`, but need not be trusted: Lean checks every arrow of the graph.

## Files

| File | Purpose |
|---|---|
| [Rule.lean](Rule.lean) | The rule, and where the runs go |
| [GraphData.lean](GraphData.lean), [Graph.lean](Graph.lean) | The graph and its check |
| [FiveSteps.lean](FiveSteps.lean) | The proof for S ≥ 0 |
| [AllSlips.lean](AllSlips.lean) | The mirror, and every whole number |
| [FiniteRows.lean](FiniteRows.lean) | Section 2 of PROOF.md |
| [Ends.lean](Ends.lean) | Section 3 of PROOF.md |
| [Endless.lean](Endless.lean) | Section 4 of PROOF.md |
| [Anchors.lean](Anchors.lean) | Section 6 of PROOF.md |
| [Melting.lean](Melting.lean) | Section 7 of PROOF.md |
| [Labels.lean](Labels.lean), [Recurrence.lean](Recurrence.lean) | Section 8 of PROOF.md |
| [RecurrenceAll.lean](RecurrenceAll.lean) | Theorem 1 for every whole number |
| [EachCircle.lean](EachCircle.lean) | Part 1 of the Theorem, without Lemma 6 |
| [TwoRows.lean](TwoRows.lean) | The rule on rows, and section 5 of PROOF.md |
| [RowCircle.lean](RowCircle.lean) | Rows and circles follow the same rule |
| [Check.lean](Check.lean) | Prints the statements and the axioms |
| [gen_graph.py](gen_graph.py) | Writes the table |
| [compare_rule.py](compare_rule.py) | **[Empirical]** The Lean rule agrees with [slip_rule.py](../code/slip_rule.py) on 3,000 random circles, slips −13 to 12 |
| [check.sh](check.sh) | Runs all of this in a few seconds |

```sh
LEAN=/path/to/lean bash check.sh
```

GitHub does not run it, because Lean is not installed there: it is the manual check `slipped-digits-five-steps-lean`.

*Written on 28 December 2026 by Claude, asked by Parker.*

[Back to the page with the proof](../EVERY_SLIP_FACTS.md)
