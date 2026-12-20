# Kolakoski checkpoint 5 — How much bias can successive levels share?

**Finite.** A history ending at depth 21 can approach 74.6362% of each of the separate maxima at levels 20 and 21 simultaneously. This is the sharp supremum rounded to four decimal places in percent. It cannot sustain 75% of both. The greatest common absolute excess per digit is about 0.0013671940.

**Theorem.** For any fixed number of consecutive levels, there are histories retaining a positive fraction of every level's separate bound simultaneously, uniformly in depth. The guaranteed fraction depends on the window width. Consequently a proof that the common bias on a fixed window goes to zero would also prove the original unrestricted graph bounds go to zero.

**Open.** The calculations do not resolve whether the proportion of ones in the Kolakoski sequence tends to one half. There is no claim of priority or record precision.

## Two different ways to compare levels

One decoder reads a digit and emits that many copies of its current symbol, then switches between 1 and 2. The word 122112122… reproduces itself when decoded starting at 1. An n-level graph records all n starting phases, with one edge per input choice. It allows arbitrary input. We study closed walks, allowing repeated vertices. Let L_i count digits and D_i count ones minus twos after i decoders along the same walk. Put

    r_i = D_i/L_i,      L_(i+1) = (3L_i − D_i)/2.

Write b_i for the largest possible r_i at depth i. A flip of the last phase reverses D_i, so |r_i| ≤ b_i. Removing the first decoder preserves final output and proves b_i is nonincreasing. Truncating the last decoder instead keeps the earlier outputs. This second operation creates the cross-scale question. Merely projecting to the same final output at several depths would count the same bias repeatedly.

For levels n−w+1 through n take the supremum over closed walks of

* the minimum r_i, called the common bias, or
* the minimum r_i/b_i, called relative retention.

For two levels the same suprema hold with absolute values. Longer-window calculations here ask for a positive bias toward ones at every selected level. The number 74.6362% is a fraction of available excess, not the proportion of ones.

## Why mixtures are legitimate

**Theorem.** The closure of achievable count vectors normalized by one chosen length is the convex hull of the corresponding normalized simple-cycle vectors. Decompose a closed walk into cycles and weight by the chosen lengths. Conversely repeat each desired cycle in proportion to its target weight divided by its normalizing length, rounding the repetition counts. Join the cycles by fixed paths and close the tour. The contribution of the joins tends to zero. This argument gives a supremum and does not require one finite walk to attain it.

The graph is strongly connected. To see this, write P,Q for the one- and two-input permutations on a stack one level shorter. The leading phase flips on both moves. Within its zero half, reading 2 then undoing the move for 1 induces P. Reading 1 twice induces QP. These generate both shorter moves. The maps are permutations by the decoder recursion, so each inverse can be realized by positive powers. Induct from the singleton graph and use one digit to cross halves.

## Two adjacent levels — exact optimization

Normalize by the penultimate length. Write

    x = D_(n−1)/L_(n−1),     y = D_n/L_(n−1).
    r_(n−1) = x,            r_n = 2y/(3−x).

Flipping the final phase negates y. Flipping both final phases negates x and preserves y. Indeed the final input has even length on a closed walk. Complementing its digits negates the alternating sum, and switching the starting phase negates it again. Thus the feasible polygon is invariant under both coordinate reflections. Taking x,y nonnegative can only improve the two absolute biases.

Use targets U=V=1 for the common bias, or U=b_(n−1), V=b_n for relative retention. We seek the largest t with x ≥ Ut and 2y/(3−x) ≥ Vt. For a supporting line

    p x + q y ≤ r

with p,q positive, the point on the target curve has x=Ut and y=Vt(3−Ut)/2. At the optimum on each computed face, t is the smaller root of

    q U V t² − (2 p U + 3 q V)t + 2r = 0.

Here is why the root certifies an upper bound. For a candidate t, any qualifying point satisfies (p−qVt/2)x + 3qVt/2 ≤ r. At the stated root p−qVt/2 is positive for every reported face, as verified below. At that threshold any strict improvement in both biases contradicts the supporting line. Two attainable endpoint vectors bracket the target, giving the lower bound by interpolation.

