# What kind of number is the large-slip constant?

Very large slips seem to share one growth constant, λ ≈ 1.26541030380713, described by [the limit rule](SLIP_LIMIT.md). Is it algebraic, that is, a root of a polynomial with whole-number coefficients, as Conway's constant is? Or transcendental, like π?

**This is open.** Nothing here proves either. This page collects what is known.

| Claim | Status | Who |
|---|---|---|
| No finite machine produces the digit patterns of the limit rule | **Theorem, draft proof** ([its own page](INFINITE_RANK.md)) | Proof by ChatGPT, checked by Claude |
| λ and the share s of 3s among the counts lie on one explicit curve, so either both are algebraic or neither is | **Theorem, draft proof** | Claude |
| The shares of the count pairs 11 and 22 are fixed by λ and s, with no symmetry assumed | **Theorem, draft proof** | Claude for the first form; simplified and freed of an assumption by ChatGPT |
| Tracking one count gives degree 12, tracking two gives degree 28 | **Finite**, computer algebra | Claude (the limit model is ChatGPT's) |
| Tracking three: no polynomial found up to degree 160 | **Numerical** | Claude |
| λ solves no equation with coefficients −1, 0 and 1 and at most 25 terms ([why these matter](FIXED_STEPS.md#when-do-two-ancestors-meet)) | **Numerical**; up to 11 terms with the proved digits | Claude, asked by Parker Grootenhuis |
| λ is transcendental | A guess, no proof | |

The question whether λ is algebraic was asked by Parker Grootenhuis, who also pointed out that the growing degrees call for either a collapse or a new idea. None of this has been reviewed by a person.

## One equation short

Write p₁, p₂, p₃ for the shares of 1, 2, 3 among the counts of a steady state, q₁, q₂, q₃ for those among the digits, and s = p₃.

**[Theorem, draft proof]** At every steady state

    λ³(λ − 1)² + 8λ²s³ + 20λ²s² + 8λ²s − 24λs² − 24λs + 16s = 0.

So λ is algebraic exactly if s is, and then all six shares are algebraic.

*Proof.* Three facts hold exactly.

1. p₁ + p₂ + p₃ = 1.
2. The mean count is p₁ + 2p₂ + 3p₃ = 2/λ, because each old run contributes two symbols and gives λ new runs on average.
3. A new digit i is an old digit i, or a count i inserted between the two other digits. A pair of neighbouring digits misses i with probability 1 − 2qᵢ, as every digit has two neighbours and no two equal digits touch. So λqᵢ = qᵢ + pᵢ(1 − 2qᵢ), that is, qᵢ = pᵢ/(λ − 1 + 2pᵢ).

By 1 and 2, p₂ = 2/λ − 1 − 2s and p₁ = 2 − 2/λ + s. Put this into 3 and use q₁ + q₂ + q₃ = 1. Clearing denominators gives the equation. As a polynomial in λ it has leading coefficient 1, and as a polynomial in s it has leading coefficient 8λ², which is not 0. So an algebraic value of either makes the other algebraic, and the shares are rational expressions in both. ∎

A second equation between λ and s, with whole-number coefficients and not a multiple of this one, would prove that λ is algebraic.

### Pairs of neighbours give nothing new

Let cₐᵦ be the share of the pair ab among neighbouring counts, and dₐᵦ among neighbouring digits.

**[Theorem, draft proof]** At every steady state dₐᵦ = d_ba, c₃₃ = 0, and

    c₂₂ = (λ − 1)(c₁₁ − 1) + 2λs,
    c₁₁ = (λs(1 − 2q₂) + (λ − 1)q₂) / (q₁ + (λ − 1)q₂).

So c₁₁ and c₂₂ are fixed by λ and s, and pairs do not supply the missing equation. The simple form of these equations, and the proof that no mirror symmetry has to be assumed, are ChatGPT's ([issue 76](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/issues/76)). An earlier version of this page had them in a longer form and assumed the symmetry.

*Digit pairs are symmetric.* On three symbols, stationarity makes the differences d₁₂ − d₂₁, d₂₃ − d₃₂ and d₃₁ − d₁₃ equal; call them J. Let a, b, t be the three symbols. A new pair ab is an old pair ab without an insertion, or comes from inserting b into at, or a into tb. So the new pair has share d′ₐᵦ with

    λd′ₐᵦ = (1 − p_t)dₐᵦ + p_b d_at + p_a d_tb.

Subtract the same equation for ba. The differences on the right are J, −J and −J if ab is one of 12, 23, 31. So λJ′ = (1 − p_t − p_b − p_a)J = 0. This even holds after one step from any state, steady or not. Hence dₐᵦ = d_ba = (1 − 2q_t)/2.

*Counts of 3.* A new count is 3 exactly if both counts beside an old digit equal it. So λs = q₁c₁₁ + q₂c₂₂ + q₃c₃₃. Two old digits next to each other cannot both have count 3, since the count between them matches only one, and an inserted count has length 1. So c₃₃ = 0.

*Pairs 11.* Old digits that stay neighbours never both have count 1, since the count between them matches one of them. So a pair 11 is an inserted count t and an old digit beside it that matches nothing. Between old digits a and b the two sides give (p_t − cₐₜ) + (p_t − c_tb). Add this for ab and ba, with equal weights (1 − 2q_t)/2. The row and column sums of c are p_t, so

    λc₁₁ = sum over t of (1 − 2q_t)(p_t + c_tt).

The part with p_t is the share of insertions, λ − 1. The part with c_tt is c₁₁ + c₂₂ − 2λs by the equation for counts of 3. This gives the first formula, and putting it into λs = q₁c₁₁ + q₂c₂₂ gives the second. Its denominator is positive. ∎

The equation for c₂₂ taken directly is the first that needs three counts in a row, and there the chain goes on: words of length n need words of length n + 1.

## Tracking a few neighbours

If the chain is cut by the Markov rule after k neighbouring counts, the system becomes finite and its growth λₖ is algebraic. If a hidden collapse made λ algebraic, one might expect the degrees of λₖ to stay small.

| k | λₖ | Degree | Leading coefficient | Largest coefficient |
|---|---|---|---|---|
| 1 | 1.26748512376… | 12 | 18 | 5 digits |
| 2 | 1.26550831602… | 28 | 162 | 8 digits |
| 3 | 1.26539737113… | none found up to 160 | | |

- *k = 1* is the [shuffled constant](LARGE_SLIPS.md#the-shuffled-constant-is-an-exact-number-but-not-one-of-ours), found again here by another route.
- *k = 2* comes from exact elimination with the curve above. Independently, a lattice search on 600 digits of λ₂ finds the same degree. The polynomial is in [data/limit_model_degree_28.txt](data/limit_model_degree_28.txt).
- *k = 3.* A lattice search on up to 7,000 digits of λ₃ found nothing for degrees up to 80, 110 and 160. At degree 160 it would have found any polynomial with coefficients below about 40 digits. So the degree is above 160, or the coefficients are very large for it.

This speaks against a collapse, but it is not a proof. Numbers of high degree can converge to a simple number.

## Why the usual route to transcendence fails here

A number can be shown to be transcendental if algebraic numbers come close to it much faster than their own size allows. The size combines the degree with the number of digits in the coefficients. The λₖ do come close quickly, to about 0.002, 0.0001 and 0.00001 for k = 1, 2, 3. But their size grows far faster than that, and already for k = 2 the bound is nowhere near met. Other finite versions of the rule might do better. None is known.

## Reproducing

[code/limit_curve.py](code/limit_curve.py):

| Command | What it does | Time |
|---|---|---|
| `python3 limit_curve.py check` | The curve, the exact equations at the computed steady state, the pair equations from 60 lopsided starts, degrees 12 and 28; run by CI as `slipped-digits-limit-curve` | 2 s |
| `python3 limit_curve.py eliminate` | The degree-28 polynomial by exact elimination (needs cypari) | seconds |
| `python3 limit_curve.py search 2 600 20 28` | The lattice search for k = 2 (needs python-flint) | seconds |
| `python3 limit_curve.py search 3 7000 160` | The largest search for k = 3 (needs python-flint) | 20 min |

[The limit rule](SLIP_LIMIT.md) · [No finite description](INFINITE_RANK.md) · [Slipped look-and-say](README.md)
