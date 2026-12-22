# One-sided RG — checkpoint 29: general large-donor capture and unconditional terminal clock

Target: N(t)=4 sqrt(t/3)+O(log t), original R1=(1,) seed, generation zero, unchanged `one_neighbor` rule. Continues checkpoints 26–28. The new local capture theorem requires only a clean history, not regularity or a marker-preserving collision cover. The terminal specialization proves an exact three-step natural reset and geometric growth of flip magnitudes along the seed, conditional only on the checkpoint-26 global clean-feeding theorem. This removes the previous collision-cover and marker-domain hypotheses from the right-boundary reset count. The population ledger for interior episodes still requires its earlier hypotheses. No new full-seed or reduced-map record is claimed.

## 1. Conventions and inherited facts

Write G_a=-a, R_a=a. In a normalized clean input there is no G,1,G, so every green with a neighboring red feeds. A fed green stays green, even if it merges with another green (its magnitude cannot decrease). After feeding, each surviving equal-red run emits (count,value), and an unfed green flips to red without reproduction. Recursive equal-signed fusion follows. Checkpoint 26's raw-output lemma says each surviving red-run count is at most three: only the ends of an original normalized red block can decrease, and a length-three equal run occupies the entire original block. In a red block touching the right word endpoint only the left endpoint can decrease, so each count is at most two. A count two there must arise from the first two original reds becoming equal at the decremented left endpoint. It is the first count and is preceded by a fed green. Distinct red runs have different surviving values. Fusing a positive run produces a negative token, not deletion; further fusion can only merge greens.

Checkpoint 26 also proves that a protected cut G,1,B,G, B>=3, counts down exactly to B=2 irrespective of outside irregularities. At the step starting with B=2, both green faces feed, the remaining unit emits (1,1), and the cut expires. The new arguments use these facts locally, and are unconditional on the seed once checkpoint 26 is accepted. They do not require the no-trapped-G3 invariant directly, except through the proof of global clean feeding.

## 2. General right-face capture theorem

At generation t of any normalized clean history suppose a red token R_b, b>=10, is immediately followed by a green. There is no hypothesis on the word to its left or on the remainder to its right, including magnitudes of the other tokens. Assume cleanliness for the next four transitions (or until capture). Follow the red value emitted from the surviving red run containing this token; if it joins an equal red run, follow the value of that run, not separate identities of every original token.

**Theorem.** The tracked red value becomes the large member of a protected cut G,1,B,G after h<=4 transitions, with

    B=b-h-epsilon, epsilon in {0,1},
    E=t+h+B-2=t+b-2-epsilon.

If it is initially protected, h=0, epsilon=0. Here E is its absolute expiry. The bound h<=4 is sharp for general clean inputs. Once established, this cut persists until E under further cleanliness. In particular B>=b-5, so its remaining lifetime at formation is at least b-7. This is a red-value theorem, not a theorem that distinct original red or green marker identities survive equal-red grouping.

### 2.1 Survival, and at most one extra decrement

At any clean step before capture the right green eats from the donor, stays green, and cannot fuse across a surviving red. The donor loses one on the right, and at most one on the left. If it is immediately preceded by a green, it is a single-red block, and both greens eat. Provided the resulting value is >=2, its emitted pair is (1,b-2), automatically bounded by greens. This is capture and further left feeding is from the emitted unit, not directly from the large red. Thus the first direct left consumption is also the last while the cut survives.

If the left neighbor is red or absent, the donor loses only one. In all four formation steps its surviving magnitude is >=b-5>=5 (inductively, if an extra left loss occurs, capture has already happened in that transition). It is the last value of its surviving red run and its reproduction is immediately followed by the fed right green. It cannot fuse with its own count, which is at most three. Any fusion of the count with a preceding raw positive value produces a green immediately before the donor, or merges it with other greens there. Thus the tracked red remains positive, immediately followed by a green, and is preceded after one transition by either a green or a red count in {1,2,3}. This remains true if the donor was initially equalized with a left neighbor during feeding: the output contains the surviving value of the entire run.

