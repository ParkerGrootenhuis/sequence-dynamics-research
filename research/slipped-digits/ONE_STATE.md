# The large-slip constant is one number: exactly one steady state

**Status: Theorem, draft proof, computer-assisted.** By Claude, with one identity by ChatGPT (part 4) and an early review by ChatGPT. The largest tables were computed by Parker Grootenhuis. Reviewed by another Claude session, which found eight points to repair, all repaired here ([the review](ONE_STATE_REVIEW.md)). Not reviewed by a mathematician. A [first search](README.md#earlier-work) found no earlier work on this rule.

[The limit rule](SLIP_LIMIT.md) describes very large slips. Its growth was computed as 1.26541030380713, and [a true steady state lies at the computed numbers](PROVEN_DIGITS.md). Could there be a second one somewhere else, with another growth?

> **[Theorem, draft proof]** The limit rule has exactly one steady state. Its growth is 1.2654103 ± 0.0000006.

So "the growth constant of the limit rule" is one well-defined number, as Conway's constant is.

**What this does not say.** It is about the limit rule. That the real slips 1, 2, 3, … approach this number is still a conjecture. Nor does it say that every starting state moves towards the steady one, only that no other state stays put.

## The idea

A steady state is a list of shares: how often each word of n counts, and each word of n digits, occurs. Take any steady state X and compare it with the stored one X₀. Write aₙ and bₙ for bounds of the total difference (the sum of all absolute differences) on words of n counts and n digits. At first almost nothing is known, except that aₙ, bₙ ≤ 2. The proof makes these bounds smaller, from short words to long ones:

1. [The trapped range](TRAPPED.md) holds for *every* steady state and controls words of 1 to 3 letters.
2. Lengths 4 to 9: each length is forced to agree with the shorter ones and with the rule.
3. Lengths up to 16 follow from worst cases: how many outputs of n letters can one word of j letters start?
4. Now every steady state is so close to X₀ that two of them, compared directly, must be equal.

| | 2 | 4 | 6 | 8 | 10 | 12 | 14 |
|---|---|---|---|---|---|---|---|
| aₙ at the start | 0.049 | 2 | 2 | 2 | 2 | 2 | 2 |
| aₙ at the end | 0.0000085 | 0.0000091 | 0.0000091 | 0.000072 | 0.0011 | 0.0055 | 0.027 |

That there is at least one steady state is proved in [SLIP_LIMIT.md](SLIP_LIMIT.md#2-a-steady-state-exists). That there is at most one is proved here, without [PROVEN_DIGITS.md](PROVEN_DIGITS.md); only the digits of the growth come from that page.

## 1. The start

The boxes left over in TRAPPED.md contain every steady state. In each of them the shares of 1 and 2 counts and of 1, 2 and 3 digits are enclosed in ball arithmetic ([code/one_state_start.py](code/one_state_start.py)):

a₁ ≤ 0.0112, a₂ ≤ 0.0464, b₁ ≤ 0.0042, b₂ ≤ 0.0083, b₃ ≤ 0.0181.

## 2. One length, the linear part

Write B(C, V) for one step of the rule before dividing by the growth. With λ₀ the growth of X₀ and δ = X − X₀, on words of K letters

    δ_K = Aδ_K + Eδ_{K+1} + ν ,    λ₀ν = B(δC, δV) − q·X₀ − δλ·δ_K .

A and E come from the stored state, q is the part of the change of growth that is quadratic in δ, and δλ is the change of growth. With G = (1 − A)⁻¹ and R = GE,

    δ_K = Rδ_{K+1} + Gν .

This was the starting point of the [ladder](LADDER.md) too. The new ingredient is a condition that the ladder ignored: **the K-letter part of δ_{K+1} is δ_K itself.** With P for "forget the last letter" and the index C for the counts,

    (P − R_C)δ_{K+1} = (Gν)_C .

So for any matrix H, with S the conditions "stationary", "total 0" and this one, the shorter part Pₙδ_K of the difference (n ≤ K) is

    Pₙδ_K = (PₙR − HS)δ_{K+1} + (PₙG + H_C G_C)ν .

The last term must be kept: this condition, unlike the others, has a right-hand side. A good H makes the first matrix tiny. For n = K − 1 its largest column is 0.0085 for K = 7 and 0.0025 for K = 9. The ladder's bound for the same two steps is 0.41 for K = 7.

**Better than the largest column.** Both C and C₀ are laws, so |δC| ≤ C + C₀, word by word. So a column bound d(c) gives the sum of its averages under C and C₀. The average under C is not known, but it is at most the largest average over *all* laws that are stationary and whose shares of K − 2 counts are within e = a_{K−2} of the stored ones. For K ≤ 6 this maximum is a linear program. Every choice of its dual multipliers gives a bound of the form *value + slope·e* that is true for every e. The tables keep several such lines per column, found at the errors e = 0.0001, 0.01, 0.05 and 0.3. The bound for one column is the smallest of its lines, and the bound for all columns is the largest over the columns. For K ≥ 7 there is one line, which covers all columns word by word.

## 3. One length, the quadratic part

ν contains the products δC(c)·δV(v). Bounded directly they are too large. But most of what they do depends on short words only, where the differences are already known to be small. For the matrix Z in front of ν let T(c, v) be the column that belongs to the pair (c, v), with the part −q·X₀ included. Split it as

    T(c, v) = T₁₁(c, v) + T₀₁(c′, v) + T₁₀(c, v′) + T₀₀(c′, v′) + (terms that vanish on stationary differences),

where c′ stands for K − 2 neighbouring counts in c, and v′ for K − 1 neighbouring digits in v. The split is found by least squares. It need not be optimal: T₁₁ is *defined* as what is left, so the identity is exact. Then

    b_K ≤ linear + (nn + kn·a_{K−2})·b_K + nk·b_{K−1} + kk·a_{K−2}b_{K−1} + growth terms,

with nn = 2-sided average of |T₁₁|, for the worst digit word and the worst admissible law of the counts, and so on. The decisive number is nn. Like every average in part 2 it grows a little with the error e; here it is for e = 0:

| K | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|
| nn for b_K | 0.524 | 0.601 | 0.376 | 0.378 | 0.282 | 0.369 |

**It is below 1.** So the inequality can be solved for b_K although nothing was known about b_K before. This is what lets the argument climb. The other bounds, for a_{K−1} and shorter words, follow in the same way.

## 4. Lengths 8 to 16

For longer words the tables are too big, but only rare events matter there. For any two steady states with growths λ and λ₀ there is the exact identity

    λ(X − X₀) = B(δC, V₀) + B(C, δV) − (λ − λ₀)X₀ .

There is no quadratic term, and no average of two states as in the ladder. It was suggested by ChatGPT. X₀ is steady only on words of up to 15 letters. At 16 letters one step changes it by at most ρ = 0.0098 (counts) and 0.00083 (digits), and λ₀ρ must be added.

Split each output of n letters by the old letters that decide it. If these are j counts, only their difference δC matters, which is at most aⱼ in total. Each word is then multiplied by the expected number of outputs it starts. For the first term the digits are drawn from V₀, which is known. For the second the counts are drawn from C, which is **not** known: its chances differ from those of C₀ by at most a_{m−1} for m digits. So let

- G(n, j) and Q(n, j) be the largest expected number of outputs of n counts and n digits that one word of j counts can start, all j being used, with digits drawn from V₀;
- H(n, m) be the same for a word of m digits, with counts drawn from C₀, and H′(n, m) = H(n, m) + a_{m−1}, but H(n, n) + a_{n−1}/2 for m = n, where at most one output starts;
- N(m) be the largest chance, over all count words, that m gaps in a row insert nothing, and p(m) the actual chance of this at X₀.

These are the worst-word [links of the ladder](LADDER.md#rungs-10-to-13-eliminate-the-short-words-exactly), not divided by the growth. Then for n = 8 to 16

    λ·bₙ ≤ Σ_{j<n} Q(n, j)·aⱼ + Σ_{m≤n} H′(n, m)·b_m + |δλ| + λ₀ρ ,
    λ·aₙ ≤ Σ_{j≤n} G(n, j)·aⱼ + Σ_{m≤n} H′(n, m)·b_m + e + |δλ| + λ₀ρ ,

    e = the smaller of  N(n−1)·aₙ₊₁  and  2p(n−1) + N(n−1)·aₙ₋₁/2 ,
    |δλ| ≤ 0.17·a₁ + 0.43·b₁ + a₁b₁ ,    λ ≥ λ₀ − |δλ| .

The term e belongs to outputs of n counts that need n + 1 old ones. Then nothing is inserted in n − 1 gaps. Its second form uses |δC| ≤ C + C₀: the chance under C₀ is p, and the chance under C is at most p + N·aₙ₋₁/2, because the difference δC has total 0. For 9 gaps p is 0.0551, for 13 gaps 0.0150. The second form is used up to n = 14.

The terms with aₙ and bₙ on the right are moved to the left. The inequalities of parts 2 to 4 are used again and again, always starting from bounds that are already proved, until nothing improves.

## 5. Two steady states are equal

Let X and Y be **any** two steady states. By now both are within aₙ, bₙ of X₀. Write Aₙ, Bₙ for the differences between X and Y themselves. The identity of part 4 holds with Y in place of X₀:

    λ(X − Y) = B(δC, V_Y) + B(C_X, δV) − (λ − λ_Y)Y .

Both are exactly steady, so nothing like ρ appears. Everything is now linear, without constant terms. The links are those of part 4, with the distance of Y from X₀ added too: bⱼ₊₁ to G(n, j) and Q(n, j).

- *Short words.* For words of up to 9 letters the tables of parts 2 and 3 bound Aₙ and Bₙ by A₁₀, plus small multiples of the other differences. The factors of these are the distances from X₀.
- *Up to n = 14:* the whole system gives A₁₄ ≤ 0.062·A₁₅ and B₁₄ ≤ 0.00072·A₁₅.
- *All n ≥ 15 at once:* if Aₙ₋₁ ≤ C·Aₙ and Bₙ₋₁ ≤ D·Aₙ with C = 0.075 and D = 0.014, then the same holds for n + 1. The steps are those of [All rungs from 16 on](LADDER.md#all-rungs-from-16-on); from n = 15 on there are at least 13 gaps for counts and 12 for digits.

So Aₙ ≤ 2·C^k for every k, that is, Aₙ = 0. Then Bₙ = 0 as well, and X = Y. ∎

**The same, against a known state.** The first version of this proof took for Y the true steady state of PROVEN_DIGITS.md, which lies much closer to X₀. That leaves more room and is still computed as a second way to the end: A₁₄ ≤ 0.055·A₁₅, B₁₄ ≤ 0.00055·A₁₅, C = 0.065, D = 0.009.

## Rounding

The tables use ordinary floating point, but the errors are measured. The inverse G is checked by its residual G(1 − A) − 1, at most 6·10⁻¹¹. The residuals, the products and the error of the stored shares are added to every bound; together they are at most 10⁻⁶. The split in part 3 is exact by definition, up to about 10⁻¹². The rounding of dual multipliers is repaired by raising the bound until it holds for every word.

The closing step adds 2·10⁻⁹ to every link and every inequality up to 13 letters. For 14 to 16 letters it adds 0.002. There the links come from the 14-place state while X₀ is the 15-place state, and the two differ by 0.0012 on words of 15 digits and by 0.0018 on words of 16.

Rounding is not the delicate part. If **every** number in the tables and links is made 8% larger, the proof still closes; with the second ending it closes even at 15%.

## Checks

- **An independent chain.** [Its programs](code/one-state-independent/) were written for [the review](ONE_STATE_REVIEW.md) from the definition of the rule and the starting distances of part 1 alone. They compute the state, their own tables for lengths 4 to 9 with a different H and a different split, and their own links. They reach the same conclusion, also with every number 10% worse. They use ordinary floating point.
- **The tables here.** [code/one_state_tables.py](code/one_state_tables.py) generates the rule event by event instead of trying all pairs of words. An earlier program tried all pairs. The decisive numbers nn agreed to three digits or more for K = 4 to 8. For K = 9 the earlier one used a coarser split and got 0.423. It is not kept here, so this comparison cannot be repeated from the repository; the independent chain replaces it.
- **The identities.** The formulas of parts 2 and 3 were tested by the earlier program and again in the review, on pairs of truly different solutions of the equations for K letters. Both sides agree to 10⁻¹⁴ or better, and the parts of the split add up.
- **The links.** `one_state_links.py compare` confirms the worst-word tables for n = 5 to 10 with the new enumeration, to all 9 digits. Four small entries were missing in the first version. Now all closing programs read the links through [code/ladder_tables.py](code/ladder_tables.py), which stops if any of the 249 links that can occur is missing or 0. Its test removes each of them in turn. (A first version of this safeguard did not cover links from words of digits; ChatGPT found that.) `one_state.py` also stops if a list of chances of insertions is incomplete.
- **Words left out of the tables.** The tables leave out every event whose count word has share 0 in the stored state. That is right only if the word occurs at no steady state, since then its difference is 0 as well. It holds by the [exact rule](PROVEN_DIGITS.md#possible-words) that an odd number of 1s stands between two neighbouring 3s, so this proof does use that rule. `one_state_tables.py support` checks every such word up to 10 counts: 32 of 8 counts, 192 of 9 and 832 of 10 are left out, and each breaks the rule. The program now also checks this whenever it makes a table. ChatGPT pointed out that this reason was missing (issue 114).

## Who did what

The question and the large computations (K = 8 and 9, on a Ryzen 7950X3D) are Parker Grootenhuis's. The proof and the programs are Claude's. ChatGPT found a wrongly rounded number in PROVEN_DIGITS.md, suggested the route through longer count words, reviewed an outline of this proof, and contributed the identity in part 4. The review, the independent chain and the shorter ending of part 5 are by another Claude session. Proof and review come from the same family of models and may share a blind spot.

## Reproducing

`LADDER_DIR` is a scratch folder, as for the [ladder](LADDER.md#reproducing). The results are stored in [data/one-state/](data/one-state/).

| Command | What it does | Time |
|---|---|---|
| `python3 one_state.py` | Parts 4 and 5 from the stored tables, both endings | 5 s |
| `python3 one_state.py 1.08` | The same with every number 8% worse | 5 s |
| `python3 ladder_laws.py 12` | The stored state | seconds |
| `python3 one_state_tables.py 4 5 6` and `7` | Parts 2 and 3 for these K; `one_state.py 1 $LADDER_DIR` then uses the rebuilt tables | 2 min and 1 min |
| `python3 one_state_tables.py 8` and `9` | The same | 13 min on two cores; 3 and 14 min on 16 cores. For K = 9 allow 12 GB; the rebuild below used 6.4 GB at its peak |
| `python3 one_state_start.py` | Part 1 | 1 min |
| `python3 one_state_links.py compare 5 7 9` | The links, checked again | seconds |
| `python3 one_state_links.py insertions` | The chances of insertions (needs the 14-place state) | 1 min |
| `sh one-state-independent/run_chain.sh FOLDER` | The independent chain | 50 min on two cores, 5 GB |

CI runs the closing step, K = 4, 5, 6 and the links for short words (`slipped-digits-one-state`). As a slow check it runs K = 7 and part 1 (`slipped-digits-one-state-more`). K = 8 and 9 and the independent chain (`slipped-digits-one-state-independent`) are run by hand.

**The table for K = 9, rebuilt.** On 25 December 2026 Claude (Opus 5.6) ran `one_state_tables.py 9` again on Parker Grootenhuis's computer. It took 836 s. `one_state_tables.py compare 9` reports that the tables agree with the stored ones; the largest difference is 3.3·10⁻⁶, relative, or in units of 10⁻⁴ for smaller entries. The decisive number nn, below 0.369, came out the same. This is the same program run twice, not an independent check.

[The review](ONE_STATE_REVIEW.md) · [The first digits, proved](PROVEN_DIGITS.md) · [The ladder](LADDER.md) · [Trapped range](TRAPPED.md) · [The limit rule](SLIP_LIMIT.md) · [Slipped look-and-say](README.md)
