# NC closure: which neighbour-count rules does the cut method close?

**Status: exploratory.** The NC grammars (NC1, NC2, NC4, the [NC variants](../nc-variants/)) are built by the cut-certificate method in [`../nc4/code/ncgen2.py`](../nc4/code/ncgen2.py): find places where the word provably splits into pieces that evolve independently forever, then close the set of pieces into a finite grammar. This project asks why it closes for some rules and not others, and why the closed grammars differ so much in size (blind sum's grammar is about five times NC2's).

The answer so far has three parts. **Distance matters** (Empirical): within a small family of rules, how far a count is written from the runs it describes decides grammar size. For one-sided rules, looking the other way changes that distance. **The rules that did not close failed for a fixable reason** (Finite and Empirical): they contain growing periodic regions that are fixed points of the rule. Cuts inside them are permanent, but the certificate check can only confirm cuts in regions that expand. **A new kind of cut fixes it for the one-sided rule** (Theorem, computer-assisted): a *self-consistent cut* assumes what its neighbour looks like and checks that every reachable state keeps the assumption true. With it, right-only and its mirror close.

## The direction family [Empirical]

Six rules f = a·p + b·k + c·l + d on the lengths p, k, l of the previous, current and next runs, each in both output orders: count first (f, v), as in NC1/NC2, or value first (v, f). All runs start from the seed (1, 2, 1). One-sided rules need d = 1: from a one-run seed they get stuck at length 2, because a lone run has no neighbours.

Reversing a word swaps left and right and the two output orders, so a rule and its mirror image have the same growth constant. The palindromic seed makes each mirror pair directly comparable, and every pair agrees: the same growth constant to about 13 digits, and similar grammars. So the differences below come from the rules, not the method.

"Toward" means the rule reads the neighbour on the side where its count is written (the left neighbour, for count first); "away" means the other side.

