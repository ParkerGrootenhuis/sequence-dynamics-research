# Why the degree is smaller than the number of new stretches

**Status: draft proof, with computer checks.** Asked by Parker, 26 December 2026. Written by Claude. ChatGPT read the proofs and the programs, without running the large computations. It found no gap in the two theorems, corrected what was said about the [large rules](#large-rules), and added the [growth](#what-always-holds) in Theorem 1 and the last step of the one-pattern check. No person has read it. The main idea is [known mathematics](#earlier-work); what is ours is the use for look-and-say and the numbers.

Write down all stretches of n neighbouring runs in the late words of a rule. When n grows by one, a nearly constant number of new stretches appears. In twelve predictions made in advance, the degree was about that number divided by 2 ([PREDICTIONS_2.md](PREDICTIONS_2.md)). [CLOSED_WALKS.md](CLOSED_WALKS.md) proves that the degree is at most that number plus one, if the stretches form one connected graph. Why it is about half was open.

**In short:** the new stretches count *loops* in a graph. Many loops are only there because a stretch of n runs shows too little. One step after another, the rule wipes them out. Those that are left bound the degree. In 14 of the 15 rules tested, the degree is exactly the number of loops left, minus some that only repeat in a fixed rhythm. In the 15th, one more small factor has to be left out.

## Loops

Take the graph whose *arrows* are the stretches of r runs that occur in the late words of a circle. Each arrow goes from its first r − 1 runs to its last r − 1 runs. Reading a circular word once round is a closed walk in this graph.

A *circulation* gives each arrow a number, such that at each corner as much comes in as goes out. Closed walks are examples. The circulations form a space Z, whose dimension is

> number of loops = (arrows) − (corners) + (connected parts).

With one part this is the number of new stretches plus one.

**The setting.** The rule is local, as in CLOSED_WALKS.md, with a finite certificate from there: a finite set E of stretches of r runs, containing all those of the words from some generation T on. Each stretch in E, taken alone, decides all stretches of r runs that begin in the image of its first run, and these are in E too. We ask for a little more:

> **(G)** At each run in the image of its first run, it decides at least r + 1 runs from there on, not only r.

Let E be made of exactly the stretches that come from the word w_T in this way. Then every arrow lies on a closed walk, that of a word w_t. Let M be the rule on E: it takes a stretch to the sum of the stretches that begin in the image of its first run. A circular word whose stretches all lie in E is a closed walk, and M takes it to the closed walk of the next word. Closed walks span Z, as every arrow lies on one. So M maps Z into itself.

## What always holds

> **Theorem 1.** Let u be the number of eigenvalues of M on Z that are not 0, counted with multiplicity. From some generation on, the lengths follow a linear recurrence of order u with integer coefficients and leading coefficient 1. The growth constant is the largest real root of its polynomial. So its degree is at most u.

*Proof.* The counts x_t of the stretches in w_t lie in Z, and x_{t+1} = M x_t for t ≥ T. M maps the whole-number vectors in Z to such vectors. So its characteristic polynomial on Z has integer coefficients and leading coefficient 1. Write it as x^d · P(x) with P(0) ≠ 0, so P has the degree u. By Cayley–Hamilton P(M) x_t = 0 for all t ≥ T + d. The length is a fixed linear function of x_t.

*The growth (ChatGPT).* Let A be the rule on all combinations of stretches in E, not only on Z. It is a matrix without negative entries. Let ρ be its spectral radius, and p a weight on the stretches with p ≥ 0, p ≠ 0 and p(A x) = ρ p(x) for all x. That exists by Perron and Frobenius. Every stretch in E comes from the word w_T. So for some k the vector A^k x_T is positive at a place where p is, and ρ^k p(x_T) = p(A^k x_T) > 0. So p is not 0 on Z, as x_T lies in Z. So ρ is an eigenvalue of M on Z as well, and no eigenvalue there is larger. Finally, each run has a length of at least 1. So the length at time T + t is at least c · p(x_{T+t}) = c ρ^t p(x_T) for some c > 0. It cannot grow at a larger rate than ρ either. So its t-th root tends to ρ. ∎

So d loops *die*: after d steps nothing is left of them. The other u *survive*. The degree is u exactly if P cannot be factored. Otherwise it is the degree of the factor of P with the largest real root.

## Survivors can be seen in the words alone

Theorem 1 uses the rule to say which loops survive. There is a second way, which does not mention the rule.

Let L_n be the set of the stretches of n runs that occur in infinitely many of the words w_t. Let G_n be the graph with the arrows L_{n+1}, and Z_n its circulations. Forgetting the last runs of a stretch gives a map from Z_N to Z_n for N > n. Let

> U_n = the circulations in Z_n that come from Z_N for *every* N > n.

A loop outside U_n is an echo of the short window: no longer window shows it.

> **Theorem 2.** Let (G) hold, let E = L_r, and let the late words have one pattern: for each n there is an N such that every stretch in L_N contains all stretches in L_n. Then the dimension of U_{r−1} is u, and M has no eigenvalue 0 on U_{r−1}.

So under this condition the rule wipes out exactly the echoes.

*Proof.* Here Z = Z_{r−1}. Write U for U_{r−1}.

**1. After enough steps only survivors are left.** By (G) a stretch e in E decides after m steps at least r + m runs from any run in the m-th image of its first run on. *By induction:* r + j decided runs contain j + 1 stretches of r runs. Start at the last run of the image of the first one. After it come images of j − 1 runs, none empty, and then the last stretch decides at least r + 1 more. That makes r + j + 1.

Let N be any length and r + m > N. So for each e the stretches of N + 1 runs that begin in the m-th image of its first run are known. Adding them up takes a closed walk of G_{r−1} to one in G_N, for large m. Its shadow in Z is M^m of the walk. So M^m Z lies in the image of Z_N for every such m. The spaces M^m Z shrink and stop at a space M^∞ of dimension u, on which M is invertible. So M^∞ lies in U.

**2. M maps U into itself.** An element of U comes from Z_N for every N. One step takes stretches of N + 1 + k runs to stretches of N + 1 runs, where k is the reach of the rule. So its image comes from every Z_N as well.

**3. M has no kernel on U.** This is the main step. A *weight* is a function g on E. For z in Z let g(z) be the sum of g over z. Let g∘M be the weight that gives e the sum of g over M e, so (g∘M)(z) = g(M z). We show:

> (∗) If g∘M is 0 on all of U, then so is g.

This is enough: if M were not onto as a map from U to U, there would be a weight that is 0 on M U but not on U, against (∗). As U has finite dimension, M is then also one-to-one.

- *g∘M has bounded sums.* The images of Z_N in Z shrink as N grows, and stop, as the dimension is finite. So for some N the image of Z_N is U. Then g∘M adds up to 0 on every closed walk of G_N. So each corner of G_N can be given a number such that g∘M of an arrow is the difference of the numbers at its ends. So the sums of g∘M along all stretches in all L_n lie between fixed bounds.
- *g has bounded sums.* Every stretch in L_n lies, but for a bounded number of runs, in the image of a stretch from some L_{n′}. For it occurs in infinitely many w_t, so in the images of infinitely many w_{t−1}, and only finitely many stretches can be its origin. So one of them comes back infinitely often. The sum of g over the image of a stretch is the sum of g∘M over the stretch. Blocks have bounded lengths, so the ends add a bounded amount, however long the stretch is.
- *Between equal places the sum is 0.* The sums of g along stretches take finitely many values: g has finitely many values, and we may take them to be whole numbers, because U is given by equations with whole numbers. Let c be the largest sum, and let it occur along the stretch q. Take a stretch in which q occurs twice, first at a and later at b. The sum from a to the end of the second q is at most c. It is the sum S from a to b, plus c for the second q. So S is at most 0, also if the two copies overlap. Suppose S < 0 for one such stretch v. By the one-pattern condition, v occurs as often as we like in long stretches. Between successive copies of q the sum is never above 0, and each separate copy of v lowers it by at least 1. So there would be sums as low as we like, a contradiction. So S = 0 always.
- *So g is 0 on U.* Let N be so large that every stretch in L_N contains a full copy of q and the r runs from each of its places that are used. Give a corner of G_N the sum of g from its beginning to a copy of q in it. By the last point it does not matter which copy. So g of an arrow of G_N is the difference of the numbers at its ends, and g adds up to 0 on each closed walk of G_N. These span Z_N, so g is 0 on U. ∎

**4. The count.** By 2 and 3, M is invertible on U. So U = M^m U lies in M^m Z for all m, that is in M^∞. With step 1, U = M^∞, and its dimension is u. ∎

## Results

**[Finite]** Everything here is slipped look-and-say on a circle, with the counts written in different ways as in PREDICTIONS_2.md. *Rhythm* means roots of unity among the surviving eigenvalues. *Known degree* is the order of the shortest recurrence of the lengths that was found before, without the rhythm part.

| Rule | Start | r | Loops | Die | Survive | Rhythm | Rest | Known degree | One pattern |
|---|---|---|---|---|---|---|---|---|---|
| base 10, S = 0 | 132 | 90 | 169 | 79 | 90 | 19 | **71** | 71 | yes |
| base 10, S = 1 | 132 | 90 | 4,498 | 2,730 | 1,768 | 11 | **1,757** | 1,757 | yes |
| base 10, S = 2 | 132 | 90 | 35,781 | 22,084 | 13,697 | 0 | **13,697** | 13,697 | yes |
| base 3, S = 1 | 102 | 90 | 394 | 203 | 191 | 0 | **191** | 191 | yes |
| base 3, S = 2 | 102 | 60 | 340 | 191 | 149 | 0 | **149** | 149 | yes |
| base 2, S = 1 | 100 | 120 | 108 | 48 | 60 | 0 | **60** | 60 | yes |
| gray, S = 1 | 100 | 300 | 96 | 52 | 44 | 11 | **33** | 33 | yes |
| backwards3, S = 0 | 102 | 90 | 245 | 121 | 124 | 0 | **124** | 124 | yes |
| backwards3, S = 1 | 102 | 120 | 100 | 48 | 52 | 0 | **52** | 52 | yes |
| negaternary, S = 1 | 102 | 120 | 127 | 60 | 67 | 2 | **65** | 65 | yes |
| negaternary, S = 2 | 102 | 60 | 547 | 323 | 224 | 0 | **224** | 224 | yes |
| factorial, S = 1 | 102 | 90 | 212 | 99 | 113 | 4 | **109** | 109 | yes |
| factorial, S = 2 | 102 | 120 | 72 | 28 | 44 | 10 | **34** | 34 | not shown |
| doubled, S = 0 | 102 | 90 | 136 | 41 | 95 | 31 | **64** | 64 | not shown |
| negabinary, S = 1 | 100 | 120 | 79 | 46 | 33 | 10 | **23** = 3 + 20 | 23 | not shown |

All rows but two are exact: the characteristic polynomial was computed with whole numbers and factored. Base 10 with S = 1 and 2 was done [modulo 2³¹ − 1](#large-rules).

- **Twelve degrees are now exact.** In every exact row but negabinary the rest is one polynomial that cannot be factored. By Theorem 1 the growth constant is a root of it, and its degree is the number in the table. For the rules of PREDICTIONS_2.md this had not been tested.
- **Negabinary has degree 20, not 23.** Its rest is a factor of degree 3, with largest root 1.3247…, times one of degree 20, with largest root 1.3608794850… . Counted exactly, the first has no real root above 4/3 and the second has one. By Theorem 1 the growth constant is the largest real root, so it belongs to the second.
- **The number of loops depends on r; the survivors need not.** At base 10, S = 0, r = 60 gives 175 loops and r = 90 gives 169. Both leave 90.
- **Without one pattern** only Theorem 1 applies. Negabinary has a smaller pattern inside a larger one. In the other two the set of late stretches does not settle down within 400 steps. For factorial it changes with a period of 3.
- **It depends on the start.** From 1011001010, gray leaves a rest of 52, not 33 (modulo a prime). Its late words contain the pattern of the start 100 and a second one.

## What this does not say

- **It is not a shortcut.** The complete list of stretches is needed. For S = 3 that is 1,778,673 loops, which was not tried, and for S = 4 far more.
- **No formula in S.** Base 3 has degree 191 for S = 1 and 149 for S = 2.
- **Why the rest cannot be factored** is not explained, and for negabinary it can.
- **Why about half of the loops die** is open. In the table it is between 30% and 62%. In base 10 it is 47%, 61% and 62% for S = 0, 1 and 2.

## Earlier work

This was found by a short search, and only parts of the papers were read.

- A. Julien, [*Complexity and cohomology for cut and projection tilings*](https://arxiv.org/abs/0804.0145), proves that the tiling space of a word is the inverse limit of its Rauzy graphs. These are the graphs G_n. He also shows that a word that is not too complex has finitely generated cohomology. So the spaces U_n are, in other words, the first (co)homology of that space, and "survivors" are a known idea.
- M. Barge and B. Diamond, [*Cohomology in one-dimensional substitution tiling spaces*](https://arxiv.org/abs/math/0702669), compute this cohomology for substitutions as a direct limit under the substitution. That is the side of Theorem 1.
- F. Durand and D. Perrin, [*Dimension Groups and Dynamical Systems*](https://arxiv.org/abs/2007.15721), treat the closely related dimension groups. We could not read the relevant part.

We did not find this used for look-and-say, or to explain the degree of its growth constant. An expert may find Theorem 2 routine.

## The checks

- *The graph and the matrix.* For each rule the program makes the list E, checks (G), and compares the counts it predicts with three real steps of the word.
- *One pattern.* The program looks for a stretch a such that all late stretches come from a after some fixed number of steps, and such that the stretches from which a does *not* come after another fixed number of steps contain no closed walk. Then every long enough stretch contains one from which a comes. So some steps later every long stretch contains all late stretches of r runs. *For longer stretches (ChatGPT):* take a length b, and j with r + j ≥ b. By (G) every late stretch of b runs begins, at a fixed place, in what a late stretch of r runs decides about j steps later. That stretch of r runs is found in every long enough late stretch, so j steps later the one of b runs is too. There are finitely many of them, so one length is enough for all.
- *Known numbers.* The largest roots agree with the growth constants in [BASES.md](BASES.md) for base 2 with S = 1 and base 3 with S = 1 and 2, and with Conway's.
- *One method for the lists.* Both programs below make the list of stretches in the same way, so the lists have not been checked by an independent program. Their sizes for base 10 with S = 0, 1 and 2 agree with [CLOSED_WALKS.md](CLOSED_WALKS.md#a-finite-certificate).

[surviving_loops.py](code/walks/surviving_loops.py) does one rule, and [surviving_loops.sh](code/walks/surviving_loops.sh) all but base 10 with S = 1 and 2, in a few seconds. The output is in [data/walks/surviving_loops.txt](data/walks/surviving_loops.txt).

### Large rules

For base 10 with S = 2 the graph has 2,848,039 arrows. Most lie on chains without branches, and a circulation has the same number all along a chain. So [surviving_loops_big.cpp](code/walks/surviving_loops_big.cpp) shrinks each chain to one arc, which leaves 105,722. It then does two things, modulo 2³¹ − 1:

1. *The shortest recurrence of a random loop,* from twice as many numbers as there are loops. So it is the true one for that loop modulo the prime. It has no factor x, so its order is a **certified lower bound** for the number of survivors. It can be too small: if a factor occurs several times, it may be seen less often.
2. *The rank of what is left of many random loops after 120 steps.* This is a **probabilistic estimate from above**, not a certified bound. All survivors are still there after 120 steps, but unlucky random numbers or an unlucky prime could hide some. Loops that need more than 120 steps to die would be counted too.

| Base 10 | Certified: at least | Estimated: at most |
|---|---|---|
| S = 0 | 81 | 90 |
| S = 1 | 1,768 | 1,768 |
| S = 2 | 13,697 | 13,697 |

For S = 1 and 2 the two agree. For S = 0 some roots of unity repeat, and the exact count of the other program is 90. The output is in [data/walks/surviving_loops_big.txt](data/walks/surviving_loops_big.txt).

An earlier version of this page said that the rank can only come out too small. That was wrong, as ChatGPT found.
CI runs `slipped-digits-surviving-loops` and `slipped-digits-surviving-loops-big`, for S = 0 and 1. The slow check `slipped-digits-surviving-loops-big-2` does S = 2 without the rank. The manual check `slipped-digits-surviving-loops-2` includes the rank. It takes about 3 minutes on 24 threads.
## Where to look for a mistake

1. Step 3, "g has bounded sums": is every late stretch really in the image of a late stretch?
2. Step 3, the sums between two copies of q, if copies of q overlap.
3. Step 1: (G) must hold at every run of the image, not only at the first.
4. The one-pattern check, and its last step to stretches of any length.

ChatGPT looked at all four and found no gap.

[Slipped look-and-say](README.md) · [Few stretches force a recurrence](CLOSED_WALKS.md) · [Twelve predictions](PREDICTIONS_2.md) · [Research index](../README.md)
