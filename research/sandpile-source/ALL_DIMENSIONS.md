# The endless source in every dimension d ≥ 2

**Status: draft proof, not independently reviewed.** The extension was proposed by ChatGPT in [issue 57](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/issues/57); Claude audited it, completed the lower comparison and tested it in three dimensions. The [two-dimensional draft](LIMIT_PROOF.md) stands on its own. This page repeats its plan, gives in full what changes, and refers to it for what does not.

## Statement

Sand on `Z^d`. The origin topples at every step. Every other site starts empty, topples when it holds at least `2d` grains, and gives one to each of its `2d` neighbours. `u_t(x)` counts the topples at `x` in the first `t` steps. `V_M` counts those of the classic pile: `M` grains dropped on the origin and left to settle. Put `T(M) = V_M(0)` and `R = M^{1/d}`.

**[Theorem, draft proof]** Let `d ≥ 2`. As `M → ∞`, both `R⁻² V_M(⌊Rx⌋)` and `R⁻² u_{T(M)}(⌊Rx⌋)` converge to the same function `V_d(x)`, locally uniformly for `x ≠ 0`. Let `r̄ = sup{ |x|_∞ : V_d(x) > 0 }`, and let `a_d(n)` be the first step at which sand reaches sup-norm distance `n`. Then

    a₂(n) ~ n² ln n / (2π r̄²),        a_d(n) ~ G_d(0) n^d / (2d r̄^d)   for d ≥ 3.

`G_d(0)` is the expected number of visits to its starting point by a simple random walk on `Z^d`, counting the start. For `d = 3` it is 1.5164….

Convergence of the classic pile itself is due to Pegden and Smart. What is new here is the endless source.

**Why not d = 1?** The argument needs `R²/T(M) → 0`: a site at a fixed fraction of the reach topples about `R²` times in about `T(M)` steps, so it topples ever more rarely, and small patches have time to settle. For `d = 2` the ratio is of order `1/ln M`, and for `d ≥ 3` of order `R^{2−d}`. For `d = 1` it stays constant, and there [the running pile never catches up](ONE_DIMENSION.md).

## What is used

