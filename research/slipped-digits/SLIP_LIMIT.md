# The limit rule for very large slips

[Slipped look-and-say](README.md) with a very large slip S all seem to grow by about 1.26541 per step ([measurements and model](LARGE_SLIPS.md)). Is there one constant behind this, and what kind of number is it? This page takes the limit first, studies the rule that is left, and keeps apart what is proved and what is not.

The numerical value of the steady growth is

**1.26541030380713**

| Claim | Status |
|---|---|
| The limit rule has a steady state, and its growth is above 1 | **Theorem, draft proof** |
| A piece of range k affects only ranges k − 1 and up (counts) or k and up (digits) | **Theorem, draft proof** |
| The 15 digits above | **Numerical**, no guaranteed error bound |
| Nearby states come 0.5145 times closer per step | **Numerical** |
| Every steady state grows by a factor between 1.2644 and 1.2662 | **Theorem, draft proof**, computer-assisted, [on its own page](TRAPPED.md) |
| No second steady state is close to the computed one | **Theorem, draft proof**, computer-assisted, [on its own page](LADDER.md) |
| A true steady state lies next to the computed one, with growth 1.2654103 ± 0.0000006 | **Theorem, draft proof**, computer-assisted, [on its own page](PROVEN_DIGITS.md) |
| There is exactly one steady state | **Theorem, draft proof**, computer-assisted, [on its own page](ONE_STATE.md) |
| The growth of slip S tends to this number as S → ∞ | **Conjecture**, measured to about 5 decimals |
| No finite machine produces the digit patterns of the limit rule | **Theorem, draft proof** by ChatGPT, [on its own page](INFINITE_RANK.md) |
| Is the number algebraic? | **Open**, see [what is known](WHAT_KIND_OF_NUMBER.md) |

Written by Claude and not independently reviewed, except that the theorem on finite machines and its proof are ChatGPT's. The model behind the limit rule was proposed by ChatGPT in [issue 59](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/issues/59). A [first search](README.md#earlier-work) found no earlier work on this rule, and no priority is claimed.

## 1. The rule

A **state** is a pair of laws: one for an endless row of counts, one for an endless row of digits. All symbols are 1, 2 or 3, neighbouring digits differ, and both laws are stationary, that is, they look the same from every place. Counts and digits are independent of each other. This is where S = ∞ enters: the counts beside a digit come from infinitely far away.

One step draws counts c and digits v, writes … c₁ v₁ c₂ v₂ c₃ v₃ …, and reads off the runs. The run lengths are the new counts, the run digits the new digits, both seen from a run chosen uniformly. In detail, v(i) sits in a run of length 1 + [c(i) = v(i)] + [c(i+1) = v(i)], and c(i+1) is a run of its own, **inserted** between v(i) and v(i+1), exactly if it differs from both. The laws of the new counts and of the new digits, each taken alone, form the new state. The number of runs grows by the factor

    growth = 1 + P(a count is inserted),   between 1 and 2.

That real slips follow it for large S is the heuristic of [LARGE_SLIPS.md](LARGE_SLIPS.md).

## 2. A steady state exists

**[Theorem, draft proof]** The rule has a steady state, and every steady state has growth above 1.

*Existence.* With the usual weak topology the states form a compact convex set: a product of two sets of stationary laws. The probability that k new runs in a row read as given is a sum over the two kinds of starting run, an old digit or an inserted count. Each term depends on a bounded number of counts and digits, so the sum is a finite sum of products of window probabilities. It is divided by the growth, which is at least 1. So the step is continuous. It leads from states to states: the new laws are stationary because all runs are counted equally, new neighbouring digits differ, and no run is longer than 3. By the Schauder–Tychonoff theorem a continuous map of a compact convex set into itself has a fixed point.

*Growth above 1.* Each old run contributes two symbols, so the mean of the new counts is 2/growth. Suppose a steady state has growth 1. Then the mean count is 2 and nothing is ever inserted. Call w a *gap* if two neighbouring digits are the two symbols other than w with positive probability. No gap can occur as a count. Not all three symbols are gaps, as some count must occur.

- *Two gaps.* All counts equal the third symbol, which must be 2 because of the mean. Then the new counts are 1 + 2[v(i) = 2]. They are 1 or 3 and not constantly 2, a contradiction.
- *One gap w.* The digits alternate between the other two symbols a and b, and the counts are a or b. If w = 1 or 3, then 2 is one of a and b and the other lies on one side of it, so mean 2 forces all counts to be 2. Then the new counts are 1 + 2[v(i) = 2] again, a contradiction. If w = 2, the counts are 1 or 3 and never 2. A new count is 2 exactly if one of c(i), c(i+1) equals v(i) and the other does not, that is, if c(i) ≠ c(i+1). So neighbouring counts are always equal. But with constant counts x the new counts are 1 + 2[v(i) = x], which alternate between 1 and 3 as the digits do, a contradiction. ∎

The theorem does not say that the steady state is unique. So the constant is not yet well defined by it.

## 3. The number

The program follows windows of K counts and K digits and extends them by one count with the Markov rule when needed.

