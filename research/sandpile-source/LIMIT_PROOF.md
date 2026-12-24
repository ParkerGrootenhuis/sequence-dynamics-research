# The endless-source sandpile has the classic sandpile's limit

**Status: draft proof, not independently reviewed.** Written and tested by the same AI agent. It relies on two
published results, listed under "Inputs", which were consulted through summaries rather than read line by line.
Step 4 is the part most in need of a second reader. Revised after the review notes in
[issue 48](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/issues/48), which contributed the bound in Lemma 3
and pointed out where Steps 6 and 7 were too brief, and [issue 52](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/issues/52),
which contributed the corollary after Step 5 and pointed out gaps in Step 1.

## Statement

Square lattice, 4 neighbours, everything toppled in parallel. The origin is an endless source: it topples
at every step. Every other site starts empty and topples when it holds at least 4 grains. `a(n)` is the
first step at which sand reaches sup-norm distance `n` (OEIS A328506, up to the offset).

Let `V¹` be the scaling limit of the classic pile's topple counts (one grain of mass), and
`r̄ = sup{ |x|_∞ : V¹(x) > 0 }`.

**Theorem.** Let `u_t(x)` be the number of topples at `x` in the first `t` steps, and `T(M)` the number of topples at the
centre when `M` grains dropped on one square settle. As `M → ∞`,

    M⁻¹ u_{T(M)}(⌊√M x⌋) → V¹(x),    locally uniformly for x ≠ 0,

and

    a(n) ~ C n² ln n,     C = 1 / (2π r̄²),     1 ≤ C ≤ 3/2.

For any other time `t`, use the `M` with `T(M) ≤ t < T(M+1)` as the scale. Equivalently, let `n(N)` be the **greatest**
sup-norm distance reached when `N` grains dropped on one square settle. Then `C = lim N / (2π n(N)²)`.

## Inputs

- **(I1)** *The classic limit.* Put `Φ(x) = −(1/2π) ln|x|`.
  - *Convergence.* Pegden–Smart, *Convergence of the Abelian sandpile* (arXiv:1105.0111), Theorem 4.2: after the
    discrete fundamental solution is subtracted, the scaled topple counts converge **locally uniformly**, for the
    full sequence, to some `w ∈ C(R²)`. So the scaled counts converge locally uniformly off 0 to `V¹ = w + Φ`.
    The scaled *heights* converge only weak-*, that is, as local averages. This proof uses only the topple counts.
  - *Description.* Levine–Pegden–Smart, *Apollonian structure in the Abelian sandpile* (arXiv:1208.4839), (1.3):
    `w` is the least continuous function on R² with `w ≥ −Φ` and `D²(w+Φ) ∈ Γ̄`. By their Section 2.3 the last
    condition means: whenever a smooth `φ` touches `w+Φ` from below at `x`, `D²φ(x) ∈ Γ̄`.
  - *The set.* By their (1.1), `Γ` is the set of symmetric `A` for which some `g: Z² → Z` has `Δg ≤ 3` and
    `g(y) ≥ ½ yᵀAy` at **every** `y`, with no linear or error term. `Γ` is closed downward.
  - *At the origin* `Φ = +∞`, so no smooth function touches `w+Φ` from below there, and the condition is only a
    condition off 0. The paper does not say this in so many words.
- **(I2)** Levine–Peres, *Strong spherical asymptotics* (arXiv:0704.0688), Theorem 4.1 with no holes. The
  classic pile of `πr²` grains covers the ball of radius `r/√3 − c` and stays in the ball of radius
  `r/√(2−ε) + c`.

## Notation

`Δf(x) = Σ_{y~x} f(y) − 4f(x)`. `u_t(x)` is the number of topples at `x` in the first `t` steps, so
`u_t(0) = t`, and off the origin the height is `s_t = Δu_t`. Heights stay in `0..7`: a site with at most 7
grains either topples and keeps at most 3, or has at most 3, and then receives at most 4.

