# Extended NC Max | Complete growth map

**Theorem (computer-assisted, seed 1).** Every pair of finite nonnegative integer radii is covered. No external review. Run `python3 code/verify.py` without optimization. The verifier uses only the Python standard library.

Each maximal run simultaneously emits the largest run length in its window followed by its original symbol. A window includes the current run, up to L runs left and up to R runs right. Missing lengths are zero. Counts occupy one symbol. N(t) is word length, starting at t = 0.

| L left / R right | 0 | 1 | 2 | 3 | ≥ 4 |
|---|---|---|---|---|---|
| 0 | Exponential | Exponential | Exponential | Linear | Two-cycle |
| 1 | Exponential | Cubic | Linear | Linear | Linear |
| 2 | Quadratic | Exponential | Linear | Linear | Linear |
| ≥ 3 | Linear | Linear | Fixed | Fixed | Fixed |

Linear, quadratic and cubic mean order t, t² and t³ respectively, bounded above and below by positive multiples for all sufficiently large t. Exponential means log N(t) has order t. This classification does not assert the existence of a limiting successive length ratio in every exponential case. A two-cycle alternates between two distinct words of equal length. A fixed word repeats unchanged.

There are exactly five exponential pairs, one quadratic pair and one cubic pair. The degrees are bounded by three among polynomial cases. Comparing (2,0) with (0,2) shows that reflection changes the growth class. Reflecting a word also reverses the order of count and symbol inside each output pair, so it does not preserve this rule.

## Four exponential certificates

Take a substring x of the current word. Its first and last runs might extend outside it. Discard the output of the first L+1 and last R+1 runs when evolving x. The retained runs and everything their windows use are complete inside x. Their emitted pairs occur consecutively in the full output. Even if new runs merge across the edges, the next application of the same trimming argument stays valid. Disjoint occurrences have disjoint retained images because they use different complete input runs.

The verifier finds each 24-symbol witness by taking a slice from the specified generation and checks nonoverlapping copies of that same witness after the indicated number of trimmed steps. Offsets start at zero.

| (L,R) | Generation | Offset | Steps | Copies |
|---|---:|---:|---:|---:|
| (0,0) | 16 | 0 | 13 | 2 |
| (1,0) | 15 | 0 | 10 | 2 |
| (0,1) | 16 | 5 | 10 | 2 |
| (0,2) | 19 | 20 | 30 | 3 |

After j such intervals there are at least copies^j disjoint witnesses. One step at most doubles length, so intervening lengths are also exponentially large by comparison with the next interval endpoint. The same doubling bound supplies the exponential upper bound. The fifth exponential case (2,1) is treated below.

## Right only, radius three

**Exact result.** N(t+28) = N(t) + 848 for every t ≥ 26, with mean increase 212/7 per step. It fails at t = 25.

Here the word has several moving regions. A proof based on adding a single repeating prefix would miss the changes in the middle. Instead, track eight sites where we can insert repeated material.

A site is just before a maximal 333. Insert any number of tiles 3331 or 3332 there. The preceding runs whose windows see the insertion already saw a triple. Their counts cannot change. The suffix sees nothing to its left. Each inserted tile emits itself, since its singleton sees the next triple. In the new word the site offset in the original unmodified evolution becomes twice the number of runs preceding the site. As long as that new site is again before a maximal triple, the insertions can be carried along unchanged. Several ordered sites work simultaneously.

Let X be generation 184 and Y generation 212. The verifier checks that Y equals X with one block added at each of these zero-based offsets in X. Each block is a concatenation of tiles. Its content is recovered directly from Y.

| Site in X | Block length | Tracked site in Y |
|---:|---:|---:|
| 52 | 16 | 52 |
| 510 | 128 | 654 |
| 1182 | 168 | 1326 |
| 2236 | 112 | 2660 |
| 2900 | 168 | 3324 |
| 3954 | 112 | 4658 |
| 4378 | 16 | 5082 |
| 4822 | 128 | 5670 |

Each tracked site stays valid for all 28 steps and lands immediately before or after its own added block in Y. Hence starting with n copies of each block inserted in X gives n+1 copies after 28 steps. At intermediate phases all inserted blocks retain their lengths. Induction proves the length identity for t ≥ 184 in every phase. Direct checks cover 26 through 183.

## Right only, radius four and beyond

For (0,4) the first two-cycle starts at generation 15 with length 90. For (0,5) and (0,6) it starts at generation 8 with length 26. We check exact word equality two steps apart and distinctness of successive words. On the entire radius-six orbit, including both phases, the counts already equal the maxima with unlimited right reach. Monotonicity of each maximum on a fixed word extends that orbit to every larger radius.

## Positive left reach

The fragment proof below covers L ≥ 1 except (1,0), which was settled by the substring certificate above.

## Why the square appears

