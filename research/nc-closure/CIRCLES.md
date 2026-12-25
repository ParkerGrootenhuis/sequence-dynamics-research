# Neighbour-count rules on a circle

What changes if the word has no ends, so that its last run sits next to its first? Everything on this page is **Empirical** unless marked. A word that is a single run counts as its own neighbour.

**[Theorem] The number of runs never falls**, on a line or a circle, for any rule that writes each run as a count next to its value. The values of the old runs all survive in the new word in the same order, and values of neighbouring runs differ, so there are at least as many runs as before. A circle therefore either grows without bound or, since the word then has bounded length and symbols, ends up repeating.

**Exponential rules hardly notice.** From all 225 starts of length up to 6 over 1, 2, 3 (counted up to rotation), look-and-say and its mirror, slipped digits with S = 1, NC1, NC2, blind sum, blind max, NC Median, Consensus and Rebellion grow at about their usual rate from all but one or two starts. The exceptions are small patterns that map to themselves, such as 22 and 2444. Larger circles can map to themselves too, such as 11331222 for S = 1; see the [loops of slipped digits](../slipped-digits/README.md#loops), which also proves the growth rates of S = 0 to 3 on a circle.

**Look-and-say** breaks into independent pieces at Conway's split points, and once a circle has such a point it can be cut open there without changing anything. Every circle except 22 gets there within 28 steps: see [Conway's theorem on a circle](../slipped-digits/CIRCLE_THEOREM.md) [Theorem, draft proof]. Slip −1, with the digits one run early, is exactly look-and-say on a circle, read with the digit first. (The program calls it `left-only`, and slipped digits with S = 1 `right-only`; it adds 1 to every count of both, so there the start that settles is 33 and not 22.)

**NC Max depends on the start.** On a line it grows cubically from the seed 1. On a circle the 95 starts of length up to 5 fall into four groups:

| Length grows like | Starts | Example | Measured exponent |
|---|---|---|---|
| (settles) | 17 | 3 | — |
| t | 36 | 1 | 0.99–1.00 |
| t² | 32 | 113 | 1.9–2.1 |
| t³ (probably) | 10 | 132 | 2.7–2.8 and still rising |

The line itself measures 3.01 at the same length. What decides the group is open.

**NC Range** grows exponentially from 189 of the 225 starts, but only linearly from 12, such as 11132, and settles from 24. In the linear cases the circle fills with the frozen stretches of 222x blocks described in [NC Range](../nc-variants/README.md#nc-range).

**Difference-and-Say** settles from 17 of 225 starts, two of them (including 1113) into a cycle of period 2.

| File | Contents |
|---|---|
| [code/circles.cpp](code/circles.cpp), [data/circles.txt](data/circles.txt) | Fifteen rules from all 225 starts, and the output |
| [code/circle_nc_max.cpp](code/circle_nc_max.cpp), [data/circle_nc_max.txt](data/circle_nc_max.txt) | Growth exponents of NC Max, and the output |

[Back to solving rules by cutting](README.md)