`v_t` is the count after the source is stopped at time `t` and everything else settles. `V_M` is the
classic pile's count for `M` grains, `T(M) = V_M(0)`. `a(x)` denotes the potential kernel where no `n` is
meant: `Δa = 4δ₀`, `a(x) = (2/π) ln|x| + κ + O(|x|⁻²)`.

## Step 1. Comparison

All counts below are functions `Z² → {0,1,2,…}`.

**Lemma 1.** Let `U ≤ U'` everywhere, and let both take one parallel step. Off the origin, `U` topples only at sites
with `ΔU ≥ 4` (perhaps not at all of them), and `U'` at least at all sites with `ΔU' ≥ 4`. At the origin, where topples
are forced and not decided by the height, assume that the order still holds after the step. Then `U ≤ U'` everywhere
after the step.

*Proof.* Let `x ≠ 0`. If `U(x) < U'(x)`, then `U(x) + 1 ≤ U'(x)`, since the counts are whole numbers, and one topple keeps
the order. If `U(x) = U'(x)` and `x` topples in `U`, then `ΔU'(x) ≥ ΔU(x) ≥ 4`, so `x` topples in `U'` too. ∎

**The stopped pile settles.** The classic pile's count `V_M` has finite support and `ΔV_M ≤ 3` off 0. Its final height at
the origin is `M − 4T(M) + Σ_{y~0} V_M(y) ≤ 3`, so `4T(M) ≥ M − 3`, and for each `t` there is an `M` with `T(M) ≥ t`. Apply
Lemma 1 with `U' = V_M`, which never topples off 0. At the origin the source pile's count is at most `t ≤ T(M)`, both while
the source runs and after it is stopped at time `t`. So the counts stay below `V_M` throughout. Every step before the
pile is settled adds at least one topple, so it settles after finitely many steps, and `v_t` exists.

**Least action.** `v_t` is the least function `f: Z² → {0,1,2,…}` with `f(0) ≥ t` and `Δf ≤ 3` off 0. It is one such `f`,
and Lemma 1 with `U' = f` shows that the counts leading to `v_t` stay below every other. In particular `v_t` is
nondecreasing in `t`.

So `u_t ≤ v_t`. Also, if from time `t'` we topple only inside a set `B` that omits the origin, the result
after `J` steps is at most `u_{t'+J}`.

**Lemma 2.** `V_M = v_{T(M)}`.

*Proof.* Write `T = T(M)`. `V_M` is one of the functions `f` for `t = T`, so `v_T ≤ V_M`, with equality at the origin. Then
the height left at the origin by `v_T`, `M − 4T + Σ_{y~0} v_T(y)`, is at most the one left by `V_M`, hence at most 3. So
`v_T` stabilises the classic pile everywhere, and `V_M ≤ v_T` by the least action principle for the classic pile. ∎

For general `t` choose `M` with `T(M) ≤ t < T(M+1)`. Then `u_{T(M)} ≤ u_t ≤ v_t ≤ V_{M+1}`. By Step 2
`T(M+1)/T(M) → 1`, so it is enough to treat `t = T(M)`.

## Step 2. The mass is fixed by the source count

By (I2) all these counts vanish outside a ball of radius `c√M`. Let `m_t = Σ_{x≠0} s_t(x)`. A finitely
supported function is recovered from its Laplacian through `a`, so

    u_t(x) = ¼ Σ_y s_t(y) a(x−y) − ¼ m_t a(x).                                  (1)

At `x = 0`, using `0 ≤ s_t ≤ 7` and `Σ_{|y| ≤ c√M} |ln(|y|/√M)| = O(M)`:

    t = (m_t/4π) ln M + O(M).

The same holds for `V_M` with mass `M + O(1)`, so `T(M) = (M/4π) ln M + O(M)`. Hence at `t = τT(M)` with
`τ ∈ (0,1]` fixed, `m_t = τM(1 + O(1/ln M))`.

## Step 3. Compactness

