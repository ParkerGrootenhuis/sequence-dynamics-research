# One-sided RG — checkpoint 27: unconditional left clock and arbitrary-width separated-marker collision theorem

Target remains N(t)=4 sqrt(t/3)+O(log t), seed R1=(1,), generation zero. This checkpoint continues 26 (GLOBAL_CLEAN_FEEDING.md) and the earlier left injection and collision catalogues. It proves the all-time protected left injection using checkpoint 26, and a new analytic collision closure and resonance ledger for arbitrary widths, including terminal collisions, under explicit magnitude separation. It does not establish those magnitude hypotheses indefinitely along R1 or bound the total number of resonances. No new record full-orbit or reduced-suffix levels are claimed.

## 1. Unconditional left injection

The signed-word reference rule is unchanged. Write G_a=-a and R_a=a. Checkpoint 26 proves that no shared R1 between greens occurs on the seed orbit. Thus any cut G_left,1,B,G_right counts down for B-2 transitions, no matter what happens outside the cut. The left-of-cut word evolves identically to the word truncated after (1,B) and supplied with an artificial green sentinel: both faces stay green, the left face takes the unit and the right face takes one from B, and normalization cannot cross the cut. The exterior need not itself be regular.

Let t(a)=3a²/4+11a/2+3 for even a>=100. Use the 32-token W(a) of checkpoint 6, reproduced here:

```
(-a,1,4,-a,-(3a+9),1,4,-(2a+3),-(4a+5),1,2,-(3a+5),-(5a+9),
 1,a-7,-(6a+9),-9,1,9a-20,-(2a+26),1,5a-31,-(5a+34),1,6a-46,
 -(8a+38),1,2a-49,-(11a+40),1,3a-66,-(13a+57))
```

Define P(a) = W(a) followed by (1,16a-188,-81,-(19a-33),1,13a-228). The last gap's right face is green. At a=100 the literal seed trajectory is exactly at this prefix at t=8053; the included independent reference replay verifies the complete word. During 3a+14 steps its last guard has residual B=10a-242>=3. The inherited checkpoint-6 affine certificate, independently regenerated in affine_prefix.py, produces the prefix

```
W(a+2), 1,16a-156,-81,-(19a+5),1,13a-202,
 -(3a+95),-(22a-19),1,10a-242
```

with a green immediately on the right. Its first 38 tokens are P(a+2); the right face of this new prefix is also green. Since t(a+2)-t(a)=3a+14, induction proves P(a) at every such clock date. This is unconditional relative to the checkpoint-26 theorem, not a regular-return or full-word asymptotic claim. The 13-token quadratic clock of checkpoint 3 is contained in W(a). The two nominal doubles emitted per cycle have the exact magnitudes and deadlines of the prior injection theorem, with one new double and the updated old one, not two newly added doubles.

We independently certify a larger 85-token affine prefix at every even a>=400. The exact coefficients c,d for token c+d*n, n=(a-400)/2, are obtained from the first 85 tokens of the a=400 and 402 complete words in clockstates.txt. The seed base is t(400)=122203. The rightmost reservoir is B=2330+18n, and the cycle length is 1214+6n, so it stays protected. The symbolic calculation has 34 literal transitions and 8 regular jumps, outputting 89 tokens before its original guard's right face. Its first 85 are precisely the shifted prefix c+d+d*n and have a green right face. At every intermediate generation the simulated prefix including its original guard has at least 84 tokens, and the actual orbit has at least one additional green right face. Therefore N(t)>=85 for every t>=122203. This is only a fixed lower bound, not a proof that N(t) tends to infinity. The 85-token certificate includes all six level-0 doubles and part of level 1 at the clock dates. We do not infer a uniform-in-width prefix induction from these finite symbolic certificates.

The affine verifier uses exact integer pairs, checks signs for the entire ray and checks every equality comparison either identical or with no nonnegative integer root. Regular jumps require a common affine minimum across the entire ray; the countdown leaves all green pair differences unchanged and every gap at least 2. The initial exterior protection is assured by checkpoint 26. The verifier checks that the old guard remains (1,B-elapsed) with green faces, and verifies the output coefficient-by-coefficient. The prefix coefficients were discovered from two finite states, but the proof is the exact all-parameter verification and induction, not the extrapolation.