- **(P1)** Levine–Peres, *Strong spherical asymptotics* ([arXiv:0704.0688](https://arxiv.org/abs/0704.0688)), Theorem 4.1: for every `d`, the classic pile of `M` grains stays in a ball of radius `cR`.
- **(P2)** Two facts of analysis, as stated in Pegden–Smart, *Convergence of the Abelian sandpile* ([arXiv:1105.0111](https://arxiv.org/abs/1105.0111)). *Proposition 2.4:* a continuous function with bounded weak Laplacian is twice differentiable almost everywhere. *Proposition 2.5:* if such a function on a ball is somewhere larger than its supremum on the boundary, then, at a set of points of positive measure, it exceeds that supremum, is twice differentiable, and has a negative definite Hessian.
- **(P3)** Standard estimates: `G_d(x) = c_d |x|^{2−d} + O(|x|^{1−d})` for `d ≥ 3`, with differences between neighbours `O(|x|^{1−d})`. For `d = 2`, the potential kernel as in the 2D draft.

The planar description of the limit by Apollonian packings is **not** used, for any `d`. Step 5 replaces it by an argument taken from Pegden and Smart's proof of uniqueness (their Theorem 4.2). For `d = 2` this gives a second route through Step 5 of the 2D draft, with fewer inputs.

The papers were consulted through automated summaries, not read line by line.

## Step 1. Comparison

Unchanged, with 4 replaced by `2d` and 3 by `2d − 1`. Heights off the origin stay in `0, …, 4d − 1`. The stopped pile settles to a count `v_t`, the least whole-number function `f ≥ 0` with `f(0) ≥ t` and `Δf ≤ 2d − 1` off 0. So `u_t ≤ v_t`, `V_M = v_{T(M)}`, and `2d·T(M) ≥ M − (2d−1)`. For general `t`, take `T(M) ≤ t < T(M+1)`; then `u_{T(M)} ≤ u_t ≤ v_t ≤ V_{M+1}`.

## Step 2. The clock, for d ≥ 3

`−ΔG_d = 2d·δ₀`. Let `s_t` be the heights off the origin and `m_t` their sum. All counts vanish outside a ball of radius `cR`, so

    2d·u_t(x) = m_t G_d(x) − Σ_{y≠0} s_t(y) G_d(x−y).                            (1)

At `x = 0` the sum is at most `(4d−1) Σ_{0<|y|≤cR} G_d(y) = O(R²)`. So `2d·t = m_t G_d(0) + O(R²)`, and likewise for the classic pile, whose mass off the origin is `M + O(1)`:

    T(M) = G_d(0) M/(2d) + O(R²),      m_t = τM + O(R²) at t = ⌊τT(M)⌋, 0 < τ ≤ 1.    (2)

Since `R²/M = R^{2−d} → 0`, `T(M+1)/T(M) → 1`. (For `d = 2` see the 2D draft.)

## Step 3. Compactness

Let `Φ` be the fundamental solution, `−ΔΦ = δ₀` on `R^d`. Scale space by `R`, counts by `R²` and time by `T(M)`: `U_M(x,τ) = R⁻² u_{⌊τT(M)⌋}(Rx)`. By (1) and (2),

    U_M(·,τ) = W_M(·,τ) + τΦ + o(1)   locally uniformly off 0,     W_M = −(2d R²)⁻¹ Σ_y s_t(y) G_d(R·−y).

The heights are bounded, `Σ_{|y|≤cR} |y|^{2−d} = O(R²)` and `Σ_{|y|≤cR} |y|^{1−d} = O(R)`. So the `W_M` are bounded, and their differences between neighbouring sites are `O(1/R)`: they are Lipschitz, uniformly in `M` and `τ`, **also near 0**. The discrete Laplacian of the unscaled regular part is `s_t`, with value 0 at the origin. So every limit `W` of the `W_M` is Lipschitz with weak Laplacian between 0 and `4d − 1` on all of `R^d`, including at 0. The same holds for `V_M`, with bound `2d − 1`.

Pass to a subsequence along which `U_M(·,τ) → U(·,τ)` for all rational `τ`, and `R⁻²V_M(R·) → V`. Let `U⁻ = lim_{τ↑1} U(·,τ)`. Then

    U⁻ = W_a + Φ,     V = W_c + Φ,

with `W_a`, `W_c` as above. The same singular part `Φ` appears in both, because by (2) both masses are `M(1 + o(1))`. (For `d = 2` the masses agree up to `O(M/ln M)`, which leaves a bounded constant in the regular parts.)

## Step 4. The running pile's limit passes every small test

Let `Γ_d` be the set of symmetric matrices `A` for which some `h: Z^d → Z` has `Δh ≤ 2d − 1` and `h(y) ≥ ½ y·Ay` at every `y`. If `A ∈ Γ_d` and `B ≤ A`, then `B ∈ Γ_d`.

**Patches settle.** A disc of radius `K` with heights at most `4d − 1`, in which only its own sites topple, settles within

    J(K) ≤ (4d−1) |B_K| (K+1)² / (2d) = O(K^{d+2})   steps.

The proof is that of Lemma 3 in the 2D draft: the weight `(K+1)² − |y|²` has Laplacian `−2d`, so each topple costs at least `2d`.

**Proposition.** If a smooth `φ` touches `U⁻` from below at a point `x₀ ≠ 0`, then `D²φ(x₀)` is in the closure of `Γ_d`.

*Proof.* As for the Proposition in the 2D draft. Tilting the test function slightly in time puts the discrete minimum at a site `x_M` and a time `t_M` strictly inside a small space-time box, using only that `U_M` is nondecreasing in `τ`. Go back `J(K)` steps, and let only the patch of radius `K` around `x_M` topple until it settles. The result `g` lies below `u_{t_M}`, has `Δg ≤ 2d−1` in the patch, and exceeds the quadratic part of `φ` up to two errors:

- Taylor's formula: `O(R² (K/R)³) = O(K³/R)`;
- the tilt: `O(R² J(K)/T(M)) = O(K^{d+2} R²/T(M))`.

With `K = ⌊ln M⌋` for `d ≥ 3`, and `K = ⌊(ln M)^{1/5}⌋` for `d = 2`, both tend to 0, and `J(K)/T(M) → 0`. Subtracting a whole-number linear function and passing to the limit gives `h: Z^d → Z` with `Δh ≤ 2d−1` and `h(y) ≥ q·y + ½ y·Ay` for all `y`, where `q ∈ [0,1]^d`. For `ε > 0`, `h` plus a large constant is at least `½ y·(A−εI)y`, so `A − εI ∈ Γ_d`. ∎

## Step 5. The lower comparison

**Claim.** `V ≤ U⁻`.

*Proof.* Suppose not. Let `g = V − U⁻ = W_c − W_a`. The singular parts cancel, so `g` is continuous on **all** of `R^d`, with bounded weak Laplacian. It is positive somewhere and vanishes outside a large ball.

**1. A good point.** By (P2) there is a set of positive measure where `g > 0`, both `W_a` and `W_c` are twice differentiable, and `D²g` is negative definite. Choose such a point `a ≠ 0`. For some `ε > 0`,

    D²V(a) ≤ A − 2εI,    where A = D²U⁻(a),    and V(a) > U⁻(a) ≥ 0.

**2. A witness.** For each `η > 0` the second-order expansion of `U⁻` at `a`, with `A` replaced by `A − ηI`, touches `U⁻` from below at `a`. By Step 4, `A` is in the closure of `Γ_d`. That closure contains matrices of `Γ_d` arbitrarily near `A`, and one of them is at least `A − εI`; so `A − εI ∈ Γ_d`. Let `h` be its witness: `Δh ≤ 2d−1` and `h(y) ≥ ½ y·(A−εI)y` for all `y`.

**3. A competitor.** Work on the lattice with a small `ρ > 0` and `κ > 0`, to be chosen in that order. Let `a_M = ⌊Ra⌋` and, for `|y| ≤ ρR`,

    H(a_M + y) = h(y) + ⌊R·DV(a)⌋·y + V_M(a_M) − ⌈κR²⌉.

This is a whole number, and `ΔH ≤ 2d − 1`. By uniform convergence near `a` and the expansion of `V` there,

    V_M(a_M + y) ≤ V_M(a_M) + R·DV(a)·y + ½ y·(A−2εI)y + o(ρ²)R² + o_M(R²).

- *On the rim*, `ρR − 1 ≤ |y| ≤ ρR`: `H − V_M ≥ ½ερ²R² − κR² − o(ρ²)R² − o_M(R²) − O(ρR)`. Take `ρ` small enough that `o(ρ²) ≤ ερ²/8`, then `κ = ερ²/8`. For large `M` this is positive.
- *At the centre*, `H(a_M) = V_M(a_M) + h(0) − ⌈κR²⌉ < V_M(a_M)` for large `M`, as `h(0)` is a fixed number.
- *Positivity.* `H ≥ R²(V(a) − κ − O(ρ)) − O(R)`, which is positive if `ρ` was also small compared with `V(a) > 0`. The ball does not contain 0 if `ρ < |a|/2`.

**4. Contradiction.** Let `f = min(V_M, H)` in the ball and `f = V_M` outside. The minimum of two functions with `Δ ≤ 2d−1` has the same property. Near the rim `f = V_M`, so nothing goes wrong there. So `f ≥ 0` is a whole-number function with `f(0) = T(M)` and `Δf ≤ 2d−1` off 0. But `f(a_M) < V_M(a_M)`, and `V_M` is the least such function (Step 1). ∎

**Convergence.** `U_M(·,1) ≥ U_M(·,τ)` for `τ < 1`, so the claim gives `liminf U_M(·,1) ≥ U⁻ ≥ V`. Step 1 gives `u_{T(M)} ≤ V_M`, so `limsup U_M(·,1) ≤ V`. Hence `U_M(·,1) → V` along the subsequence.

**The limit is unique.** `V` itself satisfies the Proposition, with the same proof and no patches to settle, since `ΔV_M ≤ 2d−1` already. So if `V` and `V′` are limits along two subsequences, the claim applies to `V` with `V′` in place of `U⁻`, and vice versa, and `V = V′`. (This is Pegden and Smart's theorem and essentially their proof.) So the whole sequence converges. ∎

## Step 6. The reach

The lemmas of the 2D draft carry over with these changes.

- **Grains on toppled sets.** A finite set `F` of toppled sites and its neighbours hold at least `d|F|` grains, since at least `d|F|` edges meet `F`.
- **Random walk**, from the centre of `B_ρ` until it leaves, for `d ≥ 3`. The chance to leave at a given site is `O(ρ^{1−d})`: near the boundary the expected number of visits is `O(ρ^{1−d})`, a difference of values of `G_d`. The expected number of visits to a site within `ρ/2` of the centre is at least `c₀ρ^{2−d}`: this holds at distance about `ρ/2`, by the asymptotics of `G_d`, and further in by the minimum principle.
- **Doubling.** Suppose `V_M(z) = h ≥ 1` and `V_M < 2h` within `ρ + 1` of `z`. Averaging over spheres of radius `r ≤ σ` with weights `r^{d−1}`, at least `cρ^d` sites near `z` have toppled, so at least `cρ^d` grains lie there. Each raises the mean of `V_M` over the exit points by at least `cρ^{2−d}`, together `cρ²`. So `ρ ≤ C√h`, as in two dimensions.
- So there are no thin arms: if `V_M(z) ≥ 1` and `1 ≤ r ≤ |z|/2`, then `V_M ≥ cr²` somewhere within `r` of `z`. Hence the classic pile reaches `(r̄ + o(1))R` in sup norm.

Bracketing the clock as in Step 7 of the 2D draft, `a_d(n) ~ T(M)` with `M ~ n^d/r̄^d`, and (2) gives the theorem. ∎

## Corollary: what one site still owes

Stop the source at time `t`, with `T(M) ≤ t < T(M+1)`. Then, over all sites, including those next to the source,

    R⁻² max_x (v_t(x) − u_t(x)) → 0.

*Proof.* As in the 2D draft, for `D = v_t − u_t`: `D(0) = 0`, and `ΔD ≥ −(4d−1)` off 0, so `D + (4d−1)|x|²/(2d)` is subharmonic off 0. The maximum principle on a ball of radius `εR` without the origin bounds `D` there by its maximum on the rim, which is `o(R²)`, plus `(4d−1)(εR+1)²/(2d)`. Then let `ε → 0`. ∎

For `d ≥ 3` the counts near the source are of order `R^d`, far larger than this bound.

## Test in three dimensions

[code/three_dimensions.cpp](code/three_dimensions.cpp) runs the pile on `Z³` and stops it at various distances. Output: [data/three_dimensions.txt](data/three_dimensions.txt).

| n | a₃(n) | Grains M | T/M (limit 0.2527) | a₃(n)/n³ | Most topples owed | the same / M^{2/3} |
|---|---|---|---|---|---|---|
| 10 | 3,114 | 12,948 | 0.2405 | 3.114 | 1 | 0.0018 |
| 20 | 27,181 | 110,142 | 0.2468 | 3.398 | 1 | 0.0004 |
| 40 | 230,408 | 922,350 | 0.2498 | 3.600 | 8 | 0.0008 |
| 60 | 790,650 | 3,152,646 | 0.2508 | 3.660 | 14 | 0.0007 |
| 70 | 1,263,779 | 5,033,628 | 0.2511 | 3.684 | 4 | 0.0001 |

- `T/M` approaches `G₃(0)/6`, as (2) says.
- `a₃(n)/n³` is still rising. The predicted constant `G₃(0)/(6 r̄³)` is estimated by `G₃(0)M/(6n³)`, which was 3.709 at `n = 70` [Empirical].
- The running pile is almost settled at all times: at every stop it had reached exactly as far as it would after settling, and no site owed more than 14 topples. Whether that number stays bounded is open.
- The inequality behind the corollary, the height limit 11, `u ≤ v`, and the count of `d|F|` grains held in every case.

These are finite tests at small sizes. They support the theorem and do not prove it.

## Proved, conditional, open

| Statement | Status |
|---|---|
| Steps 1 to 6 and the corollary, for each `d ≥ 2` | draft proof, given (P1) to (P3) |
| Value of `r̄` and of the constants | open for every `d` |
| Any rate of convergence | open |
| How the constants depend on `d`, or a statement uniform in `d` | not considered |

One search for earlier work on a source that never stops, in three or more dimensions, found none. It was not exhaustive, and no priority is claimed.

[Back to the sandpile page](README.md) · [One dimension](ONE_DIMENSION.md) · [Two dimensions](LIMIT_PROOF.md)