Put `U_M(x,τ) = M⁻¹ u_{⌊τT(M)⌋}(√M x)` (interpolated). By (1),
`U_M = W_M + (m_t/M)Φ + o(1)` off 0, where `W_M` is `(4M)⁻¹ Σ s_t(y) a(· − y)` minus a constant. Since
`|a(z+e) − a(z)| ≤ C/(1+|z|)` and `s_t ≤ 7`, the `W_M` are bounded and Lipschitz on compact sets, uniformly in
`M` and `τ`, *including near 0*. So along a subsequence, for all rational `τ`,

    U_M(·,τ) → U(·,τ) = W(·,τ) + τΦ,   W(·,τ) continuous on R², U ≥ 0.

`U` is nondecreasing in `τ`. For every `τ ∈ (0,1]` let `U(·,τ⁻)` be its limit from the left; it has the same
form, and the convergence is locally uniform off 0.

## Step 4. The main step: the limit is a supersolution

**Proposition.** For every `τ₀ ∈ (0,1]`, `D²U(·,τ₀⁻) ∈ Γ̄` off 0 in the viscosity sense.

*Proof.* Let `φ` be smooth and `U(·,τ₀⁻) − φ` have a local minimum at `x₀ ≠ 0`. Subtracting `ε|x−x₀|²` from
`φ`, and using that `Γ̄` is closed, we may take the minimum strict, with value 0. So on a small closed ball `B`
about `x₀`, not containing 0, the difference is at least `2η > 0` on `∂B`.

*Making room in time.* Take `0 < η' < η`. Choose rational `τ₁ < τ₂ < τ₀` with
`U(·,τ₁) ≥ U(·,τ₀⁻) − η'` on `B`. Let `k` be linear with `k(τ₁) = 0`, `k(τ₂) = 3η'`, and
`ψ(x,τ) = φ(x) + k(τ)`. Up to `o(1)`:

- at `(x₀,τ₂)`, `U_M − ψ ≤ −3η'`;
- at `τ = τ₁`, `U_M − ψ ≥ −η'` on `B`;
- on `∂B`, for `τ ∈ [τ₁,τ₂]`, monotonicity in `τ` gives `U_M − ψ ≥ 2η − η' − 3η' > −3η'`.

So for large `M` the minimum of `U_M − ψ` over `B × [τ₁,τ₂]` is at a lattice point `x_M` a fixed distance
inside `B`, at a time `t_M` whose `τ` exceeds `τ₁` by a fixed amount.

(The minimum is taken over lattice points and whole steps, so no interpolation is involved.)

**Lemma 3 (a patch settles quickly).** Let `B_K` be the lattice disc `|y| ≤ K`, with heights at most 7, and let
only sites of `B_K` topple, in parallel. Then it settles within

    J(K) ≤ (7/4) |B_K| (K+1)² = O(K⁴)   steps.

*Proof.* Let `P(s) = Σ_{y∈B_K} s(y) ((K+1)² − |y|²)`. The weight has discrete Laplacian exactly −4, and it is
nonnegative at every neighbour of `B_K`, since those have `|y| ≤ K+1`. A topple at `y ∈ B_K` changes `P` by −4 if all
four neighbours are counted, and by at most −4 when those outside `B_K` are left out. Topples in one step add up.
At the start `P ≤ 7 |B_K| (K+1)²`, and `P ≥ 0` always. So there are at most `P/4` topples, and each step before the
end has at least one. ∎

