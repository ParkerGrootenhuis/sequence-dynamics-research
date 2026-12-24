# The endless-source sandpile has the classic sandpile's limit

**Status: draft proof, not independently reviewed.** Written and tested by the same AI agent. It relies on two
published results, listed under "Inputs", which were consulted through summaries rather than read line by line.
Step 4 is the part most in need of a second reader.

## Statement

Square lattice, 4 neighbours, everything toppled in parallel. The origin is an endless source: it topples
at every step. Every other site starts empty and topples when it holds at least 4 grains. `a(n)` is the
first step at which sand reaches sup-norm distance `n` (OEIS A328506, up to the offset).

Let `V¹` be the scaling limit of the classic pile's topple counts (one grain of mass), and
`r̄ = sup{ |x|_∞ : V¹(x) > 0 }`.

**Theorem.** After scaling, the topple counts of the source pile converge to `V¹`, locally uniformly away
from the origin, and

    a(n) ~ C n² ln n,     C = 1 / (2π r̄²),     1 ≤ C ≤ 3/2.

Equivalently, if `N` grains dropped on one square reach distance `n`, then `C = lim N / (2π n²)`.

## Inputs

- **(I1)** Pegden–Smart, *Convergence of the Abelian sandpile* (arXiv:1105.0111), in the form (1.3) of
  Levine–Pegden–Smart, *Apollonian structure in the Abelian sandpile* (arXiv:1208.4839). With
  `Φ(x) = −(1/2π) ln|x|`, the scaled classic topple counts converge locally uniformly off 0 to
  `V¹ = w + Φ`, where `w` is the least continuous function on R² with `w ≥ −Φ` and `D²(w+Φ) ∈ Γ̄`
  in the viscosity sense. Here `Γ` is the set of symmetric `A` for which some `g: Z² → Z` has
  `Δg ≤ 3` and `g(y) ≥ ½ yᵀAy`. `Γ` is closed downward.
  At the origin `Φ = +∞`, so no smooth function touches `w+Φ` from below there, and the condition is only a
  condition off 0.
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

**Lemma 1.** If `U ≤ U'` everywhere and both take one parallel step (`U'` possibly toppling at more sites
than its rule requires, `U` possibly at fewer), then still `U ≤ U'`.

*Proof.* Where `U < U'`, adding at most 1 keeps the order. Where `U(x) = U'(x)` and `x` topples in `U`,
`ΔU'(x) ≥ ΔU(x) ≥ 4`, so `x` topples in `U'` too. ∎

So `u_t ≤ v_t`. Also, if from time `t'` we topple only inside a set `B` that omits the origin, the result
after `J` steps is at most `u_{t'+J}`.

**Lemma 2.** `V_M = v_{T(M)}`.

*Proof.* Both are least-action odometers. `v_T` is the least `f ≥ 0` with `f(0) = T` and `Δf ≤ 3` off 0, and
`V_M` is one such `f`, so `v_T ≤ V_M`. Then the height left at the origin by `v_T`,
`M − 4T + Σ_{y~0} v_T(y)`, is at most the one left by `V_M`, hence at most 3. So `v_T` stabilises the classic
pile, and `V_M ≤ v_T`. ∎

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