| f reads | Toward the count's side | Away from the count's side |
|---|---|---|
| one neighbour | closes, about 150 states in the dominant component, growth 1.3035772690 of algebraic degree 71: this is [look-and-say in disguise](#look-and-say-in-disguise) | closes only with [self-consistent cuts](#self-consistent-cuts): 4,271 states in the dominant component, degree 1,761 (exact), growth 1.2124522620 of algebraic degree 1,757 |
| one neighbour + own length | closes, about 350 states, growth 1.4415083428 of algebraic degree 69 | closes, 2,208 states, degree 752, growth 1.4229287787: this is NC1 |
| both neighbours | | blind sum: about 19,900 states, degree about 7,520 |
| both neighbours + own length | | NC2: about 4,350 states, degree 1,536 |

The degrees are modular Berlekamp–Massey degrees, upper bounds for the algebraic degree (NC1's true degree is 752, NC2's 1,533, blind sum's 7,506; see their projects). Results are in [data/family.tsv](data/family.tsv).

Observations: the same one-sided rule is tiny looking one way and needs a new kind of cut, and a grammar about 28 times larger, looking the other. Including the run's own length helps on the "away" side (non-closing → NC1; blind sum → NC2) but not on the "toward" side.

## Why the "away" rules did not close

**More compute does not help** [Empirical]. For right-only count first and its mirror, an escalated search (twice the samples, 24-run windows instead of 16, a 60-step horizon instead of 36, ten refinement rounds) finds exactly the same 15 certificates as the default search, and none inside the uncut fragment ([data/escalate.txt](data/escalate.txt)). The grammar builder stops when a piece exceeds 40,000 symbols, and one piece always does.

**The uncut piece is a periodic region** [Finite + Empirical]. 88% of it is one periodic region of the block 3³ 2² 3² 2¹ 4² (17,939 runs), with an irregular stretch of 2,489 runs at its left end and 11 at its right. In the sequence itself the region is small (65 runs at generation 76), but it grows, and the grammar builder follows it thousands of generations ahead. Then:

- [Finite] The block is a fixed point: a periodic word maps to itself symbol for symbol.
- [Finite] Exactly two of its five run boundaries (after 2¹ and after 4²) map to themselves; the other three merge at once. So in a periodic region those two are permanent cuts.
- [Finite] The certificate check (`Rule.cert`) still rejects them. It requires the evolved window to grow back to the original window, but the rule preserves length here and each step loses known context at the window's outer ends (48 → 44 → 42 → 40 symbols in the check).
- [Empirical] The region only grows: it gains exactly one run per generation, all at its left edge, in a repeating rhythm of +1, +1, +1, +2, +2 symbols, while its right edge stays fixed. Followed over 30 to 44 generations from two starting points ([data/walls.txt](data/walls.txt)).

A diagnostic over 2,000 candidate cuts in the uncut piece agrees: about 64% merge across the cut within a median of 2 steps (the three merging boundaries of five), and the rest run out of known context first (the two permanent ones, which the method cannot confirm).

**NC Range fails the same way** [Finite + Empirical]. Its uncut fragment, also capped at about 40,000 symbols, contains the block 2³ 0¹ 2³ 1¹ 2³ 0¹, which is also a fixed point. Its periodic regions also grow, gaining 6 runs every 7 generations. Unlike right-only it has many such regions (about 1,570 at generation 64, covering 7% of the word). Consensus is different: it finds no cut certificates anywhere, so it is not this phenomenon.

**What followed.** This suggested that "does not close" was a limitation of the certificate check, not of the rules. For right-only that is now confirmed by the self-consistent cuts below. Naively accepting any cut with periodic surroundings would be unsound, because a cut near a region's edge can still be disturbed; the self-consistency check is what rules this out.

## Self-consistent cuts

A self-consistent cut sits at a permanent boundary of a frozen periodic region. Instead of evolving a window until it regrows (which `Rule.cert` needs and a frozen region never does), it **assumes** that the run next to the boundary on each side stays the block's run there, so each side passes the other a constant length. Then it **checks** the assumption on the finished grammar: every state beside such a cut must end (or begin) with exactly that run. Both pieces beside a cut keep their outer drivers in all their descendants, so if every reachable state passes, induction on time shows the assumption holds forever: the pieces really exchange the assumed lengths, their adjacent values differ so they never merge, and their children are again checked states. If any state fails, nothing is claimed. (This is the standard method of proof by an inductive invariant, applied to these grammars.)

**Right-only, count first (f = l + 1), and its mirror** [Theorem, computer-assisted; Finite for the degree]. Cutting at the block 3³ 2² 3² 2¹ 4²'s two permanent boundaries (after 2¹ and after 4²):

- The grammar closes with 4,528 states; 31 of them have a self-consistent cut on one side and 1 on both sides (two copies of the block, which maps to itself). All 33 state ends beside the cuts pass the check.
- The grammar's lengths agree with the real sequence through generation 60.
- The dominant component has 4,271 states and period 1, with growth constant 1.2124522620.
- [Theorem, computer-assisted] Its length sequence has minimal recurrence of degree exactly 1,761. The recurrence polynomial P has integer coefficients of at most 23 digits; it is Φ₅ (the 5th cyclotomic polynomial) times an irreducible polynomial H of degree 1,757. So the growth constant is an algebraic number of degree 1,757 with minimal polynomial H. The argument is the one used for NC4 and the NC variants (see [`scripts/checks/exact_recurrence.py`](../../scripts/checks/exact_recurrence.py)):
  - modular minimal polynomials at 12 primes ([data/bm_right_only.txt](data/bm_right_only.txt)) show no shorter recurrence exists;
  - P, found by CRT over 40 primes ([data/exact/](data/exact/)), annihilates the sequence for every t, checked in exact arithmetic by Cayley–Hamilton;
  - P divides exactly by Φ₅, and the factor degrees of H modulo 10 primes ([data/factorisations/](data/factorisations/)) leave no possible degree for a proper factor ([data/certificate_right_only.json](data/certificate_right_only.json)).
- The mirror rule (left-only, value first) gives identical numbers. So do rebuilds with a different sampling seed, a larger sample, or 20 instead of 10 runs recognised on each side of a cut; the last adds 10 states, all outside the dominant component. Total state counts depend on such choices; the dominant component, growth constant and degree did not.

**NC Range** resisted this version of the cut, because its frozen stretches repeat in length but not in value: 2³ runs separated by single markers in a non-repeating order. Cutting on the lengths alone closes it, with a growth constant of degree 73. See [NC variants](../nc-variants/README.md#nc-range). The `range` option of `self_consistent_cuts.py` is the earlier attempt, kept for the record.

Output of all three runs: [data/self_consistent_cuts.txt](data/self_consistent_cuts.txt).

**An explanation that was considered and dropped.** An earlier reading of the family table was that "away" rules pass information across every boundary, so fragments stay entangled. The periodic-region analysis contradicts this for the non-closing rules, so the reason behind the direction pattern is open again.

## Slipped counts

What if the counts in look-and-say slip, so that before each digit stands the length of the run S places ahead? The degree of the growth constant goes from 71 to 1,757, 13,697 and about 618,400 (estimated) for S = 0, 1, 2, 3. S = 1 is right-only, solved above. This has its own page: **[Slipped counts](SLIPPED_COUNTS.md)**.

## Look-and-say in disguise

**[Theorem, computer-assisted]** The two rules that look towards the side their count is written on have growth constants of small degree:

| Rule (count first) | Writes | Growth constant | Algebraic degree |
|---|---|---|---|
| Left-only | previous run's length + 1 | 1.3035772690 | **71** |
| Left + self | previous run's length + this run's | 1.4415083428 | **69** |

Left-only's constant is Conway's constant: its growth polynomial is the one found for ordinary look-and-say. The reason is visible in the word. For runs v₁^k₁ … vₙ^kₙ, left-only writes 1 v₁ (k₁+1) v₂ (k₂+1) … vₙ, so each count lands right after the run it describes. Apart from the ends, that is look-and-say with the value written first and every count one larger. Left + self writes k₁ v₁ (k₁+k₂) v₂ (k₂+k₃) … vₙ: each number stands between the two runs whose lengths it adds.

So a count that lands next to what it describes gives a small grammar, and one that lands a run away, as in right-only, gives a large one. [Slipped counts](SLIPPED_COUNTS.md#what-matters-is-the-distance) follows this further. Why the degree grows so fast with the distance is open.

[code/toward_side.py](code/toward_side.py) proves the degrees from two seeds each and checks the word identities; the polynomials are in [data/toward/](data/toward/). Both have the full symmetric group as Galois group, and each has 47 roots outside the unit circle, so neither constant is a Pisot or Salem number [Finite, from the algebraic-profile programs].

## Rules that look two runs away [Empirical]

Growth estimates from words of about 150 million symbols ([code/two_away_growth.cpp](code/two_away_growth.cpp)). Apart from the run after next, solved above, none has a closed grammar yet. An early search with one-sided cuts failed, but it also failed on a control that is known to close, so it says little. The [flexible search](code/slip_search.cpp) has not been tried on them.

| Before each value, write | Growth per step |
|---|---|
| Previous run + run after next | about 1.4032 |
| Runs two away on each side, added | about 1.3827 |
| Run two back + next run | about 1.3814 |
| Difference between the two neighbours (one run away) | about 1.2793 |
| Largest of the four nearest runs, not counting this one | about 1.155 |

## On a circle

What happens to these rules when the word has no ends is described in [CIRCLES.md](CIRCLES.md).

## Reproducing

| Script | What it shows | Time |
|---|---|---|
| [code/fixed_points.py](code/fixed_points.py) | The two fixed-point blocks, the two permanent boundaries, and the certificate check rejecting them | 1 s |
| [code/walls.py](code/walls.py) | Edge movement of the largest periodic region for right-only and NC Range | 10 s |
| [code/family.py](code/family.py) | The twelve-run direction family | 30 min |
| [code/escalate.py](code/escalate.py) | The escalated search for both "away" rules, and the uncut-fragment diagnosis | 15 min |
| [code/build_component.py](code/build_component.py) | Rebuilds the closed right-only grammar and writes its dominant component for the exact-recurrence checks | 6 min |
| [code/toward_side.py](code/toward_side.py) | Exact growth polynomials of the two toward-side rules | 3–6 min |
| [code/two_away_growth.cpp](code/two_away_growth.cpp) | Growth estimates for rules that look two runs away | 2 min |
| [code/self_consistent_cuts.py](code/self_consistent_cuts.py) | Self-consistent cuts: the closed right-only grammar and its check (`right-only`, `left-only-vf`), and the NC Range attempt (`range`) | 7 min each |

The programs for slipped counts are listed on [their page](SLIPPED_COUNTS.md#reproducing).

[code/seeded.py](code/seeded.py) loads the NC4 pipeline with a chosen seed (it patches the three hard-coded seeds in memory; `../nc4/code/ncgen2.py` is unchanged on disk). `family.py`, `escalate.py` and `self_consistent_cuts.py` need a compiled `research/nc4/code/bm.cpp` as `./bm` in the directory they run from. `fixed_points.py` and `walls.py` run in CI as `nc-closure-fixed-points` and `nc-closure-walls`; the right-only closure is the manual-run check `nc-closure-self-consistent-cuts`. Its exact recurrence is checked by `nc-closure-exact-factor` (every push) and `nc-closure-exact-inputs`, `-recurrence`, `-rederive` and `-rebuild` (manual).

Open questions: why the degree grows so fast with the distance between a count and the run it describes; rules that look two runs away.

[Back to the research index](../README.md)