**Finite.** At n=21 the common-bias face is

    1268725 x + 1274434 y ≤ 4347.

Its endpoints are (448,779)/359138 and (336,429)/223838. The common bias is approximately 0.0013671940, or 81.55% of the final level's separate maximum 35/20877. The relative-retention face instead has coefficients (1819066,1084454,4809). Its second endpoint is (252,150)/129148, and its first is the preceding face's second endpoint. The earlier maximum is 387/189367.

| Final depth | Common bias as % of final maximum | Relative retention (%) |
|---:|---:|---:|
| 6 | 50.93 | 50.93 |
| 8 | 50.17 | 50.17 |
| 10 | 62.80 | 62.80 |
| 12 | 77.16 | 70.93 |
| 15 | 69.33 | 67.79 |
| 18 | 78.19 | 69.88 |
| 19 | 78.03 | 71.19 |
| 20 | 81.40 | 73.05 |
| 21 | 81.55 | 74.64 |

**Theorem.** For the actual word let A(N) be its excess in the first N digits and M=(3N−A(N))/2. The common-bias face implies

    1268725 |A(N)| + 1274434 |A(M)| ≤ 4347 N + O(1).

At fixed depth the all-zero decoding path follows actual prefixes. The lengths after the first 20 decoders form an increasing list with bounded gaps because one input digit has bounded expansion at that fixed depth. At these endpoints remove cycles, leaving a bounded simple path. Each cycle satisfies the inequality with either sign by the reflections above. For arbitrary N move to the nearest endpoint, changing both lengths and counts by bounded amounts. Thus the smaller absolute bias of a prefix and its decoded prefix has limsup at most the common-bias root. This does not bound both members of every pair by that root. If a density exists its distance from one half is at most half the root. Deeper single-level calculations by Rao already give stronger numerical bounds. The purpose here is the joint constraint.

## Finite — Longer histories ending at depth 12

Each row optimizes a single common history within that row and column. Both columns ask for positive signed bias. The first compares every level with the same target based on b_12. The second asks each level to keep a fraction of its own maximum. Intervals are strict, certified bounds in percent.

| Levels | Common bias as % of b_12 | Relative retention (%) |
|---|---:|---:|
| 11–12 | 77.1–77.2 | 70.9–71.0 |
| 10–12 | 70.9–71.0 | 51.5–51.6 |
| 9–12 | 64.7–64.8 | 43.9–44.0 |
| 7–12 | 60.9–61.0 | 30.8–30.9 |
| 5–12 | 58.3–58.4 | 25.4–25.5 |
| 3–12 | 58.2–58.3 | 24.3–24.4 |
| 1–12 | 58.2–58.3 | 21.6–21.7 |

The equal displayed intervals in the first column do not imply exact equality. The depth-12 maximum is 7/765. A single walk can keep a bias exceeding 0.00532549 at every level from 1 to 12, corresponding to more than 50.26627% ones everywhere. The simultaneous optimum is below 0.00533465. By contrast, asking the early levels to compete with their much higher individual maxima produces a larger relative penalty. In the upper certificate for the common bias over all twelve levels, levels 1, 2 and 5 receive zero weight. The other nine suffice for the stated upper bound.

**Next test.** Increase the final depth and window width together. Compare the common bias with the last level's maximum for windows that start at level one, then repeat for windows covering the last half of the levels. A shrinking relative-retention score alone could reflect the changing denominators. To address the actual word one must also allow oscillating prefix biases or independently prove convergence. Positive common bias over arbitrarily many levels would still require a link to the specific self-generating input.

## Theorem — A limitation of every fixed window

For any w ≥ 1 and n ≥ w, the relative retention is at least

    c_w = α^(w−1) / (2^w S),    α = 1/(1+2^w),    S = 1+α+…+α^(w−1).

The constant is deliberately conservative. The key property is independence from n.