For (2,0) the first few words are 1, 11, 21, 1211, 111221, 313231, 131113121311. Once the word splits into independent pieces, the following small production system accounts for the quadratic term. A vertical bar marks a cut.

- The leftmost piece cycles through 31 → 1311 → 111321 → 31 | 333211.
- The freshly emitted piece 333211 becomes 333231.
- Each such producer cycles through 333231 → 33323311 → 33323321 → 3332332221 → 3332 | 333231.
- Each 3332 remains unchanged.

The leftmost cycle first reaches 31 at generation 8. There is one copy. Every three steps it adds a producer, each producer adds four permanent symbols every four steps, and none of these producers disappear. After t steps the number of producers is t/3 + O(1). Summing their production gives t²/6 + O(t) symbols. Initial extras contribute at most linearly. To see this directly, at generation 15 the fragments in order are

    1311 | 333231 | 3332332221 | 3331 | 3331 | 3332 | 3331 |
    3332 | 333231 | 3332332221 | 3332 | 33323321

Here 3331 is also fixed. This decomposition and the four updates above suffice to reproduce the quadratic mechanism by hand.

## Exact counts

For every t ≥ 14,

    N(t) = (t² + 10t + c[t mod 6]) / 6
    c = [36, 37, 36, 33, 40, 33]

Equivalently N(t+6) − N(t) = 2t + 16. The successive six-step gains increase by 12. The formula fails at t = 13. Its correction has least period six by inspection. At generations 100 and 1000 the lengths are 1840 and 168340.

For (2,2), N(t+5) − N(t) = 48 for every t ≥ 9. The identity fails at t = 8. The lengths at generations 100 and 1000 are 910 and 9550.

## Why checking finitely many steps proves this

Every output window of four symbols includes two consecutive retained values, which differ. Thus all runs have length at most three, also true initially. For L ≥ 1 an internal maximal 333 followed by a different symbol provides a permanent cut immediately before it. The triple emits 33 and the next run emits 3 followed by a non-3. The left side ends in a retained non-3. Any window reaching across the cut includes the triple, so no further information across it can affect the maximum. This extends the NC Max permanent cut argument to unequal radii.

Represent a fragment by its word and whether a triple immediately follows it. The flag is redundant at R = 0. Split at every available cut after each step. The verifier constructs all reachable fragments, retaining multiplicities. It separately checks whole words through generation 20. With offspring matrix M and vector w of fragment lengths, N(t) is the seed coordinate of M^t w.

The quadratic graph has 26 states. The residual N(t+6) − N(t) − 2t − 16 obeys a monic recurrence of order at most 28 by Cayley–Hamilton applied to M and the two extra coordinates t and 1. Checking 28 consecutive zeros starting at 14 therefore suffices. The six starting values yield the displayed formula by induction. The linear graph for (2,2) has 20 states and its residual needs just one constant coordinate, so 21 zeros starting at 9 suffice. The verifier checks both much further.

## How the whole map is certified

The verifier builds 59 graphs for L = 1 through 6 and R = 0 through 9, excluding (1,0). At L = 6 or R = 9 it compares every reachable fragment's output with that obtained by looking all the way to the corresponding end, including the external triple if applicable. It checks both extensions together at the corner. Maxima are monotone in each radius for a fixed input. Equality at the extremes proves equality at every intermediate radius. Induction therefore covers arbitrarily large finite windows.

Except at (2,1), each strongly connected component with a cycle is a simple cycle with unit internal multiplicities. If the maximum number of cyclic components on a path is h, the length has order t^(h−1). Indeed, paths of length t count offspring. For each fixed route the first h−1 cycle lap counts have O(t) choices each and the final partial or complete laps are determined by the time remaining. For a matching lower bound choose a longest route, spend independently up to a small fixed fraction of t in each earlier cycle and finish in the last cycle. All terminal weights are positive and bounded. The fixed cases are additionally checked by equality of consecutive whole words. Their final lengths for L = 3,4,5,≥6 are 48,52,44,36 respectively.

## An exponential surprise

For (2,1) there is just one branching strongly connected component, with 20 states. Write B for its internal offspring matrix and u for the all-ones vector. The verifier checks exactly

    B^15 u = B^10 u + B^5 u + u.

Consequently the counts of internal descendants obey the Tribonacci recurrence in five-step intervals. Each residue class has positive initial values. Comparing with a geometric sequence gives growth factor λ = 1.129613538… per step, where λ^15 = λ^10 + λ^5 + 1 and λ > 1. The other components are transient or simple cycles. They cannot increase this rate because their polynomial path counts, summed with exponential discount for time outside B, give a convergent bound. Reachability gives the matching lower bound. The internal recurrence need not hold for the entire population.

The key comparison is at fixed L = 2. Extending the window to the right first creates a reproducing branch and then eliminates it. Growth is not monotone in neighbourhood size.
