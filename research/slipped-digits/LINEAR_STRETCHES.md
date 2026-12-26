# The number of different stretches grows linearly

**Status: draft proof, computer-assisted.** The proof and the first program are ChatGPT's ([issue 119](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/issues/119)). Claude read the proof, repeated the runs for S = 0 to 2 and added S = 3. Another Claude session then found no gap in the main proof, found and repaired an error in the proof of the [n log n bound](#every-growing-circle-at-most-n-log-n), and confirmed S = 3 with a program of its own. No person has reviewed it.

Let p(n) be the number of different stretches of n runs that keep occurring in the words from a given start on a circle, that is, in infinitely many of them. The [complete lists](DISTINCT_STRETCHES.md) stop at about 100 runs. This page is about *all* lengths.

> **Theorem.** Let S = 0, 1, 2 or 3 and start from 132 or 1232 on a circle. Then p(n) grows in proportion to n: it lies between two positive multiples of n for n ≥ 2, and p(n + 1) − p(n) stays bounded. Both starts have the same stretches of every length. For each n there is a generation from which on every word contains all of them, and any two occurrences of the same one are at most a fixed multiple of n apart.

So the bounded number of new stretches, a **conjecture** in [CLOSED_WALKS.md](CLOSED_WALKS.md#what-it-says-about-slipped-look-and-say), is proved for these starts.

**What it does not say.** It does not say that p(n + 1) − p(n) settles on one value, and does not explain why the measured values are 2.4 to 2.9 times the degree. It does not cover other starts or larger slips.

## The certificate

Fix r. List all stretches of r runs that occur from some generation on, as for the [finite certificate](CLOSED_WALKS.md#a-finite-certificate). Each one, a, determines the one or two stretches σ(a) of r runs that begin in the image of its first run. So the step becomes a **substitution** on a finite alphabet: label every run by the stretch of r runs that begins there, and replace each label a by σ(a). The *spare* is how many runs are known beyond what σ(a) needs, at the least.

A computer checks that

1. the spare is at least 1;
2. in the graph with an arrow from a to each letter of σ(a), one letter reaches all others. The letters that also reach it back are the *core*. Its cycle lengths have greatest common divisor 1, and it has more inner arrows than letters;
3. letters outside the core never lead back into it, and their descendants stay bounded in number;
4. the list contains the stretches of the other start too, at its own first generation of 100,000 runs.

| S | r | Stretches | Spare | Core | Inner arrows minus core | Outside the core |
|---|---|---|---|---|---|---|
| 0 | 100 | 16,664 | 16 | 12,024 | 3,686 | 4,640, at most 2 descendants each |
| 1 | 100 | 414,949 | 4 | 414,949 | 87,898 | none |
| 2 | 100 | 3,206,208 | 6 | 3,206,118 | 852,875 | 90, 1 descendant each |
| 3 | 90 | 133,847,459 | 1 | 133,847,459 | 33,644,808 | none |

The two starts give the same line each time. As each list contains the first stretches of the other start and is closed, the two lists are equal.

## Proof

Call the labels *letters*, and let the generations be late enough for the list.

**1. Any r neighbouring letters grow at the same pace.** By check 2 the arrows within the core form a primitive matrix, with one or two arrows from each letter. Let λ be its largest eigenvalue; 1 < λ < 2. After t steps a letter of the core has between c·λᵗ and C·λᵗ descendants, with the same c, C > 0 for all; each letter of the core also gives a bounded number of descendants outside it per step, so these add up to at most a multiple of λᵗ as well. Now take any r neighbouring letters. As the spare is at least 1, they have at least r + 1 descendants after one step, and by repeating this for the last r of them, at least r + t after t steps. So they are not all outside the core, where descendants stay bounded. Hence any r neighbours have between c·λᵗ and C′·λᵗ descendants.

**2. Every stretch comes back within a bounded distance, for each fixed length.** There is an h such that every letter of the core has every letter of the list among its descendants after exactly h steps: go round in the core first, then along a path. The descendants of r neighbours after h steps are at most r·2ʰ runs, and every stretch of 2r·2ʰ runs contains all the descendants of some r neighbours whole. So in late words every letter occurs in every stretch of 2r·2ʰ runs. Now let n > r. A letter determines more than r runs of its future: what is known behind the last descendant of its first run gains at least the spare in every step. So after j = ⌈(n − r)/spare⌉ steps a letter determines all stretches of n runs that begin at its descendants. As the letters come back within a bounded distance, these stretches do as well. It also follows that both starts have the same stretches of n runs.

**3. The distance is at most a multiple of n.** Take the least t with c·λᵗ ≥ n; then λᵗ is at most a multiple of n. By step 1 a stretch of n runs lies within the descendants, after t steps, of 2r neighbouring letters: the one it starts in, and r more suffice. Those 2r letters are given by 3r neighbouring runs, and such a pattern comes back within a bounded distance by step 2. Each time it does, the stretch comes back, at the same place among the descendants. The bounded number of letters in between has at most a multiple of λᵗ, so of n, descendants. So there is a K such that every stretch of K·n runs in late words contains every stretch of n runs. In particular p(n) ≤ K·n.

**4. The increase is bounded.** By step 3 there is an endless word with exactly these stretches: a limit of late words, read from the middle to the right. By a theorem of Cassaigne, for an infinite word with p(n) ≤ K·n the differences p(n + 1) − p(n) are bounded (J. Cassaigne, *Special factors of sequences with linear subword complexity*, 1995; quoted as theorem 3.7 in the PDF of [Pavlov and Vanier](https://arxiv.org/pdf/1903.04325), where the condition is that p(n) − K·n is bounded from above for some K. The original was not read).

**5. It cannot be smaller than the degree allows.** For each n, a late word is one closed walk that uses all arrows of the graph Gₙ of [CLOSED_WALKS.md](CLOSED_WALKS.md#setting), so Gₙ has one part. By the theorem there, the growth rate has degree D ≤ p(n + 1) − p(n) + 1 for all large n. As λ is an algebraic integer between 1 and 2, it is not rational, so D ≥ 2 and p(n) grows at least like n. ∎

With the [known degrees](README.md) step 5 says that for large n there are at least 70, 1,756 and 13,696 new stretches per extra run for S = 0, 1 and 2, and 618,364 for S = 3 if its computed degree is right. Measured at 90 to 100 runs: 169, 4,497, 35,817 and 1,778,665.

## Every growing circle: at most n log n

For all other starts a weaker bound follows from [FROZEN_PIECES.md](FROZEN_PIECES.md), also a draft proof. This is ChatGPT's argument for S = 1; it works in the same way for S = 2 to 4.

> **Corollary.** Let S be 1 to 4. For the growing circles of that theorem, all together, p(n) is at most a multiple of n·log n.

*Proof.* There the step, taken five times, is a substitution on a finite set of stretches, and there is an M such that every M neighbouring runs gain at least one run in five steps. So M neighbours have n descendants after a number of rounds of order log n. Take a stretch of n ≥ 2 runs in a late word and go back that many rounds: it lies within the descendants of M + 1 neighbours. If it lies within the descendants of a single run, go forward again until, for the first time, it does not. At that moment it touches the descendants of two or more neighbours. There are at most B of them, a fixed number: either the M + 1 from the start, or the images of one run in one round, which are at most 32. The stretch is given by the labels of all the neighbours it touches, the number of rounds left, and its place across the first border between them. For the labels there is a bounded number of possibilities, for the rounds a multiple of log n, and for the place at most n − 1. ∎

The first version used the labels of two neighbours only, which need not be enough.

## Reproducing

[code/linear/core.cpp](code/linear/core.cpp) is ChatGPT's program, for S = 0 to 2 and r = 100. It compares stretches as whole texts. [code/linear/linear.cpp](code/linear/linear.cpp) is Claude's: the packed list of [exact.cpp](code/walks/exact.cpp) with the graph checks added, for r up to 96. At r = 96 it passes for S = 0 to 2 as well. For S = 3, `./linear 3 90 1e5 132 28` takes 27 seconds and 8.4 GB, and at r = 96 it also passes, with 144,519,645 stretches and spare 1. The other Claude session confirmed S = 3 at r = 90, from both starts, with a separate program that is not in this repository: the same numbers in every column of the table. The outputs are in [data/linear/results.txt](data/linear/results.txt). CI runs both programs for S = 0 to 2, as `slipped-digits-linear-stretches`.

[Slipped look-and-say](README.md) · [Listing the different stretches](DISTINCT_STRETCHES.md) · [Few stretches force a recurrence](CLOSED_WALKS.md) · [Research index](../README.md)
