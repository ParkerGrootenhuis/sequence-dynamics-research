# No second steady state is close: the ladder

**Status: Theorem, draft proof, computer-assisted.** By Claude, not reviewed by a person. A [first search](README.md#earlier-work) found no earlier work on this rule.

Does [the limit rule](SLIP_LIMIT.md) for very large slips have only one steady state? This page proves that there is no second one *close to the computed one*. That there is none farther away either is proved since, on [its own page](ONE_STATE.md).

> **[Theorem, draft proof]** At most one steady state of the limit rule lies within these distances of the computed numbers: 0.00001 for its growth, for its shares of words of 13 counts and of words of 14 digits, and 0.02 for words of 14 counts and of 16 digits. (Distance: the sum of all absolute differences.)

So a steady state there is isolated. It is not one of a continuous family with varying growth.

A true steady state next to the computed one is now proved to exist, on [its own page](PROVEN_DIGITS.md), in a slightly larger box in which it is also the only one. Comparing solutions that track 13 and 14 places, and following the trend, the stored numbers should be off by about 10⁻⁸ at 13 counts, 10⁻¹¹ at 14 digits, 3·10⁻⁵ at 14 counts and 0.003 at 16 digits [Numerical].

**Correction.** The first version of this page called rungs 3 to 9 proved, for pairs of states within 0.00025 of its stored numbers. Those numbers tracked only 8 places. For words of 9 and 10 letters they were off by about 0.03 and 0.05, so for rungs 8 and 9 the statement was probably about nothing. Now 14 places are tracked, and all rungs have been redone.

## The idea

Let X and Y be two steady states. Write aₙ for the total difference between their shares of words of n counts, and bₙ for words of n digits. Both are at most 2, and neither falls as n grows.

A **rung** is an inequality aₙ ≤ cₙaₙ₊₁ with cₙ < 1. If all rungs from some n on hold, with cₙ below one fixed number smaller than 1, then climbing gives aₙ ≤ 2·cₙcₙ₊₁cₙ₊₂… = 0. Then all differences vanish and X = Y.

Rungs come from an exact identity. Write B(C, V) for one step of the rule before dividing by the growth; it is linear in the law C of the counts and in the law V of the digits. With differences δC, δV, δλ and averages C, V, λ of the two states,

    λδ + δλ·(C, V) = B(δC, V) + B(C, δV).

## Rungs 3 to 9: a finite linear system

New words of length n need at most n digits and n + 1 counts. So on words of length n the identity is a finite system δₙ = Aδₙ + Eδₙ₊₁, and δₙ = (1 − A)⁻¹E δₙ₊₁. The rung is the norm of (1 − A)⁻¹E.

**Balance.** The norm may be taken over real differences only. Those sum to 0, and the total over words that begin with u equals the total over words that end with u. So any matrix H·S, with S these conditions, may be subtracted first. A good H lowers the numbers by up to 70%.

| n | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|
| cₙ | 0.85 | 0.88 | 0.80 | 0.69 | 0.60 | 0.54 | 0.53 |

## Rungs 10 to 13: eliminate the short words exactly

The direct calculation grows about sixfold per rung and stops at n = 9. For longer words, split each contribution by the exact number of places it uses.

- **At most 9 places.** Such a contribution depends on δ₉ only, and δ₉ = (1 − A)⁻¹E δ₁₀ is known exactly. So all of them together form one explicit operator Lₙ on differences of 10 counts. Its norm is taken after balancing.
- **10 places or more.** For each length take the worst word: the largest expected number of outputs, given that word, over the random other row. There are few such lengths, and long words are rarely used in full.

The first part is what makes it work. Bounded length by length it comes to about 1 at n = 10. As one operator it is below 0.19.

| n | 10 | 11 | 12 | 13 |
|---|---|---|---|---|
| Norm of Lₙ onto counts, at most | 0.182 | 0.189 | 0.091 | 0.029 |
| Norm of Lₙ onto digits, at most | 0.222 | 0.298 | 0.258 | 0.182 |

(Length 10 was balanced with 8 rounds, the others with 1.) For each n this gives aₙ ≤ tₙaₙ + eₙaₙ₊₁, where eₙ is the worst chance of no insertion at all, so cₙ = eₙ/(1 − tₙ).

| n | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|
| tₙ | 0.654 | 0.675 | 0.534 | 0.354 | 0.269 | 0.220 |
| cₙ | 0.291 | 0.244 | 0.135 | 0.078 | 0.055 | 0.052 |

For n = 14 and 15 the contributions of at most 9 places are bounded length by length, using rungs 3 to 9.

## All rungs from 16 on

Suppose aₙ₋₁ ≤ 0.1·aₙ and bₙ₋₁ ≤ 0.03·aₙ. This holds for n = 16. Split the contributions to words of length n:

- *At most n − 1 places used.* Each word starts at most two outputs, so these add at most (2/λ)(aₙ₋₁ + bₙ₋₁).
- *All n counts used.* Then at most one insertion happens in the n − 2 inner gaps. If none happens and the counts at both ends are inserted ones, the word can start two outputs. So the bound is twice the chance of no insertion plus the chance of one. It only falls with the number of gaps, so its worst value for 13 gaps is a bound for all n ≥ 16.
- *All n digits used.* Then nothing is inserted in the n − 3 inner gaps. The worst value for 12 gaps is a bound.
- *n + 1 counts used.* Nothing is inserted in n − 1 gaps. The worst value for 12 gaps is a bound.
- *The change of the growth.* It is at most (2/λ) times the difference in words of 3 letters, which is far smaller.

Together tₙ ≤ 0.454, so aₙ ≤ 0.092·aₙ₊₁ and bₙ ≤ 0.024·aₙ₊₁. That is the assumption for n + 1. By induction every rung from 16 on is below 0.1. ∎

Only words of bounded length were used, and this is why closeness on words of bounded length is enough.

## Error terms

The averages C, V, λ are not known, only close to the stored numbers. [code/ladder_close.py](code/ladder_close.py) adds the effect of the allowed distances to every link, to the elimination and to the operators Lₙ. The largest is 0.003 for the elimination. The inverse is checked by its residual, sums and products by standard bounds for floating point. The figures in the tables from n = 10 on include all of this.

## Checks on the programs

- [code/steady_long.cpp](code/steady_long.cpp), which computes the accurate shares, agrees with the older [slip_limit.py](code/slip_limit.py) at 8 places to 15 digits.
- [code/ladder_test.py](code/ladder_test.py) compares the two programs that split a step into pieces, and a plain enumeration, word by word. They agree, and the pieces add up to 1. This test matters: before it existed, some contributions were missed between the two programs and the ladder seemed to close too easily.
- [code/ladder_tables.py](code/ladder_tables.py) reads the links and stops if one that can occur is missing. `python3 ladder_tables.py test` removes each in turn.

## What is still open

1. **A second steady state farther away.** Excluded since: [exactly one steady state](ONE_STATE.md). Before that, the [trapped range](TRAPPED.md) allowed only growth between 1.2644 and 1.2662, but controlled only short words, and far less tightly than the distances here.
2. **A true steady state next to the computed one.** Done since: [the first digits, proved](PROVEN_DIGITS.md).

## Reproducing

All programs use a scratch folder `LADDER_DIR`. The results of the long runs are stored in [data/ladder/](data/ladder/).

| Command | What it does | Time, two cores |
|---|---|---|
| `python3 ladder_close.py` | The whole ladder from the stored results | 1 s |
| `python3 ladder_laws.py 14` | Accurate shares of long words | 5 min |
| `python3 limit_ladder.py 25 3 4 5 6 7` and `20 8` | Rungs 3 to 8 | 2 min |
| `python3 ladder_feed.py 8 9 10`, then `1 9 11 12 13` | Rung 9 and the operators Lₙ; for `feed.json` the smaller value for each n is kept | 1 h, 5 GB |
| `./ladder_links 0 15`, `./ladder_links 1 14` ([code/ladder_links.cpp](code/ladder_links.cpp)) | The worst words for each length | 35 min |
| `python3 ladder_test.py` | The comparison of the programs | 1 min |

CI runs the closing step and rungs 3 to 5 (`slipped-digits-ladder`), and as a slow check rungs 3 to 8 and the comparison (`slipped-digits-ladder-all`). The runs of an hour are not in CI.

[The first digits, proved](PROVEN_DIGITS.md) · [Trapped range](TRAPPED.md) · [The limit rule](SLIP_LIMIT.md) · [Slipped look-and-say](README.md)
