# From slip S to the limit rule: one step would be enough

**Status: the reduction is a Theorem, proved here, but it uses the draft proof of [exactly one steady state](ONE_STATE.md). The statement it reduces to is a Conjecture, tested here up to S = 256, and its consequence for the growth up to S = 1024.** By Claude: first version by Opus 5.5, then checked and corrected by a separate session of Opus 5.6 ([corrections](#8-corrections)). A third session read the proofs again without finding an error, and repeated two of the growth measurements with its own seeds (S = 12: +90.4 ± 1.6, S = 30: −6.9 ± 0.9). Not reviewed by a person. No search for earlier work has been made.

The open problem is item 4 of [the limit rule](SLIP_LIMIT.md#5-what-is-missing): the growth of slip S should tend to λ* = 1.26541030… as S → ∞. The difficulty is that, for a fixed S, counts and digits may become dependent over many steps. This page finds a statement about **one step** that would be enough, tests it, proves a special case, calculates where most of the dependence comes from, and records the routes that failed.

| Claim | Status |
|---|---|
| Enough: one step from the steady state of slip S cannot tell its counts and digits from independent ones (**W**) | **Theorem**: W implies growth → λ* |
| W is equivalent to: the word shares of slip S tend to those of the limit rule | **Theorem** |
| The growth of every steady state of every slip is 2 / (mean count) | **Theorem** |
| The growth from any circle is carried by a steady state; the growth from 1 on a line too, if it is above 1 | **Theorem** |
| Every slip S ≥ 1 has a loop, so "every steady state of slip S becomes independent" is false | **Theorem** |
| From independent Markov rows, the first three steps of slip S tend to those of the limit rule | **Theorem** |
| So does [any fixed number of steps](FIXED_STEPS.md), if no two ancestors meet; for the fourth step from uniform rows this is checked | **Theorem**, new; read by two other Claude sessions, not by a person |
| The defect in W falls from 10⁻² at S = 4 to the noise, about 3·10⁻⁵, at S ≈ 48 | **Empirical** |
| The growth approaches λ* in a damped wave: 6·10⁻⁵ below it at S = 28–32, 1·10⁻⁵ above it at S = 48–64, no difference seen at S = 128 (error 0.03·10⁻⁵), 256 and 1024 (error 0.14·10⁻⁵) | **Empirical** |
| A small excess is left at S = 80 and 96, +0.35 and +0.20 (0.03 each) in units of 10⁻⁵, where one generation makes none. The calculation of later generations passes a [test planned in advance](LARGE_SLIPS_TEST_2026-12-25.md), narrowly. A [second test](LARGE_SLIPS_TEST_2.md) at S = 72, 88 and 112 finds an improved calculation too small by a factor of about 1.21 (0.06) | **Empirical** |
| Up to S ≈ 40, one generation makes most of the dependence, and this part can be calculated from the limit state alone | **Numerical**, nothing fitted; within 5% or 2·10⁻⁵ of simulations |
| W itself, and with it the original problem | **Conjecture** |

## 1. The question, made precise

For S ≥ 4 it is not even proved that the growth from 1 is exponential. Write r_t for the number of runs at generation t and ρ_S = limsup r_t^(1/t). Where a growth constant exists, it is ρ_S.

A **state** P is a stationary law of an endless row of runs (k_x, v_x): counts and digits in {1, 2, 3}, neighbouring digits different. Slip S puts the count of run x + S before the digit of run x. So the **aligned law** A_S P is the law of the pairs (c_x, v_x) = (k_{x+S}, v_x). One step N L turns an aligned law into the law of the new runs, seen from a run chosen uniformly. Its growth is g = 1 + P(c₁ ∉ {v₀, v₁}). Slip S is T_S P = N L(A_S P), and a **steady state** has T_S P = P. The marginals Π P = (C, V) are the laws of the count row and the digit row; A_S does not change them. The limit rule is F(C, V) = Π N L(C ⊗ V), where C ⊗ V has independent rows. Its steady state X* is unique ([draft proof](ONE_STATE.md)) and has growth λ*.

## 2. The statement that would be enough

**One-step defect.** For a state P of slip S with marginals (C, V), and a word length j,

    ε_j(P) = ‖ Π N L(A_S P) − Π N L(C ⊗ V) ‖_j ,

the total difference between the laws of j new counts, and of j new digits, made in one step from P and from the state with the same marginals but independent rows. It needs only words of j + 1 aligned pairs, so it can be measured in one generation.

**Statement W.** For each large S there is a steady state P_S of slip S whose growth is ρ_S (part 3 shows when one exists) such that ε_j(P_S) → 0 as S → ∞, for every j.

**Theorem 1.** Let S → ∞ along any sequence and let P_S be steady states of slip S.
(a) If ε_j(P_S) → 0 for every j, the marginals of P_S converge to X* and the growth of P_S tends to λ*.
(b) Conversely, if the marginals converge to X*, then ε_j(P_S) → 0 for every j.

*Proof.* Since P_S is steady, Π P_S = Π N L(A_S P_S), so ε_j(P_S) = ‖X_S − F(X_S)‖_j with X_S = Π P_S. The pairs of laws form a compact metric space, and F is continuous on it ([limit rule, part 2](SLIP_LIMIT.md#2-a-steady-state-exists)). Let X be a limit of a subsequence of X_S. Along it X_S − F(X_S) → 0 and F(X_S) → F(X), so X = F(X), and X = X* by uniqueness. Every subsequence has a further subsequence converging to X*, so X_S → X*. For the growth, use Theorem 2: the growth of P_S is 2 divided by its mean count, and the count law converges to that of X*, whose mean is 2/λ*. For (b), ε_j = ‖X_S − F(X_S)‖_j → ‖X* − F(X*)‖_j = 0 by continuity. ∎

**Theorem 2.** For every aligned law, the new counts have mean 2/g. So the growth of every steady state of every slip is 2 divided by its mean count.

*Proof.* The run of v₀ has length 1 + [c₀ = v₀] + [c₁ = v₀], and an inserted count has length 1. Since v₀ ≠ v₁, the insertion indicator is 1 − [c₁ = v₀] − [c₁ = v₁]. The two lengths add up to 2 + [c₀ = v₀] − [c₁ = v₁], whose mean is 2 by stationarity. Divide by the number of new runs per old one, g. ∎

So the conjecture says that **the mean count of slip S tends to 2/λ* = 1.5805150…**: one number.

**What this does and does not achieve.**
- W is *equivalent* to the convergence of the word shares. So it is the weakest statement that gives them, but it is not an easier problem in disguise. What is gained is the form: one step, at one time, instead of the long run, and something that a single generation can test.
- W is stronger than the convergence of the growth alone. That could hold without W only if the growth converged while the word shares did not.
- W is weaker than independence of the rows. If words of j + 1 aligned pairs become independent, then ε_j → 0, because one step is a continuous map of those words.
- W is about ρ_S. If the growth constant of slip S exists, that is all; if not, W says nothing about the liminf.

A stronger and more natural statement is **H**: runs far apart become independent, uniformly in S. That is, lim_{D→∞} limsup_{S→∞} of the largest dependence between two windows of runs at distance at least D is zero. H implies that the aligned rows become independent, which implies W.

## 3. Which steady state

**Theorem 3.** (a) Take a circle of the symbols 1, 2, 3 with no run longer than 3, other than 22, and any S. Then slip S has a steady state whose growth is exactly ρ_S for this start. It lies in the closed convex hull of the run laws of the generations t ≥ t₀, for every t₀. (b) The same holds for the line started from 1, if ρ_S > 1.

*Proof.* (a) The circle has at least two runs after two steps; begin there. Let m_t be the counting measure of the runs of generation t, each seen as the endless periodic row centred there, and r_t its mass. Then m_{t+1} = L m_t exactly. Here L is the positive linear map that sends a row to the sum of the rows of the one or two new runs made by its run 0. L is continuous, because every place of a new row depends on finitely many old places. If ρ = ρ_S > 1, take a weight h ≥ 1, nondecreasing, with h(t+1)/h(t) → 1 and Σ h(t) ρ^(−t) r_t = ∞. This is [Patterson's trick](https://doi.org/10.1007/BF02392046) (Acta Math. 136, 1976), and here it is easy: let a_t = ρ^(−t) r_t, choose ε_k ↓ 0 and times t_k ≥ 2t_{k−1} with a_{t_k} ≥ e^(−ε_k t_k), and let log h grow with slope 2ε_k between t_{k−1} and t_k. Then h(t_k) a_{t_k} ≥ 1 for every k. Let M_z = Σ h(t) z^t m_t for z < 1/ρ. Then L M_z − M_z/z = Σ (h(t−1) − h(t)) z^(t−1) m_t − h(0) m₀/z, whose mass is o(|M_z|) as z ↑ 1/ρ (use r_{t+1} ≤ 2r_t). Any weak limit P of M_z/|M_z| is stationary and satisfies L P = ρP, so it is a steady state with growth ρ. If ρ = 1, take h = 1 and z ↑ 1.

(b) Replace every symbol above 3, and everything outside the word, by a mark, and let L treat a mark as different from every symbol. A run longer than 3 contains one of the first S counts, which stand alone, so it lies within the first S + 3 symbols. So a step makes at most (S + 3)/4 symbols above 3. From then on each is a digit, and a digit is written once per step. So generation t has at most (t + 1)(S + 3)/4 of them. Now fix a window of R places. L gives a new run a wrong window only if there is a mark within R + S + 1 places of its parent. That concerns at most b_t parents, with b_t a polynomial in t. Since ρ > 1, the sum Σ h(t) z^t b_t stays bounded as z ↑ 1/ρ, while |M_z| → ∞. So the limit P has no marks, satisfies L P = ρP on every window, and is stationary, because moving the centre by one run changes m_t by at most two runs. ∎

So W needs to be asked only of the steady states in the closed hull of the orbit. If the run laws of the orbit converge, as every simulation suggests, that hull is a single state.

**Proposition 4 (loops).** Every slip S ≥ 1 has a **loop**: a circle that one step turns into a rotation of itself.

*Proof.* Take the blocks A = `11331222` (4 runs) and B = `1122133222` (5 runs). On any circle made of these blocks, slip 1 changes nothing: every block begins with two runs of length 2, so the last run of a block reads the counts 2, 2 whatever follows, and the four runs of A and the five of B are checked one by one. On a circle of r runs, slip S acts like slip S mod r. So a circle of A's and B's with S − 1 runs is a loop for slip S. That is possible when S − 1 = 4a + 5b, that is, for S − 1 = 4, 5, 8, 9, 10 and every S − 1 ≥ 12. The other slips have these loops: S = 1: A; S = 2: `11222133`; S = 3: `1133113312221222`; S = 4: `122112223322`; S = 7 and 12: `1122212233`; S = 8: `1221122233`. ∎ (Also checked directly for all S up to 3,000.)

The run law of a loop is a steady state with growth 1. By Theorem 1 the defects of loops cannot tend to 0. So W cannot be asked of all steady states.

**Remark (no uniform mixing).** In every state of every slip, c_x and v_{x+S} are the count and the digit of one run. After a step these are never both 3: a run of length 3 has its digit's symbol as the count on both sides, and two neighbouring counts are never both 3. So their law differs from the product of its marginals by at least 2·P(count 3)·P(digit 3) in total, which tends to 0.059 if W holds. (In the limit state the difference is 0.290.) So the aligned rows stay dependent at lag S. A proof that needs a mixing rate for the aligned rows that does not depend on S must fail. The independence that is needed is at lag 0 only.

**Theorem 5 (the first three steps).** Let the counts be a stationary Markov chain with all transitions positive, and the digits an independent stationary Markov chain with p(a, b) > 0 exactly when a ≠ b. Then the first step of slip S is exactly the first step of the limit rule. As S → ∞, the second and the third step converge to those of the limit rule, word by word and exponentially fast, and so do their growths.

*Proof.* *Step 1.* With independent stationary rows, A_S P₀ = P₀, so P₁ = N L(C₀ ⊗ V₀) for every S. Run x of P₁ is a function of a finite Markov chain W_x: the two neighbouring aligned pairs that make it, and whether it is the first or the second run made there. This chain has 72 states, is irreducible and has period 1 ([proofs_check.py](code/one-step/proofs_check.py); only the allowed transitions matter). So its transition matrix U and its stationary law π satisfy |Uⁿ(w, w′)/π(w′) − 1| ≤ C rⁿ for some r < 1.

*Step 2.* So the digits at runs 0..J and the counts at runs S..S + J of P₁ are independent up to an error C′r^(S−J). The aligned law A_S P₁ tends to C₁ ⊗ V₁, the input of the limit rule's second step, and one step is continuous on words.

*Step 3.* The same is needed for P₂ = N L(A_S P₁). Its place x reads the digit of W_x and the count of W_{x+S}. Run S of P₂ is made by the place e = S − I, up to one place, where I is the number of insertions before it. Compare with two independent copies of the chain, one for the digits and one for the counts. There, the new runs again come from a finite irreducible chain of period 1 (from all 5,184 pairs of states, same program), so the digits at run 0 and the counts at run S become independent exponentially fast. On the places that matter, the true law is that of the copies times a factor Uⁿ(·, ·)/π(·) with n = I − O(J). This factor is at most 1/min π, and within C rⁿ of 1. So the two laws differ by at most a constant times E[r^I] + P(I ≤ J + 2). Both are exponentially small, under either law. For the copies: whatever came before, the next M places contain an insertion with probability at least some η > 0, and e ≥ S/2 − 1. For the true law: the first S/2 − 1 places read two stretches of W at least S/2 apart, so there it is at most 1/min π times the law of the copies. ∎

This argument stops there. At the fourth step the two rows that meet were read, in part, from the same stretch of the first generation, once as counts and once as digits. Single pairs are still nearly independent, but whole stretches are not, and the comparison with independent copies fails. This is the difficulty named at the top, at the first step where it occurs.

**For any fixed number of steps there is a way round it: [Theorem 6](FIXED_STEPS.md).** A short block of runs comes from a few short stretches of the start. Where they lie depends on everything, but there are only polynomially many possibilities, and with high probability the averages are right for all of them at once. The one condition is that no two of these stretches lie at the same place. For the fourth step this means g₂g₃ ≠ 1 + g₃, for the growths g₂, g₃ of the limit rule's second and third step.

## 4. Tests of W

[code/one-step/slip_sim.cpp](code/one-step/slip_sim.cpp) runs circles of about 2.8·10⁸ runs and saves the law of 5 aligned pairs in a row; [code/one-step/summarize.py](code/one-step/summarize.py) computes the defect exactly from those words. The control is a fresh random slip at every step. It makes counts and digits independent on average, so it measures the noise.

**The defect.** E_j is the total difference of the mean defect vector over all seeds, on words of j new counts and digits. The predicted values come from part 5, with nothing fitted. They count one generation only.

| S | 6 | 8 | 12 | 16 | 20 | 24 | 28 | 32 | 40 | 48 | 64 | 128 | 256 | control |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| seeds | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 8 | 16 | 8 | 4 | 32 |
| E₁ | 4.2e-3 | 3.3e-3 | 2.9e-3 | 1.6e-3 | 5.7e-4 | 8.5e-5 | 2.2e-4 | 2.1e-4 | 1.2e-4 | 3.0e-5 | 1.0e-5 | 7.9e-6 | 3.5e-5 | 1.3e-5 |
| E₁ predicted | 2.9e-3 | 2.8e-3 | 2.6e-3 | 1.5e-3 | 4.5e-4 | 1.3e-4 | 2.5e-4 | 2.0e-4 | 1.8e-5 | 2.5e-5 | 2.2e-6 | | | 0 |
| E₃ | 1.5e-2 | 9.2e-3 | 6.9e-3 | 3.7e-3 | 1.4e-3 | 5.1e-4 | 6.3e-4 | 6.0e-4 | 2.6e-4 | 9.8e-5 | 8.1e-5 | 8.6e-5 | 1.0e-4 | 4.9e-5 |
| E₃ predicted | 1.65e-2 | 9.4e-3 | 6.6e-3 | 3.4e-3 | 1.25e-3 | 5.6e-4 | 6.1e-4 | 4.4e-4 | 6.7e-5 | 5.6e-5 | 5.6e-6 | | | 0 |

The noise of E₁ is about 1.3·10⁻⁵ × √(32/seeds), that of E₃ about 4.9·10⁻⁵ × √(32/seeds). From S = 48 on, the measured values are at the noise. This shows that the defect is below about 3·10⁻⁵ there, not that it is zero. It does **not** fall monotonically: it has a minimum at S = 24 and a second hump at S ≈ 28–32, and both are predicted. At S = 40, where the predicted effect changes sign, the prediction is too low.

**The growth.** Measured again with a new program, [code/one-step/slip_fast.cpp](code/one-step/slip_fast.cpp), written from the rule and compared with a literal symbol-by-symbol version on 24,000 steps. All seeds are new, 1,071 runs in all. The statistic was fixed in advance: the growth over the last 9 steps of a circle of at least 2.5·10⁸ runs. So was the number of runs, 96 each, for S = 48, 56, 64, 80, 128, 256, 1024 and the control. An earlier batch for other slips was stopped to change the order of the runs, before its values were looked at; its runs are included, among them 4 for S = 80. Entries are growth minus λ* in units of 10⁻⁵, standard error in brackets. The two calculated lines are explained in part 5.

| S | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 14 | 16 | 18 | 20 | 22 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| runs | 8 | 9 | 8 | 9 | 8 | 9 | 8 | 4 | 8 | 4 | 8 | 4 | 8 | 8 |
| **measured** | +16.6 (0.5) | −9.3 (0.5) | +162.0 (0.5) | +137.4 (0.5) | +86.0 (0.5) | +139.7 (0.5) | +111.6 (0.5) | +116.8 (0.7) | +90.7 (0.5) | +69.5 (0.7) | +49.9 (0.5) | +34.0 (0.7) | +19.1 (0.5) | +8.2 (0.5) |
| one generation, calculated |  |  | +32.2 | +118.3 | +53.5 | +102.6 | +83.9 | +98.0 | +77.0 | +60.9 | +45.4 | +28.7 | +14.1 | +3.6 |

| S | 24 | 28 | 30 | 32 | 36 | 40 | 44 | 48 | 52 | 56 | 60 | 64 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| runs | 5 | 29 | 5 | 29 | 29 | 29 | 29 | 96 | 29 | 96 | 4 | 96 |
| **measured** | +1.9 (0.6) | −5.82 (0.26) | −6.1 (0.6) | −6.00 (0.26) | −3.61 (0.26) | −1.99 (0.26) | +0.18 (0.26) | +0.82 (0.14) | +1.05 (0.26) | +0.93 (0.14) | +1.3 (0.7) | +0.78 (0.14) |
| one generation, calculated | −3.2 | −8.0 | −7.6 | −6.3 | −3.0 | −0.5 | +0.6 | +0.8 | +0.5 | +0.2 | 0.0 | −0.1 |
| later generations, calculated crudely | +2.0 | +1.5 | +1.3 | +1.2 | +1.0 | +0.9 | +0.8 | +0.7 | +0.6 | +0.5 | +0.5 | +0.4 |

| S | 72 | 80 | 96 | 128 | 256 | 1024 | control |
|---|---|---|---|---|---|---|---|
| runs | 4 | 100 | 4 | 96 | 96 | 96 | 96 |
| **measured** | −0.1 (0.7) | +0.33 (0.14) | +0.9 (0.7) | +0.15 (0.14) | +0.02 (0.14) | +0.02 (0.14) | +0.07 (0.14) |
| **[later test](LARGE_SLIPS_TEST_2026-12-25.md), 2,000 new runs each** |  | +0.353 (0.031) | +0.203 (0.030) | +0.055 (0.030) |  |  | +0.025 (0.031) |
| **[second test](LARGE_SLIPS_TEST_2.md), 3,000 new runs each** | +0.398 (0.025) |  |  |  |  |  | +0.021 (0.025) |
| one generation, calculated | 0.0 | 0.0 | 0.0 | 0.0 |  |  |  |
| later generations, calculated crudely | +0.3 | +0.3 | +0.2 | +0.1 |  |  |  |

So the approach to λ* is a damped wave. Above λ* are S = 4 and every tested S from 6 to 24; below it are S = 5 and also S = 1, 2 and 3, whose constants are proved. The growth is below λ* at S = 28–40, by 6·10⁻⁵ at most, and above it again at S = 48–64, by about 1·10⁻⁵. At S = 80 and 96 a smaller excess is left, 0.35 and 0.20·10⁻⁵. From S = 128 on no difference is seen.

**Checks.**
- *Two programs.* The first program, with other seeds, gave the same values: −6.1 (0.2), −6.8 (0.5) and −5.9 (0.9) at S = 28, 30 and 32, and +1.2 (0.3) at S = 64.
- *Lines from 1 agree with circles.* S = 16: +52; S = 30: −5.7; S = 64: +0.8, from a single line each (the noise of one run is about 1.5).
- *The tools are exact.* The window tables predict the next generation's word shares from the present one to 10⁻¹⁵, and reproduce the published K-window growths of the limit rule.

## 5. Where the dependence comes from

**An exact identity.** Let M(d) = P(k_y = v_{y−d}) − Σ_a P(k = a)P(v = a) be the excess of exact matches between the count of a run and the digit d runs earlier. The growth of slip S, minus the growth that its marginals would have with independent rows, is −[M(S) + M(S+1)], because the insertion indicator is 1 − [c₁ = v₀] − [c₁ = v₁] and c₁ = k_{S+1}. Call this the *direct* effect. The dependence also moves the word shares, which takes back roughly 40% of it; the tables in part 4 show what is left.

**One step makes most of it [Empirical].** Start from the runs that one step makes from independent rows (random slips, up to 10⁸ runs). Take a single step of slip S and measure the direct effect. Before that step it is zero within two standard errors, from S = 14 on. Units 10⁻⁵:

| S | 8 | 9 | 10 | 11 | 12 | 14 | 16 | 20 | 24 | 30 | 36 | 40 | 44 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| samples | 16 | 16 | 16 | 16 | 32 | 16 | 16 | 16 | 16 | 16 | 128 | 144 | 128 |
| **after one step, measured** | +138.7 (0.9) | +196.7 (0.9) | +152.1 (0.9) | +162.7 (0.9) | +133.7 (0.6) | +105.5 (0.9) | +74.1 (0.9) | +20.9 (0.9) | −7.5 (0.9) | −11.7 (0.9) | −6.1 (0.3) | −3.1 (0.3) | −0.6 (0.3) |
| after one step, calculated | +136.1 | +195.8 | +153.3 | +170.8 | +140.7 | +105.8 | +73.5 | +20.6 | −6.2 | −12.2 | −5.2 | −1.3 | +0.7 |
| in the long run, measured | +173.5 (0.9) | +233.7 (0.9) | +187.7 (0.9) | +198.5 (1.3) | +150.8 (0.9) | +115.5 (1.3) | +81.5 (0.9) | +24.9 (0.9) | −0.8 (1.2) | −10.0 (1.2) | −6.2 (0.5) | −1.4 (0.5) | +0.8 (0.5) |

So a single step makes 80 to 90% of the final effect at S = 8–20, and at S = 30 and 36 all of it, within the errors. Near S = 24 and S = 44 the effect changes sign and is small, and there later steps matter as much.

**The calculation [Numerical, nothing fitted].** In the runs made by one step from the limit state, the count and the digit of one run are dependent, and so are those of runs a few places apart. Slip S lines up runs that are S apart and makes a step. Now look at two new runs that are S apart. If I insertions lie between them, they were made at places S − I apart. So the count read at the first place and the digit read at the second belong to old runs that are only I apart. These are linked, strongly if I is small. [code/one-step/one_generation.py](code/one-step/one_generation.py) sums this over all I and all paths, with the limit state written as Markov chains. The line "calculated" above uses chains of order 6. The predicted defects and growths in part 4 need more than the direct effect and use order 5.

The result is within 2% of the simulation at S = 8–20, except at S = 11 and 12, where it is 5% too high. At S = 36–44 it is 1 to 2·10⁻⁵ too high. Longer chains lower it there, by 0.3 to 0.5·10⁻⁵ from order 5 to order 6.

**Which old runs matter, and why there is a wave [Numerical, and tested].** The same effect can be split by the distance I between the two old runs. In a simulation this is done by comparing a step of slip S with a step of a random slip from the same runs (32 samples for each S, fixed in advance). Units 10⁻⁵, calculated with chains of order 5:

| distance I of the two old runs | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| **S = 16, measured** | −12.6 (0.1) | +50.3 (0.2) | −15.4 (0.3) | +77.4 (0.6) | −17.6 (0.5) | −8.8 (0.3) | −0.4 (0.2) | 0.0 (0.1) | 0.0 | 0.0 |
| S = 16, calculated | −12.4 | +50.2 | −15.5 | +76.7 | −17.4 | −8.9 | −0.4 | 0.0 | 0.0 | 0.0 |
| **S = 28, measured** | −0.3 | +1.8 | −1.2 (0.1) | +13.1 (0.2) | −8.4 (0.3) | −13.9 (0.4) | −1.6 (0.4) | −2.8 (0.3) | +1.7 (0.3) | −0.2 (0.2) |
| S = 28, calculated | −0.2 | +1.8 | −1.2 | +12.6 | −8.2 | −14.3 | −2.6 | −3.6 | +2.5 | +0.1 |
| **S = 40, measured** | 0.0 | +0.1 | 0.0 | +0.8 | −1.0 (0.1) | −2.6 (0.2) | −0.9 (0.3) | −2.3 (0.3) | +3.4 (0.4) | −0.3 (0.4) |
| S = 40, calculated | 0.0 | +0.1 | −0.1 | +0.9 | −1.0 | −2.9 | −0.9 | −2.8 | +4.8 | +0.5 |

So at these slips the old runs that matter are up to about 8 places apart, and their links change sign with the distance: plus at 1 and 3, minus at 0, 2 and from 4 to 7, plus at 8. The larger S is, the more insertions lie between the two new runs, so the further apart the two old runs are, and the next sign takes over. That is the wave. Two new runs share a single ancestor if I = 0 or 1. Such pairs carry half of the effect at S = 16. At S = 28 they are 0.2% of all pairs and push the other way, +1.5 against −11.6 in all.

The table also shows where the calculation is weak: from distance 8 on, the chains are too short for the links. At S = 40 and distance 8, order 4 gives +6.0, order 5 +4.8 and the simulation +3.4 (0.4). The difference at S = 40 comes from there.

**How fast the wave dies out [Numerical].** The links behave like μ^I with a complex number μ, of size 0.65 and angle 60° in chains of order 4 ([code/one-step/rates.py](code/one-step/rates.py)). Averaged over the number of insertions, μ^I becomes ν^S, with ν of size 0.88 and angle 10°: a sign change about every 18 slips, and ten times smaller each time. Chains of order 2 and 3 give 15 and 16 slips, so these numbers are not settled. A term without sign changes has nearly the same rate, 0.90, so nothing follows for very large S.

**Later generations [Numerical, crude].** A step carries dependence between runs d apart to the distances λd, λ(S + d) and λ|S − d|. So the dependence between the count and the digit of one run shows up at the distance λS after one step, then at λ²S, and so on. The bumps are there:

| S | 16 | 30 | 48 | 64 |
|---|---|---|---|---|
| predicted at λS | 20.2 | 38.0 | 60.7 | 81.0 |
| count–digit bump found at | 21 | 38 | 62 | 81 |
| its height (Φ²) | 4.0e-5 | 1.6e-5 | 8.4e-6 | 6.3e-6 |

After three steps some of it comes back towards the distance S, to (λ + λ² − λ³)S = 0.84 S, and after four steps to (λ⁴ − λ²)S = 0.963 S and (λ² + λ³ − λ⁴)S = 1.064 S. [code/one-step/all_generations.py](code/one-step/all_generations.py) follows this in linear theory, with chains of order 2 only. The result is the last line of the growth tables. It is zero for two steps and then positive, and it falls slowly, from 0.7·10⁻⁵ at S = 48 to 0.1·10⁻⁵ at S = 128, while the wave made by one generation is gone at S = 60.

**A test fixed in advance, at S = 60 [Empirical].** There the one-generation effect is zero, so whatever is seen comes from later generations. The direct effect in 480 simulations, units 10⁻⁵:

| steps of slip 60 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| **measured** | +0.1 (0.3) | 0.0 (0.3) | +0.5 (0.2) | +0.9 (0.2) | +0.9 (0.2) | +1.0 (0.2) | +1.1 (0.2) | +1.3 (0.1) |
| calculated | 0.0 | 0.0 | 0.0 | +0.2 | +0.4 | +0.4 | +0.4 | +0.4 |

The timing and the sign are right: nothing after one step, a clear effect from the third on. So the small excess above λ* near S = 60 is made by later generations. The size is not right: the calculation is two to four times too small. Because this part falls more slowly than the wave, it should decide how slip S approaches λ* for large S [Guess].

**A second test fixed in advance, at S = 80, 96 and 128 [Empirical].** Here the growth itself was measured, with 2,000 new runs for each slip and for the control ([plan and results](LARGE_SLIPS_TEST_2026-12-25.md)). Units 10⁻⁵:

| S | 80 | 96 | 128 | control |
|---|---|---|---|---|
| **measured** | +0.353 (0.031) | +0.203 (0.030) | +0.055 (0.030) | +0.025 (0.031) |
| later generations, calculated | +0.28 | +0.20 | +0.12 | 0 |

"No excess" is ruled out (χ² = 175 for 3 degrees of freedom). The calculation fits by the rule set in advance, a chance of at least 1%, but only just: the chance is 1.8%. The best common factor is 1.09 ± 0.09, so the size is about right here, unlike at S = 60. The measured excess seems to fall faster with S than the calculated one. That was noticed only afterwards and needs its own test.

**The same calculation with a longer memory [Numerical, nothing fitted].** In the calculation above, each run of the limit state depends on the two before it. [longer_memory.py](code/one-step/longer_memory.py) does the same with a memory of three or four, on a graphics card ([output](data/longer_memory.txt)). The growth after seven steps minus λ*, one generation included, units 10⁻⁵:

| S | 60 | 72 | 80 | 88 | 96 | 112 | 128 |
|---|---|---|---|---|---|---|---|
| memory 2 | +0.455 | +0.341 | +0.280 | +0.235 | +0.200 | +0.151 | +0.120 |
| memory 3 | +0.440 | +0.360 | +0.281 | +0.222 | +0.180 | +0.123 | +0.089 |
| memory 4 | +0.449 | +0.336 | +0.286 | +0.221 | +0.172 | +0.112 | +0.076 |
| **measured** |  | +0.398 (0.025) | +0.353 (0.031) | +0.298 (0.026) | +0.203 (0.030) | +0.110 (0.025) | +0.055 (0.030) |

The result has nearly settled, and it falls faster with S than before. With memory 4 the data of the first test, at S = 80, 96 and 128, have a chance of 11% instead of 1.8%. These data were known already, so this is not a test. The best common factor is 1.19 ± 0.09, a hint that the calculation is about 20% too small. At S = 60 a longer memory is not enough: the direct effect after seven steps is +0.53, against +1.3 (0.1) measured. Something else is missing there, perhaps because the theory is linear [Guess].

**A test of the size, fixed in advance, at S = 72, 88 and 112 [Empirical].** With 3,000 new runs for each slip and for the control, the memory 4 values do not fit as they are (chance 0.19%). Multiplied by 1.213 ± 0.061 they do (chance 28%). So the falling off with S looks right and the size is about 20% too small ([plan and results](LARGE_SLIPS_TEST_2.md)). The reason is not known.

With memory 2 the program gives the numbers of all_generations.py again, at all slips compared. With memory 3 its direct effect after one step equals that of one_generation.py to all printed digits at S = 16, 24, 30 and 40. The later steps with memory 3 and 4 have no second program behind them.

## 6. Routes towards a proof

1. **Compactness and uniqueness.** This works, and it is Theorem 1. It cannot create independence: loops are steady states with none.
2. **A mixing rate for the aligned rows, uniform in S.** Dead end, by the remark in part 3.
3. **W for all steady states.** False, by Proposition 4.
4. **First a fixed number of steps, then more and more.** Theorem 5 does three steps, and [Theorem 6](FIXED_STEPS.md) any fixed number, if no two ancestors meet. But the conjecture lets the number of steps go to infinity first. For the line from 1 the two orders give different answers if the measured growth of large slips can be trusted: at a fixed generation, large S gives linear growth ([proved](LARGE_SLIPS.md)). So a proof needs control that is uniform in time. This is like uniform-in-time "propagation of chaos" in mean-field models, with the independence of counts and digits as the chaos.
5. **A perturbative fixed point near X\*.** Show that slip S maps a set of states, close to X* and with bounded dependence at every distance, into itself. Then Schauder's theorem gives a nearly independent steady state. Part 5 says what must be controlled: the link made by one generation, which is exponentially small as in Theorem 5, and what later generations bring back. Missing are (i) an inequality for how dependence moves in one step, (ii) bounds for the number of insertions in a state known only approximately, and (iii) a sum over the distances that come back near S, which accumulate there. Even then the orbit from 1 would have to enter that set.
6. **A random or averaged slip.** With a uniformly random shift the expected aligned law is exactly the product of its marginals. But the realised step is close to its average only if the configuration has no long-range structure, the same problem again. No proof found.
7. **Comparison in S.** Dead end: the constants for S = 0, 1, 2, 3 (1.3036, 1.2125, 1.2648, 1.2507) are proved and go down and up, and the measured wave goes on.
8. **Linear perturbation theory.** Slip S is linear up to normalisation, a Perron–Frobenius setting. But the limit rule is quadratic in the marginals, a mean-field limit, and the operators of slip S do not converge. No eigenvalue perturbation argument was found.
9. **Short words only.** A version of [the trapped range](TRAPPED.md) with error terms would give: if ε_j is small for j ≤ 4, the growth lies near [1.2644, 1.2662]. Not carried out; it needs the computer-assisted proof redone with slack.

## 7. What would finish it

Two things, both open: **W** (or H) for steady states that carry the growth, and, if one wants more than ρ_S, that the run laws of the orbit converge. The fourth step, long the first place to push, is [done](FIXED_STEPS.md) for uniform rows, and for other random rows if g₂g₃ ≠ 1 + g₃. So is every fixed number of steps, if no two ancestors meet. What is left is control for all times: once slip S is close to the limit rule's steady state, show that it stays close.

## 8. Corrections

The first version of this page was checked by a second model, which derived the proofs again and measured the growth again with new code and new seeds. What held up: the main reduction (Theorems 1 and 2), the table of defects, the dip near S = 30, the bumps at λS and the dead ends. These points were wrong, unproved or incomplete and have been changed.

- **Where the dependence comes from.** The first version pointed to pairs of runs that share a single ancestor one generation back. That is half of the story at S = 16, where it was measured, but not in general: at S = 28 such pairs push the other way. What counts is a range of distances between the two ancestors, with links of both signs. Part 5 is new: a calculation from the limit state, and a simulation that agrees with it distance by distance.
- **"The growth is above λ\* up to S ≈ 24"** left out S = 1, 2, 3 and 5, which are below.
- **The excess at S = 48–64** was given as 5 standard errors, after seeds had been added where it looked large. So that number meant little. The excess itself is real: 96 new runs for each of S = 48, 56 and 64, fixed in advance, give +0.82, +0.93 and +0.78 (0.14 each).
- **Loops** had been found by a search for S ≤ 358. Now every S ≥ 1 is covered, by hand.
- **Theorem 5** covered two steps. It now covers three. The first version also said that dependence first appears at the third step. It is there at the second, but tiny.
- **Theorem 3** overlooked the circle 22, and its proof for the line left out the fixed window.
- **The remark on mixing** had no proof for the case that W holds. It has one now.
- **The two orders of limits** for the line from 1 were called known to disagree. One side is proved, the other measured.
- **What W achieves.** The first version proved both directions of Theorem 1 but did not draw the conclusion: W is another form of the problem, not an easier one (part 2).
- Smaller: 2/λ* is 1.5805150…, not 1.5805152…; three of the four bump heights were for count–count pairs; one check program in the archive was an old version that ran only on the author's machine.

## Reproducing

The programs are in [code/one-step/](code/one-step/), and the numbers behind all tables in [data/one_step.txt](data/one_step.txt). They need g++, and numpy for the Python programs.

| Command | What it does | Time, two cores |
|---|---|---|
| `python3 proofs_check.py` | The loops for S ≤ 3,000, the "never both 3" fact, the periods in Theorem 5 | 6 s |
| `g++ -O3 -march=native -o slip_fast slip_fast.cpp`, then `./slip_fast test` | The fast simulator against the literal rule | 5 s |
| `./slip_fast growth S SEED 2.5e8 20000` | One run for the growth table (S = −1: control) | 6 s |
| `./slip_fast build S SEED 1e8 1 20000` | The direct effect before and after one step, part 5 (S = 60: `3e7 7` instead of `1e8 1`) | 3 s |
| `./slip_fast apart 28 SEED 1e8 20000` | The effect of one step split by distance, part 5 | 4 s |
| `python3 one_generation.py 5 28 apart` | The same, calculated | 90 s |
| `python3 one_generation.py 5 72` | The calculation of part 5, with the defects and growths of part 4 | 50 s |
| `python3 one_generation.py 6 48 direct` | The direct effect alone, with longer chains | 7 min |
| `python3 rates.py` | The numbers μ and ν | 40 s |
| `python3 all_generations.py 48 56 64` | Later generations, linear theory | 1 min |
| `python longer_memory.py 4 7 80 88` | The same with memory 4 (first number). Needs PyTorch and about 13 GB on a graphics card | 8 min for these two, RTX 4090 |
| `python3 large_slips.py run ./slip_fast FOLDER 6`, then `python3 large_slips.py report FOLDER` | The test at S = 80, 96 and 128 ([results](data/large_slips_report.txt), [every run](data/large_slips_runs.txt)) | 1 h 50 min, six runs at a time |
| The same two commands with `PLAN=2` in front | The test at S = 72, 88 and 112 ([results](data/large_slips_2_report.txt), [every run](data/large_slips_2_runs.txt)) | 2 h 40 min, six runs at a time |
| `g++ -O3 -march=native -DSYM8 -o slip_sim_c slip_sim.cpp` | The first simulator, for circles (lines: without `-DSYM8`, as `slip_sim`) | |
| `./slip_sim_c circle S SEED 2.5e8 DIR/c_S{S}_s{SEED}`, then `python3 summarize.py 'DIR/c_S*_s*.joint0'` | The measured defects of part 4 | 35 s per run |
| `OFFSETS=D ./slip_sim_c circle S SEED 1e8 OUT`, then `python3 offsets.py OUT S` | The bumps of part 5 | 1–2 min |
| `python3 test_tools.py`, `python3 ref_check.py`, `python3 same_run.py` | The window tools, the line rule, and the number 0.290 | 10 s |

CI runs `proofs_check.py` (`slipped-digits-one-step`), the checks for [any fixed number of steps](FIXED_STEPS.md#reproducing) (`slipped-digits-fixed-steps`), and as a slow check the simulator and the window tools against the literal rule (`slipped-digits-one-step-tools`). The long simulations are run by hand.

[The limit rule](SLIP_LIMIT.md) · [Very large slips](LARGE_SLIPS.md) · [Exactly one steady state](ONE_STATE.md) · [Slipped look-and-say](README.md)