### 2.2 Capture from a small preceding count

A preceding green gives capture in one step as above. If the preceding token is a red unit, a green immediately to its left means the cut is already protected. Otherwise the unit survives the next feeding (both immediate neighbors red, or it is at the word boundary). Its emitted run has value 1 even if another red joins it. The tracked large donor is a separate run, emitting (1,b'), and the preceding raw value 1 fuses with this new count 1. The result has a green directly before b', hence capture at the next step. So a preceding unit suffices in at most two further steps.

If the preceding token is 2 or 3, it loses at most one (its right neighbor is the red donor). It survives with a value v<=3, distinct from the large surviving donor. The donor is therefore a singleton surviving red run, emitting (1,b'). Immediately before that unit in the raw word is the preceding run's value v. If v=1 it fuses with the unit and produces a green immediately left of b'. If v=2 or 3, it either remains positive or fuses to green on the left; in either case the emitted unit 1 remains immediately left of b'. Thus after one step the donor has either a green or a unit as its preceding token. This takes at most two more steps to capture. Starting with the one transition of §2.1 gives the universal h<=4. Since exactly one right decrement occurs per transition and the extra left decrement occurs at most once, the stated magnitude and deadline formula follow. No bound on original red-block width, or on equality comparisons away from the donor, is used.

Sharp example under the literal rule (synthetic, not a seed-orbit claim):

    0: (9,10,-5)
    1: (2,9,-6)
    2: (1,2,1,8,-7)
    3: (-3,2,-3,7,-8)
    4: (-4,-5,1,5,-9)

The value 10 in the first word is tracked through the equal surviving red run at the first step. All four inputs are clean. First capture occurs at h=4, with epsilon=1 and B=5. This also illustrates why preserving the value of a large donor is weaker than preserving every original marker identity.

## 3. Exact terminal reset, without collision coverage

Define stable terminal form as a suffix G_g,sigma, g>=5, sigma=+/-2. When sigma=+2 it is eaten once by the terminal green; the remaining unit reproduces into G2. The green grows by one plus any left feeding. When sigma=-2 it has no positive neighbor to the left, so it flips to +2. If the terminal green has a red on its left, it feeds and remains green. A green on its left or no left neighbor means it is unfed, and it too flips. The two red values are unequal since g>=5. The terminal green cannot merge with a newly generated equal red to its left: its preceding token, if any, was green and is either fed or flips at its original distinct magnitude. Any green fusion farther left does not cross it. Thus the suffix after this terminal flip at generation u is exactly (c,2), c=g, and this is the only way to leave stable terminal form. In the nonflip cases the terminal green may merge with a green on its left, increasing its magnitude; the oscillator of magnitude 2 cannot merge with it. At a reset assume c>=14 (the bootstrap below gives this).

**Exact reset theorem.** In three clean transitions after u, regardless of all tokens to the left of (c,2), the suffix has the form

    u:     ..., c, 2
    u+1:   ..., b1, 1, 2
    u+2:   ..., b2, -3, 2
    u+3:   ..., G, 1, B, -5, -2,

where B=c-1-epsilon, epsilon in {0,1}. The two bounding greens are real tokens, even when the initial (c,2) was the entire word. The last protected cut therefore has absolute expiry

    E = u+3+B-2 = u+c-epsilon.

Its birth is at u+3. Neither the complete terminal collision duration nor a marker-separation hypothesis enters this theorem.

### 3.1 First two transitions

At u the rightmost red2 has a red left neighbor and does not decrease. The donor c can lose at most one on the left, and its surviving value b1>=c-1 is distinct from 2 and every count (<=2 in the red block touching the right endpoint). Consequently b1 is followed by the raw (1,2) from the last red; these three tokens cannot fuse. Immediately before b1 is a green, a count 1, or a count 2. In the latter case count2 must be first in the original endpoint block, preceded by a fed green, by §1.

At u+1 the two terminal reds (1,2) have no green neighbors and remain unchanged; they emit (1,1),(1,2), fusing three units into G3, followed by R2. The tracked red still exceeds three and persists as b2 immediately left of this G3. We inspect its left side:

- If b1 was immediately preceded by green, it is consumed once on the left and emits (1,b2) preceded by that green. The following raw count from terminal (1,2) cannot fuse with b2.
- If the predecessor of b1 was a red unit with a green on its left, that unit is consumed and b1 emits (1,b2) after the fed green.
- If the predecessor was a red unit without a green on its left, its surviving run emits value 1, and b1 is a singleton red run (its two red neighbors were units). The count 1 emitted by b1 fuses with the preceding value 1, yielding a green immediately left of b2.
- If the predecessor was count 2, its left neighbor is green as established above. It decreases to 1 and emits (1,1), then b1 emits (1,b2). The three units fuse to green immediately left of b2.

Thus at u+2 the left side of b2 is either already G,1,b2 or is G,b2. Once the large donor has had a direct left-green request, its emitted unit protects it on the left for the remaining steps; the same unit protection works here even before a right bounding green exists, since b1/b2 are large and the terminal raw counts are small. Hence at most one left decrement occurs in all three reset steps.

### 3.2 Third transition

At u+2 the G3 consumes one from b2 and one from R2, becomes G5, and the remaining right unit reproduces to G2. The left side of b2 is either protected by a unit, which its left green consumes, or the left green directly eats one. In both cases the surviving donor is a singleton red run, and it emits (1,B) after the fed left green. Its large value is not affected by fusion. The only right decrement from c in these three steps is the one taken by G3 in this last step; the total left decrements are zero or one. Therefore B=c-1-epsilon, exactly as asserted. The green G5 cannot fuse with the oscillator G2. The suffix is a protected cut and stable terminal form at u+3. QED.

## 4. Unconditional geometric terminal clock on the seed

The seed bootstrap is exact: at t=23 the last two tokens are (-14,-2) and at t=24 they are (14,2); this is a terminal flip with c=14. These small finite states are verified by the unchanged literal rule. Starting with this flip, the reset theorem produces a stable terminal form and protected cut at u+3. That cut lasts through the transition beginning at B=2. In its B-1 countdown/expiry transitions the terminal green always feeds one unit from the left, and it also feeds from the oscillator on alternating steps, starting with a negative oscillator. At the end its magnitude is at least

    5 + (B-1) + floor((B-1)/2)
      >= 5 + (c-3) + floor((c-3)/2)
       = ceil(3c/2).

It remains in stable terminal form throughout, possibly merging with greens to its left; such fusions cannot decrease the magnitude. At every subsequent nonflip transition it also remains green and its magnitude never decreases, until the next terminal flip (if any). Consequently for successive flip generations u_j and magnitudes c_j, starting u_1=24,c_1=14,

    c_(j+1) >= ceil(3 c_j / 2),
    u_(j+1) >= u_j + c_j + 1.

Indeed u+3+(B-1)>=u+c is still a stable green state; a next flip cannot occur until the following generation. Induction keeps c>=14 and the reset theorem always applies. No assumption that another flip must eventually occur is needed for the upper bound. The exact E_j=u_j+c_j-epsilon_j and reset birth u_j+3 are proved even when an arbitrary wider interior collision is still active.

If K(T) is the number of flips from generation 24 through T, then for T>=24

    u_j >= 24 + 28[(3/2)^(j-1)-1] + (j-1),
    K(T) <= 1 + log_(3/2)((T+4)/28).

In particular K(T)=O(log T). All states from generation 24 onward have stable terminal form except the three generations u_j,u_j+1,u_j+2 of each reset (at u_j+2 the magnitude is 3, not >=5). Thus the total number of generations outside stable terminal form is at most 3K(T), and the terminal oscillator is exactly +/-2 during the stable intervals. These statements are unconditional relative to checkpoint 26's global cleanliness. They do not prove that every terminal-touching collision is regular, nor do they bound the full green population changes in an irregular region on the left of the terminal cut.

## 5. Consequences for the resonance ledger

Each natural terminal reset creates one protected cut at u_j+3, with E_j=u_j+c_j-epsilon_j. These cut identities are distinct and have disjoint lifetimes in time (the next flip occurs after expiry). Their count is at most K(T). Therefore the visible-resonant births of these particular cut identities are O(log T), without a collision cover. More generally, under the checkpoint-28 disjoint-pair charging hypothesis, any two-ended plateau whose charged pair contains a natural terminal-reset cut can be charged to that cut itself (even if it was the earlier-born member). Each cut is used at most once by disjointness of the pairs. Such plateau contributions are O(log T). This does not bound visible resonances involving only other cut identities, or prove the interior patch cover. In a covered history the terminal-run terms E_terminal are at most K(T), now known independently of coverage. An uncovered terminal-touching episode can still create additional greens to the left, and no bound for that interior contribution is claimed.

The general right-face capture theorem is an additional new tool for exceptional collisions: a surviving sufficiently large red value that acquires a right green cannot remain indefinitely unprotected. Its future separator deadline is one of exactly two absolute integers regardless of the detailed collision. This can be used in a future proof to replace a lost marker identity by a surviving separator value. It does not show that a large red with no adjacent right green ever acquires one, nor that equality mergers have a bounded total cost.

## 6. Finite verification (not the proof)

`verify_terminal.py` uses the unchanged literal reference, enumerating short normalized arbitrary prefixes and additional randomized ones, starting with suffix (c,2), c>=14. 6,447 admitted trials, 6,440 complete successful clean-conditioned episodes, seven stopped upon detecting a nonclean input (not asserted to be seed-reachable); 163,874 completed clean transitions including partial episodes. Every completed reset has its protected cut at u+3, with 6,201 one-extra-left-decrement cases and 239 zero-extra cases. It also replays the original seed through generation 20,000, checking all states clean and normalized, the bootstrap, exact reset theorem at each detected flip, the geometric lower bound, and stable suffix outside reset generations. The 16 flips since t=24 have (u,c) equal to the pairs in terminal_verified.log; 48 nonstable generations. This is an audit of a previously computed range, not a new record.

`verify_capture.py` tags the surviving red-run value in an independent small implementation and compares every transition to the unchanged literal rule. 10,846 admitted synthetic trials, 10,812 completed tests (5,752 to expiry and 5,060 through eight transitions), 34 interrupted upon encountering a nonclean input (31 before and three after capture); 83,721 clean transition comparisons, zero theorem failures. 10,815 captures observed, including 425 at h=4. The test checks capture deadlines and one-extra-loss bound, and follows countdown for the available horizon. The tagged value may survive as the value of a merged equal-red run, as required by the theorem. Neither test estimates how often arbitrary synthetic states are reachable from R1.

Reproduce with Python 3 standard library: `python verify_terminal.py` and `python verify_capture.py`. Logs included. The proofs are symbolic; the tests provide independent literal corroboration. They inherit checkpoint 26's clean-feeding theorem and raw-output lemma, not a formally machine-checked or independently peer-reviewed proof of them. The previous checkpoints and unchanged reference are included. No claim of a complete asymptotic proof or all-time patch cover is made.

## 7. Next attack

The terminal reset frequency no longer needs the marker domain or all-time patch cover, and natural terminal-reset deadlines are exact up to one. The remaining large problem is to control interior loss and resonance births and the frontier deficit. The new capture lemma suggests a local alternative to marker survival: preserve a large red value through an equality-run event and certify its two possible deadlines once its right face is green. Quantify the changes in the green ledger when markers are merged or deleted, prove a reachable bound on small/unattached donors, and establish the spatial admission or alternative population-counting invariant. The exact coefficient 4/sqrt(3) and the O(log t) remainder remain open.
