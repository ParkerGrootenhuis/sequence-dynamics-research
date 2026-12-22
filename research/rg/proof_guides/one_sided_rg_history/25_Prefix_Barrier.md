# One-sided RG — arbitrary-width first-cut formation and the contested-unit barrier

Checkpoint 17 December 2026. Target N(t)=4 sqrt(t/3)+O(log t), seed R1=(1,). Continuation of COLLISION_FRONTIER_RESONANCE.md. New symbolic local theorem; no new original-seed or reduced-map trajectory levels. The prior conditional fixed-site liveness argument is retained, not independently re-audited. Global reachability, persistence and the target remain open.

## 1. Rule and hypotheses

Use the literal `one_neighbor` rule in `closure/reference.py`: signed greens negative, reds positive; a green requests from all adjacent positive tokens, and a shared unit donor rejects *every* candidate requesting it, even if one of those candidates is rejected for another reason. Accepted feeding is simultaneous. Surviving original equal-red runs emit (count,value), unfed greens become red without reproduction, and identical adjacent signed values are recursively fused into a green of summed magnitude until normalized. All statements below refer to that rule, not two-neighbor RG-F.

At generation t let the prefix of the active region be

    ... G_x, 1,L, G_a,G_b, 1,2, G_c, [arbitrary suffix]

with a,b,c>=3, a!=b, L>=6, the left exterior green eating the left unit of the guard on each required step, and G_c accepting its feed on the first step. The latter holds for an ordinary regular suffix (one- or two-green colonies separated by (1,B), B>=2; or a last singleton with oscillator +/-2). No separation between other deadline times is needed, nor a bound on the number of active reservoirs. The guard is assumed protected through the local formation interval. The starting word may have equal greens elsewhere; in the table predicting the fault from the first right double, its two members must be distinct and the far member initially fed. No restriction of >=40 on active core magnitudes is used.

## 2. Theorem: arbitrary-width first-cut formation

There is f in {0,1} such that at local generation s=3+f the first left interface is

    G_(a+2s-2), 1,b, G_...

The fault has an exact local definition: f=0 iff the green (if any) immediately right of the red 2 at local generation 2 actually accepts feeding in the third step. Otherwise f=1. In particular the newly established cut has deadline D'=t+b+1+f. For the singleton charge convention J=g-2*time+D+1 and initial double at expiry J=a+b-t, this gives J'=J+f. The result is **formation**, not a claim that every subsequent right face accepts feeding.

Proof (all times local). At time 1 the left guard has counted down by 1 and the left core begins G_(a+1),G_(b+1),G_2,G_C, C>=4. The first red of (1,2) was consumed by G_b; G_c consumed one unit of the 2; the remaining red unit reproduces (1,1), fusing into G_2. Both large left greens feed once, are unequal, and neither can merge with the G_2. Any fusion at or to the right of G_c cannot reduce its magnitude. At time 2, G_(b+1) and G_2 have no adjacent reds, turn red, and cannot fuse (b+1>=4). The left core starts G_(a+2),b+1,2,U, with |U|>=4 (if there is a fusion it only increases magnitude). The exterior guard still feeds G_(a+2).

At the third step the left green consumes one unit from b+1 as well as from its left guard. The surviving red b is distinct from 1 and 2 and reproduces as (1,b). If U is a green that accepts feeding, it consumes one unit of the red 2, which reproduces as (1,1), fusing into G_2. U is still green of magnitude >=5. The resulting cut is G_(a+4),1,b,G_2,... (f=0).

Otherwise the red 2 survives, and its reproduction begins (1,2). If U is red, it remains at least 3 after feeding. Its surviving equal-red run has length at most two: the word at time 2 is normalized, the first token U has a red on its left, and only a red at the far edge of a run can be decreased by a green. If U is itself decreased it is immediately followed by a fed green and has a run of length one. If U is not decreased, a second equal red could only be created by that second token being decreased at the far edge; there cannot be a third red in that run. Hence the count emitted immediately after (1,2) is either 1 (followed by a value >=3) or 2 (fusing with the preceding 2 to give G_4). If U is a rejected green, its rejection must come from a shared unit on its other side, because the red 2 on the left is not contested. It turns into a red >=4, immediately followed by the reproduction of that shared red unit, (1,1); so the 2 followed by this red >=4 cannot disappear or turn into a green at that boundary. Thus time 3 starts with G_(a+4),1,b,1, followed by either a green or a red 2 whose next token is red. The 1 after b is untouched by fusion because its left neighbor b>=3 and its right neighbor is the just-described 2 or green.

At the fourth step b has red neighbors (the two units) and remains b. The left unit is consumed, and the left green gains two. The right unit is either consumed by an accepted green (which stays green), or it survives. In the latter case it cannot be in an equal surviving-red run: if followed by a red 2, that 2 has red neighbors and is not decreased; if followed by a rejected green it is reproduced separately before that green flips. It therefore emits (1,1), fusing into a green. Further fusions can only merge it with other greens, not with the preceding b>=3. The resulting prefix is G_(a+6),1,b,G_... (f=1). The exterior guard remains regular by the assumed consumption at its two ends. This proves formation in at most four generations independent of the entire later collision evolution.

## 3. Fault classification for a regular input

