# One-sided RG — checkpoint 26: global clean feeding and unconditional cut countdown

Continuation of checkpoint 25, `PREFIX_BARRIER.md`, in the supplied combined handoff. Target remains `N(t)=4 sqrt(t/3)+O(log t)`, seed `(1,)`, generation zero. This checkpoint proves a symbolic all-generation feeding invariant for the seed (and a specified regular-input class). It does **not** prove global regularity, frontier admission, or the asymptotic target. No new record trajectory level is asserted.

## 1. Statement and rule

Use the unchanged literal `one_neighbor` variant of `reference.py`: all adjacent positive donors are requested by a green with at least one; accept iff every requested donor has capacity for the full original demand. Feeding simultaneous, exhausted reds removed, surviving original positive runs emit `(count,value)`, unfed greens flip without reproduction, then repeatedly fuse maximal equal signed runs into a green of summed magnitude.

Write G_a=-a, R_a=a. Words are normalized (unequal adjacent signed tokens). Green magnitudes are at least two; this holds for the seed and is preserved by the rule. Define:

- C: no `G_a,1,G_b` anywhere (no contested red unit).
- H: no `G_a,G_3,G_b` anywhere (no trapped magnitude-three green).

**Theorem.** Both C and H hold at every generation of the R1 orbit. They also hold for every normalized regular initial word that begins with green, has internal red blocks `(1,B)` with `B>=2` bounded by greens, has green colonies of length one or two, and has either a green at its right end or a terminal oscillator `+/-2` after a singleton. All nonoscillator initial greens have magnitude at least three. For the negative oscillator the terminal singleton and oscillator form a two-green run; they are treated as singleton plus oscillator in the initial description. No lower bound on initial timer spacing or on differences of distinct core magnitudes is required beyond normalization. For R1 the theorem is unconditional; for the stated synthetic class it is an independent theorem on those starting words, not a reachability assertion.

A clean step means a step whose input satisfies C. Every requesting green feeds in a clean step: at most two requests are made to any donor, and a shared unit is the only possible over-demand. The proof below treats arbitrary red-block widths, not just regular returns.

## 2. Raw-output lemma for a clean step

Before normalization, positive runs from an original maximal red block have the form

    (k1,v1),(k2,v2),...,(km,vm),

where each vi>=1, successive vi differ, and ki are lengths of surviving equal-red runs. Only the two endpoints of the original red block can decrease (for a singleton between greens both requests may go to that one token). For original blocks of length >=2 each endpoint loses at most one. Deleting zeros only deletes endpoints. Therefore a nonsingleton surviving run touches an original endpoint that was decreased. In particular:

- Only the first and last surviving runs can have count >1.
- Counts are at most 2 except a count of 3, which is possible only for a *sole* run occupying an entire original block `(v+1,v,v+1)` between greens.
- In a string with at least two pairs, a first count 2 requires a left bounding green, and a last count 2 requires a right bounding green.
- Every old bounding green remains green in the raw output, and after normalization (possibly merged).

These statements follow because original adjacent reds were unequal; an unchanged adjacent pair cannot become equal. A three-token equal surviving run must use both changed endpoints and its one unchanged middle; a longer equal run would have adjacent unchanged originals.

Every other maximal raw positive block is an unfed-green block: all entries >=2, adjacent entries distinct. Indeed, in a clean step any green adjacent to red is fed, so a flipped-green block and an original red reproduction block are separated by fed green(s). A flipped-green block bounded by greens in the output consists of originally interior unfed greens, each with two original green neighbors. An unfed block touching a word endpoint cannot become bounded at that endpoint.

Normalization never creates new adjacencies of positive tokens across an intervening negative token or fused positive run: each fused run is replaced by a negative token, not erased. In particular a final positive red block is an unchanged contiguous substring of one of these raw positive blocks. A raw positive token disappears into a green iff it belongs to a maximal equal positive run of length >=2. Subsequent fusion passes only merge greens.

Throughout the proof, when discussing a run-pair string, `count` means the first token of a pair and `value` the second. The two roles alternate in the raw string even if equal tokens will subsequently fuse.

