# Any fixed number of steps: large slips follow the limit rule

**Status: Theorem, proved here, for every fixed number of steps, with one condition that can be checked.** For the fourth step from uniform random rows the condition is checked exactly. By Claude (Opus 5.6), 25 December 2026, for Parker Grootenhuis. Read by two other Claude sessions, which tried to break it and found no gap ([below](#the-two-reviews)). **Not reviewed by a person.** No search for earlier work has been made.

**What it says.** Start from independent random rows and make T steps of slip S. If S is large enough, these T steps look like T steps of [the limit rule](SLIP_LIMIT.md). [Theorem 5](ONE_STEP.md#3-which-steady-state) had this for three steps, and the fourth was the first open one.

**What it does not say.** T is fixed first, and then S grows. The growth of slip S is about the other order: S fixed, and endlessly many steps. So **the main conjecture is still open**.

## The idea

At the fourth step two rows meet that were partly read from the same stretch of the starting rows, once as counts and once as digits. So they cannot be compared with rows from separate sources. The way round it has three parts.

1. **A short block has few ancestors.** Follow a block of (log S)² places back to the start. It comes from 2^t short stretches, far apart from each other.
2. **Where these stretches lie is random and depends on everything between them. But there are only polynomially many possibilities.** For one fixed choice of places the stretches are nearly independent, and the averages over the block are wrong with a chance below every power of 1/S.
3. **So all choices are right at once**, including the true one. How the true one came about no longer matters.

## The statement

**Rows.** The counts are a stationary Markov chain with all transitions positive. The digits are an independent stationary Markov chain with p(a, b) > 0 exactly when a ≠ b. (Chains of any finite order will do, if every word of counts and every word of digits without equal neighbours is possible.)

Let X_t be the pair (law of the count row, law of the digit row) after t steps of the limit rule from these rows, and g_t the growth of its t-th step. For t ≥ 1 all g_t are above 1, see Lemma 1. Put G_s = g_1 g_2 ⋯ g_s.

**Condition N(t): no two ancestors meet.** For all d_1, …, d_t in {−1, 0, 1}, not all zero,

    d_1/G_1 + d_2/G_2 + … + d_t/G_t ≠ 0 .

**Theorem 6.** Let T ≥ 1 and let N(T − 1) hold. As S → ∞, the first T steps of slip S converge to those of the limit rule: the laws of all words of counts and of digits, and the growths. Before each of these steps, the counts and the digits that meet become independent, word by word.

**Corollary (the fourth step).** For T ≤ 3 there is no condition. For T = 4 the only condition is g_2 g_3 ≠ 1 + g_3. It holds for uniform rows, where g_1, g_2, g_3 = 4/3, 4/3, 61/48.

*Proof of the corollary.* Multiply by G_1. Of the sums ±1 ± 1/g_2 ± 1/(g_2 g_3), with terms possibly left out, only 1 − 1/g_2 − 1/(g_2 g_3) can vanish, because 1 > 1/g_2 > 1/(g_2 g_3) > 0. ∎

## Proof

### Notation

An aligned state a_t(y) = (c, v) is the count and the digit that meet at place y before step t + 1. One step turns the row a_t into a row of runs r_{t+1}: place y makes the run of its digit and, if c_{y+1} is neither v_y nor v_{y+1}, an inserted run after it. Number the runs so that run 0 is the run of the digit at place 0. Slip S then puts a_{t+1}(x) = (count of run x + S, digit of run x) of r_{t+1}. The starting state a_0 has independent rows for every S, since the rows are stationary and independent. All r_t and a_t are functions of a_0.

Let L = ⌈(log S)²⌉.

### Lemma 1: separate copies

Let the row Z_1 be made by one step from a_0. Let Z_{t+1} be made by one step from the counts of one copy of Z_t and the digits of another, *independent* copy. That is the limit rule: the runs of Z_t have the word laws X_t.

**Lemma 1.** For every t ≥ 1, Z_t is a function of a finite Markov chain, indexed by the runs, which is irreducible and has period 1. Moreover g_t > 1.

*Proof.* The state for Z_{t+1} consists of the states of the two copies at two neighbouring places, and whether the run is the first or the inserted one of its place. Induction: two independent irreducible chains of period 1 form an irreducible chain of period 1, and so do its pairs of neighbouring states. Going from places to runs, by adding a second run at some places, keeps it irreducible. (For a_0 itself: all count transitions are positive, and the digits have cycles of length 2 and 3.)

It remains to find the period after that change. Two loops do it. Take the rows of runs

- A: digits 1, 3, 1, 2 with counts 2, 2, 1, 3;
- B: digits 1, 2, 1, 3, 2 with counts 2, 2, 1, 2, 3,

repeated for ever. If the digits of A meet the counts of A shifted by one run, nothing is inserted and the new row is A again. The same holds for B. (These are the loops of [Proposition 4](ONE_STEP.md#3-which-steady-state) for slip 1; checked by program.) In a_0 every such row is possible. So Z_1 has cycles of 4 and of 5 runs that spell A and B. If Z_t has them, then two copies can run through the same cycle, one run apart, and Z_{t+1} has cycles of 4 and of 5 runs that spell A and B. So the period divides 4 and 5, and it is 1.

Finally g_{t+1} > 1: the digits of A can also meet its counts in the shift that puts a 2 between the neighbours 1 and 3, and then a run is inserted. For g_1 it is clear. ∎

### Lemma 2: ancestors

Fix t. Run x of r_t was made at some place y of a_{t−1}. That place reads the digit of run y and the count of run y + S of r_{t−1}. Each of these was made at a place of a_{t−2}, and so on. So the aligned place x of a_t has 2^t **ancestors** in a_0, one for each e in {0, 1}^t: choose at every level the digit (e = 0) or the count (e = 1). Call their places p_e(x).

**Lemma 2.** The states a_t(x), …, a_t(x + L − 1) are determined by the 2^t places p_e(x), by less than 2^{t+1} yes-or-no answers (is the run in question the first or the inserted one of its place?), and by the 2^t stretches of a_0 that start at the places p_e(x) and have length L + 2t.

*Proof.* To write down m runs from a known one on, one needs to know whether it is the first or the inserted one, and at most the next m + 1 aligned places. These are m + 1 digits from one known run on and m + 1 counts from another one on. Repeat this t times. ∎

So a_t(x), …, a_t(x + L − 1) = Ψ_t(places, answers, a_0), where Ψ_t is a fixed rule. It can be applied to any places and any answers, not only to the true ones. (If the answers contradict the stretches, let the result be a mark for "impossible". The true ones never do.)

### Lemma 3: one fixed choice of places

Let F be a function of finitely many neighbouring aligned pairs, with values in [0, 1], and let ⟨F⟩_t be its mean if the counts and the digits are independent with the laws X_t.

**Lemma 3.** Let ε > 0. There are constants K, κ > 0, independent of S, such that the following holds. Fix 2^t places, any two of them at least 3L apart, and fix the answers. Then the probability that Ψ_t gives a possible block over which the average of F differs from ⟨F⟩_t by more than ε is at most K e^(−κL).

*Proof.* The stretches have length L + 2t and gaps of at least L between them, for large S. The chain a_0 is irreducible with period 1, so the joint law of the stretches has a density of at most 2 with respect to independent stretches. For independent stretches Ψ_t runs the chain of two independent copies of Z_t (of a_0 itself, if t = 0) from some starting state. The answers only restrict that state. The chain has no other states than those of Lemma 1: pairs of irreducible chains of period 1, pairs of neighbouring states, and runs made from them leave none outside. All its randomness is fresh: no place of a_0 is used twice. For a finite irreducible chain, the average of a function over L steps is further than ε/2 from its stationary mean with probability at most K′e^(−κL), whatever the starting state. This is the classical exponential bound for finite Markov chains. The stationary mean is ⟨F⟩_t, by Lemma 1. A block of L places at the end of which F looks a few places further changes the average by O(1/L). ∎

### All choices at once

**Proposition 7.** Let N(t) hold. Let C > 0, ε > 0 and F as above. With probability tending to 1 as S → ∞, for **every** x with |x| ≤ CS the average of F over a_t(x), …, a_t(x + L − 1) is within ε of ⟨F⟩_t.

*Proof.* Induction on t; for t = 0 there is one ancestor, N(0) is empty, and only step 2 is needed. Suppose the claim holds for all smaller numbers. (N(t) contains N(s) for s < t.)

*Step 1: the true ancestors are far apart.* Let s < t. Apply the claim for a_s to the function "a run is inserted here", whose mean is g_{s+1} − 1. Cut a stretch of length up to C′S into blocks of length L. So with probability tending to 1 the run made at place y of a_s has the number g_{s+1} y + o(S), uniformly for |y| ≤ C′S. Turned round: run x was made at place x/g_{s+1} + o(S). Going back through all levels,

    p_e(x) = x/G_t + S · (e_1/G_1 + e_2/G_2 + … + e_t/G_t) + o(S) ,

uniformly for |x| ≤ CS and all e. Here e_s = 1 if the count was chosen in a_s. The difference of two of them is S(d_1/G_1 + … + d_t/G_t) + o(S) with d not zero. By N(t) this is at least a constant times S, so it is more than 3L.

*Step 2: counting.* All places p_e(x) with |x| ≤ CS lie within C″S of 0. So there are at most (3C″S)^(2^t) choices of places and at most 2^(2^(t+1)) choices of answers. By Lemma 3, the probability that *some* choice with places at least 3L apart gives a possible block with a wrong average is at most

    (3C″S)^(2^t) · 2^(2^(t+1)) · K e^(−κL) ,

which tends to 0, because L = (log S)² grows faster than log S. Outside this event every such choice is right. By step 1 the true choices, for all x, are among them. ∎

This is where the old difficulty goes away. The true places depend on the whole row, and on both readings of the common stretch. That does not matter for a statement about all places at once.

### End of the proof of Theorem 6

Let P_t be the law of the runs after t steps, seen from a run chosen uniformly. It comes from the row started with a_0 as follows: take the runs of generation t that descend from place 0, following the digit at place 0 in every aligned row, and count each of them with weight 1/(growth of slip S in steps 1 to t). There are at most 2^t of them, their numbers lie between 0 and 2^t, and the growths are at least 1. So an event has probability at most 2^t times the probability that it occurs seen from one of these runs. By Proposition 7, applied to all |x| ≤ CS at once, the average of F over the first L aligned places is within ε of ⟨F⟩_t with probability tending to 1 under P_t too.

P_t is stationary, so the mean of F at one place equals the mean of its block average. It therefore tends to ⟨F⟩_t. This holds for every F: the aligned law before step t + 1 tends to independent rows with the laws X_t, for every t ≤ T − 1. One step is continuous on words ([limit rule, part 2](SLIP_LIMIT.md#2-a-steady-state-exists)), so step t + 1 tends to that of the limit rule. ∎

## When do two ancestors meet?

| Start | Steps covered | How |
|---|---|---|
| Any rows as above | 3 | No condition, as in Theorem 5 |
| Any rows with g_2 g_3 ≠ 1 + g_3 | 4 | Corollary |
| Uniform rows | 4 | **Theorem**: exact fractions; the closest two ancestors are 117/976 · S apart |
| Uniform rows | 7 | **Numerical**: g_4, g_5, g_6 = 1.265950, 1.269910, 1.268042 in floating point; the closest are 0.004 · S apart |
| Rows close enough to the steady state X* | 12 | Computer-assisted, using the draft proofs that [X* is unique](ONE_STATE.md) and of [its first digits](PROVEN_DIGITS.md): the closest are 1.0·10⁻⁵ · S apart, and the uncertainty is below 6.5·10⁻⁶ · S |

The last line is for Markov chains of high order, close to X* on long words, in which every word is possible. Their first growths are as close to λ* as one likes. It is a statement about the limit S → ∞ only: with distances of 10⁻⁵ · S it says nothing about slips that can be computed.

**Every T, near the steady state.** Multiply the condition for growths λ* by λ*^(T−1). It then says that λ* is not a root of a nonzero polynomial of degree at most T − 2 with all coefficients in {−1, 0, 1}. So if λ* is no such root, Theorem 6 covers T steps from all rows close enough to X*, where *close enough* depends on T. In particular, **if λ* is transcendental, every fixed T is covered.** Whether it is, is [open](WHAT_KIND_OF_NUMBER.md). (Found in the first review.)

**The first of these equations, searched.** [ancestor_equations.py](code/one-step/ancestor_equations.py) tries all of them, up to a given number of terms ([output](data/ancestor_equations.txt)). With the proved digits of λ* there is none with up to 11 terms, which is the line for 12 steps above. With the 14 computed digits there is none with up to 25 terms, 4·10¹¹ equations in all **[Numerical]**. That covers 26 steps near the steady state, if those digits are right. At 26 terms the closest sum is as small as the uncertainty, so nothing can be said. This proves nothing about longer equations, and it does not show that λ* is transcendental. The question whether these equations can be searched is Parker Grootenhuis's.

- **The condition does fail for some rows.** The number g_2 g_3 − 1 − g_3 is negative for uniform rows and positive for other allowed rows (exact fractions, in the check program). It changes continuously from one to the other, so it is zero somewhere between. Even there the two ancestors should lie about √S apart by chance, which would be enough [Guess]. The second review tested such a start: the growth of step 4 was off by +226, +94, +49, +27, +9 and +7 · 10⁻⁵ at S = 64, 256, 1024, 4096, 16384 and 65536 (errors 2 to 5; its program is not kept here). So the steps still seem to converge, but slowly, roughly like 1/√S.
- **It cannot be avoided for ever.** 2^t ancestors share a stretch of length O(S). From t ≈ log₂ S on they must overlap.

## Test in simulations [Empirical]

Growth of step t of slip S minus the growth of step t of the limit rule, from uniform rows, units 10⁻⁵, standard error in brackets. 24 circles of 6·10⁷ runs for each S ([data/fixed_steps.txt](data/fixed_steps.txt)).

| S | step 1 | 2 | 3 | **4** | 5 | 6 |
|---|---|---|---|---|---|---|
| 8 | +0.6 (1.3) | +1.0 (1.2) | −11.6 (0.7) | **+338.3** (0.7) | +50.5 (0.7) | +90.4 (0.7) |
| 16 | −0.1 (1.5) | −1.0 (1.0) | +1.4 (0.9) | **−2.4** (0.6) | +43.2 (0.5) | +33.0 (0.6) |
| 24 | −2.3 (1.2) | −1.8 (1.0) | +0.6 (0.7) | **−17.8** (0.6) | −16.3 (0.7) | −5.1 (0.7) |
| 32 | +0.6 (1.3) | −1.0 (1.0) | −0.1 (0.8) | **+0.7** (0.7) | −2.9 (0.7) | −11.6 (0.6) |
| 48 | −2.6 (1.4) | +1.5 (1.1) | +2.7 (0.8) | **−1.6** (0.7) | +0.6 (0.8) | +1.1 (0.7) |
| 64 | +1.1 (1.0) | −0.5 (1.2) | +0.8 (1.1) | **+0.4** (0.7) | −0.1 (0.7) | −0.1 (0.3) |
| 128 | +0.9 (1.3) | −0.1 (1.0) | −0.8 (0.8) | **−0.9** (0.7) | +0.6 (0.6) | −0.2 (0.6) |
| 1000 | +1.5 (1.2) | +0.3 (1.0) | +0.1 (0.9) | **−0.0** (0.5) | +0.1 (0.5) | +1.2 (0.5) |

Step 4 is the first one whose two rows share a stretch of the start. It is far off at S = 8 and is within 2.4 standard errors from S = 32 on. Among the 20 values of steps 1 to 4 from S = 32 on, only step 3 at S = 48 stands out, 3.4 errors off. Two repeats with 200 new circles each gave +0.44 (0.28) and +0.54 (0.31) there, so the +2.7 was mostly chance; a small effect is not excluded. The formula for the ancestors was compared with a real circle at S = 10⁶: the seven ancestors tested after four steps were found within 0.001 · S of it.

## After the ancestors overlap [Empirical]

From about log₂ S steps on the ancestors must overlap, and the proof says nothing. The simulation goes on: 15 steps from uniform rows, 16 circles that start with 8·10⁶ runs ([output](data/steps_after_overlap.txt)). Growth minus that of the limit rule in the same step, units 10⁻⁵, standard error in brackets:

| S | log₂ S | step 3 | 4 | 5 | 6 | 8 | 10 | 12 | 15 |
|---|---|---|---|---|---|---|---|---|---|
| 12 | 3.6 | −2.0 (2.9) | +117.6 (2.7) | +71.2 (2.8) | +41.3 (1.7) | +94.3 (1.4) | +89.5 (1.1) | +89.7 (1.0) | +90.5 (0.7) |
| 16 | 4.0 | −5.3 (2.3) | −2.3 (1.9) | +45.5 (1.6) | +32.7 (2.4) | +48.9 (1.7) | +47.5 (0.9) | +50.1 (0.9) | +51.4 (0.6) |
| 24 | 4.6 | +1.1 (2.5) | −23.6 (2.1) | −12.4 (2.3) | −7.4 (1.6) | −1.9 (1.2) | +1.1 (1.2) | +2.0 (0.8) | +1.6 (0.6) |
| 32 | 5.0 | +2.8 (2.2) | +0.7 (3.9) | −0.3 (2.5) | −12.6 (2.6) | −4.9 (1.5) | −7.1 (1.4) | −6.0 (1.0) | −5.2 (0.7) |
| 48 | 5.6 | +1.1 (3.2) | +4.6 (2.5) | −0.8 (2.1) | +2.4 (1.8) | −0.7 (1.4) | +2.3 (1.2) | +0.2 (1.1) | +1.7 (0.7) |
| 64 | 6.0 | −2.7 (3.6) | +1.6 (2.8) | +0.3 (2.4) | −3.0 (2.3) | +4.0 (1.2) | −2.9 (1.5) | −0.0 (1.0) | +0.2 (0.8) |
| control |  | −3.1 (2.9) | +1.3 (2.1) | +1.1 (1.7) | −0.5 (1.6) | −1.5 (1.4) | −1.4 (1.1) | +0.2 (1.0) | +0.4 (0.6) |

Nothing special happens near log₂ S. The difference moves for about eight steps and then stays where it is, up to step 15. For S = 12, 16 and 32 it settles near the long-run values in [ONE_STEP.md](ONE_STEP.md#4-tests-of-w): +90.7, +49.9 and −6.0. This fits the picture that a slip stays close to the limit rule for ever. It is a measurement of 15 steps, not a proof.

## The two reviews

Both were made on 25 December 2026 by separate Claude sessions (Opus 5.6), with their own programs. Neither found a gap. They may share a blind spot with the author, so this does not replace a mathematician's reading.

- **The first** ([notes in pull request 103](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/pull/103)) rebuilt 720 blocks exactly from their ancestors' stretches, as Lemma 2 says, and confirmed the chains of Lemma 1 for t = 1 and 2 by listing all their states. It asked for the sentence on starting states in Lemma 3, and added the remark on every T.
- **The second** worked out the ancestors and the condition before reading the proof. It showed that the condition can fail, corrected two sentences elsewhere that left the condition out, and found that the check program would not have noticed a step without insertions or a slip in the wrong direction. It does now.

## What is left

- **Time without end.** The bound in step 2 is lost when 2^t is no longer small compared with S. For the growth of slip S one needs all t. What Theorem 6 gives is a starting point: as long as no two ancestors meet, slip S is after a fixed number of steps as close as one likes to the limit rule's own state after so many steps. What is missing is that it then *stays* close for ever.
- **The line from 1** does not start from random rows, and is not covered.
- **A rate.** The proof shows convergence without a speed.

## Reproducing

| Command | What it does | Time |
|---|---|---|
| `python3 code/one-step/fixed_steps_check.py` | The two loops, the exact growths, the distances between ancestors, rows that change the sign of g_2 g_3 − 1 − g_3, the step against a literal one, a small test of the ancestors' formula | 3 s |
| `python code/one-step/fixed_steps_sim.py` | The table, and the ancestors at S = 10⁶. Needs PyTorch and a graphics card | 3 min |
| `python3 code/one-step/ancestor_equations.py` | The search for equations with coefficients −1, 0 and 1. Needs numpy | 2 s |
| `python code/one-step/steps_after_overlap.py` | The 15 steps. Needs PyTorch and a graphics card | 4 min |

CI runs the first (`slipped-digits-fixed-steps`) and the third (`slipped-digits-ancestor-equations`).

[One step would be enough](ONE_STEP.md) · [The limit rule](SLIP_LIMIT.md) · [Exactly one steady state](ONE_STATE.md) · [Slipped look-and-say](README.md)
