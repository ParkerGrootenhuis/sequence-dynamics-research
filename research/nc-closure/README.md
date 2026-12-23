# NC closure: which neighbour-count rules does the cut method close?

**Status: exploratory.** The NC grammars (NC1, NC2, NC4, the [NC variants](../nc-variants/)) are built by the cut-certificate method in [`../nc4/code/ncgen2.py`](../nc4/code/ncgen2.py): find places where the word provably splits into pieces that evolve independently forever, then close the set of pieces into a finite grammar. This project asks why it closes for some rules and not others, and why the closed grammars differ so much in size (blind sum's grammar is about five times NC2's).

The answer so far has two parts. **Direction matters** (Empirical): within a small family of rules, what a rule reads relative to where it writes its count decides grammar size and closure. **The rules that do not close fail for a fixable reason** (Finite and Empirical): they contain growing periodic regions that are fixed points of the rule. Cuts inside them are permanent, but the certificate check can only confirm cuts in regions that expand.

## The direction family [Empirical]

Six rules f = a·p + b·k + c·l + d on the lengths p, k, l of the previous, current and next runs, each in both output orders: count first (f, v), as in NC1/NC2, or value first (v, f). All runs start from the seed (1, 2, 1). One-sided rules need d = 1: from a one-run seed they get stuck at length 2, because a lone run has no neighbours.

Reversing a word swaps left and right and the two output orders, so a rule and its mirror image have the same growth constant. The palindromic seed makes each mirror pair directly comparable, and every pair agrees: the same growth constant to about 13 digits, and similar grammars. So the differences below come from the rules, not the method.

"Toward" means the rule reads the neighbour on the side where its count is written (the left neighbour, for count first); "away" means the other side.

| f reads | Toward the count's side | Away from the count's side |
|---|---|---|
| one neighbour | closes, about 150 states in the dominant component, recurrence degree ≤ 87, growth 1.3035772690 | **does not close**, growth ≈ 1.2120 |
| one neighbour + own length | closes, about 350 states, degree ≤ 69, growth 1.4415083428 | closes, 2,208 states, degree 752, growth 1.4229287787: this is NC1 |
| both neighbours | | blind sum: about 19,900 states, degree about 7,520 |
| both neighbours + own length | | NC2: about 4,350 states, degree 1,536 |

The degrees are modular Berlekamp–Massey degrees, upper bounds for the algebraic degree (NC1's true degree is 752, NC2's 1,533, blind sum's 7,506; see their projects). Results are in [data/family.tsv](data/family.tsv).

Observations: the same one-sided rule is tiny looking one way and does not close looking the other. Including the run's own length helps on the "away" side (non-closing → NC1; blind sum → NC2) but not on the "toward" side.

## Why the "away" rules do not close

**More compute does not help** [Empirical]. For right-only count first and its mirror, an escalated search (twice the samples, 24-run windows instead of 16, a 60-step horizon instead of 36, ten refinement rounds) finds exactly the same 15 certificates as the default search, and none inside the uncut fragment ([data/escalate.txt](data/escalate.txt)). The grammar builder stops when a piece exceeds 40,000 symbols, and one piece always does.

**The uncut piece is a periodic region** [Finite + Empirical]. 88% of it is one periodic region of the block 3³ 2² 3² 2¹ 4² (17,939 runs), with an irregular stretch of 2,489 runs at its left end and 11 at its right. In the sequence itself the region is small (65 runs at generation 76), but it grows, and the grammar builder follows it thousands of generations ahead. Then:

- [Finite] The block is a fixed point: a periodic word maps to itself symbol for symbol.
- [Finite] Exactly two of its five run boundaries (after 2¹ and after 4²) map to themselves; the other three merge at once. So in a periodic region those two are permanent cuts.
- [Finite] The certificate check (`Rule.cert`) still rejects them. It requires the evolved window to grow back to the original window, but the rule preserves length here and each step loses known context at the window's outer ends (48 → 44 → 42 → 40 symbols in the check).
- [Empirical] The region only grows: it gains exactly one run per generation, all at its left edge, in a repeating rhythm of +1, +1, +1, +2, +2 symbols, while its right edge stays fixed. Followed over 30 to 44 generations from two starting points ([data/walls.txt](data/walls.txt)).

A diagnostic over 2,000 candidate cuts in the uncut piece agrees: about 64% merge across the cut within a median of 2 steps (the three merging boundaries of five), and the rest run out of known context first (the two permanent ones, which the method cannot confirm).

**NC Range fails the same way** [Finite + Empirical]. Its uncut fragment, also capped at about 40,000 symbols, contains the block 2³ 0¹ 2³ 1¹ 2³ 0¹, which is also a fixed point. Its periodic regions also grow, gaining 6 runs every 7 generations. Unlike right-only it has many such regions (about 1,570 at generation 64, covering 7% of the word). Consensus is different: it finds no cut certificates anywhere, so it is not this phenomenon.

**What follows** [Heuristic]. "Does not close" for right-only and NC Range is, very probably, a limitation of the certificate check, not a property of the rules. A sound certificate for periodic regions would let the grammar treat each region's two edges as states of their own, with the periodic interior as an inert, fixed driver; the grammar would then close if the edge pieces do. That is not done. Note that naively accepting any cut with periodic surroundings would be unsound, because a cut near a region's edge can still be disturbed.

**An explanation that was considered and dropped.** An earlier reading of the family table was that "away" rules pass information across every boundary, so fragments stay entangled. The periodic-region analysis contradicts this for the non-closing rules, so the reason behind the direction pattern is open again.

## Two new growth constants [Empirical]

Left + self, count first (f = p + k) grows by 1.4415083428 with recurrence degree at most 69. Left-only, count first (f = p + 1) grows by 1.3035772690 with recurrence degree at most 87 (78 to 87 depending on the seed and orientation; the bound includes seed-dependent cyclotomic factors). Their exact degrees and minimal polynomials can be determined with the [exact-recurrence checks](../../scripts/checks/exact_recurrence.py); not done.

## Reproducing

| Script | What it shows | Time |
|---|---|---|
| [code/fixed_points.py](code/fixed_points.py) | The two fixed-point blocks, the two permanent boundaries, and the certificate check rejecting them | 1 s |
| [code/walls.py](code/walls.py) | Edge movement of the largest periodic region for right-only and NC Range | 10 s |
| [code/family.py](code/family.py) | The twelve-run direction family | 30 min |
| [code/escalate.py](code/escalate.py) | The escalated search for both "away" rules, and the uncut-fragment diagnosis | 15 min |

[code/seeded.py](code/seeded.py) loads the NC4 pipeline with a chosen seed (it patches the three hard-coded seeds in memory; `../nc4/code/ncgen2.py` is unchanged on disk). `family.py` and `escalate.py` need a compiled `research/nc4/code/bm.cpp` as `./bm` in the directory they run from. `fixed_points.py` and `walls.py` run in CI as `nc-closure-fixed-points` and `nc-closure-walls`.

Open questions: a sound periodic-region certificate, and whether right-only and NC Range then close; why direction relative to output order controls grammar size; the exact degrees of the two new constants; Consensus.

[Back to the research index](../README.md)