## 3. Exact first-conflict classification

Suppose the input is normalized, has no green of magnitude 1, and satisfies C. If its output violates C, the cause is one of the following input red blocks:

(A) an entire red block bounded by greens of form `(3,x,x+1)` or `(1,2,x,x+1)`, with x>=1, x!=2;

(B) an entire red block with a right bounding green and suffix `(2,1,2)`.

Proof. A surviving red unit between greens cannot originate from a flipped green (all magnitudes >=2). In a raw reproduction pair string its 1 is either a count or a value. It is a singleton raw run of ones, since otherwise it fuses.

If it is a count 1, its paired value v>=2 on the right has to fuse with the following count. Thus v=2, and that following count 2 must be the final pair's count. To its left there must either be a bounding fed green (the unit is the first count), or a previous value that fuses with its own count (it cannot fuse with this unit). In the second case that preceding pair must be the first pair `(2,2)`, and its value equals the current value 2, contrary to distinct successive run values. Thus the entire surviving run-pair list is `(1,2),(2,x)` with x!=2, and both original boundaries are green. The right two original reds are x,x+1. The initial surviving 2 came either from a left endpoint 3 decremented to 2, or from an original 2 exposed by deletion of a left endpoint 1. This gives A exactly.

If the unit is a value 1, its count k>=2 on the left has to fuse with the preceding pair's value k. The count is not the first count, so k=2 and this is the last pair. The right boundary must be green. The final pair `(2,1)` originated from red suffix `(1,2)`. The preceding surviving value 2 is either an unchanged original 2 (giving B), or a left endpoint 3 decremented to 2 (giving the A block `(3,1,2)`). These are all possibilities. Conversely A produces a contested unit at the left side of the reproduced block. B need not be used as a sufficient condition here (e.g. the whole block `(2,1,2)` with both greens does not give a conflict). Necessity is all that the induction uses. QED.

## 4. Forbidden red-block consequences of clean history

The raw-output lemma implies the following facts. All facts concern positive blocks, not arbitrary patterns crossing green separators.

(P) In the output of a clean step, any occurrence of `(2,1,2)` in a red block forces the **whole** block to be `(2,1,2,y)`, y>=3, bounded by greens. In the raw pair string the triple could be value 2, count 1, value 2, which is forbidden by distinct successive values. Otherwise it is count 2, value 1, count 2. The counts must be first and last, so the entire raw block is `(2,1),(2,y)`, with green boundaries. y!=1 by distinct values; y=2 would fuse away the last 2. For y>=3 all four reds survive. This proves P. In particular a red block ending `(2,1,2)` is impossible after a clean step.

(Q) The output of a clean step cannot have a red substring `(3,1,2,3)` or a red-block suffix `(1,3,2)`. Neither can originate in a flipped block. In the first pattern at least one of the two 3s is a count under either alternating pair alignment, impossible since count 3 occurs only in a sole pair. For the suffix, the only possible alignment is count 1, value 3, count 2 (the other alignment has a nonsole count 3). The final count 2 is followed by its value, which either stays positive or fuses with the count itself, so cannot end the red block at a surviving 2. This also applies at a word endpoint.

(R) A red substring `(3,2,1)` in the output of a clean step must end its red block at a right bounding green. The only possible raw alignment is value 3, count 2, value 1. That count 2 is nonfirst and therefore last, and requires a right bounding green. Consequently the terminal unit of this substring is consumed in the next clean step. This rules out any *surviving* consecutive original reds `(3,2,1)` in that next step.

(S) A whole red block `(1,2,x,x+1)` with x!=2 is impossible after a clean step. For x=1 use P. For x>=3 the two possible raw alignments would require a nonsole count x or x+1. A flipped block cannot contain 1.

(T) A whole red block `(3,1,2)` bounded by greens is impossible after **three consecutive clean steps**. (Two are not sufficient for the argument: endpoint deletion requires the third ancestor.)

Suppose the successive clean transitions are A -> B -> C -> D, and D has such a block. In the last raw output the 3 is a value followed by count 1 and value 2. Its own count must be 1 and have fused with a preceding value 1. Indeed a count 2 could only be first, where it cannot disappear before value 3; count 3 cannot be nonsole. Thus the last step has consecutive surviving runs with values 1,3,2, the latter two singleton.

