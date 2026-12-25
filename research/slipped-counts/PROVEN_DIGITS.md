# The first digits of the large-slip constant, proved

**Status: Theorem, draft proof, computer-assisted.** By Claude, not reviewed by a person. A [first search](README.md#earlier-work) found no earlier work on this rule.

[The limit rule](SLIP_LIMIT.md) describes very large slips. A steady state was computed before, with growth 1.26541030380713. But a computation that settles down is not a proof: it follows words up to some length and guesses the rest. Is there a true steady state where the computer sees one?

> **[Theorem, draft proof]** The limit rule has a steady state with growth **1.2654103 ± 0.0000006**. It lies in the box below, and it is the only steady state in the box.

So the constant is 1.26541 to five decimals. The other digits, 1.26541030380713, are still [Numerical].

**The box** is a distance from the computed state for each word length (the sum of all absolute differences):

| Word length | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|
| Counts | 0.0000056 | 0.000016 | 0.000046 | 0.00021 | 0.0018 | 0.017 |
| Digits | 0.0000021 | 0.0000051 | 0.000013 | 0.000049 | 0.00049 | 0.0041 |

**Correction.** The first version of this page gave 0.0000020 for words of 10 digits. That was rounded down, and the box as printed failed its own test. ChatGPT [found this](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/issues/82). The program now checks the printed numbers themselves.

At length 16 the same inequalities give 0.19 (counts) and 0.04 (digits). They are used in [Exactly one steady state](ONE_STATE.md), which shows that there is none outside the box either.

**What is not proved.** That the real slips 1, 2, 3, … approach this constant. This is still a conjecture.

## The idea

Write T for one step of the rule, including the division by the growth. Let X₀ be the computed state. It follows words of 15 letters, and T changes those shares by less than 2·10⁻¹². Longer words are filled in by a simple rule, so X₀ is not steady for them.

Mix the two: for a number θ between 0 and 1 look at the states with

    X = θ·T(X) + (1 − θ)·X₀.

For θ = 0 there is one, X₀ itself. For θ = 1 these are the steady states. **If no such X, for any θ, lies on the edge of the box, then T has a steady state inside the box.** As θ runs from 0 to 1, the solution has no way out.

*Proof.* The states form a compact convex set K, and T is continuous on it, since the growth is at least 1. Let Z be the set of all solutions in the closed box, for all θ. It is closed and does not meet the edge. So there is a continuous function m on K, with values from 0 to 1, that is 1 on Z and 0 outside the open box. The map X ↦ m(X)·T(X) + (1 − m(X))·X₀ sends K to itself. By Schauder's theorem it has a fixed point X. If X were outside the open box, then m(X) = 0 and X = X₀, which is inside. So X is inside, it solves the equation with θ = m(X), so it is in Z, so m(X) = 1 and X = T(X). ∎

What remains is an estimate: *every solution in the closed box is strictly inside it.*

## The estimate

It is the [ladder](LADDER.md) again. There, X and Y were two steady states. Here X is a solution for some θ and Y = X₀. Write aₙ and bₙ for the differences on words of n counts and n digits, and λ for the growth at X. Then

    λ(T(X) − T(X₀)) = B(δC, V) + B(C, δV) − δλ·T(X₀),    X − X₀ = θ(T(X) − T(X₀)) + θ(T(X₀) − X₀),

with C and V the averages of the two states. So the links between word lengths are the same as in the ladder, times θ ≤ 1. There are three differences.

**Short words.** Words of 9 letters were eliminated with (1 − A)⁻¹E. Now the operator is θ(1 − θA)⁻¹E, for unknown θ. With Sₖ = E + AE + … + AᵏE,

    θ(1 − θA)⁻¹E = Σₖ (1 − θ)θᵏ⁺¹ Sₖ    for θ < 1.

The weights are positive and add up to θ. So any norm of it, also after applying a further operator, is at most the largest value for the single Sₖ. These were computed for k = 0 to 16 and for the limit; the rest is bounded with the norms of the powers of A. The partial sums turn out to be hardly worse than the limit:

| Words of at most 9 letters feed into | 10 counts | 10 digits | 11 counts | 11 digits | 12 counts | 12 digits |
|---|---|---|---|---|---|---|
| Limit | 0.181 | 0.221 | 0.188 | 0.298 | 0.146 | 0.321 |
| Largest over all k | 0.188 | 0.221 | 0.190 | 0.298 | 0.146 | 0.321 |

(Lengths 10 and 11 are [balanced](LADDER.md#rungs-3-to-9-a-finite-linear-system), length 12 is not. Length 13 is bounded length by length.)

**The top.** The ladder went up forever. Here it stops at 16, because X₀ is not steady for longer words. At length 16, T changes X₀ by 0.0097 (counts) and 0.0008 (digits). Beyond that only the trivial a₁₇ ≤ 2 is used.

**The errors.** The box itself says how far the averages C, V can be from the stored numbers. This is added to every link, as in the ladder.

Together this is a system x ≤ Mx + k for the 14 unknowns a₁₀ … a₁₆, b₁₀ … b₁₆, with M ≥ 0 and k ≥ 0. [code/ladder_exist.py](code/ladder_exist.py) gives a vector w > 0 with Mw + k < w. Then x ≤ w: if t, the largest xᵢ/wᵢ, were above 1, then x ≤ t(Mw + k) < tw, which contradicts the choice of t. For the box above, w is smaller than the box in every entry from 10 to 15. A solution also stays within the *possible* words used for the links. Take for K only the states that use possible words. T maps them to such states, X₀ is one, and so are all mixtures.

**The computed state, made exact.** The stored shares of 15-letter words are rounded, so they are not exactly stationary: the shares of their first and of their last 14 letters differ by ε = 7·10⁻¹⁶ (counts) and 6·10⁻¹⁵ (digits) in total. Read the shares as a flow between 14-letter words. The excess ε/2 at some words is led to the words that lack it, along possible words. That takes at most 15 letters, because any possible 6 letters can be continued to any other possible 6 letters within 7 steps. So added shares of at most 7.5ε, and scaling the total back to 1, give an exactly stationary X₀ that uses possible words only and is within 15ε of the stored one. This changes T(X₀) − X₀ by at most 14 times as much, 210ε; the program allows 250ε.

**The growth.** It is 2 − 2Σ c(x)v(x), where c(x), v(x) are the shares of x among counts and digits. So it changes by at most 0.17·a₁ + 0.43·b₁, and a₁, b₁ are at most 0.21 and 0.12 times a₁₀. This gives 5·10⁻⁷.

## Why there is only one in the box

For two steady states in the box θ is 1, and the ladder applies as it stands, with the box as the allowed distance. The rung at 15 is 0.081 (counts) and 0.015 (digits), and by the induction in [All rungs from 16 on](LADDER.md#all-rungs-from-16-on), now started from 0.12 and 0.035, all later rungs are below 0.098. So the two states are equal. ∎

The distances allowed in LADDER.md are smaller than this box at 13 counts, so this is not a direct consequence of that page.

## More digits

Each further place that is tracked multiplies the work by about 4 and gives one to two more digits. No fast formula like those for π is known.

## Reproducing

`LADDER_DIR` is a scratch folder, as for the [ladder](LADDER.md#reproducing), with the 14-place state in it. The results are stored in [data/ladder/exist.json](data/ladder/exist.json).

| Command | What it does | Time, two cores |
|---|---|---|
| `python3 ladder_exist.py` | Everything on this page, from the stored results; run by CI as `slipped-counts-digits` | 1 s |
| `./steady_long 15 26 state14 state15` | The 15-place state | 45 min |
| `./steady_check 15 1 state15 /dev/null` ([code/steady_check.cpp](code/steady_check.cpp)) | How far it is from steady, with 80-bit sums | 1 min |
| `./steady_long 16 1 state15 /dev/null` | The change at length 16 | 2 min |
| `python3 ladder_sums.py near state15` | Distance between the 14- and the 15-place state | seconds |
| `python3 ladder_sums.py start 9`, then `onto 9 10 8`, `onto 9 11 1`, `onto 9 12 0` | The partial sums | 2 h, 5 GB, 16 GB on disk |

CI also runs the partial sums for a small case, and compares them with the older program of the ladder. The long runs are not in CI.

[Exactly one steady state](ONE_STATE.md) · [The ladder](LADDER.md) · [Trapped range](TRAPPED.md) · [The limit rule](SLIP_LIMIT.md) · [Slipped digits](README.md)
