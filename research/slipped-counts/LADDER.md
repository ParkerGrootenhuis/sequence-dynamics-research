# A ladder towards uniqueness

**Status: incomplete.** By Claude, not reviewed. Rungs 3 to 9 are proved with computer assistance. Rungs 10 to 13 are missing. This page is written so that someone else can take over.

Does [the limit rule](SLIP_LIMIT.md) have only one steady state? [Every steady state grows by nearly the same factor](TRAPPED.md), but that does not make it unique. This page tries to show that no second one is close to the computed one.

## The idea

Let X and Y be two steady states. Let Dₙ be the larger of two numbers: the total difference between their shares of words of n counts, and the same for words of n digits. Two facts are free: Dₙ never falls as n grows, and it is at most 2.

A **rung** is an inequality Dₙ ≤ cₙ Dₙ₊₁ with cₙ < 1. If all rungs from some n on hold, with cₙ below one fixed number smaller than 1, then climbing gives Dₙ ≤ 2·cₙcₙ₊₁cₙ₊₂… = 0, so X = Y.

## Where rungs come from

Write B(C, V) for one step of the rule before dividing by the growth. It is linear in the law C of the counts and in the law V of the digits. For two steady states with differences δC, δV and δλ, and averages C, V, λ, there is an exact identity:

    λδ + δλ·(C, V) = B(δC, V) + B(C, δV).

New words of length n need at most n digits and n + 1 counts, and n + 1 only if nothing is inserted. So on words of length n this is a finite linear system δₙ = Aδₙ + Eδₙ₊₁, and δₙ = (1 − A)⁻¹E δₙ₊₁. The rung is the norm of (1 − A)⁻¹E.

**Balance.** The norm may be taken over real differences only. Those sum to 0, and the total over words that begin with u equals the total over words that end with u. So any matrix of the form H·S, with S these conditions, can be subtracted first without changing the result. A good H lowers the rungs by up to 70%.

## Proved rungs

**[Theorem, draft proof, computer-assisted]** Let X and Y be two steady states whose average lies within a distance r of the stored numbers (total difference, for the words used and for the growth). For r → 0, and including all rounding errors, Dₙ ≤ cₙDₙ₊₁ with cₙ as below. For r up to the value in the last row the factor is still below 1. So for r = 0.00025 all seven rungs hold together.

| n | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|
| cₙ | 0.85 | 0.86 | 0.79 | 0.69 | 0.60 | 0.58 | 0.51 |
| below 1 up to r = | 0.00027 | 0.00025 | 0.0004 | 0.0007 | 0.0008 | 0.001 | 0.0013 |

The stored numbers are the windows of the K = 8 state, extended by the Markov rule. It is not proved that a true steady state lies next to them, which is why the statement is about pairs. [code/limit_ladder.py](code/limit_ladder.py) bounds every rounding error: the inverse is checked by its residual, sums and products by standard error bounds.

## What is missing

**Rungs 10 to 13.** The direct calculation grows about sixfold in memory per rung.

| n | Size of the system | Inputs | Memory, roughly |
|---|---|---|---|
| 9 | 6,189 | 13,668 | 5 GB |
| 10 | 15,000 | 33,000 | 30 GB |
| 11 | 37,000 | 81,000 | 180 GB |

Sizes for 10 and 11 are extrapolated. With a program that works in pieces, 10 should fit an ordinary large desktop and 11 perhaps too. 12 and 13 need another idea.

**Rungs 14 and up** [Estimates]. For long words a simple bound is enough. Split the inputs by how many places they use, and take the worst word for each length. [code/ladder_links.cpp](code/ladder_links.cpp) computes these links and [code/ladder_close.py](code/ladder_close.py) combines them:

| Rungs assumed | Next rungs from the simple bound |
|---|---|
| 3 to 9 | 10 fails (1.75) |
| 3 to 10 | 11 fails |
| 3 to 11 | 12 fails |
| 3 to 12 | 13 fails |
| 3 to 13 | 14: 0.20, 15: 0.06 |

Here rungs 10 to 13 are assumed to go on as 0.45, 0.40, 0.36, 0.32. A proof for all n from 14 on is not written. It should follow from the fact that long words almost surely contain many insertions, so that they shorten when traced back.

**Then still:** states farther away than such a distance. For rungs up to n the distance is measured on words of up to n + 1 counts. The [trapped range](TRAPPED.md) controls words of up to four counts, and not nearly that well.

### Ideas

- Group rare words. Most of the 33,000 inputs at n = 10 have tiny probability, but the norm treats them like the others.
- A better general bound. The simple one takes the worst word separately for each length, and these words differ. A bound that uses one word throughout, or the balance condition, might work from 10 on. Applying balance to each length separately does not help [Numerical].
- Sort differences by range, as on [the limit-rule page](SLIP_LIMIT.md#4-why-differences-die-out). There, information moves to shorter ranges only one place per step, and the links of a range to itself have long-run factors below 0.25 for counts.

## Reproducing

| Command | What it does | Time |
|---|---|---|
| `python3 limit_ladder.py 25 3 4 5` | Rungs 3 to 5; run by CI as `slipped-counts-ladder` | 25 s |
| `python3 limit_ladder.py 25 3 4 5 6 7`, then `14 8`, then `5 9` | All proved rungs; the slow check `slipped-counts-ladder-all` | 1 min, 40 s, 3 min |
| `python3 limit_ladder.py 5 10` | Rung 10; not tried, needs about 30 GB | |
| `python3 ladder_close.py laws`, `./ladder_links 0 16 > links_C`, `./ladder_links 1 17 > links_V`, `python3 ladder_close.py close` | The estimates for the higher rungs | 10 min |

[Trapped range](TRAPPED.md) · [The limit rule](SLIP_LIMIT.md) · [Slipped counts](README.md)
