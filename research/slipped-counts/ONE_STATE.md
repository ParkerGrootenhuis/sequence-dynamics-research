# The large-slip constant is one number: exactly one steady state

**Status: Theorem, draft proof, computer-assisted.** By Claude, with one identity by ChatGPT (part 5) and an early review by ChatGPT. The largest tables were computed by Parker Grootenhuis. Not reviewed by a mathematician. A [first search](README.md#earlier-work) found no earlier work on this rule.

[The limit rule](SLIP_LIMIT.md) describes very large slips. Its growth was computed as 1.26541030380713, and [a true steady state lies at the computed numbers](PROVEN_DIGITS.md). Could there be a second one somewhere else, with another growth?

> **[Theorem, draft proof]** The limit rule has exactly one steady state. Its growth is 1.2654103 ± 0.0000006.

So "the growth constant of the limit rule" is one well-defined number, as Conway's constant is.

**What this does not say.** It is about the limit rule. That the real slips 1, 2, 3, … approach this number is still a conjecture. Nor does it say that every starting state moves towards the steady one, only that no other state stays put.

## The idea

A steady state is a list of shares: how often each word of n counts, and each word of n digits, occurs. Take any steady state X and compare it with the stored one X₀. Write aₙ and bₙ for the total difference (the sum of all absolute differences) on words of n counts and n digits. At first almost nothing is known, except that aₙ, bₙ ≤ 2. The proof makes these bounds smaller, from short words to long ones:

1. [The trapped range](TRAPPED.md) holds for *every* steady state and controls words of 1 to 3 letters.
2. Lengths 4 to 9: each length is forced to agree with the shorter ones and with the rule.
3. Lengths up to 16 follow from chances that nothing, or little, is inserted.
4. Now X is so close to the true steady state that the two must be equal.

| | 2 | 4 | 6 | 8 | 10 | 12 | 14 |
|---|---|---|---|---|---|---|---|
| aₙ at most, at the start | 0.049 | 2 | 2 | 2 | 2 | 2 | 2 |
| aₙ at most, at the end | 0.0000085 | 0.0000091 | 0.0000091 | 0.000072 | 0.0011 | 0.0055 | 0.023 |

## 1. The start

The boxes left over in TRAPPED.md contain every steady state. In each of them the shares of 1 and 2 counts and of 1, 2 and 3 digits are enclosed in ball arithmetic ([code/one_state_start.py](code/one_state_start.py)):

a₁ ≤ 0.0112, a₂ ≤ 0.0464, b₁ ≤ 0.0042, b₂ ≤ 0.0083, b₃ ≤ 0.0181.

## 2. One length, the linear part

Write B(C, V) for one step of the rule before dividing by the growth. With λ₀ the growth and δ = X − X₀, on words of K letters

    δ_K = Aδ_K + Eδ_{K+1} + ν ,    λ₀ν = B(δC, δV) − q·X₀ − δλ·δ_K .

A and E come from the stored state, q is the part of the change of growth that is quadratic in δ, and δλ is the change of growth. With G = (1 − A)⁻¹ and R = GE,

    δ_K = Rδ_{K+1} + Gν .

This was the starting point of the [ladder](LADDER.md) too. The new ingredient is a condition that the ladder ignored: **the K-letter part of δ_{K+1} is δ_K itself.** With P for "forget the last letter" and the index C for the counts,

    (P − R_C)δ_{K+1} = (Gν)_C .

So for any matrix H, with S the conditions "stationary", "total 0" and this one, the shorter part Pₙδ_K of the difference (n ≤ K) is

    Pₙδ_K = (PₙR − HS)δ_{K+1} + (PₙG + H_C G_C)ν .

The last term must be kept: this condition, unlike the others, has a right-hand side. A good H makes the first matrix tiny. For n = K − 1 its largest column is 0.0085 for K = 7 and 0.0025 for K = 9. The ladder's bound for the same two steps is 0.41 for K = 7.

**Better than the largest column.** Both C and C₀ are laws, so |δC| ≤ C + C₀, word by word. So a column bound d(c) gives the sum of its averages under C and C₀. The average under C is not known, but it is at most the largest average over *all* laws that are stationary and whose shares of K − 2 counts are within a_{K−2} of the stored ones. For K ≤ 6 this maximum is found by linear programming and bounded by the dual multipliers. For K ≥ 7 it is bounded word by word.

## 3. One length, the quadratic part

ν contains the products δC(c)·δV(v). Bounded directly they are too large. But most of what they do depends on short words only, where the differences are already known to be small. For the matrix Z in front of ν let T(c, v) be the column that belongs to the pair (c, v), with the part −q·X₀ included. Split it as

    T(c, v) = T₁₁(c, v) + T₀₁(c′, v) + T₁₀(c, v′) + T₀₀(c′, v′) + (terms that vanish on stationary differences),

where c′ stands for K − 2 neighbouring counts in c, and v′ for K − 1 neighbouring digits in v. The split is found by least squares. It need not be optimal: T₁₁ is *defined* as what is left, so the identity is exact. Then

    b_K ≤ linear + (nn + kn·a_{K−2})·b_K + nk·b_{K−1} + kk·a_{K−2}b_{K−1} + growth terms,

with nn = 2-sided average of |T₁₁|, for the worst digit word and the worst admissible law of the counts, and so on. The decisive number is nn:

| K | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|
| nn for b_K | 0.524 | 0.601 | 0.376 | 0.378 | 0.282 | 0.369 |

**It is below 1.** So the inequality can be solved for b_K although nothing was known about b_K before. This is what lets the argument climb. The other bounds, for a_{K−1} and shorter words, follow in the same way.

## 4. Lengths 9 to 16

For longer words the tables are too big, but only rare events matter there. For any two states with growths λ and λ₀ there is the exact identity

    λ(X − X₀) = B(δC, V₀) + B(C, δV) − (λ − λ₀)X₀ .

There is no quadratic term, and no average of two states as in the ladder. It was suggested by ChatGPT. The first term needs only the well-known law V₀. In the second, C may differ from C₀, by at most a_{m−1} for words of m digits. The sizes of both are the worst-word links of the ladder. New here are bounds that use chances instead of worst words:

- A word of n new counts that uses n + 1 old ones needs n − 1 gaps without insertion. The chance of this is known: 0.055 for 9 gaps, 0.015 for 13.
- A long output needs a long input only if few symbols are inserted. The chances of i insertions in m gaps are known for m ≤ 13. This bounds the whole output of 14 to 16 letters at once.

All inequalities of parts 2 to 4 are used again and again, always starting from bounds that are already proved, until nothing improves.

## 5. Two steady states are equal

Let X\* be the true steady state of [PROVEN_DIGITS.md](PROVEN_DIGITS.md), which lies in a tiny box around X₀. Use the identity of part 4 with X\* instead of X₀. For the differences Aₙ, Bₙ between X and X\* everything is now linear, with no constant terms:

- *Up to n = 14:* the inequalities give A₁₄ ≤ 0.053·A₁₅ and B₁₄ ≤ 0.00052·A₁₅.
- *All n ≥ 15 at once:* if Aₙ₋₁ ≤ C·Aₙ and Bₙ₋₁ ≤ D·Aₙ with C = 0.06, D = 0.009, then the same holds for n + 1, with 0.06 and 0.0075. The steps are those of [All rungs from 16 on](LADDER.md#all-rungs-from-16-on); from n = 15 on there are at least 13 gaps for counts and 12 for digits.

So Aₙ ≤ 2·C^k for every k, that is, Aₙ = 0. Then Bₙ = 0 as well, and X = X\*. ∎

## Rounding

The tables use ordinary floating point, but the errors are measured. The inverse G is checked by its residual G(1 − A) − 1, at most 6·10⁻¹¹. The residuals, the products and the error of the stored shares are added to every bound; together they are at most 10⁻⁶. The split in part 3 is exact by definition, up to about 10⁻¹². The closing step adds 2·10⁻⁹ to every inequality.

Rounding is not the delicate part. If **every** number in the tables and links is made 15% larger, the proof still closes.

## Checks

- **Two programs.** All tables were computed twice, by programs that share no code, only the stored state. The second one, kept here, generates the rule event by event instead of trying all pairs of words. For K = 4 to 8 the decisive numbers nn agree to three digits or more, although the program chose H and the split anew. For K = 9 the first program used a coarser split and got 0.423, the second 0.368; the proof closes with either.
- **The identities.** The formulas of parts 2 and 3 were tested with the first program, on pairs of truly different solutions of the equations for K letters (K = 3, 4, 5). Both sides agree to 10⁻¹⁵, and the four parts of the split add up.
- **The old links.** The new program confirms the ladder's worst-word tables for n = 5, 7, 8, 9 and 10, to all 9 digits.

## Who did what

The question and the large computations (K = 8 and 9, on a Ryzen 7950X3D) are Parker Grootenhuis's. The proof and the programs are Claude's. ChatGPT found a wrongly rounded number in PROVEN_DIGITS.md, on which part 5 rests, suggested the route through longer count words, reviewed an outline of this proof, and contributed the identity in part 4.

## Reproducing

`LADDER_DIR` is a scratch folder, as for the [ladder](LADDER.md#reproducing). The results are stored in [data/one-state/](data/one-state/).

| Command | What it does | Time |
|---|---|---|
| `python3 one_state.py` | Parts 4 and 5 from the stored tables | 1 s |
| `python3 one_state.py 1.15` | The same with every number 15% worse | 1 s |
| `python3 ladder_laws.py 12` | The stored state | seconds |
| `python3 one_state_tables.py 4 5 6` and `7` | Parts 2 and 3 for these K | 10 s and 1 min |
| `python3 one_state_tables.py 8` and `9` | The same | 13 min on two cores; 3 and 14 min on 16 cores, 12 GB |
| `python3 one_state_start.py` | Part 1 | 1 min |
| `python3 one_state_links.py compare 5 7 9` | The ladder's links, checked again | seconds |
| `python3 one_state_links.py insertions` | The chances of insertions (needs the 14-place state) | 1 min |

CI runs the closing step, K = 4, 5, 6 and the links for short words (`slipped-counts-one-state`), and as a slow check K = 7 and part 1 (`slipped-counts-one-state-more`). K = 8 and 9 are not in CI.

[The first digits, proved](PROVEN_DIGITS.md) · [The ladder](LADDER.md) · [Trapped range](TRAPPED.md) · [The limit rule](SLIP_LIMIT.md) · [Slipped digits](README.md)