If `(1,2)` is not the last pair, the following count must be 1 (a count 2 would fuse away the 2), and must fuse with its value 1 to give the right green. Thus C has surviving consecutive original reds `(3,2,1)`. The original 3 and 2 are unchanged; the last 1 cannot have arisen by decrement of an original final 2, which would give adjacent original 2,2, or exposure of original 1 by deletion of an adjacent final 1. By R applied to B -> C, that last unit must be the end of a red block with a right bounding green and is consumed. Contradiction.

If `(1,2)` is the last pair, a right bounding green is required. If it came from decrementing the last red, that red was 3, contradicting adjacency to the preceding unchanged original 3. The remaining possibility is deletion of a final unit, so C has suffix `(3,2,1)` and has a preceding red that survives as 1. By R the ancestral raw pair string (B -> C) ends with `(...,(k,3),(2,1))`, k=1 or 2. We must exclude a preceding red surviving as 1, not simply assume the deletion is impossible.

* If k=2, both counts 2 are at opposite ends of the pair string. B's original red block was exactly `(4,3,1,2)` between greens. This is impossible in B, itself a clean output: either raw alignment requires a nonsole count 4 or 3, and a flipped block contains no 1.
* If k=1, the raw count immediately preceding C's 3 must remain a red 1. If fused into green, C has no preceding red at that face (and the green would decrement 3). If the count is the first red with a left bounding green, it is consumed in C -> D, leaving no preceding surviving run 1. Consider its origin in B. The final pair `(2,1)` comes from suffix `(1,2)`, and the preceding singleton surviving 3 is either a decremented left endpoint 4, or an unchanged original 3. In the first case `(1,3)` is the first pair with a left bounding green, already excluded. In the second case B has red-block suffix `(3,1,2)`. Since B is a clean output, this substring has raw alignment value 3, count 1, value 2. The 3's own raw count is 1 or 2. If fused into green, B's 3 is at the left red face and is decreased, so cannot be the unchanged surviving 3. If the count remains as red 2, it is first in the ancestral string with a left bounding green, so it decreases to 1 in B -> C. If the count remains as red 1, it either survives as 1 or is consumed by the left bounding green. Whenever a preceding 1 survives, C's newly emitted count 1 before 3 fuses with that value 1 and is not a red. Whenever the preceding 1 is consumed, `(1,3)` is the first pair with a left bounding green in C and its count is consumed in C -> D. Thus all options contradict the requisite preceding surviving 1 in C.

This proves T, including the endpoint-deletion branch. It does not assume that red blocks have bounded width. QED.

(U) Two further consequences when H holds in the relevant ancestors:

* A bounded red block `(2,3,2)` cannot occur in the output of a clean step with H at its input. In a raw pair string the only potentially permitted alignment is count 2, value 3, count 2; the last count 2 has a following value that either remains red or fuses away that 2, so the observed block cannot end there. The other alignment requires a nonsole count 3. If from a flipped block, the original G3 has green neighbors, violating H.
* A bounded red block `(3,2)` cannot occur after two clean steps with H in both inputs. If from a flipped block, its G3 was trapped. If from a pair string, it is either value 3, count 2 (which cannot end the block, as above), or the sole pair `(3,2)`, requiring the previous bounded red block `(3,2,3)`. That triple could not be a raw pair substring: count 3 is nonsole in one alignment, and successive run values 3,3 would be equal in the other. If it is a flipped block, one of its G3 tokens was trapped. Both alternatives excluded.

## 5. Preservation of C from a clean history

Suppose S_t is the output of at least three consecutive clean steps and H holds at S_(t-1). Suppose S_t itself satisfies C. By the first-conflict classification, to violate C at S_(t+1) one needs A or B. The suffix B is impossible by P, the length-four A by S, and A with x=1 by T. For the remaining A `(3,x,x+1)`, x>=3, all three entries are >=3. It cannot come from a raw pair string: every three consecutive raw tokens contains a count and a count >=3 is only possible in a sole pair. A flipped block bounded by greens would have contained a trapped G3 at S_(t-1), contrary to H. Hence S_(t+1) satisfies C.

