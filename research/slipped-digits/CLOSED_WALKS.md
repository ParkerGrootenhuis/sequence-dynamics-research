# Few different stretches force a recurrence

**Status: draft proof.** Written by Claude and not yet read by a person. The idea came from another Claude session; the version below closes a gap in it (see [the gap](#the-gap)). That session then read this page, including the two results by ChatGPT, and found no gap, but it is not a neutral reader. With a program of its own it got the same certificates for S = 0 and 1; those for S = 2 and 3 it did not repeat, and it did not read the cited papers. ChatGPT also read it, found no gap, and added two results: [fewer than quadratically many stretches are enough](#less-than-quadratic-is-enough) and [a finite certificate](#a-finite-certificate).

In short: write down how often each stretch of n runs occurs in a circular word. These numbers are not free, because the word is a closed walk. If few new stretches appear when n grows by one, the numbers lie in a space of small dimension, and one step of the rule becomes a linear map on it. So the lengths follow a recurrence, and its order is at most the number of new stretches plus the number of separate parts.

## Setting

A *circle* is a cyclic sequence of letters from a finite alphabet A. For slipped look-and-say a letter is a run: its digit and its length. A *stretch* of n letters is read from some position to the right, going round as often as needed. N_w(u) is the number of positions of the circle w from which the stretch u is read.

A rule is *local* if there are k ≥ 0 and a map φ from A^(k+1) to **nonempty** words such that the image of w = w₁…w_N is the circle φ(w₁…w₁₊ₖ) φ(w₂…w₂₊ₖ) … φ(w_N…w_N₊ₖ).

**Slipped look-and-say with S ≥ 0 is local with k = S + 1**, on circles of at least two runs, none longer than 3, in base 4 or more. Let run i have digit w, let c and d be the lengths of runs i + S and i + S + 1, and x the digit of run i + 1. Then φ gives a run of w of length 1 + [c = w] + [d = w], followed by a single d if d ≠ w and d ≠ x. Negative slips are mirror images of these.

Fix a start w₀ and let w₀, w₁, w₂, … be its words. Let

- Lₙ be the set of stretches of n letters that occur in w_t **for infinitely many t**;
- Gₙ the graph with corners Lₙ and an arrow for each u in Lₙ₊₁, from its first n letters to its last n letters;
- s(n) = |Lₙ₊₁| − |Lₙ|, and c(n) the number of connected parts of Gₙ.

## Theorem

**Let the rule be local, and let s(n) + c(n) ≤ B for infinitely many n. Then from some generation on, the lengths of the words satisfy a linear recurrence with integer coefficients, leading coefficient 1 and order at most B. If λ = limsup (length of w_t)^(1/t), then λ is an algebraic integer of degree at most B.**

*Proof.*

**1. Only the recurring stretches matter.** For each n there are finitely many stretches of n letters. Those outside Lₙ occur in finitely many words. So there is T(n) such that all stretches of n letters of w_t are in Lₙ for t ≥ T(n). Let xₜⁿ be the vector (N_w(u)) for w = w_t and u in Lₙ.

**2. Closed walks.** Let t ≥ T(n) and t ≥ T(n + 1). Reading w_t once round is a closed walk in Gₙ, and the entries of xₜⁿ⁺¹ say how often it uses each arrow. At each corner as many arrows come in as go out. The vectors with this property form a space of dimension (arrows) − (corners) + (parts) = s(n) + c(n).

**3. The spaces V(n).** Let V_T(n) be the rational span of all xₜⁿ with t ≥ T. It can only shrink as T grows, and its dimension is a whole number, so it is constant from some T on. Call that space V(n). By step 2, dim V(n + 1) ≤ s(n) + c(n).

**4. They stop growing.** N_w(u) is the sum of N_w(ua) over all letters a. This linear map sends xₜⁿ⁺¹ to xₜⁿ, so it maps V(n + 1) *onto* V(n), and dim V(n) never decreases with n. It is at most B for infinitely many n, hence for all n. So it has a constant value d ≤ B from some n₀ on. For every m ≥ n₀ the map π from V(m) to V(n₀) is then one-to-one and onto.

**5. One step reads slightly longer stretches.** Let u have n letters. An occurrence of u in the image of w begins inside the block φ(w_i…w_i₊ₖ) of exactly one i. No block is empty, so u ends at the latest in the block of i + n − 1. Whether and how often u begins in block i therefore depends only on the n + k letters w_i…w_i₊ₙ₊ₖ₋₁. So the counts of n-stretches in the image are A applied to the counts of (n + k)-stretches in w, where A is a fixed matrix of whole numbers.

**6. One step is linear on V(n₀).** Put n = n₀ and m = n₀ + k, and take T so large that V_T(n₀) = V(n₀), V_T(m) = V(m), and T ≥ T(n₀), T(m). For t ≥ T, step 5 gives xₜ₊₁ⁿ = A xₜᵐ = A π⁻¹ xₜⁿ. So F = A π⁻¹ maps V(n₀) to itself and takes xₜⁿ to xₜ₊₁ⁿ for all t ≥ T.

**7. The recurrence.** The whole-number combinations of the xₜⁿ with t ≥ T form a lattice of rank d, which F maps into itself. So the characteristic polynomial of F has integer coefficients, leading coefficient 1 and degree d. By the Cayley–Hamilton theorem the vectors xₜⁿ satisfy the recurrence it describes. The length of w_t is a fixed linear function of xₜⁿ: add the lengths of the first letters. So it satisfies the same recurrence.

**8. The growth.** The generating function of the lengths from T on is therefore a rational function, whose poles are at reciprocals of roots of that polynomial. Its coefficients are positive, so by Pringsheim's theorem the point 1/λ on its circle of convergence is a pole. So λ is a root of a polynomial with integer coefficients, leading coefficient 1 and degree d ≤ B. ∎

## The number of parts takes care of itself

**Corollary. It is enough that s(n) ≤ C for infinitely many n. The lengths then satisfy a linear recurrence from some generation on, and, except when the words end up as repetitions of finitely many circles, its order is at most 2C.**

*Proof.* Every arrow of Gₙ lies on a closed walk within Gₙ, so each corner has an arrow coming in and one going out. In each part there are then at least as many arrows as corners, with equality only if the part is a single ring.

*No Gₙ has a part that is a single ring.* Then every part has more arrows than corners, so c(n) ≤ s(n), and the theorem applies with B = 2C.

*Some Gₙ has a part that is a single ring.* Its stretches occur in infinitely many w_t. For large t the whole walk of w_t lies in one part, so infinitely many w_t go round this ring some number of times: they are repetitions of one circle u. The image of a repetition is the repetition of the image. So the shortest circle that w_t repeats determines the one that w_t₊₁ repeats. As u comes back, these circles are periodic in t from then on, with some period j, and the image of u after j steps is u repeated e times. So the length is multiplied by e every j steps, which is a recurrence. ∎

In particular it is enough that the number of stretches of n letters is at most C·n for infinitely many n: if s(n) were more than C from some point on, there would be more than that.

Turned round: **if the lengths of a local rule on a circle follow no recurrence, then s(n) tends to infinity**, and the number of different stretches grows faster than any multiple of n.

## Less than quadratic is enough

This stronger version is ChatGPT's (issue 114). Let p(n) = |Lₙ|.

**Theorem. Let the rule be local, and let p(n)/n² come arbitrarily close to 0. Then the lengths satisfy a linear recurrence with integer coefficients and leading coefficient 1 from some generation on.** This gives no bound for its order.

*Proof.* If k = 0, each letter is replaced by a fixed word, and the counts of the letters follow a fixed matrix. Let k ≥ 1 and d(n) = dim V(n).

- *One equality is enough.* If d(n + k) = d(n) for a single n, then π from V(n + k) to V(n) is one-to-one, and steps 6 and 7 give the recurrence. They use no other lengths.
- *Suppose there is no recurrence.* Then d(n + k) ≥ d(n) + 1 for every n, so d(n + 1) ≥ 1 + ⌊n/k⌋ ≥ n/k.
- No part of any Gₙ is a single ring, as that would give a recurrence by the proof above. So c(n) ≤ s(n), and with step 2: 2s(n) ≥ s(n) + c(n) ≥ d(n + 1) ≥ n/k.
- Adding up from 1 to n − 1 gives p(n) ≥ n(n − 1)/(4k). So p(n)/n² stays away from 0. ∎

## A finite certificate

The theorems above need all lengths n. For one given start a finite computation can be enough. This is also ChatGPT's idea.

**Theorem. Let r > k, and let E be a finite set of stretches of r letters that contains all those of the word w_T. Suppose that every e in E, taken alone, determines all stretches of r letters that begin in the image of its first letter, and that these are again in E. Then from generation T on the lengths satisfy a linear recurrence with integer coefficients and leading coefficient 1. Its order is at most (arrows) − (corners) + (parts) of the graph whose arrows are the stretches in E.**

*Proof.* Every position of the image of w lies in the block of exactly one letter of w. So the counts of the stretches in E for w_t₊₁ are M times those for w_t, where the entry of M for (u, e) says how many times u begins in the first block of e. By induction this holds for all t ≥ T. The rational span of these count vectors is mapped into itself by M and lies in the space of step 2. The rest is as in step 7. ∎

[code/walks/exact.cpp](code/walks/exact.cpp) searches for such a set for slipped look-and-say. It compares stretches in full, not by fingerprints.

**[Finite] With r = 90 it succeeds for S = 0 to 3 from the start 132:**

| S | Arrows | Corners | Parts | Order at most | Degree |
|---|---|---|---|---|---|
| 0 | 14,970 | 14,802 | 1 | 169 | 71 |
| 1 | 369,983 | 365,486 | 1 | 4,498 | 1,757 |
| 2 | 2,848,039 | 2,812,259 | 1 | 35,781 | 13,697 |
| 3 | 133,847,459 | 132,068,787 | 1 | 1,778,673 | 618,365 (computed, not proved) |

For S = 0 to 2 the start 1232 gives the same numbers. As a test, the program compares M with the counts in three real steps. ChatGPT's own program, with r = 100, gives 173, 4,494 and 35,829 for S = 0, 1 and 2; those runs were repeated here. That these starts follow a recurrence was known from the [grammars](README.md#the-proofs-for-s--1-2-and-3); this proof needs no cuts. It does not give the exact order or degree, and it covers only the starts that were computed.

**What could stop it.** A stretch of r runs determines enough if its first r − k runs make at least k + 1 = S + 2 runs more than they are. So for a given start there is a certificate, and a recurrence, as soon as for some r every stretch of r − k runs in the late words gains that many runs in one step. Only stretches that hardly grow, of every length, could prevent it.

### How long are the slow stretches? [Empirical]

Call a stretch *slow* if it makes at most S + 1 extra runs in one step. If the longest slow stretch in the late words has L runs, stretches of r = L + S + 2 runs are enough for a certificate. The longest ones found, from the start 1232:

| S | 10 billion runs | 100 billion | 300 billion | 1 trillion | How often the longest occurred |
|---|---|---|---|---|---|
| 0 | 24 | 24 | | | 53,046,245 |
| 1 | 61 | 61 | | | 583,562 |
| 2 | 62 | 62 | | | 197 |
| 3 | 84 | 84 | | | 244 |
| 4 | 103 | 103 | 103 | 103 | 1,084 |
| 5 | 115 | 120 | 120 | 120 | 13 |
| 6 | 129 | 130 | 135 | 135 | 8 |
| 7 | 123 | 133 | 136 | 142 | 1 |

- For S = 0 to 4 the length has stopped rising. For S = 2, 3 and 4 it asks for r = 66, 89 and 109, and the complete lists had no unclear case at 70, 90 and [110](DISTINCT_STRETCHES.md#the-complete-list-for-slip-4).
- For S = 5 it did not rise between 100 billion and 1 trillion runs. That suggests a recurrence, with r = 127, but the longest ones are rare and a longer one may still come. A recurrence for every growing circle now follows [in another way](FROZEN_PIECES.md), as a draft.
- For S = 6 and 7 the words are too short to tell.

So no slip is seen to break, and none from 6 on is settled. **Open: is the length of slow stretches bounded for every S and every start that grows?** On [loops](README.md#loops), circles that never grow, every stretch is slow, so a proof has to use that the word grows.

**For S = 1 a weaker statement is enough and is proved**, as a draft: in late words every stretch of 166 runs makes a new run within *five* steps. So [every circle of slip 1 follows a recurrence](FROZEN_PIECES.md). The same is shown there for S = 2 to 5, with other bounds.

## The gap

The original idea took all stretches of all words. That fails: a short early word w_t, read round and round, gives long stretches that occur nowhere else, so for large n each early word is a separate ring of Gₙ. So the number of rings can grow without limit with n. (It need not: the rule a → aa has a single ring for every n.) Taking only stretches that occur in infinitely many words removes them.

## What it says about slipped look-and-say

| S | New stretches per extra run | Degree |
|---|---|---|
| 0 | 169.4 | 71 |
| 1 | 4,496.6 | 1,757 |
| 2 | 35,816.9 | 13,697 |
| 3 | 1,778,665.4 | 618,365 (computed, not proved) |

The counts are from the [complete lists](DISTINCT_STRETCHES.md) at 90 to 100 runs.

- **It gives one half of the pattern** that the degree follows the number of new stretches: if there is one connected part and the number does not change any more, the degree is at most the number of new stretches plus one. Why it is 2.4 to 2.9 times smaller, and not a hundred times, is not explained here. [A later page](SURVIVING_LOOPS.md) shows where the others go: the rule wipes them out.
- **The table counts slightly more than the theorem does.** The lists hold every stretch of every word from some generation on, also those that occur a few times and never again. The theorem counts only stretches that occur in infinitely many words, and its s(n) could differ from the table's.
- **The first two theorems alone prove nothing for a slip**, since they need a bound for infinitely many n, and the table covers lengths up to 100 only. The [certificate](#a-finite-certificate) does prove recurrences, for single starts. That s(n) is bounded for every S and every start is a natural **conjecture**. For S = 0 to 3 and the starts 132 and 1232 there is a [draft proof](LINEAR_STRETCHES.md).
- **It does not apply to half slips**, which read the runs in pairs and are not local.

## Test [Empirical]

Steps 1 to 6 work word for word for several circles together, with one closed walk for each. So the count vectors of many circles must have rank at most s + c, and from some n on one step must be linear on them. For words of 200,000 to 2 million runs (S = 0) and 20,000 to 200,000 runs (S = 1):

| S | Circles | Stretch length | s + c | Rank | Rank with the next word joined |
|---|---|---|---|---|---|
| 0 | 40 | 4 | 127 | 92 | 94 |
| 0 | 40 | 6 | 170 | 107 | 108 |
| 0 | 40 | 8 | 175 | 108 | 108 |
| 0 | 40 | 30 | 196 | 108 | 108 |
| 1 | 480 | 8 | 2,922 | 1,841 | 1,878 |
| 1 | 480 | 16 | 4,363 | 2,123 | 2,124 |
| 1 | 480 | 24 | 4,489 | 2,248 | 2,248 |

The bound holds in every row. When the last two columns agree, no sign was found that one step is not linear on these words. That is weaker than showing that it is linear: the ranks are taken modulo a prime and after a random projection, which can hide a difference. The ranks were found with enough different words (345 and 4,886) not to be cut off by their number. They are above the degrees, 71 and 1,757, because many circles were taken together and because the count vectors also contain parts that do not grow. The words are finite samples, so this tests the argument and does not replace it.

## Earlier work

The ingredients are known. The graphs Gₙ are called Rauzy graphs, and their closed walks are used to compute dimension groups, for example in [Durand and Perrin, *Dimension Groups and Dynamical Systems*](https://arxiv.org/abs/2007.15721). For minimal subshifts, [Donoso, Durand, Maass and Petite](https://arxiv.org/abs/2003.06328) show that complexity which is not superlinear forces finite topological rank, a related kind of finiteness. A short search did not find the statement above for look-and-say or for rules of this kind. That is not a claim that it is new; an expert may well know it.

## Reproducing

[code/walks/walks.cpp](code/walks/walks.cpp) makes the test; its output is in [data/walks/walks.txt](data/walks/walks.txt). The commands are `./walks 0 40 200000 2000000 4 6 8 14 20 30` and `./walks 1 480 20000 200000 8 16 24`, together a few minutes. CI runs a smaller one for S = 0, as `slipped-digits-closed-walks`.

[code/walks/exact.cpp](code/walks/exact.cpp) finds the certificates; its output is in [data/walks/certificates.txt](data/walks/certificates.txt). For example `./exact 2 90 1e5 132 23`. S = 0 to 2 take seconds and are repeated by CI, as `slipped-digits-certificates`. S = 3 (`./exact 3 90 1e5 132 28`) takes about a minute and 8 GB and is not run by CI.

[code/walks/slow.cpp](code/walks/slow.cpp) finds the slow stretches; its output is in [data/walks/slow.txt](data/walks/slow.txt). A trillion runs take about 80 s on 24 threads. A plain program that makes the whole word gave the same lengths for S = 1 to 3 at 20 million runs as this one at 100 million: 61, 58 and 83. CI repeats S = 1 and 2 at 100 million runs, as `slipped-digits-slow-stretches`.

[Slipped look-and-say](README.md) · [Listing the different stretches](DISTINCT_STRETCHES.md) · [Every circle of slip 1](FROZEN_PIECES.md) · [Different neighbourhoods](NEIGHBOURHOODS.md) · [Research index](../README.md)