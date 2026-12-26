# For slip 1, all growing circles grow at the same rate

**Status: draft proof, computer-assisted.** Written by Claude and not yet read by anyone else. It uses the theorem of [FROZEN_PIECES.md](FROZEN_PIECES.md) for slip 1, which is a draft proof too. The finite checks were done with two programs that share no code, both by Claude.

> **Theorem (slip 1).** Take any circle of at least two runs, with digits 1, 2 and 3 and no run longer than 3, that one step changes. Then its number of runs is c·λ^t·(1 + o(1)) with some c > 0, and λ = 1.2124522620… is the same for all these circles. So is the share of every stretch of up to 90 runs, in the limit.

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

After many steps not every stretch of 18 runs is possible any more, whatever the start. Begin with all stretches of 4 runs, keep those that occur in images of rows made of what is left, until nothing changes, then pass to 5 runs, and so on. **[Finite]** Of the stretches of 18 runs, 157,967 are left. This takes a fixed number of steps, so from some T on every circle contains only these.

Take as states those of them that have an odd stretch of 12 runs at place L = 4. There are 84,500.

**[Finite]** There is a function b ≥ 0 on the states with whole values up to 7, Φb ≤ b and

V₂₂₀ ≤ V₂₀₀ + 20b.

Then V₂₂₀₊₂₀ⱼ = Φ²⁰V₂₀₀₊₂₀ⱼ ≤ Φ²⁰(V₂₀₀ + 20jb) ≤ V₂₂₀ + 20jb ≤ V₂₀₀ + 20(j + 1)b by induction. The up to 19 steps in between only add another bounded function. So V_t ≤ C(1 + t), and D₁₂(T + t) ≤ C(1 + t)·D₁₂(T).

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
- Follow a clear one back through its parents. By V_τ = 0 there cannot be τ + 1 clear ones in a row, from parent to child. So within τ steps one comes to a disturbed one, except in the first τ steps after T.
- A disturbed one has at most six children, and a clear one has at most V_s descendants in s steps along clear ones, which is bounded.

So D_n(t) is at most a constant times the sum of D_m over the last τ + 1 steps. After seven stages, **D₉₀(t) ≤ C(1 + t)**.

From n = 35 on, Aₙ was found to be exactly the set of stretches of n runs in E. This is not needed.

## Step 3: a growing circle reaches the main list

By [step 5 of FROZEN_PIECES.md](FROZEN_PIECES.md) the number of runs of a circle that is not frozen grows at least exponentially. So at some time T it is larger than D₉₀(T), and then a stretch of the main list occurs.

## Step 4: the main list sets the rate

Let x_t be the vector that says how often each stretch in E occurs, and M the matrix that takes a stretch to those that begin in the block of its first run.

**[Finite]** M is primitive: every stretch in E is reached from every other one, and the lengths of the closed ways have no common divisor.

So M has a largest eigenvalue λ, with a positive left eigenvector u, and λ^(−t)·M^t converges to a positive matrix. It is the growth factor of the start 132, whose late words have all their stretches in E.

- A stretch in E gives M's share, and only odd stretches can give more. So x_t₊₁ = M·x_t + e_t, where e_t ≥ 0 has a sum of at most 2·D₉₀(t) ≤ 2C(1 + t).
- u·x_t·λ^(−t) never falls, and is positive from T on by step 3.
- What the e_t add to it is at most a constant times the sum of (1 + t)·λ^(−t), which is finite. So it converges to some c₀ > 0, and x_t·λ^(−t) converges to c₀ times the right eigenvector of M, scaled so that u times it is 1.
- The number of runs is the sum of the entries of x_t plus D₉₀(t), and D₉₀(t)·λ^(−t) goes to 0. ∎

The digits and lengths of the runs have limiting shares too, so the number of digits also grows like a constant times λ^t.

## The checks

- [odd.cpp](code/growth/odd.cpp) does all finite checks. It compares stretches by fingerprints of 61 bits.
- [odd_second.cpp](code/growth/odd_second.cpp) does them again, except for the common divisor and the value of λ. It shares no code with the first, compares stretches in full, and makes a step by writing out lengths and digits as text. All counts of stretches and states and all τ agree.
- **The choice of the parent matters in step 1.** With the *last* odd stretch as the parent, the test of step 1 failed in every setting tried. The bound is then cruder, as less is known of the right surroundings. The proof needs only one choice that works. In step 2 both choices work, and the second program uses the last one there.
- Both programs refuse claims that are too strong: V₂₀₁ ≤ V₂₀₀ + cb in step 1 (both), and the pair 9 → 10 in step 2 (odd.cpp), where odd stretches need not die out.
- **[Empirical]** 200 random growing circles of 2 to 61 runs, followed to a million runs: 151 had no odd stretch of 90 runs at all, and the others had at most 491.

`g++ -O3 -pthread -std=c++17 -o odd code/growth/odd.cpp && ./odd all` takes about 35 seconds and 300 MB; CI runs it as `slipped-digits-one-rate`. The second program takes about as long and 400 MB, and `./odd test` a minute and a half; they are the slow checks `slipped-digits-one-rate-second` and `slipped-digits-one-rate-test`. The outputs are in [data/growth/results.txt](data/growth/results.txt).

## Open

- The same for slips 2 to 5. The main lists are much larger there: 2,848,039 stretches of 90 runs for S = 2.
- Circles with digits of 4 or more.
- What decides the constant c?