## 6. Preservation of H: full magnitude-three ancestry

Assume S_(t-3), S_(t-2), S_(t-1), S_t satisfy C and H, with t>=3. All three prior transitions are clean, and the next step is clean. A green of magnitude 3 in S_(t+1) can only be born from three adjacent raw red units, or from a G2 feeding on exactly one donor. Fusion of negative tokens of magnitude >=2 cannot give 3; a green of magnitude >=3 either grows or flips. We exclude the two possible origins of a trapped G3 separately.

### 6.1 Birth by fusion of three units

Three raw consecutive units in a pair string necessarily consist of `(1,1)` followed by the next count 1; successive run values differ, so the unit run cannot arise from two adjacent runs of value 1. For the newborn G3 to have a green on the right, the value following this last count must fuse with the following count. Thus the value is 2 and the following count 2 is the last pair. To the left of the newborn G3 there must be a raw bounding green, or a preceding value that fuses with its own count. In the second case that pair must be the first pair `(2,2)`.

The first case has raw pair string `(1,1),(1,2),(2,x)`, x!=2, with a left bounding green. The first surviving singleton 1 must come from decrementing a left endpoint 2 (deleting a left unit cannot expose an adjacent original unit). The next surviving 2 is unchanged. This would give adjacent original 2,2. The second case has raw pair string `(2,2),(1,1),(1,2),(2,x)` from input red block `(3,2,1,2,x,x+1)`. Its internal `(2,1,2)` violates P for S_t. Thus no trapped G3 is born by fusion.

### 6.2 Birth of the previous G2

Since S_t is a clean output of S_(t-1), every G2 in S_t was formed by fusion of a maximal raw run of exactly two units: a fed green cannot have magnitude 2, and green fusion cannot give 2. Such a G2 cannot have a red unit neighbor (maximality of the raw unit run). The two raw ones have exactly two possible origins in the pair string:

(I) a singleton pair `(1,1)` followed either by the end of the pair string or by count 2 of the final pair;

(II) value 1 of a pair `(2,1)` followed by count 1 of the next pair. The count 2 of `(2,1)` is the first count and remains red, since the value is 1 and the left boundary is a fed green.

A fed G2 that becomes G3 must have exactly one red neighbor; to be trapped in the next word its other neighbor must be green (not a word endpoint). The following arguments handle both orientations. If it fuses with another green its magnitude ceases to be 3, which is harmless.

### 6.3 G2 with green on the left and red on the right

Type II is impossible because its left neighbor is a red 2. In type I, to have a red neighbor on the right it must be the final count 2, followed by a value x>=3 (x=1 would repeat the previous run value; x=2 would fuse away the count). Thus S_t contains the red block `(2,x)` to its right with a right bounding green. During the next clean step the endpoints decrease to `(1,x-1)` with x-1>=2. The raw pairs `(1,1),(1,x-1)` make G3 followed by red x-1. That newborn G3 fuses with the fed G3 immediately to its left, unless the fed G3 already fused with another green on its other side. Either way the fed token cannot remain G3, and the newborn token has a red to its right if it remains G3. No trapped G3 results from this orientation.

### 6.4 G2 with green on the right and red on the left

For type II to have a green on the right, the value following its second unit must fuse with the next count 2, so the raw pairs are `(2,1),(1,2),(2,x)`, x!=2. The original red block in S_(t-1) is `(2,1,2,x,x+1)` bounded by greens, violating P.

For type I, write v>=2 for the red value immediately left of G2 in S_t; it is the value of the preceding raw pair `(k,v)`. Since this is a nonlast pair, k=1 or 2. To have green on its right, the raw pair `(1,1)` producing G2 must either be the final pair with a right bounding green (case F), or be followed by the final pair `(2,2)` (case E), which fuses to a green. We analyze the few ways this donor can leave a green immediately left of the fed G3.

