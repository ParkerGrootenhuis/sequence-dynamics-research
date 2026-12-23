# A sandpile whose source never runs out

Put an endless supply of sand on one square of an infinite grid. At every step, each square holding 4 or more grains topples: it loses 4 grains and gives one to each neighbour. All topplings in a step happen at once, and the source topples at every step. Let a(n) be the step at which sand first reaches distance n from the source, measured as the larger of |x| and |y|. This is [OEIS A328506](https://oeis.org/A328506), submitted by the author of this repository in 2019:

1, 5, 16, 36, 66, 101, 160, 218, 285, 374, 464, 565, 680, …

**How fast does the pile spread?**

![The pile when it reaches distance 300, after 746,851 steps](data/ring300.png)

*Distance 300, step 746,851. Pale: empty. Light, middle and dark blue: 1, 2 and 3 grains. Orange to dark red: 4 or more, about to topple.*

## Results

**[Theorem] Exact identity.** Let s(x) be the number of grains on square x, and let a(x) be the potential kernel of the grid: a is 0 at the source, 1 on its four neighbours, and equal to the average of its four neighbours' values everywhere except at the source. After t steps,

> 4t = Σ s(x) · a(x), summed over all squares other than the source.

**[Theorem] Growth.** a(n) has order n² ln n. More precisely, as n → ∞,

> (1/2π + o(1)) · n² ln n ≤ a(n) ≤ (14/π + o(1)) · n² ln n.

**[Conjecture] Constant.** a(n) ~ C · n² ln n with C about 1.22. The number of grains on the board when the sand reaches distance n, divided by n², was 7.608, 7.651, 7.666 and 7.676 at n = 200, 400, 600 and 800 [Empirical]. If it tends to a limit L, then C = L/2π. The direct ratio a(n)/(n² ln n) is still 1.428 at n = 800, because the next term is only smaller by a factor of ln n.

**[Heuristic] Estimate.** If the pile were a uniform disc of radius n holding N grains, the identity would give

> t ≈ (N/2π) · (ln n + γ + (3/2) ln 2 − 1/2), where the constant is about 1.1169.

| n | a(n) | Estimate from N | Error |
|---|---|---|---|
| 100 | 68,527 | 68,510 | −0.02% |
| 200 | 311,099 | 310,729 | −0.12% |
| 400 | 1,387,103 | 1,384,997 | −0.15% |
| 800 | 6,109,895 | 6,099,968 | −0.16% |

The error settles near −0.16% rather than 0, as expected, since the pile is neither a disc nor uniform.

[data/b328506.txt](data/b328506.txt) lists a(1) to a(800). The first 52 agree with the OEIS entry.

## Proofs

Write 0 for the source, u(x) for the number of times x has toppled in the first t steps, and Δf(x) = Σ f(y) − 4f(x), summing over the four neighbours y of x. So u(0) = t. A square other than the source starts empty, gains a grain whenever a neighbour topples and loses 4 when it topples itself, so **s(x) = Δu(x) for x ≠ 0**.

### The identity

The potential kernel satisfies Δa(x) = 0 for x ≠ 0 and Δa(0) = 4. Only finitely many squares have toppled, so summation by parts is allowed:

Σ a(x) Δu(x) = Σ u(x) Δa(x) = 4u(0) = 4t.

On the left, a(0) = 0 removes the source, and Δu = s elsewhere. ∎

This is a standard use of the potential kernel (Green's identity on the grid).

### Upper bound

**No square ever holds more than 7 grains.** A square with 3 or fewer gains at most 4 in a step. A square with 4 to 7 loses 4 and gains at most 4, so it ends with at most 7.

When the sand reaches distance n, all grains lie in the box |x|, |y| ≤ n, which has (2n+1)² squares. The kernel satisfies a(x) = (2/π) ln|x| + O(1), a known estimate. So 4t ≤ 7 · 4n² · (2/π) ln n · (1 + o(1)), which gives the upper bound. ∎

### Lower bound

**Lemma 1 (reflection).** Let L be a line x = k/2 or x − y = k with k ≥ 1 an integer (or an image of one under the symmetries of the square), and let σ be reflection in L. If x is on the source's side of L, then u(x) ≥ u(σx) at every step.

*Proof.* By induction on the step. Let D(x) = u(x) − u(σx) ≥ 0 on the source's side. In one step D falls by at most 1, so only a square with D(x) = 0 can fail, and only if σx topples while x does not. The source always topples, and σx is never the source, so take x ≠ 0. Compare neighbours: a neighbour y of x is on the source's side, or on L where u(y) = u(σy), or, for a line x = k/2 with k odd, y may be σx itself, whose mirror image is x, and u(σx) = u(x). In every case u(y) ≥ u(σy). So Σ u(y) ≥ Σ u(σy) while u(x) = u(σx), and therefore s(x) = Δu(x) ≥ Δu(σx) = s(σx). If σx has 4 or more grains then so does x, and x topples too. ∎

**Lemma 2 (diamond).** If some square at distance m has toppled, then every square with |x| + |y| ≤ m has toppled.

*Proof.* By symmetry let the square be (m, j) with 0 ≤ j ≤ m. Reflections in the lines x = k/2 and y = k/2 show that u does not increase as |x| or |y| grows. So (m, 0) has toppled. Reflection in x − y = k sends (m, 0) to (k, m − k), which is on the source's side for 1 ≤ k < m, so these squares have toppled, and by symmetry so has the whole edge |x| + |y| = m. Squares inside are covered by monotonicity again. ∎

**Lemma 3 (no two empty neighbours).** If two neighbouring squares, neither of them the source, have both toppled, then they are not both empty.

*Proof.* Let y be the one that toppled last, or either one if they last toppled in the same step. In that step y gave x a grain, and x has not toppled since. (If x toppled in that same step it lost 4 of at least 4 grains and then gained this one.) So x holds at least one grain. ∎

*Lower bound.* When the sand reaches distance n ≥ 2, a square at distance m = n − 1 has just toppled. By Lemma 2 the diamond of radius m has toppled. Cut its rows into neighbouring pairs that avoid the source: this gives m² − O(m) pairs, and by Lemma 3 each holds at least one grain. All but o(n²) of them lie at distance at least n/ln n, where a(x) ≥ (2/π) ln n · (1 − o(1)). So 4t ≥ n² · (2/π) ln n · (1 − o(1)). ∎

## Open

- Does a(n)/(n² ln n) converge, and to what? This needs the limiting number of grains.
- What is the limiting outline? It is round in places and flat in others, with the same symmetries as the square.

Much is known about the related pile that starts with a fixed number of grains at one square, for example [Fey, Levine and Peres, *Growth rates and explosions in sandpiles*](https://arxiv.org/abs/0901.3805). A short search did not find this endless-source version treated; it was not a thorough one.

## Reproducing

| Command | What it does | Time |
|---|---|---|
| `python3 research/sandpile-source/code/check_identity.py` | Checks the identity exactly, in rational arithmetic, along with the height limit and the three lemmas, over 1,500 steps | 1 s |
| `g++ -O3 -march=native -std=c++17 -o sandpile code/sandpile.cpp && ./sandpile 800` | The terms, and grain counts every 50 rings | 4 min |

In CI these are `sandpile-identity` and `sandpile-terms` (the first 200 terms), on every push. The proofs above are written by hand; the program checks their statements in small cases and is not part of the proofs.

[Back to the research index](../README.md)
