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

**[Theorem, draft proof] The limit.** As n grows, the pile's scaled picture becomes that of the classic sandpile, and

> a(n) ~ C · n² ln n for a true constant C, with 1 ≤ C ≤ 3/2.

C = L/2π, where L is the limit of (number of grains)/(greatest distance reached)² for the classic pile. The [full proof](LIMIT_PROOF.md) has not been independently reviewed. It uses published theorems of Pegden–Smart, Levine–Pegden–Smart and Levine–Peres. The two weaker bounds above are proved on this page from scratch and do not depend on it.

**[Empirical] The constant.** C is between about 1.22 and 1.24. The number of grains on the board when the sand reaches distance n, divided by n², was 7.608, 7.651, 7.666 and 7.676 at n = 200, 400, 600 and 800 [Empirical]. Divided by 2π, this is 1.2217 at n = 800 and still rising slowly. A direct fit over n = 50 to 800 gives a(n) ≈ n² (1.243 ln n + 1.257) plus smaller terms. The direct ratio a(n)/(n² ln n) is still 1.428 at n = 800, because the next term is only smaller by a factor of ln n.

**[Heuristic] Estimate.** If the pile were a uniform disc of radius n holding N grains, the identity would give

> t ≈ (N/2π) · (ln n + γ + (3/2) ln 2 − 1/2), where the constant is about 1.1169.

| n | a(n) | Estimate from N | Error |
|---|---|---|---|
| 100 | 68,527 | 68,510 | −0.02% |
| 200 | 311,099 | 310,729 | −0.12% |
| 400 | 1,387,103 | 1,384,997 | −0.15% |
| 800 | 6,109,895 | 6,099,968 | −0.16% |

The error settles near −0.16% rather than 0, as expected, since the pile is neither a disc nor uniform.

**[Theorem, draft proof] The exact form.** t = (N/4π)(ln N + B) + o(N) for a constant B, measured as about 0.222. The [proof](MASS_LAW.md) uses the first five steps of the limit proof.

