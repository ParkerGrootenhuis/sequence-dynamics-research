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

Look-and-say says how long *this* run is, then its digit. Suppose the count slips: say the length of the run S places ahead instead. (The rules here also add 1, which away from the ends only renames the digits.)

| Say the length of | Growth constant | Algebraic degree |
|---|---|---|
| this run (S = 0, look-and-say) | 1.3035772690 | 71 (Conway) |
| the next run (S = 1, right-only) | 1.2124522620 | 1,757 |
| the run after next (S = 2) | 1.2647670448 | **13,697** |
| three runs ahead (S = 3) | 1.2507171397 | about 618,400 [Empirical, not proved] |

### What matters is the distance

Slipping the count **back** gives nothing new. Say the length of the run S places back, and the rule is the mirror image of slipping S − 1 places ahead:

| How far the count lands from the run it describes | Slipping ahead | Slipping back | Algebraic degree |
|---|---|---|---|
| 0 (right beside it) | this run | 1 back | 71 |
| 1 run away | 1 ahead | 2 back | 1,757 |
| 2 runs away | 2 ahead | 3 back | 13,697 |
| 3 runs away | 3 ahead | 4 back | about 618,400 [Empirical, not proved] |

**[Theorem]** For every word w and S ≥ 1, the S-back rule applied to w, without its first symbol, is the reversal of the (S−1)-ahead rule applied to the reversal of w, without its first symbol.

*Proof.* Each rule keeps the values v₁ … vₙ of the runs in order and writes one count before each. Look at the count between vᵢ₋₁ and vᵢ. Seen from that gap, run i − 1 is the first run on the left and run i is the first on the right. The S-back rule writes the length of run i − S, the S-th run on the left. The (S−1)-ahead rule writes the length of run i + S − 1, the S-th run on the right. Reversing the word swaps left and right, so the two agree in every gap. Only the count before v₁, which stands in no gap, is left over. ∎

The two rules differ only in one symbol at an end of the word, and in the growing words the growth comes from the interior, so the growth constants should be equal. That last step is not proved here in general. For 2 back and 3 back, direct simulation gives 1.2122 and 1.2640 [Empirical], in line with 1 and 2 ahead. [code/slip_mirror.py](code/slip_mirror.py) tests the theorem on random words.