*One small patch.* Fix `K`. Let `J = J(K)` be the longest time a disc of radius `K`, with heights in `0..7` and
nothing toppling outside it, takes to settle. There are finitely many starting heights and each settles, so
`J` is finite and **does not depend on `M`**. Let `t' = t_M − J`. From `u_{t'}` topple only in the disc of
radius `K` about `x_M`, until it settles at a function `g`. Then `u_{t'} ≤ g`, `Δg ≤ 3` in the disc, and Lemma 1
gives `g ≤ u_{t_M}`. Since `(x_M,t_M)` is a minimum over space and time,

    g(x_M+y) ≥ u_{t'}(x_M+y)
             ≥ u_{t_M}(x_M) + M[φ((x_M+y)/√M) − φ(x_M/√M)] − M J k'/T(M)
             ≥ g(x_M) + p·y + ½ yᵀA_M y − o(1),      |y| ≤ K.                     (2)

(`x_M` is in lattice units, `A_M = D²φ(x_M/√M)`, `p` depends on `M`.) **The time term is
`O(M/T(M)) = O(1/ln M)`, so it vanishes.** This is the one place where the slow clock is used.

*Passing to the plane.* `h(y) = g(x_M+y) − g(x_M) − ⌊p⌋·y` is integer valued, `h(0) = 0`, `Δh ≤ 3`, and is
bounded below by (2). It is bounded above at each `y` too: if `h(y)` is bounded, `Δh(y) ≤ 3` and the lower
bounds at three neighbours bound the fourth. So we may let `M → ∞` and then `K → ∞` along a subsequence and
get `h: Z² → Z` with `Δh ≤ 3` and `h(y) ≥ q·y + ½ yᵀAy`, `q ∈ [0,1]²`, `A = D²φ(x*)` for some `x* ∈ B`. For
`ε > 0`, `h` plus a large integer constant is at least `½ yᵀ(A−εI)y`, so `A − εI ∈ Γ` and `A ∈ Γ̄`. Shrinking
`B` to `x₀` gives `D²φ(x₀) ∈ Γ̄`. ∎

## Step 5. Identifying the limit

By scaling, (I1) for mass `τ` has least element `V^τ(x) = τV¹(x/√τ)`. By Steps 3 and 4, `U(·,τ⁻)` has the form
`W + τΦ` with `W` continuous, is nonnegative, and has `D² ∈ Γ̄` off 0. So `U(·,τ⁻) ≥ V^τ`. Letting `τ → 1`,
`liminf U_M(·,1) ≥ V¹`. On the other side `u_{T(M)} ≤ V_M`, so `limsup U_M(·,1) ≤ V¹`. Hence `U_M(·,1) → V¹`,
for the whole sequence. This is the first part of the Theorem.

## Step 6. No long tentacles

Convergence of the picture does not by itself give convergence of the classic pile's *reach*: thin arms
where the topple count is `o(M)` must be excluded.

**Lemma 3.** Let `A = {V_M ≥ 1}`, `F ⊂ A` finite. The final pile holds at least `2|F|` grains on `F` and its
neighbours.

*Proof.* Put the topples in an order. Each edge `{x,y}` meeting `F` has an endpoint that stopped first (or never
toppled). The other endpoint's last topple sends it a grain along that edge, which stays. Different edges
give different grains, and at least `4|F|/2` edges meet `F`. ∎

**Lemma 4.** There is `c > 0` such that if `V_M(z) ≥ 1` and `1 ≤ r ≤ |z|/2`, then `max V_M ≥ c r²` over the
sites within `r` of `z`.

*Proof.* `V = V_M` is subharmonic off 0, since heights are nonnegative and the ground starts empty. Suppose
`V(z') = h ≥ 1` and `V < 2h` on the ball `B_ρ(z')`, which omits 0. The mean value inequality on
`B_{ρ/3}(z')` bounds `h` by a constant times the average of `V`, so `V ≥ 1` on at least `c₁ρ²` of its sites. By
Lemma 3 there are at least `2c₁ρ²` grains in `B_{ρ/2}(z')`. The Green function of `B_ρ(z')` is bounded below
there, so `max_{B_ρ} V ≥ h + c₂ρ²`, which forces `ρ² < h/c₂`. (Bounded `ρ` is absorbed in the constant, as
`h ≥ 1`.) So `V` doubles within distance `C√h`. Starting from `h = 1`, it reaches `H` within distance
`C(1 + √2 + √4 + … + √H) ≤ C'√H`. ∎

So if the classic pile reached `(r̄+ε)√M` for infinitely many `M`, Lemma 4 with `r = ε√M/4` would give points of
sup norm at least `r̄ + ε/2` where `V¹ > 0`, against the definition of `r̄`. Points with `V¹ > 0` are reached
for large `M`. So the classic reach is `(r̄ + o(1))√M`.

## Step 7. The growth law

- *Lower bound.* `u_t ≤ v_t`, so when the source pile reaches `n`, the classic pile does too:
  `M ≥ (1−o(1)) n²/r̄²`.
- *Upper bound.* Let `M = (1+ε)n²/r̄²`. By Step 5 `U_M(·,1) > 0` near some point of sup norm over `n/√M`. So the
  source pile has reached `n` by time `T(M)`.

With `T(M) = (M/4π) ln M + O(M)` and `ln M = 2 ln n + O(1)`, `a(n) ~ n² ln n / (2π r̄²)`. Finally (I2) with
`M = πr²` gives `1/(3π) ≤ r̄² ≤ 1/(2π)`, that is `1 ≤ C ≤ 3/2`. ∎

## What was tested

[code/limit_lemmas.cpp](code/limit_lemmas.cpp) tries to break each lemma on real piles
(`limit_lemmas 300 50 100 200 300`, output in [data/limit_lemmas.txt](data/limit_lemmas.txt)).

| Claim | Test | Failures |
|---|---|---|
| Heights ≤ 7, `u ≤ v` | n = 50, 100, 200, 300 | 0 |
| Lemma 2 | 60 piles, up to 3,000 grains | 0 |
| Patch comparison (Step 4) | 60 patches for each K = 6, 12, 24 at each n with room for them | 0 |
| Lemma 3 | 10,682 random discs; least ratio 2.200 | 0 |
| Lemma 4 | all rim sites with count 1 to 3 in one eighth; least ratio 1.07 | 0 |

Expected trends, also seen from n = 100 to n = 300:

- topples a patch still owes at its centre, K = 6: 1.60 → 1.45 → 1.18;
- largest gap `v − u` over the mass, beyond 0.1n: 0.0039 → 0.0034 → 0.0030;
- mass of `u` over mass of `v`: 1.0067 → 1.0049 → 1.0041.

These are finite tests. They support the lemmas and prove nothing about the limit.

## Not shown

- The value of `C`. The classic pile of 2,097,152 grains reaches 526, giving 1.206, still rising
  ([data/classic_reach.txt](data/classic_reach.txt)).
- Any rate of convergence. `J(K)` is only known to be finite, so the proof gives none.
- The time for the whole pile to settle. The proof does not need it.

[Back to the sandpile page](README.md)