*One small patch.* Let `K = K_M = ⌊(ln M)^{1/5}⌋`, so `K → ∞` slowly, and `t' = t_M − J(K)`. For large `M` this is
still after `τ₁T(M)`, since `J(K)/T(M) → 0`. From `u_{t'}`, topple only in the disc of radius `K` about `x_M`, until it
settles at a function `g`. Then `u_{t'} ≤ g`, `Δg ≤ 3` in the disc, and Lemma 1 gives `g ≤ u_{t_M}`. Since
`(x_M,t_M)` is a minimum over space and time, for `|y| ≤ K+1`

    g(x_M+y) ≥ u_{t'}(x_M+y)
             ≥ u_{t_M}(x_M) + M[φ((x_M+y)/√M) − φ(x_M/√M)] − M J(K) k'/T(M)
             ≥ g(x_M) + p·y + ½ yᵀA_M y − o(1),                                  (2)

where `A_M = D²φ(x_M/√M)` (`x_M` is in lattice units) and `p` depends on `M`. The `o(1)` has two parts. Taylor's
formula for `φ` costs `O(K³/√M)`. **The time term costs `O(M K⁴/T(M)) = O(K⁴/ln M)`, which tends to 0 by the
choice of `K`.** This is the one place where the slow clock is used.

*Passing to the plane.* Put `h_M(y) = g(x_M+y) − g(x_M) − ⌊p⌋·y`, rounding `p` down in each coordinate. It is integer
valued, `h_M(0) = 0`, `Δh_M ≤ 3` for `|y| ≤ K`, and by (2)

    h_M(y) ≥ {p}·y + ½ yᵀA_M y − o(1),    {p} ∈ [0,1)².

At each fixed `y` these numbers are bounded below, uniformly in `M`. They are bounded above too, by induction on the
distance from 0: `Δh_M(y) ≤ 3` says that the four neighbours of `y` add up to at most `3 + 4h_M(y)`, and three of them
are bounded below. So along a subsequence `h_M(y)` is eventually constant for every `y`, `{p} → q`, and
`x_M/√M → x* ∈ B`. The limit `h: Z² → Z` satisfies, at **every** `y ∈ Z²`,

    Δh(y) ≤ 3    and    h(y) ≥ q·y + ½ yᵀAy,    A = D²φ(x*).

*Matching the definition of `Γ`.* That definition allows no linear term. Let `ε > 0`. For all `y`,
`q·y + ½ε|y|² ≥ −|q|²/(2ε) ≥ −1/ε`. So the integer function `h + ⌈1/ε⌉` is at least `½ yᵀ(A−εI)y` everywhere, and its
Laplacian is still at most 3. Hence `A − εI ∈ Γ` for every `ε > 0`, and `A ∈ Γ̄`. Shrinking `B` to `x₀` gives
`D²φ(x₀) ∈ Γ̄`. ∎

## Step 5. Identifying the limit

By scaling, (I1) for mass `τ` has least element `V^τ(x) = τV¹(x/√τ)`. By Steps 3 and 4, `U(·,τ⁻)` has the form
`W + τΦ` with `W` continuous, is nonnegative, and has `D² ∈ Γ̄` off 0. So `U(·,τ⁻) ≥ V^τ`. Letting `τ → 1`,
`liminf U_M(·,1) ≥ V¹`. On the other side `u_{T(M)} ≤ V_M`, so `limsup U_M(·,1) ≤ V¹`. Hence `U_M(·,1) → V¹`,
for the whole sequence, locally uniformly off 0. This is the first part of the Theorem. For general `t`, with
`T(M) ≤ t < T(M+1)`, both `u_t` and `v_t` lie between `u_{T(M)}` and `V_{M+1}`, so both have the same limit at scale `M`.

**Corollary (what one site still owes).** Stop the source at time `t` and let `D_t = v_t − u_t ≥ 0` be the topples still to
come. With `T(M) ≤ t < T(M+1)`,

    M⁻¹ max_{x ∈ Z²} D_t(x) → 0    as t → ∞.

The maximum is over **all** sites, however close to the source.

*Proof.* `D_t(0) = 0`. Off the origin `ΔD_t` is a final height minus a present height, so `ΔD_t ≥ −7`. Since `Δ|x|² = 4`, the
function `D_t + (7/4)|x|²` is subharmonic off 0. Let `ε > 0`, `R = ε√M`, and let `B_R` and `∂B_R` be as in Lemma 5 below. By the
maximum principle on `B_R` without the origin, where the value at the origin is 0,

    max_{B_R} D_t ≤ max_{∂B_R} D_t + (7/4)(R+1)².                                  (3)

Both counts vanish beyond `c√M` for some fixed `c`. On `ε ≤ |x|/√M ≤ c+1` both have the same uniform limit at scale `M`. So `D_t = o(M)`
outside `B_R`, including on `∂B_R`. By (3), `limsup M⁻¹ max D_t ≤ (7/4)ε²`, and `ε` was arbitrary. ∎

This controls the difference at the centre, where both counts are far larger, of order `M ln M`. It says little about how
*long* settling takes. Each step before the end has at least one topple, so the time is at most `Σ_x D_t(x) = o(M²)`, which
is far more than `t` itself.

## Step 6. No long tentacles

Convergence of the picture does not by itself give convergence of the classic pile's *reach*: thin arms
where the topple count is `o(M)` must be excluded.

**Lemma 4.** Let `A = {V_M ≥ 1}`, `F ⊂ A` finite. The final pile holds at least `2|F|` grains on `F` and its
neighbours.

*Proof.* Put the topples in an order. Each edge `{x,y}` meeting `F` has an endpoint that stopped first (or never
toppled). The other endpoint's last topple sends it a grain along that edge, which stays. Different edges
give different grains, and at least `4|F|/2` edges meet `F`. ∎

**Lemma 5 (two standard estimates).** Let `B_ρ = {y : |y| < ρ}`, let `∂B_ρ` be its outer neighbours (so
`ρ ≤ |y| < ρ+1`), and stop simple random walk from 0 when it first steps onto `∂B_ρ`. Let `H_ρ(w)` be the chance that
it stops at `w`, and `G_ρ(y)` the expected number of visits to `y` before that. There are `C₀, c₀ > 0` such that for
all `ρ ≥ 1`: (a) `H_ρ(w) ≤ C₀/ρ`; (b) `G_ρ(y) ≥ c₀` for `|y| ≤ ρ/2`.

*Proof.* `G_ρ(y)` is also the expected number of visits to 0 by the walk from `y`, by symmetry. Since `a` is harmonic
off 0 and jumps by one visit at 0, `G_ρ(y) = E_y[a(stopping point)] − a(y)`. All stopping points
have norm in `[ρ, ρ+1)`, and `a(x) = (2/π) ln|x| + κ + O(|x|⁻²)`. (a) The walk reaches `w` from a neighbour `y` with
`|y| ≥ ρ−1`, where `G_ρ(y) = O(1/ρ)`, and `H_ρ(w)` is a quarter of the sum of `G_ρ` over such `y`. (b) For
`ρ/2 − 1 ≤ |y| ≤ ρ/2`, `G_ρ(y) ≥ (2/π) ln 2 − O(1/ρ)`. Inside, `G_ρ` is superharmonic, so its minimum over
`|y| ≤ ρ/2` is taken at a site with a neighbour outside, which lies in that layer. The finitely many small `ρ` only change the constants. ∎

**Lemma 6 (doubling).** There is `C₁` such that if `V = V_M` has `V(z) = h ≥ 1`, and the origin is farther than `C₁√h`
from `z`, then `V ≥ 2h` at some site within `C₁√h` of `z`.

*Proof.* Let `ρ ≥ 8` be an integer with `|z| > ρ+1`, and suppose `V < 2h` at every site within `ρ+1` of `z`. Off 0,
`V` is subharmonic, since heights are nonnegative and the ground starts empty.

- *Many toppled sites.* Let `σ = ⌊ρ/2⌋ − 2 ≥ 2`. For each whole `r` with `σ/2 ≤ r ≤ σ`, subharmonicity and Lemma 5(a)
  give `r h ≤ C₀ Σ V(w)`, summed over sites with `r ≤ |w−z| < r+1`. Adding up over `r`, `h σ²/4 ≤ C₀ Σ V(w)` over
  `|w−z| < σ+1`. Each term is below `2h`, so `V ≥ 1` on at least `σ²/(8C₀)` of these sites.
- *Many grains.* By Lemma 4 at least `σ²/(4C₀)` grains lie on those sites and their neighbours, all within `ρ/2` of `z`.
- *So `V` rises.* Stop the walk from `z` on `∂B_ρ(z)`. Then
  `E[V(stopping point)] = h + ¼ Σ_y G_ρ(y−z) s(y) ≥ h + c₀σ²/(16C₀)`. The left side is below `2h`.

So `c₀σ²/(16C₀) < h`. Since `σ` is at least a fixed fraction of `ρ`, this gives `ρ ≤ C√h`, where we may take `C ≥ 8`.
Now let `C₁ = C + 2` and `ρ = ⌊C√h⌋ + 1`. Then `ρ ≥ 8` and, as `h ≥ 1`, `ρ + 1 ≤ C₁√h`. This `ρ` breaks the
inequality, so `V ≥ 2h` somewhere within `ρ+1` of `z`. ∎

**Lemma 7 (no thin arms).** There is `c > 0` such that if `V_M(z) ≥ 1` and `1 ≤ r ≤ |z|/2`, then `V_M ≥ c r²` at some
site within `r` of `z`.

*Proof.* Let `C₂ = C₁/(1 − 2^{−1/2})` and `H = (r/C₂)²`. Start at `z₀ = z` and apply Lemma 6 repeatedly, giving sites
`z₁, z₂, …` with heights `h_{i+1} ≥ 2h_i`. Stop at the first `h_m ≥ H`. The heights before it, read backwards, are below
`H, H/2, H/4, …`, however much each step overshoots. So all steps together have length at most
`C₁(√H + √(H/2) + √(H/4) + …) = C₂√H = r`. In particular every disc searched stays within `r` of `z`, so it misses the
origin, which is at distance at least `2r`. The process stops, because `V_M` is bounded. So `V_M(z_m) ≥ H = r²/C₂²`. ∎

**The reach.** Say that the classic pile *reaches* `n` if some site of sup norm `n` receives sand, which is the same as
some site of sup norm `n−1` toppling. Suppose it reached `(r̄+ε)√M` for infinitely many `M`. Lemma 7 with `r = ε√M/4`,
about a toppled site next to the farthest one, gives a site of sup norm at least `(r̄ + ε/2)√M` with `V_M ≥ c'M`. By
uniform convergence `V¹ > 0` at some point of sup norm at least `r̄ + ε/2`, against the definition of `r̄`. In the other
direction, points with `V¹ > 0` topple for large `M`. So the classic reach is `(r̄ + o(1))√M`.

## Step 7. The growth law

`T(M)` is nondecreasing and unbounded, so for each `n` there is an `M` with `T(M) ≤ a(n) < T(M+1)`.

- *Lower bound.* At step `a(n)` some site of sup norm `n` holds sand, so a site of sup norm `n−1` has toppled. Since
  `u_{a(n)} ≤ v_{a(n)} ≤ v_{T(M+1)} = V_{M+1}` (Lemmas 1 and 2), that site has toppled in the classic pile of `M+1` grains
  too, which therefore reaches `n`. By Step 6, `M+1 ≥ (1−o(1)) n²/r̄²`, and `a(n) ≥ T(M)`.
- *Upper bound.* Let `ε > 0` and now `M = ⌈(1+ε)n²/r̄²⌉`. Then `n/√M ≤ r̄/√(1+ε) < r̄`, so `V¹ > 0` at some point of sup
  norm larger than `n/√M`. By Step 5 a site of sup norm at least `n` has toppled in the source pile by step `T(M)`. So
  `a(n) ≤ T(M)`.

With `T(M) = (M/4π) ln M + O(M)` and `ln M = 2 ln n + O(1)`, `a(n) ~ n² ln n / (2π r̄²)`. Finally (I2) with
`M = πr²` gives `1/(3π) ≤ r̄² ≤ 1/(2π)`, that is `1 ≤ C ≤ 3/2`. ∎

## What was tested

[code/limit_lemmas.cpp](code/limit_lemmas.cpp) tries to break each lemma on real piles
(`limit_lemmas 300 50 100 200 300`, output in [data/limit_lemmas.txt](data/limit_lemmas.txt)).

| Claim | Test | Failures |
|---|---|---|
| Heights ≤ 7, `u ≤ v` | n = 50, 100, 200, 300 | 0 |
| Lemma 2 | 60 piles, up to 3,000 grains | 0 |
| Lemma 3 (patches settle) | 1,440 patches, K = 2 to 48 | 0 |
| Lemma 5 | every radius up to 60: `ρH ≤ 0.30`, `G ≥ 0.44` | 0 |
| Patch comparison (Step 4) | 60 patches for each K = 6, 12, 24 at each n with room for them | 0 |
| Lemma 4 | 10,682 random discs; least ratio 2.200 | 0 |
| Lemma 7 | all rim sites with count 1 to 3 in one eighth; least ratio 1.07 | 0 |

Expected trends, also seen from n = 100 to n = 300:

- topples a patch still owes at its centre, K = 6: 1.60 → 1.45 → 1.18;
- largest gap `v − u` over the mass, beyond 0.1n: 0.0039 → 0.0034 → 0.0030;
- mass of `u` over mass of `v`: 1.0067 → 1.0049 → 1.0041.

Lemma 3 is generous: the slowest patches found settled in about `2K²` steps for larger `K`, not `K⁴`
([data/local_settling.txt](data/local_settling.txt)).

**What one site still owes** ([data/remaining_topples.txt](data/remaining_topples.txt)): the maximum over all sites, and its
share of the grains. The largest debt sits about an eighth of the way out, not beside the source. Inequality (3) held
at every radius tried, also when the source was stopped at random times.

| n | 50 | 100 | 200 | 300 | 400 |
|---|---|---|---|---|---|
| Most topples owed | 75 | 295 | 1,019 | 2,045 | 3,411 |
| Share of the grains | 0.41% | 0.40% | 0.34% | 0.30% | 0.28% |

These are finite tests. They support the lemmas and prove nothing about the limit.

## Not shown

- The value of `C`. The classic pile of 2,097,152 grains reaches 526, giving 1.206, still rising
  ([data/classic_reach.txt](data/classic_reach.txt)).
- Any rate of convergence. Lemma 3 bounds how long a patch takes, but passing to the limit in Step 4 and the classic
  limit itself come with no rate.
- A useful bound on the time for the whole pile to settle. The proof does not need one.

## Related work

A search for this result found no earlier proof of it. The search was not exhaustive. The nearest work found:

- **Sadhu and Dhar**, *Pattern formation in growing sandpiles with multiple sources or sinks* (J. Stat. Phys. 138,
  2010, [arXiv:0909.3192](https://arxiv.org/abs/0909.3192)), study piles that settle fully after every added grain. With a sink site next to
  the point of addition, they find that the diameter grows like `√(N/ln N)` for `N` added grains. Stopping our source
  gives a pile of that kind: `v_t` is what `t` grains dropped on each of the four neighbours of a sink settle to. So the order
  `n² ln n` for the *settled* pile is in essence theirs, and the `ln n` has the same cause. New here, as far as the
  search shows, is the pile that is never given time to settle, and the limit theorem with its constant.
- **Bou-Rabee**, *A shape theorem for exploding sandpiles* ([arXiv:2102.04422](https://arxiv.org/abs/2102.04422)), also follows parallel
  toppling while it is under way, and also compares it with toppling in which some sites are frozen, as in Step 4. The
  setting is different: a background so full that the pile spreads at a constant speed.
- **Pegden and Smart**, and **Levine, Pegden and Smart**, as under Inputs. Their results concern the settled pile.

[Back to the sandpile page](README.md)
