# The first searches, and why they failed

Before [self-consistent cuts](README.md#self-consistent-cuts) were found, the ordinary method did not solve slipped digits with S = 1 or its mirror. This page records what was learned from the failure. The programs use [older names](README.md#older-names-in-the-programs): they call S = 1 `right-only` and add 1 to every symbol. Words on this page are in plain counts.

**More computing does not help** [Empirical]. For S = 1 and its mirror, an escalated search (twice the samples, 24-run windows instead of 16, a 60-step horizon instead of 36, ten refinement rounds) finds exactly the same 15 certificates as the default search, and none inside the piece that stays uncut ([data/escalate.txt](data/escalate.txt)). The grammar builder stops when a piece exceeds 40,000 symbols, and one piece always does.

**The uncut piece is a frozen region** [Finite + Empirical]. 88% of it is one periodic region of the block `2221122133` (17,939 runs), with an irregular stretch of 2,489 runs at its left end and 11 at its right. In the sequence itself the region is small (65 runs at generation 76), but it grows, and the grammar builder follows it thousands of generations ahead. Then:

- [Finite] The block is a fixed point: a periodic word maps to itself symbol for symbol.
- [Finite] Exactly two of its five run boundaries, after the single 1 and after 33, map to themselves; the other three merge at once. So in a frozen region those two are permanent cuts.
- [Finite] The ordinary certificate check (`Rule.cert`) still rejects them. It requires the evolved window to grow back to the original window, but the rule preserves length here and each step loses known context at the window's outer ends (48 → 44 → 42 → 40 symbols in the check).
- [Empirical] The region only grows: it gains exactly one run per generation, all at its left edge, in a repeating rhythm of +1, +1, +1, +2, +2 symbols, while its right edge stays fixed. Followed over 30 to 44 generations from two starting points ([data/walls.txt](data/walls.txt)).

A diagnostic over 2,000 candidate cuts in the uncut piece agrees: about 64% merge across the cut within a median of 2 steps (the three merging boundaries of five), and the rest run out of known context first (the two permanent ones, which the method cannot confirm).

**NC Range failed in the same way** [Finite + Empirical]. Its uncut piece, also capped at about 40,000 symbols, contains the block `222022212220`, which is also a fixed point. Its periodic regions also grow, gaining 6 runs every 7 generations. Unlike S = 1 it has many such regions (about 1,570 at generation 64, covering 7% of the word). Consensus is different: this search found no cut certificates anywhere, so it is not this phenomenon.

**What followed.** This suggested that "does not close" was a limitation of the check and not of the rules. The self-consistent cuts confirmed it. Simply accepting any cut with periodic surroundings would be unsound, because a cut near a region's edge can still be disturbed; the self-consistency check is what rules this out.

## Reproducing

| Script | What it shows | Time |
|---|---|---|
| [code/fixed_points.py](code/fixed_points.py) | The two frozen blocks, the two permanent boundaries, and the ordinary check rejecting them | 1 s |
| [code/walls.py](code/walls.py) | Edge movement of the largest frozen region for S = 1 and NC Range | 10 s |
| [code/escalate.py](code/escalate.py) | The escalated search, and the diagnosis of the uncut piece | 15 min |

`fixed_points.py` and `walls.py` run in CI as `nc-closure-fixed-points` and `nc-closure-walls`.

[Back to solving rules by cutting](README.md) · [Slipped look-and-say](../slipped-digits/README.md)
