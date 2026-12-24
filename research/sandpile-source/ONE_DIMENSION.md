# The endless source in one dimension

**Status: a new proof of a known result; draft, not independently reviewed.** The leading formula and the two regions were found by Jérôme Durand-Lose in the 1990s; see [related work](#related-work). An earlier version of this page did not know that. The limit in this form and the proof route were proposed by ChatGPT in [issue 56](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/issues/56); Claude tried to falsify them, completed the proof and wrote the tests. Unlike the [two-dimensional proof](LIMIT_PROOF.md), this one uses no published theorem.

## Statement

Sand on a line. The origin topples at every step. Every other site starts empty, topples when it holds at least 2 grains, and then gives one grain to each neighbour. All topples in a step happen at once. Let `u_t(i)` be the number of topples at `i` in the first `t` steps, `r(t)` the greatest distance sand has reached, and `a₁(n)` the first step at which it reaches distance `n`: 1, 3, 6, 10, 15, 22, 29, 38, 48, 59, 72, 85, 100, …

Put `A = √(1 + 1/√2) ≈ 1.3066`, `B = √(1 − 1/√2) ≈ 0.5412`, and for `x ≥ 0`

    W(x,τ) = ½ (A√τ − x)₊² + ½ (B√τ − x)₊²,        where y₊ = max(y, 0).

**[Theorem, draft proof]** As `N → ∞`, for every `T`,

    N⁻² u_{⌊N²τ⌋}(⌊Nx⌋) → W(x,τ)     uniformly for x ≥ 0, 0 ≤ τ ≤ T,

and

    r(t) ~ A√t,        a₁(n) ~ (2 − √2) n².

**What it looks like.** The pile has two regions. Out to `B√t` it holds 2 grains per site on average, and from there to `A√t` it holds 1.

**It never catches up with the settled pile.** Stop the source after `t` steps and let everything settle. The result reaches `√(2t)`, up to a bounded error. So the running pile reaches only `A/√2 = cos(π/8) ≈ 92.4%` as far, for ever. In two dimensions the ratio tends to 1. The difference is the clock: in two dimensions sites away from the source topple ever more rarely, like 1/ln n, and small patches have time to settle. In one dimension a site at a given fraction of the reach goes on toppling at a fixed average rate, and patches never have that time.

**[Empirical] Much closer than proved.** For every `n` up to 5,000, `a₁(n)` differs from `(2 − √2)n²` by less than 3; for example a₁(5000) = 14,644,662, against 14,644,660.9. The proof on this page gives only the leading term. **The arrival times have since been found exactly**, and the difference grows like ln n, without bound: see [exact arrival times](LINE_EXACT.md).

## 1. The rule in terms of topple counts

By symmetry look at `i ≥ 0`, with `u_t(0) = t`. For `i ≥ 1` the height is `s_t(i) = u_t(i−1) − 2u_t(i) + u_t(i+1)`. Heights stay in 0, 1, 2, 3: a site with 2 or 3 topples and keeps at most 1, a site with less keeps at most 1, and both receive at most 2. So a site topples exactly when `⌊s/2⌋ = 1`, and

    u_{t+1}(i) = ⌊ (u_t(i−1) + u_t(i+1)) / 2 ⌋,     i ≥ 1.                      (1)

**Comparison.** The right side of (1) does not decrease when `u_t` increases. So if two integer functions satisfy (1) inside a window `|i − i₀| < K`, `t₀ − J < t ≤ t₀`, and `u ≤ z` on its sides `|i − i₀| = K` and its bottom `t = t₀ − J`, then `u ≤ z` in the whole window.

**Exact solutions.** Let `Q(i) = i(i−1)/2`. Each of these satisfies (1) for all integers `i, t`, also after adding `mi + b` with integers `m, b`, and after shifting `i` and `t`:

| Name | Function | Curvature p | Speed v |
|---|---|---|---|
| Z₀ | 0 | 0 | 0 |
| Z₁ | Q(i) | 1 | 0 |
| Z₂ | Q(i) + ⌊(i+t)/2⌋ | 1 | ½ |
| Z₃ | 2Q(i) + ⌊(i+t)/2⌋ | 2 | ½ |
| Z₄ | 2Q(i) + t | 2 | 1 |

*Proof.* `Q(i−1) + Q(i+1) = 2Q(i) + 1`, which gives Z₀, Z₁ and Z₄ at once. Of `i+t−1` and `i+t`, one is even, so `⌊(i+t−1)/2⌋ + ⌊(i+t+1)/2⌋ = 2⌊(i+t−1)/2⌋ + 1`. For Z₂ the two neighbours therefore add up to `2Q(i) + 2⌊(i+t−1)/2⌋ + 2`, and half of that is `Q(i) + ⌊(i+t+1)/2⌋`. For Z₃ they add up to `4Q(i) + 2⌊(i+t−1)/2⌋ + 3`, and half of that, rounded down, is `2Q(i) + ⌊(i+t+1)/2⌋`. ∎

## 2. Simple bounds

- `0 ≤ u_t(i) ≤ t`, since a site topples at most once per step.
- **Tail sums.** Summing the heights by parts, for every `j ≥ 0`: `Σ_{i>j} (i−j) s_t(i) = u_t(j)`.
- **Grains on edges.** The sites `1, …, r(t)−1` have toppled and no farther one has. For each edge between two toppled sites other than the origin, look at the endpoint whose last topple came first (either one, if they came together). The other endpoint's last topple left a grain there, which is still there. For the edge from `r−1` to `r` there is a grain on `r`. Different edges give different grains.
- **[Lemma 1]** If `j ≤ r(t) − 2`, then `u_t(j) ≥ ½ (r(t) − j − 2)(r(t) − j − 1)`. *Proof.* In the tail sum, the edge `{i, i+1}` with `j < i ≤ r−2` contributes a grain of weight at least `i − j`. ∎
- With `j = 0`: `t ≥ ½(r−2)²`, so `r(t) ≤ √(2t) + 2`.
- `u_t(0) − u_t(i) ≤ i · Σ_{k≥1} s_t(k) ≤ 3i·r(t)`, since `u_t` is convex in `i ≥ 0` and its first difference at 0 is the sum of all heights.

## 3. The limit profile

`A² + B² = 2` and `A(A − B) = 1`. So, for `τ > 0`,

    W_τ = ( A(A√τ − x)₊ + B(B√τ − x)₊ ) / (2√τ)

decreases in `x` from 1 at `x = 0`, through exactly ½ at `x = B√τ`, to 0 at `x = A√τ` and beyond. Also `W(0,τ) = τ`, `W ≤ τ`, and `W_xx` is 2, 1 and 0 in the three regions. So:

| Region | W_xx | W_τ |
|---|---|---|
| inner, `x < B√τ` | 2 | between ½ and 1 |
| outer, `B√τ < x < A√τ` | 1 | between 0 and ½ |
| outside | 0 | 0 |

`W_x` and `W_τ` are continuous, and Lipschitz for `τ` bounded away from 0.

## 4. Convergence

Fix `T` and `0 < δ < 1`. Let `R = √(2T) + 1`, `C = R² + 1`, and

    W^±(x,τ) = W(x,τ) ± δ (C + τ − x²).

**Claim.** For all large `N`, `N² W^− ≤ u_t(i) ≤ N² W^+` at `x = i/N ≤ R`, `τ = t/N² ≤ T`.

Since `δ` is arbitrary, and both `u` and `W` vanish for `x > R` once `N` is large, this proves the convergence.

### Upper bound

Suppose `D(i,t) = u_t(i) − N²W^+` is positive somewhere. Let `(i₀,t₀)` be a maximum point, `x₀ = i₀/N`, `τ₀ = t₀/N²`.

**The maximum is not near an edge of the picture.**
- *Time 0.* On `x ≤ R`, `W^+ ≥ δ`. So `t₀ ≥ u ≥ δN²`, that is `τ₀ ≥ δ`.
- *The origin.* `D(0,t) ≤ −δN²`. By Section 2, `u` changes by `O(KN)` within a distance `K` of the origin, and so does `N²W^+`. So `i₀` is farther than any fixed `K` from 0 when `N` is large.
- *Far away.* For `i ≥ r(t)`, `u = 0 < W^+`. So `i₀ < r(t₀) ≤ √(2t₀) + 2`, which is within `RN` by more than any fixed `K`.

**A window.** Let `K = ⌈3/δ⌉` and `J = ⌈(K/2 + 2)/δ⌉`; these do not depend on `N`. Look at the rectangle of points `(i₀+h, t₀−s)` with real
`|h| ≤ K`, `0 ≤ s ≤ J`. Choose `(p,v)` as follows:

- `(2, ½)` if the window contains a point of the inner region;
- otherwise `(1, 0)` if it contains a point of the outer region;
- otherwise `(0, 0)`.

In the window `W_xx ≤ p`, and `W_τ ≥ v − o(1)`, because `W_τ ≥ v` holds at one of its points and `W_τ` is Lipschitz. This includes windows that straddle one of the two moving boundaries. Write `q` for `N W^+_x(x₀,τ₀)`. Changing first `x` and then `τ`, for `N` large,

    N²W^+(i₀+h, t₀−s) − N²W^+(i₀,t₀) ≤ qh + ½(p − 2δ)h² − (v + δ)s + ½.            (2)

Since `D` is largest at `(i₀,t₀)`, the same bound holds for `u_{t₀−s}(i₀+h) − u_{t₀}(i₀)`.

**An exact solution above u.** Take the solution of Section 1 with this `p` and `v` (Z₃, Z₁ or Z₀), shifted to `(i₀,t₀)`, plus `mh + b`. Let `b = u_{t₀}(i₀) − 1`, so that `z = u − 1` at `(i₀,t₀)`. Its linear part in `h` is `m` plus a multiple of ½, so an integer `m` brings its slope within ½ of `q`. Rounding down costs at most ½. So

    z(i₀+h, t₀−s) ≥ b + qh − ½|h| + ½p h² − vs − ½,

and with (2)

    z − u ≥ δh² + δs − ½|h| − 2.

On the sides, `|h| = K`, this is at least `3K − ½K − 2 > 0`. On the bottom, `s = J`, it is at least `δJ − ½K − 2 ≥ 0`. By comparison `u ≤ z` in the whole window, but `z = u − 1` at `(i₀,t₀)`. Contradiction.

### Lower bound

The same with the inequalities reversed. Suppose `N²W^− − u` is positive somewhere, and take a maximum point.

- *Time 0.* There `W^− > 0`, so `δ < W ≤ τ₀`. *The origin.* The difference at `i = 0` is at most `−δN²`. *Far away.* Where `W = 0`, `W^− < 0 ≤ u`; so `x₀ < A√τ₀`, which is inside `R`.
- Choose `(p,v)` = `(0,0)` if the window contains a point outside; otherwise `(1,½)` if it contains a point of the outer region; otherwise `(2,1)`. Now `W_xx ≥ p` and `W_τ ≤ v + o(1)` in the window.
- Use Z₀, Z₂ or Z₄ with `b = u_{t₀}(i₀) + 1`. In the same way `u − z ≥ δh² + δs − ½|h| − 2`, so `u ≥ z` on the sides and the bottom, hence in the whole window, but `z = u + 1` at `(i₀,t₀)`. Contradiction. ∎

## 5. The reach

The picture alone would allow long thin arms ahead of the front. Lemma 1 excludes them.

- *Lower bound.* If `x < A`, then `u_t(⌊x√t⌋)/t → W(x,1) > 0`, so sand gets past `x√t`.
- *Upper bound.* Let `j = ⌊A√t⌋`. Then `u_t(j) = o(t)`, since `W(A,1) = 0`. By Lemma 1, `r(t) ≤ j + 2 + √(2u_t(j)) = A√t + o(√t)`.

So `r(t) ~ A√t`. Since `r` never decreases, `a₁(n) ~ n²/A² = (2 − √2)n²`. ∎

## 6. The settled pile

**[Theorem]** Stop the source after `t ≥ 1` topples and let the rest settle. On each side the pile then fills `1, …, m` with one grain per site, except for at most one empty site, and `m(m−1)/2 ≤ t ≤ m(m+1)/2`. So its reach is `√(2t)` up to a bounded error.

*Proof.* Every site off the origin ends with 0 or 1 grain. Let `m` be the farthest site with a grain. As in Section 2, the `m − 1` edges `{1,2}, …, {m−1,m}` hold different grains on the sites `1, …, m`, so at most one of these sites is empty, and it is not `m`. Summing by parts, `Σ i s(i) = t`. This is `m(m+1)/2` minus the position of the empty site, if there is one, and that position is at most `m`. ∎

This part, the settled one, is elementary and presumably well known.

## Tests

[code/one_dimension.cpp](code/one_dimension.cpp) moves single grains on the whole line, as a check independent of (1). Output: [data/one_dimension.txt](data/one_dimension.txt).

| Test | Failures |
|---|---|
| Grain-by-grain simulation against (1), for 60,000 steps | 0 |
| Heights at most 3, symmetry, tail sums, Lemma 1, at sampled steps up to 1.8 million | 0 |
| The five exact solutions, 20,000 random places each | 0 |
| The settled pile, for t up to 400 | 0 |

| t | Reach | A√t | Largest error of the profile, divided by t |
|---|---|---|---|
| 10,000 | 130 | 130.66 | 0.00083 |
| 200,000 | 584 | 584.31 | 0.00020 |
| 1,800,000 | 1,752 | 1,752.94 | 0.00003 |

These are finite tests. They support the theorem and do not prove it.

## Related work

**Durand-Lose** studied stacks of sand that receive one grain on the first stack at every step ([1996](https://www.complex-systems.com/abstracts/v10_i03_a03/), [1998](https://doi.org/10.1016/S0304-3975(97)00073-X)). The differences between neighbouring stacks follow exactly the rule of this page ([shown here](LINE_EXACT.md#what-was-known-before)). He found the two regions, with lengths in the ratio √2, and the length √((2+√2)n/2) after n grains, which is `A√t`. So the theorem above is his in substance. His papers sketch the proof and refer to his thesis for the rest; they were read through automated summaries, and the thesis not at all. The comparison with the settled pile is not known to be in his papers.

Densities 1 and 2 are known to be special for parallel toppling on a ring: there the activity jumps between 0, ½ and 1 ([Dall'Asta, *Exact solution of the one-dimensional deterministic fixed-energy sandpile*](https://arxiv.org/abs/cond-mat/0601267)). The two regions here sit exactly at those densities. The searches made found no OEIS entry for a₁(n); they were not exhaustive.

[Back to the sandpile page](README.md)