**Proof.** Number the selected levels j=0,…,w−1 starting at depth m=n−w+1. For each j choose a cycle attaining b_(m+j). Extend it to the remaining levels by taking two copies of the current walk when needed to close the new phase. Mix equally the two starting phases of each added level. The outputs of those two choices are complements, so the added level's total excess is zero. Preserve the previously chosen weights by normalizing every component by L_m before averaging. The two extensions have identical L_m and counts at all earlier levels. This constructs a mixture M_j attaining the target at j, with zero excess at all later levels. The individual b_i are positive. For depth one this follows by choosing inputs 1 and 2 in the favorable order. From depth two onward a path to the state with both final phases flipped followed by its flipped copy has odd final length, so one choice of last phase gives positive excess.

Combine the M_j with unnormalized weights α^j. At selected level j, every component has normalized length between 1 and 2^j. Earlier components contribute zero excess. The j-th component contributes at least α^j b_(m+j). Later components together may oppose this by at most

    2^j b_(m+j) Σ_(k>j) α^k ≤ α^j b_(m+j) / 2,

since α/(1−α)=2^(−w). Total normalized length at that level is at most 2^(w−1) S. Division proves the claim. The cycle-mixture argument converts these numbers to suprema on single walks.

Thus the common bias is between c_w b_n and b_n. This does not give a uniform lower bound for growing width. It also does not show that a fixed fraction survives along the actual self-generating history.

## Computation and verification

Run `sh code/check_scales.sh` from the [project directory](README.md) with GNU C++17, Python 3.9+ and assertions enabled. No optimization library is required for verification.

* rates.txt and paired_bound.cpp reproduce checkpoint 4's bounds.csv. Only the first three columns of rates.txt are used. Candidates are checked with integer vertex potentials and tight cycles.
* faces.cpp starts from (b_(n−1),0), attainable by extending an earlier optimizer and averaging the final phases, and (0,3s_n/2), where s_n is the paired bound from checkpoint 4. The latter is attainable by mixing a paired optimizer with its twin in equal lap counts. Their penultimate lengths agree and their penultimate excesses cancel.
* For each proposed line the checker uses edge gain p D_(n−1) + q D_n − r L_(n−1). A positive cycle supplies a new polygon point. The algorithm takes the upper convex hull of the sampled points and selects the segment crossing the target curve. At termination it verifies that every edge gain is at most the increase of a vertex potential. This certifies the upper bound by summation. Positive-cycle coordinates and the two initial mixtures provide the matching lower bound. All integer computations use bounded machine arithmetic with signed overflow checks enabled.
* faces.csv contains endpoints in homogeneous coordinates (X,Y,Z) for (X/Z,Y/Z), line coefficients and query counts. profiles.py checks bracketing, endpoint equality and 2p > q b_n, sufficient because Vt ≤ b_n at the interpolated point. It reports rounded roots in profiles.csv. Mode 0 denotes common bias and mode 1 relative retention.
* windows.jsonl contains exact lower and upper witnesses at depth 12. In mode 0 the threshold is expressed as a fraction of b_12 at every level. In mode 1 the reference is each level's own b_i. For lower per-mille value c, a list of multiplicities, start states and input strings gives closed walks whose combined D_i exceeds c/1000 times the reference times L_i at every selected level. Bits are ordered least significant at the input. For the upper endpoint c+1, nonnegative integer weights combine the threshold inequalities into a single edge gain. The independent Python checker certify.py requires a potential increase strictly greater than that gain on every edge. Thus no closed walk or normalized mixture meets the upper threshold. The finite graph gives uniform strict slack. These checks use integer arithmetic.
* windows.py is the optional search program using NumPy and SciPy HiGHS. Run `(cd data && python3 -B ../code/windows.py) > trial.jsonl` from the project directory to repeat discovery. Different solver versions may select different witnesses. The saved certificates suffice.

## Context

See [Rao's transducer notes](https://www.arthy.org/kola/kola.php) for the original graph framework and deeper single-level bounds, and [Chvátal's notes](https://archive.dimacs.rutgers.edu/TechnicalReports/abstracts/1993/93-84.html) for background. This investigation asks which biases can coexist on one walk. It does not assume that every graph walk arises from the Kolakoski word.