The local definition has an even simpler form for a regular first right neighbor:

| Neighbor | Fault f |
|---|---:|
| Interior double, distinct members, both fed in step 1 | 1 |
| Interior singleton with next reservoir already expiring (1,2) | 1 |
| Interior singleton with next reservoir (1,B), B>=3 | 0 |
| Terminal singleton with oscillator +2 | 1 |
| Terminal singleton with oscillator -2 | 0 |

For a distinct double both members grow once at time 1, and the first member cannot feed at time 2 because its neighbors are greens. It stays a large red at time 2 (the other member cannot turn into an equal red, since their once-incremented magnitudes differ). For an interior singleton, an initially expiring next gap becomes G_2 at time 1, so it has no red neighbor in step 2; otherwise the first unit of its next gap remains available and is consumed at step 2. If that next gap becomes G_2 in step 2, the singleton still has the red 2 on its left to consume in step 3; if it remains a gap, the unshared first unit on the right is also safe. The terminal +2 is converted into G_2 at time 1 and the singleton loses feed in step 2. Terminal -2 flips to +2 at time 1, and the singleton feeds from it in step 2 and the red 2 at its left in step 3. This proves the table. In particular an isolated DS may become a unit fault when its right gap is simultaneous. The width of the remaining collision is irrelevant to the first cut.

## 4. The persistence issue is now local

Suppose the established cut is (1,B), B>=3, between green faces, and the left face follows its protected feeding history. If the right face accepts feeding, it consumes one unit from B and remains green; the left consumes 1 and the surviving red B-1>=2 reproduces (1,B-1). The cut follows exact countdown; any green fusion to the right keeps a green face. Thus a first failure of ordinary countdown before expiry, while the left feeding history is protected, requires rejection of the right face. Its donor B cannot be contested beyond capacity: at most two candidates and B>=3. Rejection is possible only if its other immediate red neighbor is a shared unit, i.e. the local pattern `G_right,1,G_other`. Avoiding that pattern *at this one face* is sufficient for persistence. Until the left predecessor event, if the left singleton remains protected at its other guard, it grows by two, so J stays constant. With a legal subsequent predecessor DS and coherent labels this is the cut needed by the previous cone. No all-time persistence claim is made.

A generic cut alone does not imply the no-contested-unit condition. Exact auxiliary normalized word (not claimed reachable from R1):

    (-100,1,100,-30,1,20,-4,1,-7,1,90,-100)

maps in one step to

    (-101,1,99,-32,1,20,4,-2,7,-3,89,-101).

The central cut B=20 did not count down and lost its green right face; -4 and -7 both requested the shared unit. This refutes a naive arbitrary-state protected-cut lemma, not the R1 conjecture. A correct theorem must establish that this transient pattern is unreachable at the new right face, or handle its consequences. The prior generic <=3-gap certificates already verify persistence within their own complete bursts; they are not invalidated by this auxiliary example.

## 5. New finite tests, distinct from proof

`test_prefix.py`: deterministic seed 81426, 30,000 trials, omit equal left a,b. 29,393 admitted synthetic inputs, widths 2..20 colonies, magnitudes 3..49, later expiry offsets 0..24, interior and terminal. Exact rule tested through step 8. Formation f=0:14,156, f=1:15,237. Zero formation failures; zero cut countdown failures through step 8 or just before the renewed deadline, whichever comes first. 29,103 applicable first-neighbor table checks passed (some synthetic right doubles have equal members and are omitted from that table). These are finite corroborations, not the proof of formation or indefinite persistence. A longer persistence stress run timed out and produced no usable completed result; do not cite it as successful.

`test_wide.py`: seed 229881, 3,000 synthetic generic regular inputs, 2..30 colonies, first double, large pairwise distinct magnitudes, mostly offsets 0..7, every fifth trial pairwise distinct offsets sampled from 0..59. Returns require all internal reservoirs >=100. All 3,000 return, max observed durations 64 interior,66 terminal; no positive interior green increments in this sample. The long duration includes later initial timer countdowns. This is a biased sample (first double; not an exhaustive proof of arbitrary-width closure or resonance budget). The absence of positive cases is not a universal claim. Positive tied examples from earlier S-ended catalogues remain valid.

## 6. Exact status and next step

The new theorem removes a collision-width bound, large-magnitude threshold and unrelated equality constraints from *first-cut formation*. It does not extend the previous complete-burst closure or liveness proof to arbitrary-width and exceptional-magnitude bursts. Exact timer resonances can create greens, and the number of such bursts remains unbounded by the current proof. The immediate new objective is a one-face reachability/persistence lemma: prove no shared unit can form at the new right face before a valid predecessor repair, or bound the damage if it can. Also prove the required exterior feeding and startup/glue along R1. Then quantify admission delays, negative events, singleton deficits and nonregular excursions uniformly with the left/right clocks. Do not infer O(log t) remainder or even unconditional growth constant 1 from fixed-site conditional liveness.

## Reproduce

Extract this archive with `closure/` and `prefix_attack/` as siblings. `python prefix_attack/test_prefix.py`; `python prefix_attack/test_wide.py`. Python 3 standard library. Recorded logs supplied. The analytic proof above is independent of the finite samples. The reference is copied unchanged from the prior collision continuation.