**Donor v=2 is impossible.** In case F, the original last red is 2: a final deleted unit cannot expose an adjacent original unit (normalization), and there is at least one preceding surviving red run. The preceding surviving 2 must have been a decremented left endpoint 3 to avoid adjacent original 2,2. Hence the source S_(t-1) would have the bounded block `(3,2)`, forbidden by U. In case E, the last three original reds are `(1,2,3)`: the middle singleton 1 is interior and the last pair becomes the equal run 2,2. The preceding surviving value 2 was either a decremented left endpoint 3, giving `(3,1,2,3)` forbidden by Q, or an unchanged original 2, giving the substring `(2,1,2,3)`. By P that substring is the entire block bounded by greens, in which the first 2 would have decreased, contradicting its survival as 2. Thus v cannot be 2.

**An isolated donor v=3 is impossible.** Isolation means the count preceding v has fused, so k=1 and there is a preceding run of value 1. In case F the source S_(t-1) contains a red-block suffix `(1,3,2)` (the preceding 1 unchanged) or the entire bounded block `(2,3,2)` (the preceding 1 produced by decrementing its left endpoint 2). In the latter case there can be no earlier surviving run; if the preceding run 1 has two originals, its last original 1 instead yields the former suffix. Q and U exclude both. In case E the source contains `(3,1,2,3)` (the original 3 unchanged because a previous surviving run exists), excluded by Q. Thus a lone R3 cannot be shared by G2 and another green in this orientation.

**All remaining donors leave a red next to the fed G3.** If the donor v>=4 is isolated, its two neighboring greens consume two, leaving v-2>=2, whose singleton reproduction ends in a positive value v-2. If v>=3 is not isolated, its preceding count k remains red. When k=1 it survives as 1 or is consumed at the left boundary. When k=2 it is the first count of the ancestral pair string and has a left bounding green, so it decreases to 1. In all these cases the last red v decreases by one to v-1>=2 and is a singleton surviving run (the preceding red, if any, is 1; if the count was consumed there is no preceding red in that block). Its reproduction ends in `(1,v-1)`, and that last positive value cannot fuse with the preceding 1 or the following green. Thus it remains a red neighbor of the fed G3. This proves no trapped G3 results from the second orientation either.

We have exhausted the origins of magnitude 3, proving H at S_(t+1). The arguments use clean transitions only, not structural regularity. QED.

## 7. Bootstrap and joint induction

For R1 the first four words are

    t=0: (1,)
    t=1: (-2,)
    t=2: (2,)
    t=3: (1,2)

All satisfy C and H. For t>=3, §5 gives C at t+1 using the last three clean transitions and H, and §6 gives H at t+1 using the same clean history and H. Every state remains normalized with no green of magnitude 1. Induction proves the theorem for every generation of the original seed.

For the regular initial class in §1: S_0 has C,H, no G2 except a possible unfed negative terminal oscillator, and red blocks of length <=2. C at S_1 follows from the first-conflict classification. H at S_1 holds because initial G2 cannot feed and each initial internal red block loses its left unit, so cannot produce a run of three raw ones; the terminal positive oscillator has only one red token. For C at S_2 and S_3 use the arguments of §5. At S_1 the T block `(3,1,2)` cannot arise since its formation requires at least three distinct surviving runs (a preceding 1 and singleton 3 and 2). At S_2 the nonfinal-pair case of T is excluded by R, and the final-pair case is excluded because S_1's raw ancestral pairs ending `(...,(k,3),(2,1))` require at least three original reds in one S_0 block, which is impossible. (A count 2 in a nonsole pair is a run of two distinct original red positions after feeding.) For H at S_2 and S_3, §6 applies with the same forbidden patterns in its source state S_(t-1): at S_0 P and Q hold trivially, and the exceptional bounded blocks `(3,2)` and `(2,3,2)` are absent. At S_1 P,Q hold by its clean ancestry, and U's bounded blocks are absent by H at S_0 and absence of `(3,2,3)` at S_0. No other longer history is needed in §6. Thus C,H hold through S_3 and the same induction applies. Normalization is required of the initial word; arbitrary unnormalized synthetic words are not covered.

## 8. Unconditional protected-cut countdown

