# Run entropy for the seed 1

A run is coded by its digit and length, using A, B, C for one to three ones and D, E, F for one to three twos. Let p(k) count distinct words of k consecutive complete runs occurring anywhere in any iterate, including at the ends. We use base-two logarithms. Splitting a word gives p(i+j) ≤ p(i)p(j). Unbounded row lengths ensure that p(k) is positive for every k. Subadditivity gives h = lim log₂ p(k)/k = inf log₂ p(k)/k.

## Update and unboundedness

Each current run ends its replacement with its own digit. It keeps an additional digit if its length equals its digit. It contributes one digit to the run on its left if it is B or D. For the leftmost run, that contribution creates a new singleton. This gives next length 1 + [length = digit] + [right neighbour is B or D]. Hence all lengths stay in {1,2,3}.

When the first run is B, it creates D, which creates A at the following update. To check recurrence of the leading B, one can use a finite left-edge graph. Keep up to four leading runs. If four are present, allow either incoming bit at run four. If fewer, use zero. The accompanying edge_check.py verifies that in the reachable graph no path of 5 steps can avoid adding a run. Thus the lengths are unbounded.

## Exact short counts

The program finite_counts.py keeps three sets of windows of a given width m, starting with the first row of width m. All runs survive and only the left edge grows. Every future m-window is either an updated existing m-window or starts at a newly created run. For existing windows, check both possible bit values by overlapping a second allowed window by m−1 runs. Allow bit zero at a known suffix as well. Keep left and right boundary sets separately. Iterate until no set grows. Induction gives a superset of all possible windows. Project to smaller widths, including all earlier rows. Some false positives may remain.

Use the 20,000-step lower counts from block_counts.cpp, which records width-15 windows and all shorter suffixes, then projects by dropping the last run. Every shorter window is either a suffix or such a projection. Together the bounds agree at 6,16,39,89,193,406,843,1702 through width eight. At width nine they give 3472 through 3474.

## Upper bound for arbitrarily long words

Run entropy_upper.py with Python 3, NumPy and SciPy. It starts with all one-run words. To extend by one run, require both shorter, overlapping subwords to be allowed. To refine a list of k-windows, take every compatible pair of k-windows overlapping by k−1. The resulting k+1 runs have a uniquely determined updated first k runs. Keep only k-windows that can be produced this way and were already on the list.

An invariant justifies this deletion. At each finite stage there is some margin M such that every window at least M runs from both ends is on the current list. Initially M=0. Extension preserves the margin. Each refinement can increase M by one. Indeed, a window with margin M+1 already existed in the previous row and both parent windows have margin at least M. The seed row cannot itself contain a window with that margin. The program uses finitely many refinements, so its final margin is fixed, independent of the length of the word whose entropy is sought.

For k=18 the program keeps 1,586,721 candidate edges joining their 17-run prefixes to their 17-run suffixes. The adjacency matrix A has 810,794 vertices. The program constructs a vector v with positive integer entries and verifies 100 A²v ≤ 392 v coordinate by coordinate. The maximum row sum is three. The safety checks bound all matrix products, sums and scaling operations inside signed 64-bit arithmetic.

Induction gives A^(2j)v ≤ 3.92^j v. Since v is strictly positive, the total number of paths of length t is at most a fixed constant times 3.92^(t/2), including odd t by the row-sum bound. Any long observed word can be trimmed by M runs on each end to give such a path. Restoring those ends contributes at most 6^(2M) choices, independent of the word length. Thus h ≤ log₂(3.92)/2 < 0.985427 bits per run. The graph may permit paths that never occur from seed 1. Its spectral radius does not give a lower bound.

## A conditional route to positivity

The rightmost k runs evolve autonomously once born. Let P(k) be their least eventual period. P(1)=2. In a run of twos the flag indicating length two toggles on each incoming 1. Over a period P of the shorter suffix this flag toggles overall exactly if the pulse count is odd. In that case the new period is 2P, otherwise P. The full length is determined by the previous flag and input, so it adds no further factor. For a run of ones, its length-one flag resets to zero on input 1, and toggles on input 0. This adds no period factor because P is even. The shorter suffix remains visible under projection, so no prior factor is lost.

Write D(k) for the number of even widths up to k where the incoming pulse count over the previous period is odd. Then P(k)=2^(1+D(k)). The P(k) states of a minimal cycle are distinct k-windows of the actual sequence. Hence h ≥ limsup D(k)/k. This is only a sufficient test for positive entropy. A zero doubling density would not rule out positive entropy elsewhere in the rows. The finite data do not settle the sign.

## Reproduction

Run from this directory. The C++ files require C++17. The upper-bound program may need several hundred MB of memory.

    python edge_check.py
    python -c "from finite_counts import prove; prove(12,10)"
    c++ -O3 -std=c++17 block_counts.cpp -o counts && ./counts
    c++ -O3 -std=c++17 suffix_periods.cpp -o suffix && ./suffix
    python entropy_upper.py

The text files contain the original outputs. The finite_counts output uses an earlier short enumeration for its own lower column. Replace that column by the stronger counts.txt values.
