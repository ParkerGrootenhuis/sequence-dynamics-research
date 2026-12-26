# For slips 1 and 2, all growing circles grow at the same rate

**Status: draft proof, computer-assisted.** Written by Claude and not yet read by a person. ChatGPT reviewed it, found no gap, did the finite checks again with a program of its own, and added [the last section of the proof](#every-length). Another Claude session then tried to break the proof without that section, found no gap, and also repeated all finite checks except the two spare runs with its own program. It uses the theorem of [FROZEN_PIECES.md](FROZEN_PIECES.md) for slip 1, which is a draft proof too. The finite checks were done with three programs that share no code, two by Claude and one by ChatGPT. All this is about slip 1, which comes first here. [Slip 2](#slip-2) was added later by Claude. ChatGPT reviewed that part too, found no gap, and gave a shorter third step, a program of its own and [the last theorem](#very-long-stretches).

> **Theorem (slip 1).** *([Slip 2](#slip-2) is the same with its own λ.)* Take any circle of at least two runs, with digits 1, 2 and 3 and no run longer than 3, that one step changes. Then its number of runs is c·λ^t·(1 + o(1)) with some c > 0, and λ ≈ 1.2124522620 is the same for all these circles. So is the share of every stretch of runs, of any length, in the limit.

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

## Slip 2

> **Theorem (slip 2).** The theorem holds for S = 2 as well, with λ ≈ 1.264767044754.

This is the growth factor of the start 132 for S = 2, of [degree 13,697](README.md#the-proofs-for-s--1-2-and-3). That a circle which a step changes grows at least exponentially is again a [draft proof](FROZEN_PIECES.md#slips-2-to-5). The proof is the one above, with other numbers and one new point.

**What changes with S.** The block of run j depends on the runs j to j + S + 1. So an odd stretch has its parent among S + 2 places, here j to j + 3, and we take the first odd one again. It has at most 2(S + 2) = 8 children. A state needs at least S + 1 = 3 known runs on each side.

**Step 1.** **[Finite]** Of the stretches of 20 runs, 1,084,316 are left. With the odd stretch of 14 runs at place 3 there are 517,857 states. V₂₀₀ ≤ 3,475, and there is b with whole values up to 19, Φb ≤ b and V₂₂₀ ≤ V₂₀₀ + 20b. So D₁₄(t) ≤ C(1 + t).

**Step 2.** **[Finite]** With 4 known runs on the left and 3 on the right:

| m → n | Normal stretches of n runs | States | τ |
|---|---|---|---|
| 14 → 16 | 238,560 | 631,772 | 47 |
| 16 → 18 | 301,058 | 233,413 | 22 |
| 18 → 22 | 435,409 | 503,900 | 12 |
| 22 → 27 | 608,813 | 356,819 | 8 |
| 27 → 35 | 889,318 | 534,199 | 6 |
| 35 → 45 | 1,242,832 | 434,947 | 4 |
| 45 → 55 | 1,598,382 | 255,063 | 3 |
| 55 → 70 | 2,133,271 | 420,264 | 3 |
| 70 → 90 | 2,848,039 | 512,773 | 3 |

So D₉₀(t) ≤ C(1 + t), for some C that depends on the circle.

**The new point: the main list is not one piece.** It has 2,848,039 stretches. **[Finite]** Of these, 2,847,954 form the *core* K: each is reached from every other one, and the lengths of the closed ways have no common divisor. The other 85 come from the core and never lead back to it, and each has at most one descendant among the 85 after any number of steps. 28 of them form a loop, in which each gives exactly the next. The other 57 enter it after at most 21 steps. For slip 1 there is nothing outside the core.

Let x_t count the stretches in K, y_t the 85 others, and let M be the matrix of K alone, with the largest eigenvalue λ.

*Step 3: stretches of the core occur.* **[Finite]** All 85 stretches outside K begin with a run of 1s. Neighbouring runs have different digits, so at most half of the N runs of a circle are runs of 1s. Every other run begins a stretch of K or an odd one. So at least N/2 − D₉₀(t) stretches of K occur, and that is positive from some time on, as N grows exponentially. (This argument is ChatGPT's.)

*Step 4.* Nothing outside K gives a stretch of K, except the odd ones. So x_t₊₁ = M·x_t + e_t with |e_t| ≤ 2C(1 + t), and as before λ^(−t)·x_t converges to a positive multiple of the right eigenvector of M. For the others y_t₊₁ = P·y_t + B·x_t + e′_t. Here B says what the core gives them, and |e′_t| ≤ 2C(1 + t). The powers of P are bounded and λ > 1, so λ^(−t)·y_t converges too, to the same multiple of a fixed vector, the sum over j ≥ 0 of λ^(−j−1)·P^j·B applied to the eigenvector of M. As D₉₀(t)·λ^(−t) goes to 0, the number of runs is c·λ^t·(1 + o(1)) with c > 0, and all shares have the same limits in all these circles. ∎

*Every length.* **[Finite]** For S = 2 the blocks of the first 87 runs of a stretch in E give at least 94 known runs from the last run of the first block on. So the lemma holds with 90 + 4j in place of 90 + 2j, by the same proof, and the rest does not change. Here v is the limit of the shares on all of E.

**The checks for slip 2.** [odd_slips.cpp](code/growth/odd_slips.cpp) is odd.cpp for any slip. [odd_slips_second.cpp](code/growth/odd_slips_second.cpp) is ChatGPT's odd_third.cpp, which Claude changed so that it works for any slip. So the two share no code, but the changes in both are Claude's. The second compares stretches in full. [slip_2_third.cpp](code/growth/slip_2_third.cpp) is ChatGPT's own. It checks the main list, its pieces and the 85, but not steps 1 and 2, and proves 1.264767044754373972627 < λ < 1.264767044754373972636 with whole numbers. All counts of stretches and states and all τ agree. For S = 1 both give the numbers above again.

**[Empirical]** 200 random growing circles for S = 2, followed to a million runs: 108 had no odd stretch of 90 runs, and the others had at most 867.

[slip_2.sh](code/growth/slip_2.sh) runs all finite checks with one of the programs, four at a time, in 3 to 5 minutes and up to 9 GB. The slow checks are `slipped-digits-one-rate-2-first`, `-2-second`, `-2-third` and `-2-test`, and the outputs are in [data/growth/results_slip_2.txt](data/growth/results_slip_2.txt).

## Very long stretches

This part is ChatGPT's as well; Claude checked it. It is for S = 1 and S = 2. The section on every length is about one fixed length. The lengths may also grow with the circle.

> **Theorem.** Let N_t be the number of runs of a growing circle, and let the lengths n_t ≥ 1 be such that n_t/N_t → 0. Choose a run at random, each with the same chance, and read n_t runs from there. Let P_t be the distribution of what is read. For every length n there is a distribution μₙ, the same for all growing circles of that slip, such that the total variation distance between P_t and μ at length n_t goes to 0.

So even stretches of N/ln N runs have nearly the same statistics in all of them, taken all together.

*Proof.* Let A be the matrix of the main list E, all of it, and v ≥ 0 its eigenvector for λ with sum 1. Let x_r count the stretches of E after r steps, so that x_r/(cλ^r) → v and N_r/(cλ^r) → 1. Let ε_r be the least upper bound, from step r on, of the sum of the two errors. The norm |·| is the sum of the absolute values. C is the least upper bound of |λ^(−j)·A^j·e_a| over all j and all a in E, where e_a stands for one stretch a. It is finite, as λ is a simple eigenvalue and the only one of that size.

*Blocks.* Let t = r + j. Every run at time r has a block of descendants at time t, and these blocks fill the circle in order. If a stretch a of E begins at the run, its block W(a) depends on a and j only, and has |A^j·e_a| runs. Let H be the matrix whose column a counts the stretches of n runs that lie completely inside W(a). Its column sums are max(0, |W(a)| − n + 1), at most Cλ^j. Put Q = λ^(−j)·H·v. As A^j·v = λ^j·v,

> 0 ≤ 1 − |Q| ≤ (n − 1)·λ^(−j).

*Compare the circle with Q.* Let P be the true distribution of stretches of n runs at time t, and F = H·x_r/N_t the part of it that lies completely inside the blocks of stretches in E. So 0 ≤ F ≤ P. Let r be so large that N_t ≥ cλ^t/2. Then |F − Q| ≤ 2(C + 1)·ε_r, for all j and n. What F leaves out, also in odd blocks and across borders, is only what is missing to the sum 1:

> |P − Q| ≤ 1 − |F| + |F − Q| ≤ (n − 1)·λ^(−j) + 4(C + 1)·ε_r.

*The limit.* For fixed j and n let r → ∞. Then P tends to the limiting shares μₙ of the section on every length, so |μₙ − Q| ≤ (n − 1)·λ^(−j). Together, for all j and n and all large r,

> ½·|P − μₙ| ≤ (n − 1)·λ^(−j) + 2(C + 1)·ε_r.

Now take r as the whole part of ½·log_λ(λ^t/n_t), and j = t − r. As n_t/λ^t → 0, r → ∞ and n_t·λ^(−j) ≤ √(n_t/λ^t) → 0. ∎

The point is that no bound depends on the number of possible stretches, which grows with n.

## The checks for slip 1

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

- The same for slips 3 to 5. The same method may work, but the main lists are much larger: about 134 million stretches of 90 runs for S = 3. Shorter windows, or a proof for all slips at once, would be needed. What the odd places turn into, for S = 1 to 4, is [measured here](PULSES.md).
- What is the loop of 28 stretches for S = 2, and do larger slips have such loops?
- Circles with digits of 4 or more.
- What decides the constant c?