**Corollary.** At any generation of the R1 orbit, or any covered regular-input orbit, if a gap is `G_left,1,B,G_right` with B>=3, the next generation contains `G'_left,1,B-1,G'_right` at that cut. Both bounding greens accept their requests, independent of the rest of the word. The left consumes 1, the right consumes one unit of B, and the remaining singleton red B-1>=2 emits `(1,B-1)`. Normalization cannot cross the distinct red pair. The green faces remain green, although either may fuse with other greens away from the cut. Repeat until B=2: the entire ordinary countdown is now unconditional in these orbits. At B=2 the two requests leave one unit of the former B, which reproduces to G2; the gap expires.

If the left singleton is between two such protected cuts, it feeds from both and increases by exactly two per step until one of them expires. It cannot fuse through the intervening red pairs. Thus the singleton charge J=g-2t+D+1 of checkpoint 25 is constant during this interval, without a separate right-face protection hypothesis. The newly formed first cut in checkpoint 25 has this unconditional persistence whenever its starting state lies on a covered orbit and the required exterior guard exists. Exterior countdown itself is protected automatically until its own expiry. This removes the contested-unit obstruction identified at that checkpoint, including collisions of arbitrary width and exceptional equalities within the collision (initial normalization still required).

This does **not** assert that cut expiration is an isolated DS, that a valid predecessor repair occurs, or that the whole right collision returns to a regular word. The old fixed-site liveness theorem must still be checked against the rest of the collision history. Cut persistence is a distinct new unconditional theorem, not an asymptotic theorem.

## 9. Finite checks (not used in the proof)

The included `verify.cpp` is an independent signed-token implementation. Run `g++ -O3 -std=c++17 verify.cpp -o verify && ./verify`, then `python verify_reference.py`. It checks:

* All 73,810 normalized words of lengths 1..5 over `{-5,-4,-3,-2,1,2,3,4,5,6}`, and 100,000 additional deterministic random normalized words (length 3..26). Of these 173,810 words, 156,396 satisfy C. Their clean outputs satisfy P, and all 307 first-conflict transitions have a classified precursor. There are 142,240 conditioned four-step checks: when the initial four states satisfy C,H, the fifth does also.
* 100,000 attempted normalized regular starts with first double and earliest gap, 98,281 admitted after excluding equal first-double values. 2..13 core colonies, other core values 3..14, initial later gaps 2..13, first-double magnitudes 3..32 and 3..62. Terminal oscillator used only after a singleton; other inputs have a protected right guard. 3,414,770 transitions, all satisfy C,H and the exact first-cut formula through its renewed expiry. Formation faults 47,944 zero and 50,337 one. There are 287 steps with nonsingleton surviving red runs and 48 steps with nonunit positive red fusion, which confirm that the proof cannot simply prohibit these events.
* The literal R1 seed for 20,000 steps: C,H throughout. Maximum population 336, final population 335. This is a new audit of a previously explored range, not a new record.
* 12,000 independent one-step comparisons with the inherited Python `reference.py`, including 10,000 random arbitrary normalized words and 2,000 seed states. All agree. A larger initial run timed out and is not counted in these completed results.

The proof does not rely on any of the finite checks or the C++ implementation. An independent review of the symbolic argument is still desirable, especially the endpoint-deletion branch of T and the magnitude-two birth classification. No external formal proof checker was used.

## 10. Remaining proof programme

The next obstruction is no longer contested-unit persistence. It is global structural closure/coverage: control equality exceptions and long nonregular excursions, ensure valid predecessor repairs and frontier admissions, and derive a quantitative bound on timer resonances/positive interior population increments. A promising target is an arbitrary-width return theorem using the clean raw-block structure of §2 (now valid unconditionally along R1). Since every green adjacent to red is fed, only interior greens of a contiguous green run can flip; all positive reproduction runs have count <=2 except a single three-run, and the new forbidden patterns constrain short red blocks. These restrictions may substantially reduce the exceptional grammar. The logarithmic remainder, lower bound, exact coefficient, and even an unconditional asymptotic growth constant are not established by this checkpoint alone.