| K | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|
| Growth | 1.26539737 | 1.26540960 | 1.26541030143 | 1.26541030371 | 1.265410303807474 | 1.265410303807134 | 1.265410303807133 |

At the steady state the shares of 1, 2, 3 are 0.542, 0.335, 0.123 among the counts and 0.402, 0.358, 0.240 among the digits.

**Algebraic or not?** For each K the growth solves a finite system of polynomial equations, but nothing follows for the limit K → ∞. An integer-relation search with these digits found no polynomial of degree 2 with coefficients up to 10,000, of degree 4 up to 199, or of degree 8 up to 13. That excludes only simple candidates: a number like Conway's constant, of degree 71, could not be recognised this way. For S = 0 to 3 the constants are algebraic because a finite grammar exists. The limit rule has no finite grammar of this kind: [no finite machine gives its digit patterns](INFINITE_RANK.md). The growth and the share of 3s among the counts lie on one explicit curve, which leaves the question [one equation short](WHAT_KIND_OF_NUMBER.md).

## 4. Why differences die out

### Pieces by range

Compare two states. Split the difference of their laws by **range**: the piece of range 1 is the difference in single symbols; the piece of range k is what the words of length k add once everything that follows from shorter words is taken away. Such a piece has sum zero over its first symbol, and over its last. So it can be felt only where the first and the last symbol both matter.

**[Theorem, draft proof]** If two states agree on count words shorter than k and on all digits, their images agree on count words shorter than k − 1, and on digit words of length up to k if k ≥ 2. If they agree on digit words shorter than k and on all counts, their images agree on all words shorter than k.

*Proof.* Consider j new runs in a row.

- *Counts needed.* They involve at most j old digits next to each other. The run of v(i) needs c(i) and c(i+1), so at most j + 1 counts matter. For the new digits alone, only the counts between the old digits involved matter, at most j − 1; if j = 1 and the run is an inserted count, that one count.
- *Digits needed.* If the first run is an old digit, at most j digits matter. If it is an inserted count, the digit before it matters too; then at most j − 1 further old digits are among the runs. If the last run is an inserted count, the digit after it matters, and there is one old digit less among the runs. So j digits suffice, except for j = 1 and an inserted count, which needs the two digits around it. But there only the unordered pair matters, and its law follows from the single digits: the pair {a, b} has probability 1 − 2P(third symbol), since each digit has two neighbours. The growth depends on these pairs and on single counts only. ∎

So information about long words moves towards short words only through the counts, and only one place per step.

### Sizes [Numerical]

The derivative of the rule at the steady state, sorted by range. The long-run factor is the spectral radius of the link from a range to itself:

| Range | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Counts to themselves, factor per step | 0.238 | 0.160 | 0.176 | 0.084 | 0.111 | 0.070 |
| Digits to themselves, factor per step | 0.491 | 0 | 0.221 | 0.127 | 0.159 | 0.092 |
| Upper bound for the link from count range k + 1 back to k | 1.09 | 0.81 | 0.55 | 0.44 | 0.38 | 0.29 |

(A piece of k symbols is extended to a longer word symbol by symbol, each new one with its steady chance given the nearest k − 1. The row for counts depends on this choice, and the independent [review](ONE_STATE_REVIEW.md) reproduced only the row for digits from range 3 on. No proof uses this table.)

All ranges together give 0.5145 per step. A direct run of the rule from a random start approaches the steady state at the same rate. For K = 5, 40 random starts, some of them extreme, all reached the same state to within rounding.

## 5. What is missing

For **one well-defined constant**:

1. *Distant states.* Done since: [there is exactly one steady state](ONE_STATE.md) (draft proof). That every starting state moves towards it is not proved; random starts all do.
2. *More proved digits.* [A true steady state lies next to the computed one](PROVEN_DIGITS.md) (draft proof), and its growth is 1.26541 to five decimals. The later digits are numerical.
3. *Error bounds for this page.* The numbers in parts 3 and 4 use ordinary floating point.

For **the slips themselves**:

4. *From slip S to the limit rule.* For a fixed S, counts and digits could become dependent over many steps. Tests show almost no dependence from S ≈ 10 on ([table](LARGE_SLIPS.md#tests)), but there is no proof. This is the harder part. [One step would be enough](ONE_STEP.md): if a single step of slip S cannot tell its rows from independent ones, the growth tends to λ. That is the same problem in a form that one generation can test.

## Reproducing

[code/slip_limit.py](code/slip_limit.py), with numpy:

| Command | What it does | Time |
|---|---|---|
| `python3 slip_limit.py check` | Tests, including the rule against a random word of 800,000 symbols; run by CI as `slipped-digits-limit` | 1 s |
| `python3 slip_limit.py digits 9` | The last entry of the table in part 3 | 35 s |
| `python3 slip_limit.py starts 5 40` | 40 random starts | seconds |
| `python3 slip_limit.py blocks 7` | The table in part 4 | seconds |

[Very large slips](LARGE_SLIPS.md) · [Slipped look-and-say](README.md) · [Research index](../README.md)
