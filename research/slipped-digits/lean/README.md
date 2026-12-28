# The five-step theorem in Lean

**Status: Theorem, checked by Lean.** Lean 4.35.0 without Mathlib. No person has reviewed the statements yet.

> **Theorem.** Take any whole number as a slip, and any circle of at least two runs, with digits 1, 2 and 3 and no run longer than 3. Either no step ever changes it, or it makes a new run at least once in every five steps, for ever.
>
> Five is the best possible number: for every slip, some circle makes no new run in four steps and one in the fifth.

The proof is the one in [EVERY_SLIP_FACTS.md](../EVERY_SLIP_FACTS.md): fact 2 by hand, and fact 1, ChatGPT's proof, with a graph of 1,728 states. Two things are different.

- **Every whole number.** The page asks for S ≥ 1, but the proof never uses this. So slip 0, look-and-say on a circle, is included. Negative slips follow from the [mirror](../README.md#what-matters-is-the-distance): slip −1 − S is slip S read backwards. Parker pointed this out, and it is proved here too.
- **Circles only.** The page proves facts 1 and 2 for all endless rows. Here they are proved for circles, which is what the theorem needs. [PROOF.md](../PROOF.md) uses them for endless rows, so it does not rest on this Lean proof.

## The statements

| Lean name | What it says |
|---|---|
| `five_steps_all`, `four_not_enough_all` | the theorem, for every whole number |
| `five_steps`, `four_not_enough` | the same for S ≥ 0 |
| `fact_one`, `fact_two` | facts 1 and 2, for circles |
| `mirror` | slip −1 − S writes the mirror image of what slip S writes on the mirrored circle |
| `expand_stepZ`, `Good.stepZ` | the rule on runs writes the same circular word as the rule on words, and neighbours still differ after a step, so it lists the runs of that word |

A step never removes a run, so "makes a new run" is written as "has more runs afterwards".

## What is trusted

Lean's kernel, its three standard axioms (`propext`, `Classical.choice`, `Quot.sound`), and that `sayZ` and `Good` say what is meant. The table in `GraphData.lean` comes from `gen_graph.py`, but need not be trusted: Lean checks every arrow of the graph.

## Files

| File | Purpose |
|---|---|
| [Rule.lean](Rule.lean) | The rule, and where the runs go |
| [GraphData.lean](GraphData.lean), [Graph.lean](Graph.lean) | The graph and its check |
| [FiveSteps.lean](FiveSteps.lean) | The proof for S ≥ 0 |
| [AllSlips.lean](AllSlips.lean) | The mirror, and every whole number |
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