**[Theorem and Finite] The flat sides are orderly.** Behind the middle of each flat side, the topple counts follow an exact formula that does not depend on n; see [the flat sides](#the-flat-sides).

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

## The flat sides

Take the moment the sand first reaches distance n along the positive x axis. Number the rows behind the edge: row j holds the squares with x = n − j, and y is the position along the row.

**[Theorem] Every new ring is first reached on an axis.** *Proof.* The sand reaches distance n when a square (n−1, y) topples for the first time. By Lemma 1, (n−1, 0) has toppled at least as often, so it has toppled too, and it cannot have done so earlier. ∎

**[Finite] Edge formula.** For every n from 124 to 800, and all rows j ≤ 10 and |y| ≤ 10, the number of times the square in row j at position y has toppled is

> 3j(j−1)/2, plus 1 if |y| < j.

On the axis this is 1, 4, 10, 19, 31, 46, 64, 85, 109, 136, … (the centred triangular numbers). For every n up to 800 the axis square is the only one that topples in row 1. The depth to which the axis counts hold varies with n and has been as large as 135 rows ([data/edge_depth.tsv](data/edge_depth.tsv)).

**[Theorem] Why.** The formula holds whenever the edge is a solid patch of 3s and a wave comes in along the axis:

1. *At rest.* Suppose rows 0 and 1 have not toppled for |y| ≤ Y, and in rows j = 1, 2, … every square with |y| ≤ Y − j holds exactly 3 grains. Then the square in row j at position y has toppled 3j(j−1)/2 times, for |y| ≤ Y − j + 1.
2. *A wave.* Start from such a patch. Suppose that at some step the squares toppled by the wave so far are those with |y| < j − c, for some whole number c ≥ 1, each once. Then after the next step they are those with |y| < j − c + 1. After c steps the wave reaches row 1, at y = 0 only. The sand has then reached distance n, and the counts are those of the edge formula.

*Proof of 1.* Write u(j, y) for the counts. The square (j, y) holds Δu = 3 grains, so u(j+1, y) = 3 + 4u(j, y) − u(j−1, y) − u(j, y−1) − u(j, y+1). Rows 0 and 1 are 0. If rows j−1 and j have counts b(j−1) and b(j) that do not depend on y, then u(j+1, y) = 3 + 2b(j) − b(j−1), and b(j) = 3j(j−1)/2 satisfies this. Each row loses one position at each end. ∎

*Proof of 2.* Call the toppled set T. A square of T held 3 grains, lost 4 and gained at most one from each of its four neighbours, so it holds at most 3 and does not topple again. A square outside T holds 3 plus one for each neighbour in T. So exactly the squares next to T topple. These are the squares with |y| = j − c: for y ≠ 0 they touch T on two sides and hold 5 grains, and the tip (row c, y = 0) touches it on one side and holds 4. ∎

What is not proved is that such a patch is there, with a wave of this shape, every time a ring is reached. That is the Finite statement above.

**What it says about time.** Between one ring and the next, row j topples 3j times. In particular each new ring needs exactly three more waves that get as far as the edge. This part is as regular as clockwork. The irregular part is *when* waves arrive: near n = 300 they come in bursts 1,500 to 2,200 steps apart. The successive differences a(n+1) − a(n) jump by a few percent around a smooth curve, with no sign of settling down up to n = 800 [Empirical]. An earlier version of this page blamed the disordered middle of the pile. That was wrong; see [middle and edge](#middle-and-edge).

## The outline [Empirical]

The outline is not a circle. Its distance from the source, divided by n, at n = 800:

| Direction | 0° | 6° | 12° | 18° | 24° | 30° | 36° | 42° | 45° |
|---|---|---|---|---|---|---|---|---|---|
| Distance / n | 1.000 | 1.005 | 1.023 | 1.026 | 1.021 | 1.017 | 1.018 | 1.025 | 1.029 |

There are four flat sides, facing the axes, each about 0.44n long and straighter as n grows. There are four blunt corners on the diagonals, of about 171°. The numbers agree to within 0.004 at n = 200, 400 and 800, so this looks like a limiting shape rather than an effect of small size. [data/outline_800.tsv](data/outline_800.tsv) gives the outline at n = 800.

## Middle and edge

### Small disturbances do not grow

The rule can be written with topple counts alone. If s₀ is the initial number of grains, a square's count goes up by 1 in a step exactly when s₀(x) + Σ u(y) − 4u(x) ≥ 4, summing over its neighbours y; that is, when the average of its neighbours' counts, plus s₀(x)/4, is at least 1 larger than its own.

**[Theorem]** Take two histories u and v with the same initial grains.
1. If u ≤ v everywhere at some step, then u ≤ v at every later step. Adding initial grains also never lowers a count.
2. The largest difference |u(x) − v(x)| never increases.

*Proof.* 1. Suppose u ≤ v. Counts rise by at most 1, so only a square with u(x) = v(x) could cause trouble, and only if x rises in u but not in v. But then Σ v(y) ≥ Σ u(y), and so the condition holds in v too. Extra initial grains only make the condition easier. The source always rises in both. 2. Let D be the largest difference, so u ≤ v + D. Adding the constant D to all counts does not change which squares topple, so v + D is also a history, and by part 1 u ≤ v + D for ever. The same holds with u and v exchanged. ∎

So this is not a chaotic system, in which small differences grow. The middle of the pile looks random but is stable.

### The edge remembers one number [Empirical]

Fill a central box with 0 to 3 random grains per square before starting. Rings are then reached earlier, by an amount that settles to nearly a constant. The exact identity predicts it: a quarter of the sum of (extra grains × potential kernel).

| Scrambled box | Predicted shift | Mean shift, rings 110–219 | Spread |
|---|---|---|---|
| 21 × 21 | 370 | 352 | 2.5 |
| 61 × 61 | 4,087 | 4,020 | 21 |
| 121 × 121 | 18,816 | 18,542 | 143 |

Rings are about 2,700 steps apart there and irregular by about 110. So for the smaller boxes the edge keeps its timetable, irregularities included, and only the total weight of the disturbance survives. ([data/scramble.txt](data/scramble.txt))

### The irregularity has a beat [Empirical]

Between rings 100 and 800 the gaps vary by 3.3% around a smooth curve. Part of this is regular. The two strongest beats correspond to 0.7217 and 0.7279 of a square per ring, or about one beat every 3.6 rings, at every size examined. Together they explain 26% of the variance, where two random frequencies pass 14% once in 1,000 tries. Six beats fitted on rings 100–450 have a correlation of 0.41 with the gaps of rings 451–799. Ten explain 48%; the rest is unexplained.

The identity splits each ring's time exactly among the regions of the pile, and so shows where a beat is made. Both come from about 0.70 of the radius: the first mostly on the axis, the second 7 to 15 degrees to either side. The corners on the diagonals contribute almost nothing.

![The gateway at n = 800](data/gateway.png)

*The region from 0.66 to 0.80 of the radius at n = 800; the flat side is beyond the top.*

On the axis there is a **gateway**, where two curved wings pinch together and waves pass into the solid patch behind the flat side. It sits at the outer end of a line of 2s. Over rings 120 to 700 it moved 0.7224 squares per ring, in steps of one square with regular pauses. Rings during which it pauses take 1.5% longer than the smooth curve, and the others 0.6% less. A forecast from its earlier moves alone, fitted on rings 120–399, has a correlation of 0.33 with rings 400–694.

A later run to ring 2,000 tested predictions made beforehand: the gateway stayed within 0.76 of a square of a straight line, both beats came back, and the second one is strongest along the edges of two funnels beside the axis. See [ring 2,000](RING_2000.md).

[Heuristic] The picture this suggests: a landmark of the pattern wants to sit at a fixed fraction α of the radius, but has to sit on a whole square, so it moves with a pattern of pauses that repeats with frequency α. Each landmark leaves its own small beat in the times. ([data/rhythm.txt](data/rhythm.txt))

## One picture, a clock, and rounding

**[Empirical] The picture is fixed.** Shrunk to the same scale, piles of different sizes agree more and more. Compared with n = 440, the topple counts divided by n² differ by 5% in the outer fifth at n = 100 and by 2% at n = 200, and by less further in. In one ring, a spot at a fixed fraction of the radius topples a fixed multiple of n times:

| n | at 0.2 | at 0.5 | at 0.72 | at 0.9 | source |
|---|---|---|---|---|---|
| 100 | 3.96 | 1.71 | 0.83 | 0.29 | 15.4 |
| 200 | 3.94 | 1.72 | 0.84 | 0.29 | 17.0 |
| 400 | 3.96 | 1.73 | 0.84 | 0.30 | 18.7 |

**Only the source changes**, by a fixed amount for each doubling. That is the ln n in the growth law: about n (2.486 ln n + 3.76) steps per ring. ([data/scales.txt](data/scales.txt))

**[Theorem] Stopped, the pile becomes a classic one.** Stop the source after any number of steps, when N grains lie outside the centre. Put 4 grains on the centre and let every square, the centre included, topple as usual until nothing moves. The result is exactly the classic pile made by dropping N + 4 grains on one square.

*Proof.* Start instead with N + 4 grains on the centre of an empty grid and carry out the same topplings. The number of grains outside the centre never falls: in each step the centre gives away 4 and gets back at most one from each of its 4 neighbours. So before each of its topplings the centre still holds at least (N + 4) − N = 4 grains, and all the topplings are allowed. They lead to the pile in question with 4 grains on the centre. The final result of allowed topplings does not depend on their order (the Abelian property), so letting it settle gives the classic pile. ∎

![Endless source and classic pile](data/classic_side_by_side.png)

*Left: the endless source at n = 300. Right: the classic pile with the same 687,020 grains.*

**[Theorem, draft proof] The limit is the classic one.** Shrunk to size 1, the endless-source pile converges to the same picture as the classic pile. The [proof](LIMIT_PROOF.md) in brief:

1. The endless-source pile is never ahead of the classic one, because settling only adds topples.
2. A patch of radius K settles within a constant times K⁴ steps, however large the whole pile is.
3. Away from the source, topples get rarer as the pile grows, like 1/ln n. A patch that stayed far from settled would have to topple at a fixed rate. So the *limiting* topple counts obey the condition for a settled pile. This does not say that any actual patch stops: patches keep toppling for ever, more and more rarely.
4. The classic limit is the least one that obeys this condition. The endless-source limit is therefore at least the classic one, and by 1 at most.
5. The classic pile has no long thin arms, so the distance reached converges as well as the picture.

A consequence: whenever the source is stopped, no single square, however close to the source, still owes more than a vanishing fraction of the number of grains in topples. The largest share measured was 0.41% at n = 50 and 0.28% at n = 400 [Empirical].

The simulations agree [Empirical]: with equal numbers of grains, the classic pile reaches 101, 302 and 604 where this one has reached 100, 300 and 600, and the average grains in 40 × 40 blocks have correlation 0.40, 0.88 and 0.95 at those sizes.

Steps 3 and 4 rest on the equation for the classic limit: [Pegden and Smart](https://arxiv.org/abs/1105.0111) proved convergence to the solution of an elliptic obstacle problem, and Levine, Pegden and Smart [described it](https://arxiv.org/abs/1208.4839) and [showed](https://annals.math.princeton.edu/2017/186-1/p01) that the set of curvatures which defines it has the structure of an Apollonian circle packing.

## Open

- What is the exact value of C, and how fast does a(n)/(n² ln n) approach it? The proof gives no rate.
- After the source stops, how long does the whole pile take to settle? The proof does not need to know.
- The beat at 0.7279 is strongest along [two funnels beside the axis](RING_2000.md). What sets this number, and what makes the unexplained half of the irregularity?
- Is the solid patch behind each flat side always there from some n on? With the theorem above, that would prove the edge formula.
- Is there a pattern in the arrival of the waves? That would give the terms a(n) without simulating the whole pile. No shortcut is known here.
- What is the limiting outline (the same question as for the classic pile), and why is the gateway near 0.72?

**In one dimension** the same question has a complete answer. The leading term, a₁(n) ~ (2 − √2) n², goes back to Durand-Lose in the 1990s, and the running pile stays about 7.6% short of the settled one for ever: see [the endless source on a line](ONE_DIMENSION.md). There is even an [exact formula for every arrival time](LINE_EXACT.md), governed by Pell's equation [Theorem, draft proof].

[Run the interactive simulation](https://parkergrootenhuis.github.io/sequence-dynamics-research/research/sandpile-source/media/two-walkers.html), which also works on a phone, or [watch the video](media/two-walkers.mp4). The simulation is one [self-contained file](media/two-walkers.html), so it can also be downloaded and opened offline.

**In three or more dimensions** the running pile has the classic pile's limit, as in two, and a_d(n) grows like a constant times nᵈ. See [every dimension d ≥ 2](ALL_DIMENSIONS.md) [Theorem, draft proof].

Much is known about the related pile that starts with a fixed number of grains at one square, for example [Fey, Levine and Peres, *Growth rates and explosions in sandpiles*](https://arxiv.org/abs/0901.3805). The closest earlier result found is by [Sadhu and Dhar](https://arxiv.org/abs/0909.3192): with a sink beside the point where grains are added, and full settling after every grain, the diameter grows like √(N/ln N), which is the same law as n² ln n here. A search did not find the endless-source version, which never settles; [more on related work](LIMIT_PROOF.md#related-work).

## Reproducing

| Command | What it does | Time |
|---|---|---|
| `python3 research/sandpile-source/code/check_identity.py` | Checks the identity exactly, in rational arithmetic, along with the height limit and the three lemmas, over 1,500 steps | 1 s |
| `g++ -O3 -march=native -std=c++17 -o sandpile code/sandpile.cpp && ./sandpile 800` | The terms, and grain counts every 50 rings | 4 min |
| `g++ -O3 -march=native -std=c++17 -o edge code/edge.cpp && ./edge 800` | The edge formula for every ring, the depths and the outline | 5 min |
| `g++ -O3 -march=native -std=c++20 -pthread -o rings code/rings.cpp && ./rings 2000 8 big` | [Ring 2,000](RING_2000.md): times, grains, gateway, depths and regions for every ring | 3 min |
| `python3 research/sandpile-source/code/check_structure.py` | Tests the count rule, the two parts of the disturbance theorem and the stopped-source theorem | 2 s |
| `g++ -O3 -march=native -std=c++17 -o lemmas code/limit_lemmas.cpp && ./lemmas 300 50 100 200 300` | Tries to break each lemma of the [limit proof](LIMIT_PROOF.md) on real piles | 5 min |
| [code/local_settling.cpp](code/local_settling.cpp), [code/check_walk_estimates.py](code/check_walk_estimates.py) | The settling-time bound and the random-walk estimates used in the limit proof | seconds |
| [code/three_dimensions.cpp](code/three_dimensions.cpp) | The [all-dimensions page](ALL_DIMENSIONS.md) in three dimensions | 2 min |
| [code/line_exact.py](code/line_exact.py), [code/line_walkers.cpp](code/line_walkers.cpp) | The [exact arrival times](LINE_EXACT.md) on a line | 3 s; 2 min |
| [code/one_dimension.cpp](code/one_dimension.cpp) | Every claim of the [one-dimensional page](ONE_DIMENSION.md) | 1 min |
| [code/remaining_topples.cpp](code/remaining_topples.cpp) | The most topples any square still owes, and the inequality behind the corollary | 5 min |
| `g++ -O3 -march=native -std=c++17 -o reach code/classic_reach.cpp && ./reach 21` | How far classic piles reach, up to 2,097,152 grains | 10 min |
| [code/scramble.cpp](code/scramble.cpp), [code/regions.cpp](code/regions.cpp) and [code/gateway.cpp](code/gateway.cpp) with [code/rhythm.py](code/rhythm.py), [code/classic.cpp](code/classic.cpp) and [code/scaling.cpp](code/scaling.cpp) with [code/scales.py](code/scales.py) | The experiments of the last two sections; usage in each file | minutes each |

In CI these are `sandpile-identity`, `sandpile-terms` (the first 200 terms), `sandpile-edge` and `sandpile-rings` (rings up to 200), `sandpile-structure` and `sandpile-limit-lemmas` (rings 50 and 100), `sandpile-local-settling`, `sandpile-walk-estimates`, `sandpile-remaining-topples` (rings up to 100), `sandpile-one-dimension`, `sandpile-line-exact` and `sandpile-three-dimensions` (distances up to 20), on every push. The proofs above are written by hand; the program checks their statements in small cases and is not part of the proofs.

[Back to the research index](../README.md)
