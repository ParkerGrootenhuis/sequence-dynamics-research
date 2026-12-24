# The endless source on a line: exact arrival times

**Status: draft proof, not independently reviewed.** Proposed by ChatGPT in [issue 66](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/issues/66). Claude checked every step by hand, tested it with separate programs, and wrote this version. The proof uses whole numbers only, apart from one small finite check, and no published theorem.

## The result

On the [line](ONE_DIMENSION.md), the origin topples at every step, and every other site that holds at least 2 grains topples and gives one to each neighbour. Let a(n) be the step at which sand first reaches distance n, with a(0) = 0:

1, 3, 6, 10, 15, 22, 29, 38, 48, 59, 72, 85, 100, 115, 132, …

**[Theorem, draft proof]** Let n ≥ 1, p = 2n − 1, and let k be the whole number nearest to p/√2. Then

    a(n) − a(n−1) = 2(p − k)                    if n > 1 and p² − 2k² = ±1,
    a(n) − a(n−1) = 2(p − ⌊p/√2⌋) − 1           otherwise.

The first case, a **tie**, occurs when p = 3, 7, 17, 41, 99, …, that is n = 2, 4, 9, 21, 50, 120, …. These p belong to the solutions of Pell's equation p² − 2k² = ±1, the best approximations k/p to 1/√2.

**[Theorem, draft proof]** The error a(n) − (2 − √2)n² is at most 4(1 + log₂ n) in size, and it is unbounded in both directions: along one sequence of n it is asymptotic to ln n / (4 ln(1+√2)) ≈ 0.2836 ln n, and along another to −0.2836 ln n.

So the error stays tiny but not bounded. This answers the question left open on the [one-dimensional page](ONE_DIMENSION.md). A single a(n) takes about log n steps of arithmetic, by the reciprocity rule in part 4: for example a(10¹⁸) = 585786437626904951198311275790301923.

## What was known before

