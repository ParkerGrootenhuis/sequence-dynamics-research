# For slip 1, all growing circles grow at the same rate

**Status: draft proof, computer-assisted.** Written by Claude and not yet read by a person. ChatGPT reviewed it, found no gap, did the finite checks again with a program of its own, and added [the last section of the proof](#every-length). Another Claude session then tried to break the proof without that section, found no gap, and also repeated all finite checks except the two spare runs with its own program. It uses the theorem of [FROZEN_PIECES.md](FROZEN_PIECES.md) for slip 1, which is a draft proof too. The finite checks were done with three programs that share no code, two by Claude and one by ChatGPT.

> **Theorem (slip 1).** Take any circle of at least two runs, with digits 1, 2 and 3 and no run longer than 3, that one step changes. Then its number of runs is c·λ^t·(1 + o(1)) with some c > 0, and λ ≈ 1.2124522620 is the same for all these circles. So is the share of every stretch of runs, of any length, in the limit.

λ is the growth factor of the start 132, of [degree 1,757](README.md#the-proofs-for-s--1-2-and-3). By FROZEN_PIECES.md the other circles are those that a step does not change. So the start decides only whether a circle grows at all, and the constant c.

A circle must not contain a digit of 4 or more. After one step no run is longer than 3 in any case, but a start with a run of four or more writes such a digit, and it stays.

## The idea

The late words of 132 contain only 369,983 different stretches of 90 runs. Call these the *main list*. Other circles can contain other stretches, for example pieces of frozen words. The proof shows that those *odd* places multiply too slowly to matter: their number grows at most like a straight line, and the word grows exponentially.

## Words

A stretch is read from left to right, going round the circle as often as needed. One step turns run i into a *block* of one or two runs, which depends on the runs i, i + 1 and i + 2 only.

- **Main list E.** Every stretch in E alone decides all stretches of 90 runs that begin in the block of its first run, and these are in E again ([the certificate](CLOSED_WALKS.md#a-finite-certificate) for S = 1).
- **Normal.** Aₙ is the smallest set of stretches of n runs that contains those in E and is *closed*: if the three stretches of n runs in a stretch of n + 2 runs are in Aₙ, so are all that begin in the block of its first run. A stretch of n runs is *normal* if it is in Aₙ and *odd* if not. For n = 90 normal means in E.
- **Dₙ(t)** is the number of places of the circle at which an odd stretch of n runs begins, after t steps.

**Every odd stretch has an odd parent.** Let an odd stretch of n runs in the new word begin in the block of run j. It depends on the runs j to j + n + 1. As Aₙ is closed, one of the three old stretches of n runs that begin at j, j + 1 and j + 2 is odd. Call the first odd one its *parent*. So an odd stretch at place i has its children in the blocks of the runs i − 2, i − 1 and i. These are at most six.

## Counting descendants

A *state* is a stretch of L + n + R runs whose stretch of n runs at place L is odd, so L runs are known to its left and R to its right. It decides which children the odd stretch has, and part of the surroundings of each child. Let Φ take a function V on the states to

(ΦV)(s) = the sum over the children of s of the largest V(s′), over all states s′ that agree with what is known of the child.

With V₀ = 1 and V_t₊₁ = ΦV_t, an odd stretch with surroundings s has at most V_t(s) descendants after t steps, as long as all surroundings on the way are among the states. Φ is monotone, Φ(V + W) ≤ ΦV + ΦW, and Φ(cV) = cΦV for c ≥ 0.

## Step 1: D₁₂ grows at most like a straight line

After many steps not every stretch of 18 runs is possible any more, whatever the start. Begin with all stretches of 4 runs, keep those that occur in images of rows made of what is left, until nothing changes, then pass to 5 runs, and so on. **[Finite]** Of the stretches of 18 runs, 157,967 are left. This takes at most 250 steps, whatever the circle. So from some T on every circle contains only these.

Take as states those of them that have an odd stretch of 12 runs at place L = 4. There are 84,500.

**[Finite]** There is a function b ≥ 0 on the states with whole values up to 7, Φb ≤ b and

V₂₂₀ ≤ V₂₀₀ + 20b.

Then V₂₂₀₊₂₀ⱼ = Φ²⁰V₂₀₀₊₂₀ⱼ ≤ Φ²⁰(V₂₀₀ + 20jb) ≤ V₂₂₀ + 20jb ≤ V₂₀₀ + 20(j + 1)b by induction. For the steps in between let t = 200 + 20j + r with 0 ≤ r < 20. Then V_t = Φ^r V₂₀₀₊₂₀ⱼ ≤ Φ^r V₂₀₀ + 20jb. As V₂₀₀ ≤ 1,238 and a state has at most six children, V_t ≤ 1238·6^r + 140j. So V_t ≤ C(1 + t), and D₁₂(T + t) ≤ C(1 + t)·D₁₂(T).

A straight line is the best to hope for in this way: the left end of a frozen piece can gain a run at every step. That the right end loses more is not used here.

## Step 2: from 12 to 90 runs

Let D_m(t) ≤ C(1 + t), for some C that may depend on the circle, and let n > m. Take as states all stretches of 4 + n + 4 runs in which **every stretch of m runs is normal** and the stretch of n runs at place 4 is odd.

**[Finite]** For each of these pairs no descendants are left after a few steps: V_τ = 0.

| m → n | Normal stretches of n runs | States | τ |
|---|---|---|---|
| 12 → 14 | 31,725 | 53,299 | 18 |
| 14 → 18 | 48,841 | 80,300 | 11 |
| 18 → 24 | 75,175 | 64,953 | 7 |
| 24 → 35 | 123,882 | 97,843 | 6 |
| 35 → 50 | 190,609 | 80,144 | 5 |
| 50 → 70 | 280,071 | 78,267 | 4 |
| 70 → 90 | 369,983 | 47,253 | 3 |

Then D_n(t) ≤ C′(1 + t) as well:

- Call an odd stretch of n runs *clear* if its surroundings are one of the states, and *disturbed* if not. A disturbed one has an odd stretch of m runs within reach. So there are at most (n + 8)·D_m(t) disturbed ones.
- Follow an odd stretch back through its parents. By V_τ = 0 there cannot be τ + 1 clear ones in a row, from parent to child. So for t ≥ T + τ one of the stretches from 0 to τ steps back is disturbed.
- A disturbed one has at most six children, so at most 6^j descendants after j steps, whether these are clear or not.

So D_n(t) ≤ (n + 8)·(D_m(t) + 6·D_m(t − 1) + … + 6^τ·D_m(t − τ)) ≤ C′(1 + t). This form of the argument is ChatGPT's. After seven stages, **D₉₀(t) ≤ C(1 + t)**.

From n = 35 on, Aₙ was found to be exactly the set of stretches of n runs in E. This is not needed.

## Step 3: a growing circle reaches the main list

By [step 5 of FROZEN_PIECES.md](FROZEN_PIECES.md) the number of runs of a circle that is not frozen grows at least exponentially. So at some time T it is larger than D₉₀(T), and then a stretch of the main list occurs.

## Step 4: the main list sets the rate

Let x_t be the vector that says how often each stretch in E occurs, and M the matrix that takes a stretch to those that begin in the block of its first run.

**[Finite]** M is primitive: every stretch in E is reached from every other one, and the lengths of the closed ways have no common divisor.

So M has a largest eigenvalue λ, with a positive left eigenvector u, and λ^(−t)·M^t converges to a positive matrix. It is the growth factor of the start 132, whose late words have all their stretches in E.

- A stretch in E gives M's share, and only odd stretches can give more. So x_t₊₁ = M·x_t + e_t, where e_t ≥ 0 has a sum of at most 2·D₉₀(t) ≤ 2C(1 + t).
- u·x_t·λ^(−t) never falls, and is positive from T on by step 3.
- With A = M/λ and time counted from T on, λ^(−t)·x_t = A^t·x₀ + the sum over s < t of A^(t−1−s)·λ^(−s−1)·e_s. The powers of A are bounded and converge, and the sum of λ^(−s−1)·|e_s| is finite, as |e_s| is at most a constant times 1 + s. So λ^(−t)·x_t converges to a multiple of the right eigenvector of M. The multiple is positive, because u·x_t·λ^(−t) never falls.
- The number of runs is the sum of the entries of x_t plus D₉₀(t), and D₉₀(t)·λ^(−t) goes to 0. ∎

The digits and lengths of the runs have limiting shares too, so the number of digits also grows like a constant times λ^t. The same goes for the shares of all stretches of up to 90 runs.

## Every length

This part is ChatGPT's; Claude checked it. Longer stretches have the same limiting shares in all growing circles too.

**[Finite]** Let a be in E, let Y(a) be the blocks of its first 88 runs, one after the other, and b(a) the length of its first block. Then |Y(a)| − (b(a) − 1) ≥ 92. So from the *last* run of the first block on, 92 runs are known, two more than needed.

**Lemma.** Let a stretch a in E occur somewhere in a circle. After j steps, the descendants of its first run, and at least 90 + 2j runs from the last of these descendants on, depend on a only.

*Proof.* Compare with a place where a occurs in a late word of 132, whose stretches of 90 runs are all in E, now and later. Let the two agree for D ≥ 90 runs from the last descendant on; at first D = 90. In the next step the blocks of the first D − 2 of them agree. The last 90 of the D runs are a stretch in E, because they are one in the word of 132, and they give at least 92 known runs. The D − 90 runs before them give at least one each. So the two agree for at least D + 2 runs from the last run of the first block on. If D = 90 this is the finite statement itself. Nothing was assumed about the circle beyond a. ∎

Now let w be a stretch of n > 90 runs, and take j with 90 + 2j ≥ n. By the lemma, the number H(a) of times that w begins at a descendant, j steps later, of the first run of a depends on a only. Every place has one ancestor j steps before, and an odd ancestor has at most 2^j descendants. So after t + j steps w occurs

> Σ H(a)·x_t(a) + R_t times, with 0 ≤ R_t ≤ 2^j·D₉₀(t).

As j is fixed, R_t·λ^(−t) goes to 0, and the share of w converges to λ^(−j)·Σ H(a)·v(a). Here v is the right eigenvector of M, scaled to have the sum 1. This does not depend on the circle. ∎

The limit is 0 for a stretch that never comes from the main list. Such stretches may stay for ever. So this does not say that all growing circles have the same stretches in the end, only the same shares.

## The checks

- [odd.cpp](code/growth/odd.cpp) does all finite checks. It compares stretches by fingerprints of 61 bits.
- [odd_second.cpp](code/growth/odd_second.cpp) does them again, except for the common divisor, the two spare runs and the value of λ. It compares stretches in full, and makes a step by writing out lengths and digits as text.
- [odd_third.cpp](code/growth/odd_third.cpp) is ChatGPT's and does all of them. It compares stretches in full and finds what can last in another way, by removing what nothing can produce any more. It proves 1.21245226195833 ≤ λ ≤ 1.21245226195983 with whole numbers.
- All counts of stretches and states and all τ agree. They also agree with a fourth program, by the other Claude session, which is in its review of pull request 124.
- **[Empirical]** That session compared the number of descendants in real circles with the bound V_t 189,516 times, for up to 30 steps. It was never larger, and equal in 7,108 cases with a value above 1.
- **The choice of the parent matters in step 1.** With the *last* odd stretch as the parent, the test of step 1 failed in every setting tried. The bound is then cruder, as less is known of the right surroundings. The proof needs only one choice that works. In step 2 both choices work, and the second program uses the last one there.
- The first two programs refuse claims that are too strong: V₂₀₁ ≤ V₂₀₀ + cb in step 1 (both), and the pair 9 → 10 in step 2 (odd.cpp), where odd stretches need not die out.
- **[Empirical]** 200 random growing circles of 2 to 61 runs, followed to a million runs: 151 had no odd stretch of 90 runs at all, and the others had at most 491.

`g++ -O3 -std=c++17 -o odd3 code/growth/odd_third.cpp && ./odd3` takes about 25 seconds and 500 MB; CI runs it as `slipped-digits-one-rate`. The slow checks `slipped-digits-one-rate-first` and `slipped-digits-one-rate-second` run the other two, in about 35 seconds each, and `slipped-digits-one-rate-test` the random circles, in a minute and a half. The outputs are in [data/growth/results.txt](data/growth/results.txt).

## Open

- The same for slips 2 to 5. The main lists are much larger there: 2,848,039 stretches of 90 runs for S = 2.
- Circles with digits of 4 or more.
- What decides the constant c?