## 2. Arbitrary-width interior collision closure: hypotheses

A core consists of n>=2 colonies, each one or two green tokens, all separated by gaps (1,B) with B>=2. There is a protected exterior reservoir on each side. Let d=B-2 for each original internal gap, D=max d, and L=D+7. (The minimum d need not be zero.) Let m be the number of original core green tokens, called markers, in their spatial order. Require

    a_i > 4L+10,
    |a_i-a_(i+1)| > 4L, for i=1,...,m-1.

Only adjacent markers must be separated: nonadjacent marker magnitudes may coincide. Both exterior guards have magnitude >=L+2 and green exterior faces; they must count down until L, as is automatic in the seed orbit by checkpoint 26 or in the finite sentinel realization below. The central rule can also be verified independently under supplied protected exterior faces. A right or left core endpoint stays green because it feeds on its outer cut. No condition on the number of colonies or on the pattern of initial deadlines is imposed. The magnitude conditions are conservative sufficient conditions, not necessary ones.

**Theorem.** At generation L the core is again regular, with each maximal red block (1,B') for B'>=2 and every green colony of length 1 or 2. Both exterior cuts are unchanged except for their countdown. Throughout the episode there are at most 4m-3 core tokens (not counting exterior cuts). Every initial marker survives as one token, with magnitude within 2s of its initial value at time s; each either stays green or flips from green to red exactly once and stays red through the episode. Every flip occurs by D+4. If H is the number of core greens, its exact change is the red-run ledger in §4. In particular, if n_d is the multiplicity of initial expiry d,

    H(L)-H(0) <= sum_d floor(n_d/2).

If the initial deadlines are pairwise distinct, H(L)<=H(0). This is an arbitrary-width theorem, not a finite enumeration of collision widths.

## 3. Proof: local interval grammar

A marker is tagged by its original position, not its green identity (the original identity ends when a green flips). A marker changes magnitude by at most two each step while isolated. It remains a single token even if red, because its surviving red run is singleton and emits (1,marker magnitude). The new count 1 is assigned to the interval *before* that red marker. If an unfed green marker flips, it contributes no count at that step. All other tokens between two markers belong to their interval. On the proposed trace small-token magnitudes are bounded by max(D+2,10+2s) at generation s: the initial timer is <=D+2, the only later new small greens have birth magnitude at most 10, and grow by at most 2 per step. The explicit grammar below establishes this bound, and shows there are at most three intervening small tokens at every step. Thus at all times s<=L, marker magnitude >=a_i-2s > max(D+2,10+2s), and successive marker magnitudes differ because |a_i-a_(i+1)|>4L. No marker can fuse with a small token, a neighboring marker, or disappear by feeding. Nonadjacent markers cannot interact without crossing a surviving intervening marker. These bounds and the interval grammar close a simultaneous induction, not a prior assumption that markers survive. The raw counts in the grammar are also small, so no normalization step can create an equal run containing a marker. Feeding conflicts are absent in the listed interval shapes (shared R2 is allowed), and are absent on protected exterior cuts. Every green with a red neighbor therefore feeds, consistently with the literal rule. Boundary marker colors may depend on their OTHER interval, but its actual color transition is always permitted by the grammar.

Notation: write G or R for the marker color, with unspecified large magnitude, and write the small intervening word explicitly. There are two possible initial intervals.

### 3.1 Initially empty interval (within an original double)

Both markers initially green. While both stay green the interval stays empty. If only the left marker flips at some transition, the interval is still empty at that generation, and the remaining right green feeds directly from the left red forever within the episode. The stable R-G interval is empty. If only the right marker flips, the next step emits a unit before it, giving the stable G-(1)-R interval; the left green feeds from the red marker first and subsequently from its emitted unit. Thus if both markers ever flip, they must do so simultaneously. In this case, from their joint flip generation u the intervening words are

    time u: empty; u+1: (1); u+2: G3; u+3: G5,1.

Indeed both red markers survive and the right marker emits its count unit each step. At u+1 the intervening unit survives (both neighbors red), reproduces two ones, and the right count makes three, fusing to G3. This then consumes from both red markers and grows to G5, and the right count becomes a trailing unit. Thereafter a single green grows by two and the trailing unit persists. No future small fusion can change these stable forms within the horizon.

### 3.2 Initially an ordinary gap (1,B)

Both markers feed from the gap while it counts down, so neither can flip before or at the transition starting at d=B-2. At d+1 the intervening word is G2; both markers are still green. At d+2 the intervening word is R2 (G2 was unfed); one, both or neither marker may have flipped in that step, depending on feed from its other side. Call a flip **early for this gap** if its generation is d+2. At d+2 every still-green marker feeds from R2, so it cannot flip in the next transition. The following exact four cases exhaust all possibilities:

| Early markers | Small word at d+3 | Subsequent behavior |
|---|---|---|
| neither | empty | exactly the initially empty grammar, starting with G-G |
| left only | G2 | small green eats left red; if right marker remains green, interval R-G is G_g; if it later flips, next step adds trailing 1 |
| right only | G3 | small green eats right red, then its emitted unit; interval G-R is G_g,1 from d+4; if left marker later flips, G_g consumes both sides |
| both | (1,2,1) | at d+4 G3,2,G3; at d+5 G10,1; subsequently one growing green and trailing unit |

Here g denotes the increasing positive magnitude of the small green, not a fixed constant. For left only, the R2 loses one unit to the right green; its singleton (1,1) fuses G2. For right only the left green consumes one unit from R2, and the right red marker emits its count, creating three ones and G3. For both, R2 survives and reproduces (1,2), plus the right marker's unit. On the next step the three old reds reproduce (1,1),(1,2),(1,1), and the right marker's count; the output G3,2,G3 follows from the two triple-one runs. On the next step both G3 gain two, share the middle R2 and consume it; their G5s fuse G10, and the red right marker emits a new unit. These are exact literal transitions. The small green in either one-early branch stays fed by its red-side neighbor or the emitted unit; later flipping of the opposite marker does not remove this feed.

### 3.3 Last flip and regular return

After generation d+3 of an original gap, the support (availability of a red neighbor) from that interval to a still-green marker can never change from available to unavailable. In the empty grammar support can start when the opposite marker flips, and then persists. In the one-early grammar a still-green marker has a small green next to it, so no support from that interval, permanently until it flips. In the both-early grammar there are no surviving green markers in that interval. The initially empty double grammar has the same monotonicity from generation zero. Thus by D+3 each still-green marker either has no available feed (so flips at D+4), or it has support from at least one interval or an exterior protected guard, which persists. No later marker flips are possible. Once colors are fixed, the initially empty grammar needs at most three steps, and the early grammar is stable by d+5 or at most one step after a later flip. Hence at L=D+7 all intervals are of these stable forms:

    G-G: empty;
    G-R: (1) or (G_g,1);
    R-G: empty or (G_g);
    R-R: (G_g,1).

Every red marker is preceded by a unit and has a green on its other side. Consecutive red markers have an intervening small green. Thus all red blocks are (1,marker value), bounded by greens. Every remaining green marker has an available red neighbor by the support argument, and every small green in a stable interval also feeds. There cannot be three consecutive greens (the middle one would have no red neighbor). This proves the claimed regular return, and the bound m+3(m-1)=4m-3 holds even in nonregular intermediate steps. This proof uses all widths at once.

## 4. Exact green ledger and deadline-resonance bound

At the return, partition the red markers into maximal runs of consecutive original marker indices. A run of ell red markers has lost ell original greens. Every internal interval between those markers now contains exactly one small green, contributing ell-1. Each of its two boundary intervals, between a red marker and a green marker, contributes one small green iff the interval was originally a gap and the red endpoint flipped early for that gap. This is the complete grammar above; initially empty intervals and late flips across previously cleared gaps contribute no boundary small green. Let e_left,e_right be these two 0/1 indicators. All intervals between two green markers are empty. The exact ledger is therefore

    H(L)-H(0)=sum_red_runs (e_left+e_right-1).

Each run contributes -1, 0 or +1. A positive run has two early boundary gaps. To bound their number, partition each red run into maximal plateaus of markers with identical flip generation (not necessarily identical magnitudes). Suppose a positive run has p plateaus. There are p-1 internal intervals separating unequal flip generations. The interval grammar implies that each such interval was originally a gap, and its earlier-flipping endpoint flipped early for that gap: initially empty intervals cannot have unequal flip generations if both markers flip; the neither-early gap reduces to the same empty case. Assign each of these p-1 intervals to the plateau of its earlier endpoint. Assign each of the two positive run boundary gaps to the plateau of its red endpoint. These are p+1 distinct initial gaps assigned to p plateaus. At least two are assigned to one plateau; since every assigned incidence is early, these two gaps have identical d=flip generation-2. The original gaps used in distinct red runs are disjoint (a boundary gap has one red and one green marker, an internal gap has two red markers in the same run). Consequently each positive run consumes a disjoint pair of equal-deadline gaps. With n_d initial gaps at deadline d, the number of positive interior red runs is at most sum_d floor(n_d/2). The green ledger yields the asserted inequality. This proves the earlier finite two-/three-gap observation for all widths and all stagger patterns within the magnitude domain. It does NOT bound the number of deadline ties over the full seed history, and negative contributions can still accumulate.

## 5. Terminal collision extension

Now the core has a protected left guard but ends with an original singleton marker G_c and the oscillator +/-2. Use L=D+8 and the same magnitude inequalities with this L. All internal intervals obey the previous grammar; all nonterminal marker flips occur by D+4. While the terminal marker is green, its oscillator toggles: +2 is consumed once and reproduces to G2, -2 is unfed and flips to R2. It can only flip at a transition whose input oscillator is -2, when left feed is absent. If left feed is available at D+3 it persists by the support lemma. Otherwise the oscillator is negative either then or at D+4. Thus a terminal marker that will flip does so by D+5; if it has not flipped by then, it must have acquired permanent left support and stays green. All internal intervals stabilize by D+8. The terminal marker's suffix, if it flips at generation u, is exactly

    u: R_c',2
    u+1: R_c'',1,2
    u+2: R_c''',G3,2
    u+3: R_c'''',G5,G2.

The primes indicate only magnitude decreases (at most two each step), never a split or fusion. At u+1 both red tokens emit a pair, at u+2 the two small reds produce (1,1),(1,2) fusing the three ones, and at u+3 G3 eats from the marker and small R2, gaining two, with the residual R1 reproducing G2. Thus a new terminal singleton G5 with oscillator -2 is born by u+3. The immediately preceding interval has stabilized by u+3: if the terminal flip was early, the one-early and both-early branches are settled by d+5=u+3; otherwise the empty grammar settles in at most three steps, or the previous small green from the one-early branch persists with its added trailing unit. A later flip of its left marker cannot invalidate the established cut (either it has permanent red-side support and cannot flip, or the small green already separates it). Hence at u+3 there is a protected last reservoir (1,M) with M>=c_at_flip-6, bounded by a green on the left and G5 on the right, followed by oscillator -2. This is a natural reset time, possibly before the entire wide collision has returned.

The final terminal state at L is regular: if no terminal flip, the original terminal marker remains green and has left red support permanently, so is a singleton, with magnitude >=c+L (fed every step); otherwise it has been replaced by the new terminal singleton, and the final last reservoir is the original terminal marker as red with magnitude >=c-2L. The tail after the terminal marker has at most two tokens throughout, so the core with oscillator has at most 4m-1 tokens. In the green ledger (oscillator excluded), all nonterminal red runs have the previous two-boundary formula. If the terminal marker flipped, the red run reaching the end has ell-1 internal small greens and one new terminal small green, so its contribution is exactly the early-left-boundary indicator e_left in {0,1}. Thus

    H(L)-H(0) <= sum_d floor(n_d/2) + I[terminal marker flips].

In particular positive terminal-run contributions require a terminal reset, even for arbitrary-width and staggered collisions.

### Geometric right clock in a covered history (no uniform bound on D needed)

Assume terminal-touching histories are covered by the separated-marker theorem and ordinary protected countdowns, so each terminal singleton either retains its magnitude-growing identity or undergoes the exact natural reset above; use disjoint chronological episodes, and count each natural reset once. If the previous natural reset leaves B>=18, its new G5 and oscillator -2 are protected until the last gap expires, at least B-2 steps later. In those steps the terminal green gains (B-2)+floor((B-2)/2), giving magnitude >=1.5B+1.5. Until its next flip its magnitude cannot decrease, including in intervening no-reset episodes. The next natural reset has B_new>=c_at_flip-6>=1.5B-4.5>=1.25B. This provides O(log t) resets after a reset B>=18, since the next flip must wait at least B-2 generations. The use of natural reset times removes the former need to bound the width or duration of the remaining complete burst to obtain a reset-magnitude estimate. This is conditional on coverage/identity preservation, not an unconditional terminal theorem for near-equality or small-magnitude collisions.

## 6. Independent checks and scope

`clock.cpp` performs literal C++ replay from seed to generation 273303 (previous research reached much further). `verify_clock_base.py` independently reproduces all seven full clock words using the inherited Python reference with exact regular jumps: 14,453 literal steps and 3,671 jumps. `affine_prefix.py` certifies the two prefix inductions; see clock_verified.log. It also verifies 16 nested prefix cuts at a>=400, all passing. The 85-token proof is a symbolic certificate, not a finite-time replay claim.

`collision_verify_all.cpp` is an independent integer rule implementation inherited from checkpoint 26 with new tests. 16,000 deterministic randomized regular collision episodes (8,000 interior and 8,000 terminal) completed 328,132 transitions. Width up to 101 colonies; maximum initial expiry offset 100; 5,334 pairwise-distinct-deadline episodes; 2,286 cases with repeated nonadjacent marker magnitudes (adjacent-only separation). All passed the exact guard, marker survival, color, flip-time, small-word-size, regular return, ledger, disjoint-pair numerical bound and terminal natural-reset tests. 2,710 positive interior runs observed, 1,853 positive terminal runs, 7,707 terminal resets. These are counts over synthetic inputs, not R1 frequencies. The proof is the interval grammar and plateau argument, independent of these finite checks. An earlier separate 16,000 interior-only check also passed (321,265 steps); its source and log are included, not combined as independent cases with the final test.

The previous checkpoint's full clean-feeding proof is included as a dependency; its ancestry argument was not independently formally machine-checked in this continuation. The separated-marker collision proof is local and does not need the whole previous induction if its exterior guards are supplied. The new symbolic proofs themselves have not undergone independent peer review or formal proof checking. No claim of complete proof of the target coefficient or even of unconditional unbounded population is made.

## 7. Remaining attack

The central difficulty is now reachability rather than collision width in the large separated-marker regime. Need show along R1 that the marker hypotheses hold for relevant episodes (or develop a finite grammar for near-equality and small markers), and control the sum of equal-deadline pair budgets over all interior episodes. The exact ledger also exposes the negative-run count that must be controlled. Quantitative bulk-front admission, complete global gluing, and an O(log t) bound on nonregular excess remain open. A promising next step is to replace the strong uniform separation hypothesis by local age/charge inequalities at each active pair, or to handle isolated equality mergers as additional ledger defects. The left injection clock itself is now closed without those right-side assumptions.

## Reproduce

Python 3 and C++17, no external dependencies. In the package directory:

```
g++ -O3 -std=c++17 clock.cpp -o clock && ./clock > clockstates.txt
python verify_clock_base.py
python affine_prefix.py
g++ -O3 -std=c++17 collision_verify_all.cpp -o collision_verify_all && ./collision_verify_all
```

The earlier checkpoint-26 reference is unchanged. The two analytic theorems are in this document; the code is a reproducibility aid and, for the left-prefix affine computation, the exact finite symbolic certificate.