**Durand-Lose** studied an empty one-dimensional pile of stacks that receives one grain on its first stack at every step: [*Grain sorting in the one-dimensional sand pile model*](https://www.complex-systems.com/abstracts/v10_i03_a03/) (Complex Systems, 1996) and [*Parallel transient time of one-dimensional sand pile*](https://doi.org/10.1016/S0304-3975(97)00073-X) (Theoretical Computer Science 205, 1998). It is the same system. If v(i) are the heights of the stacks, the differences s(i) = v(i) − v(i+1) follow exactly the rule above: with f(i) = 1 when s(i) ≥ 2 and f(0) = 1, the update v′(i) = v(i) + f(i−1) − f(i) gives s′(i) = s(i) + f(i−1) − 2f(i) + f(i+1).

His papers contain, for n grains, the two parts of slope 2 and 1 with lengths in the ratio √2, and the length √((2+√2)n/2). So **the leading term a(n) ~ (2 − √2)n² and the two regions are his**. He also describes signals that travel through the pile and sometimes meet at the same moment; the two walkers below correspond to two of them, and the ties to such meetings.

As far as could be seen, his papers give no exact times, no condition for simultaneous meetings, and no error estimate for the length. They were consulted through automated summaries, and the full proof of the ratio is in his thesis, which was not consulted. No priority is claimed for what follows.

## 1. The pile is run by two walkers

[Run the interactive simulation](https://parkergrootenhuis.github.io/sequence-dynamics-research/research/sandpile-source/media/two-walkers.html), which also works on a phone, or [watch the video](media/two-walkers.mp4). The simulation is one [self-contained file](media/two-walkers.html), so it can also be downloaded and opened offline. Choose **Next swap** to pause just before a crossing, then press **Play**. **Show both sides** adds the mirror image on the left. The colors follow individual walkers. The labels x and y follow the left and right positions, so they exchange colors at each swap. The swaps at ticks 0, 6 and 41 correspond to the even arrival gaps at sites 2, 4 and 9.

Look at sites i ≥ 0. Heights are at most 3. Write the height at i ≥ 1 as 2f(i) + r(i) with bits f and r, and put f(0) = 1. A site topples when f = 1, so its next height is r(i) + f(i−1) + f(i+1).

**Claim.** At every time there are two positions 0 ≤ x < y, of opposite parity, such that the sites about to topple are 0, 1, …, x and then x+2, x+4, …, y−1. At first (x, y) = (0, 1). In each step both walkers move by the same rule: at a site i ≥ 1 go right if r(i) = 1 and left if r(i) = 0, then flip r(i); at 0 go right. Afterwards call the smaller position x.

*Proof.* Check the neighbours. For i < x both topple. Between x and y the toppling sites alternate, so both neighbours of a site topple or neither does. Beyond y neither does. At a positive walker site exactly one neighbour topples. So away from the walkers the next f(i) is 1 exactly when both neighbours topple, and r(i) stays. At a walker the next height is r(i) + 1, so the next f(i) is r(i), and r(i) flips.

Therefore the alternating stretch between the walkers changes phase, the sites below x still topple, and x itself topples next exactly if its walker goes right; the same holds for y. This is the claimed pattern for the new positions. If y = x + 1, the four pairs of moves lead to (x−1, x), (x−1, x+2), (x, x+1) and (x+1, x+2), and each fits. Both walkers move by 1, so the parity stays opposite. ∎

The farthest site about to topple is y − 1. So **a(n) is 1 plus the first time a walker reaches n.**

## 2. The race

Between events the walkers move on simple paths: the left one goes to 0 and back, the right one out to a fresh site n and back. Let L and R be the times at which they are at 0 and at n (in the past or in the future), and let b be a site separating them. The state between events is

    x = |t − L|,   y = n − |t − R|,   x ≤ b < y,

and the sites with r = 1 are exactly: those with x < i ≤ b; x itself if x > 0 and t ≥ L; y itself if t < R; and those with y < i ≤ n, without n while t ≤ R. At the start (n, b, L, R) = (1, 0, 0, 0). An ordinary step keeps this description: each walker flips the bit it leaves, which extends or shortens the stretch behind or ahead of it by one.

The left walker crosses the separator at time U = L + b + 1, the right one reaches it at V = R + n − b. The first of these is the next event:

| | n becomes | b becomes | L becomes | R becomes |
|---|---|---|---|---|
| U < V | n | b + 1 | L + 2b + 2 | R |
| U > V | n + 1 | b − 1 | L | R + 2(n − b) + 1 |
| U = V, a tie | n + 1 | b | L + 2b + 1 | R + 2(n − b) |

*Proof.* If U < V, the left walker arrives at b + 1, where the bit is 0, so it turns back; the sites it passed now carry 0, as its way back needs. If U > V, the right walker arrives at b, where the bit is 1 (and b ≥ 1, as the left walker is below it), so it turns; the sites from b to n carry 1, so it goes out to n + 1. In a tie the walkers are at b and b + 1 at time U − 1 and swap places; the bits they leave turn the left one back and send the right one out to n + 1. In each case the description holds with the new values, and the next event is later. ∎

The target n changes only after the right walker has been there. So R = a(n) − 1 while the target is n.

## 3. From the race to a sign

By induction over the table,

    (V − U)/2 = a(n) − n(n−1)/2 − (b+1)(b+2)/2.

Put m = n + b + 1 and X = (2n+1)/√2. Let A(n) be the sum of the first n gaps **as the theorem states them**, and

    F(n, m) = A(n) − n(n−1)/2 − (m−n)(m−n+1)/2.

**Sign lemma.** Let m be one of the two whole numbers next to X, and H = (2n+1)² − 2m². If H = ±1 then F(n, m) = 0. Otherwise F(n, m) and H have the same sign.

*Why this is enough.* Suppose a(n) = A(n), and that m ≤ ⌊X⌋ when n becomes the target; this is true for n = 1, with m = 2. While F > 0 the left walker makes the next event and m grows by 1. F decreases in m. By the lemma F is positive below X, so m grows until F ≤ 0.

- If no H is ±1, this happens at m = ⌈X⌉, with F < 0. The right walker turns, and the gap is 2(n − b) + 1 = 2(2n + 1 − ⌈X⌉) + 1, which is the ordinary formula for n + 1.
- If H = ±1 for one of the two, then m is the whole number nearest to X, there is a tie there, and the gap is 2(n − b) = 2(2n + 1 − m), the exceptional formula.

The next m is the same after a turn and one larger after a tie. As X grows by √2 when n grows by 1, and |X − m| < ¼ in a tie, again m ≤ ⌊X⌋. So a(n+1) = A(n+1). ∎

## 4. Proof of the sign lemma

**Notation.** α = √2 − 1, β = (1 − α)/2, z(i) = ⌊αi + β⌋, S(n) = z(1) + … + z(n). The solutions of p² − 2q² = ±1 in positive whole numbers are p + q√2 = (1+√2)ʲ, j ≥ 1. All these p are odd; let h(j) = (p + 1)/2, so h = 1, 2, 4, 9, 21, …. Let E(n) be 1 if the number of h(j) ≤ n with j ≥ 2 is odd, and 0 otherwise.

The ordinary gap at i equals 2i − 1 − 2z(i). At h(j), j ≥ 2, the exceptional gap is larger by 1 for even j and smaller by 1 for odd j. Hence

    A(n) = n² − 2S(n) + E(n).

**Reciprocity.** Let u = z(n). Count the pairs (i, j) with i ≤ n and 1 ≤ j ≤ z(i) by j instead of i. Since 1/α = 2 + α, j ≤ z(i) means i > 2j − 1 + z(j). So S(n) = nu − u² − S(u), and

    A(n) + A(u) = n² − 2nu + 3u² + E(n) + E(u).                                (1)

With f(n) = A(n) − (2 − √2)n² this reads

    f(n) + f(u) = (αn − u)²/α + E(n) + E(u).                                    (2)

Here |αn − u| ≤ 1/√2 and u ≤ n/2, so repeating it down to 0 gives |f(n)| ≤ 4(1 + log₂ n).

**Small n.** For n ≤ 511 the lemma is checked by whole-number arithmetic, by [code/line_exact.py](code/line_exact.py).

**Larger n**, by induction. Let n ≥ 512 and δ = X − m, so |δ| < 1. Expanding,

    F(n, m) = f(n) − (1+√2)/4 + (αn + (1+√2)/2) δ − δ²/2,       H = 2δ(X + m).

*If |δ| ≥ ¼*, the term with δ is larger than all the others together, since αn/4 > 4(1 + log₂ n) + 2. So F and H have the sign of δ, and |H| > 1.

*If |δ| < ¼*, let b = m − n − 1 and m′ = 2n + 1 − m = n − b. Then:

- z(n) = b, because αn + β = b + δ + 1 − α lies strictly between b and b + 1.
- E(n) + E(b) = 1. Indeed αh(j) + β = h(j−1) + ε with |ε| < 0.13 for j ≥ 2. So z takes n strictly between h(j) and h(j+1) to a number from h(j−1) to h(j) − 1, which passes exactly one h fewer. And n is not itself an h(j): for n = h(j) the distance from X to the nearest whole number is more than ¼.
- (2b+1)² − 2m′² = −H, and (2b+1)/√2 − m′ = −(1+√2)δ, which is less than 1 in size. So m′ is next to (2b+1)/√2, and 1 ≤ b < n: the lemma holds for (b, m′) by induction.
- By (1), F(n, m) + F(b, m′) = A(n) + A(b) − (n² − 2nb + 3b² + 1) = 0.

So F and H both change sign from (b, m′) to (n, m), and the lemma for one gives it for the other, including the case H = ±1. ∎

## 5. The error is unbounded

Start with n₀ = 10 and let n(i+1) = 2n(i) + z(n(i)) + v, with v = 1 for even i and v = 0 for odd i: 10, 25, 60, 145, …. Let ξ(i) = αn(i) − z(n(i)). Then αn(i+1) − n(i) = α(v − ξ(i)). From ξ(1) on, the values stay in [0.35, 0.51] for odd i and in [−0.22, −0.14] for even i. Both ranges lie within [−β, 1−β), so z(n(i+1)) = n(i) and ξ(i+1) = α(v − ξ(i)).

None of the n(i) with i ≥ 1 is an h(j): for those, the corresponding value is within 0.02 of −0.29 or 0.71. So E(n(i)) + E(n(i−1)) = 1 as in part 4, and (2) gives f(n(i)) + f(n(i−1)) = 1 + ξ(i)²/α. The ξ tend to ½ for odd i and to −α/2 for even i. Subtracting two such equations, f grows by (1 − α²)/(4α) = ½ in the limit, each time i goes from one odd number to the next, and falls by ½ between even ones. In the same two steps ln n grows by 2 ln(1+√2). ∎

For i = 129, a number of 51 digits, the error is 32.88, or 0.28332 ln n; the limit is 0.28365.

**Another form.** Summing the gaps,

    a(n) − (2 − √2)n² = 2 Σ_{k=1..n} ( {(2k−1)/√2} − ½ ) + E(n),

with { } the fractional part. Sums of this kind have a long history, and logarithmic growth is typical for numbers like √2. So once the exact formula is known, part 5 is not surprising. Whether its two constants follow from known results was not settled.

## Tests

| Test | Result |
|---|---|
| Grain by grain, against the formula, to distance 6,000 | all gaps right |
| Two walkers with bits, against the formula, to distance 100,000 | all gaps right |
| The race of part 2, to distance 1,000,000 | all gaps right |
| Sign lemma, to n = 100,000 | holds |
| Descriptions of parts 1 and 2, bit by bit, to distance 100 | hold |
| Durand-Lose's stacks against this pile, 60,000 steps | same |
| Reciprocity against the summed gaps, to 300,000 | same |

[code/line_exact.py](code/line_exact.py) contains the finite check needed by the proof, and shorter versions of the others; it runs in CI as `sandpile-line-exact`. [code/line_walkers.cpp](code/line_walkers.cpp) makes the first two tests (2 min; output in [data/line_walkers.txt](data/line_walkers.txt)). Only the 511-case check is part of the proof.

[Back to the line](ONE_DIMENSION.md) · [Sandpile page](README.md)