So there is one family of slipped counts, ordered by how far the count lands from the run it describes. In the [direction family](#the-direction-family-empirical), looking "toward" or "away" matters for the one-sided rule because it changes this distance from 0 to 1.

### Slipping further [Empirical]

The growth constant does not follow the degree. Simulated on a circle, from two random starts each, it swings for small slips and then levels off:

| S | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 10 | 20 | 30–200 | counts shuffled |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Growth per step | 1.3037 | 1.2125 | 1.2650 | 1.2507 | 1.2655 | 1.2654 | 1.2671 | 1.2666 | 1.2656 | 1.2653–1.2655 | 1.2675 |

The last column replaces the slip by a random shuffle of all the counts at every step. The limit for large slips, about 1.2654, is close to it but lower. A possible reason [Heuristic]: counts from far away still arrive in their original order, and that order is not random. The values are read from [data/slip_growth.txt](data/slip_growth.txt), made with [code/slip_growth.cpp](code/slip_growth.cpp); the two starts agree to about 0.0002.

### The proofs

**The run after next** (f = length two runs ahead + 1, count first, seed 1211312) [Theorem, computer-assisted]:

- It has a frozen region too: the block 3³ 2² 4² 3² 2¹ covers 18,714 of the 20,350 runs of the ordinary grammar's largest piece. A self-consistent cut after 2¹ closes the grammar with 35,644 states. Two runs of information cross each cut, so the check covers two runs on the right of it; all 29 state ends pass. Lengths agree with the real sequence through generation 45.
- The dominant component has 35,437 states. Its minimal recurrence has degree exactly 13,701 and factors as Φ₅ times an irreducible polynomial H of degree 13,697, the minimal polynomial of the growth constant. Right-only's recurrence has the same extra factor Φ₅. The argument is the one above, with coefficients of at most 191 digits.
- Factorisations of H modulo 7, 11, 13, 17 and 19 ([data/factorisations/](data/factorisations/)) leave no degree for a proper factor. They come from [code/ddf_small.cpp](code/ddf_small.cpp), a version of `research/nc4/code/ddf.c` for small primes. It agreed with sympy on 23 smaller cases.
- As a control, the same program run for S = 1 gives right-only's growth constant 1.2124522620 and, from a different set of cuts, the same modular recurrence degree 1,761.

This is the highest proved degree in the repository, from one of its simplest rules. The Galois group of H is the full symmetric group S₁₃₆₉₇: the saved factorisations also pass the test used in the [algebraic profile](../algebraic-profile/README.md).

**Three runs ahead** (S = 3, same seed):

- [Theorem, computer-assisted] The grammar closes, with 1,585,510 states. It uses 2,598 ordinary cuts and one self-consistent cut, in a frozen region with block 3³ 2² 4² 2² 4² 2¹ 3³ 2¹. All 15 piece ends beside that cut pass the check. Lengths agree with the real sequence through generation 65. Growth constant 1.2507171397.
- [Empirical] The recurrence degree of the dominant component is 618,502 modulo one prime, or 618,408 without cyclotomic factors. For S = 1 and 2 the same computation lands 5 and 4 above the proved algebraic degree, so about 618,400 is expected here. It is not proved: the polynomial has not been found over the integers or shown to be irreducible, and if it factors, the growth constant's degree is lower. Details: [data/slips/slip3_degree.txt](data/slips/slip3_degree.txt).
- The method used for S = 1 and 2 will not prove it. If coefficients keep growing in proportion to the degree, the integer polynomial would take several gigabytes, and factoring it modulo primes is far out of reach of the programs here.

The proof has two separate programs. [code/slip_search.cpp](code/slip_search.cpp) looks for cuts, and [code/slip_verify.cpp](code/slip_verify.cpp), written independently, trusts nothing it is given: it proves every cut again, rebuilds the grammar and checks it. It needs one minute and about 1 GB of memory for S = 3. It also verifies S = 1 and 2, and it rejected four deliberately damaged lists of cuts.

The search finds cuts the earlier one could not, for two reasons. Each step writes a new count between the two sides of a cut, and it may go to **either** side; the earlier search always gave it to the right. And only the right side of the window has to recur, because these rules never read left. The same idea may help with the rules that are still open.

The degree rises by factors of about 25, 8 and 45. Why is open, and so is S = 4.

**Smaller grammars** [Finite]. The number of states depends on which cuts are used, so a search over cuts and their priorities was run for S = 1 and 2:

| S | Algebraic degree | States as published | Fewest states found |
|---|---|---|---|
| 1 | 1,757 | 4,528 (2.58 per degree) | 3,670 (2.09), in [cuts_1_small.txt](data/slips/cuts_1_small.txt) |
| 2 | 13,697 | 35,644 (2.60 per degree) | 27,098 (1.98), in [cuts_2_small.txt](data/slips/cuts_2_small.txt) |

No such grammar can have fewer states than the algebraic degree. The published grammar for S = 3 has 2.56 states per degree if the estimate of 618,400 is right, in line with the other two. That supports the estimate [Heuristic]; it does not prove it. For [NC Range](../nc-variants/README.md#nc-range), by contrast, a poor choice of cuts gave a grammar fifty times larger than its degree.

The frozen region depends on the start. For S = 1 it has the block 3³ 2² 3² 2¹ 4² from 121 and 4² 2¹ 3³ 2² from 1211312. The growth constant is the same.

## Look-and-say in disguise

**[Theorem, computer-assisted]** The two rules that look towards the side their count is written on have growth constants of small degree:

| Rule (count first) | Writes | Growth constant | Algebraic degree |
|---|---|---|---|
| Left-only | previous run's length + 1 | 1.3035772690 | **71** |
| Left + self | previous run's length + this run's | 1.4415083428 | **69** |

Left-only's constant is Conway's constant: its growth polynomial is the one found for ordinary look-and-say. The reason is visible in the word. For runs v₁^k₁ … vₙ^kₙ, left-only writes 1 v₁ (k₁+1) v₂ (k₂+1) … vₙ, so each count lands right after the run it describes. Apart from the ends, that is look-and-say with the value written first and every count one larger. Left + self writes k₁ v₁ (k₁+k₂) v₂ (k₂+k₃) … vₙ: each number stands between the two runs whose lengths it adds.

So a count that lands next to what it describes gives a small grammar, and one that lands a run away, as in right-only, gives a large one. [Slipped counts](#what-matters-is-the-distance) follows this further. Why the degree grows so fast with the distance is open.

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
| [code/slipped_counts.py](code/slipped_counts.py) | Closes the slipped-count grammars (`1` = right-only, `2` = run after next) and writes their dominant components | 4–9 min |
| [code/slip_verify.cpp](code/slip_verify.cpp) | Proves the lists of cuts in [data/slips/](data/slips/) and rebuilds the slip 1, 2 and 3 grammars | 1 s, 2 s, 1 min |
| [code/slip_mirror.py](code/slip_mirror.py) | Tests that slipping back is the mirror image of slipping ahead | 1 s |
| [code/toward_side.py](code/toward_side.py) | Exact growth polynomials of the two toward-side rules | 3–6 min |
| [code/two_away_growth.cpp](code/two_away_growth.cpp) | Growth estimates for rules that look two runs away | 2 min |
| [code/slip_search.cpp](code/slip_search.cpp) | Finds the cuts | 2 min; 25 min for slip 3 |
| [code/dominant_component.py](code/dominant_component.py), [merge_states.cpp](code/merge_states.cpp), [sequence_mod.cpp](code/sequence_mod.cpp), [berlekamp_massey_31.cpp](code/berlekamp_massey_31.cpp), [strip_cyclotomic_31.py](code/strip_cyclotomic_31.py) | In this order: the modular recurrence degree from a graph written by `slip_verify` | seconds; 2 h for slip 3 |
| [code/self_consistent_cuts.py](code/self_consistent_cuts.py) | Self-consistent cuts: the closed right-only grammar and its check (`right-only`, `left-only-vf`), and the NC Range attempt (`range`) | 7 min each |

[code/seeded.py](code/seeded.py) loads the NC4 pipeline with a chosen seed (it patches the three hard-coded seeds in memory; `../nc4/code/ncgen2.py` is unchanged on disk). `family.py`, `escalate.py` and `self_consistent_cuts.py` need a compiled `research/nc4/code/bm.cpp` as `./bm` in the directory they run from. `fixed_points.py` and `walls.py` run in CI as `nc-closure-fixed-points` and `nc-closure-walls`; the right-only closure is the manual-run check `nc-closure-self-consistent-cuts`. Its exact recurrence is checked by `nc-closure-exact-factor` (every push) and `nc-closure-exact-inputs`, `-recurrence`, `-rederive` and `-rebuild` (manual).

Open questions: why the degree grows so fast with the distance between a count and the run it describes; rules that look two runs away.

[Back to the research index](../README.md)
