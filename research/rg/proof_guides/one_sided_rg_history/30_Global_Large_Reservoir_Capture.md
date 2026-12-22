# One-sided RG — checkpoint 30: forbidden red oscillators, universal large-donor capture, and merger deadlines

Target N(t)=4 sqrt(t/3)+O(log t), unchanged one_neighbor rule from R1=(1,), generation zero. This continuation proves a new forbidden-pattern invariant and extends checkpoint 29's one-face capture theorem to every red value >=20 on the seed after t=24, including reds with no green neighbor. It further localizes large red-value mergers to recent flips with near-equal nominal deadlines. It does not establish a quantitative resonance budget, handle all small-value or green-fusion defects, or prove the full asymptotic. All seed conclusions inherit checkpoint 26's global clean-feeding theorem and checkpoint 29's terminal and right-face capture theorems.

## 1. Conventions and a real obstruction

Write G_a=-a and R_a=a. In a clean normalized word every green with a red neighbor feeds; a red can lose one unit at each green face. A surviving maximal equal-red run emits (count,value), an unfed green flips, and maximal equal signed runs fuse recursively. The checkpoint-26 raw-output lemma gives count<=3, with a count 3 possible only for a sole run of a whole original red block. In a multi-run block counts >1 occur only at the first or last run, and a nonfirst count 2 is last, with a fed green at the right boundary. Every output positive block is a contiguous substring of either one raw reproduction block or one raw flipped-green block. No new positive adjacency is created by fusion; it replaces a fused run by a green. Fed greens stay green. All original greens have magnitude >=2. Checkpoint 26 establishes C (no G,1,G) and H (no G,G3,G) on the seed. Checkpoint 29 establishes that after t=24 the rightmost token is always +/-2, including the reset transients.

Cleanliness alone does not guarantee that a large red acquires a green right face. For example, starting from (-100,1,20,1,2,-100), the red block alternates between (1,20,1,2) and (1,20,2,1) indefinitely; the green faces each gain one per step. This clean history has no trapped G3 but its large red never feeds the right face. This is a synthetic word, not a seed-orbit example.

## 2. Forbidden trailing oscillator invariant

Define O: neither (b,1,2,G) nor (b,2,1,G) occurs, with b>=4, where G is any green and all other entries are positive. We prove O on R1, using a two-step ancestry argument. In the following observations b denotes an output positive value >=4, hence never a reproduction count.

### 2.1 A suffix (b,2,1) necessarily has a right green

After a clean step, any positive substring (b,2,1), b>=4, must be in a raw reproduction block (flipped greens have no units). Its alignment is value b, count 2, value 1. The nonfirst count 2 is last and the raw block ends at a fed green. Thus the substring ends the normalized red block and has a right green. The pair (2,1) arose from two equal surviving units at the right end; the original rightmost red 2 was decremented, and its previous red was 1. The preceding red in the original block had magnitude b'>=b (it may have lost one on the far left). Consequently any output (b,2,1,G) requires an input (b',1,2,G') with b'>=4. This excludes it whenever the input has O.

### 2.2 A suffix (b,3,G) is impossible after a clean H input

In a reproduction block, b>=4 must be a value and the following 3 must be a count of a nonfirst run. A count 3 is only possible for a sole run, contradiction. In a flipped-green block, a G3 that flipped was adjacent on its left to the green that flipped into b. Since the output block has a right green, its last flipped green was not at the word endpoint: it also had a green neighbor on its right in the input (otherwise it would have fed). This contradicts H. Normalization cannot introduce the positive adjacency or supply a new green right boundary to a raw flipped block at the endpoint. This proves the assertion.

### 2.3 An output (b,1,2,G) cannot have a new origin after one ancestral clean step

Suppose A->B->C are clean transitions, A has H, B has O. If C contains (b,1,2,G), it is in a reproduction block, aligned as value b, count 1, value 2. The run of value 2 is singleton.

If that is the last run of the raw block, there is a right bounding green in B (a raw terminal red2 cannot acquire a green on its right through fusion without disappearing). Its original endpoint 3 was decremented to 2, or an original penultimate red2 was exposed by deleting the endpoint unit. Respectively B contains (b',3,G') or (b',2,1,G'), with b'>=4. Both are excluded, by §2.2 applied to A->B or by O(B). These are exhaustive because the run has an earlier value b, so cannot be a decreased left endpoint.

Otherwise the following raw count is 1 or 2. A count 2 would fuse with the surviving red2, impossible. For a count 1 immediately to its right to disappear into a green it must be followed by value 1. The three consecutive surviving run values are therefore b,2,1, with the last two singleton. The 2 is unchanged in B: it is neither the first nor last surviving run. The 1 also cannot come from an original final 2 decremented by a green, since then B would have adjacent equal original reds 2,2. It cannot come from a decremented left endpoint because it has earlier surviving runs. Hence B already contains (b',2,1), b'>=4, with the unit surviving feeding. By §2.1 for A->B this substring ends at a right green, so that unit must be eaten in the clean B->C transition, contradiction.

Thus neither oscillator phase can first arise in C. The exact initial words (1),(-2),(2),(1,2) satisfy O, and checkpoint 26 supplies C,H for all generations. Induction proves O for the entire seed. This proof does not require regularity, a marker-domain hypothesis, or the earlier collision ledger. O is not claimed for arbitrary clean H histories lacking the two-step ancestry condition.

## 3. Universal right-face acquisition within three generations

Suppose at time t>=24 a seed red R_b has b>=20. Track the red value emitted by its surviving run (if it equalizes with another red, follow the common value, not both identities). Until the first right green appears it loses at most one per transition, on the left. While large it cannot fuse with raw neighboring counts (<=3); a neighboring raw positive value is separated by a count. In particular it remains a positive token. The rightmost token is +/-2 and cannot be the tracked value.

If its right neighbor is green initially, acquisition time q=0. Otherwise consider the first transition. If the tracked run is last in its raw block, that block must have a right bounding green: it cannot be last at the word endpoint, where the surviving rightmost original positive value is at most 2. If there is a following run, its count k is 1 or 2 (nonfirst). If k fuses with its value, or the count otherwise turns green on the right, acquisition is immediate. Otherwise the new red value is followed by the surviving count k. If the associated value has fused with a subsequent count, k is immediately followed by a green. For k=1 that unit is eaten in the next step, giving a right green directly after the tracked red (its emitted large value cannot fuse); k=2 is last and cannot have a subsequent count. In the remaining cases the tracked value is followed by k and its value v, both positive.

- k=1: if v=1 the two fuse, already done. For v>=2, the unit has red neighbors. In the next transition it survives, and can only join an equal run if the following red2 is decremented by a right green, i.e. if (b',1,2,G) occurs, forbidden by O. (The large preceding red cannot equal 1.) It therefore emits (1,1), making a green directly right of the tracked value. Acquisition by step 2.
- k=2: the run is last and followed by a fed green. v=1 would give the forbidden (b',2,1,G); v=2 fuses to G4 at once. If v=3, in the next step the right green decrements v to 2, so the equal surviving run emits (2,2), giving G4 immediately after the tracked value. If v>=4, it decrements to v-1>=3, and the small pair emits (1,2,1,v-1); the tracked value is followed by a unit whose right neighbor 2 has a red right neighbor (1). At the third transition this unit survives as a singleton and emits (1,1), making a green directly right of the tracked value.

All these local arguments hold if the tracked red joins an equal run on its left, since only its emitted value and the following run are used. If it joins a run on its right, that can occur only at the last right endpoint after feeding and already gives a bounding green. The bound b>=20 makes the surviving value >=17 up to acquisition. Thus q<=3, with exactly delta left decrements before acquisition, 0<=delta<=q. No right decrements occur during these q transitions, since acquisition is defined by the first appearance of a right green in the normalized state.

## 4. Universal large-value capture and deadline band

Apply checkpoint 29's right-face capture theorem at t+q, to the tracked value b-delta>=17. It supplies a protected cut after r<=4 additional transitions with magnitude B=b-delta-r-epsilon, epsilon in {0,1}. (If already protected r=0, epsilon=0.) Total delay h=q+r<=7. The magnitude is at least b-8>=12. The absolute expiry is

    D=t+q+r+B-2=t+b+q-delta-2-epsilon.

Since 0<=q-delta<=3,

    t+b-3 <= D <= t+b+1.

There are only five possible absolute deadlines, independent of the collision width or surrounding magnitude differences. Once captured, the tracked cut counts down unconditionally until expiry under checkpoint 26. Its first capture is the one produced here if the procedure stops at the first right face and first protected cut; no capture can occur before a right face exists. The proof works for any normalized history with the supplied C,O, terminal magnitude<=2 and checkpoint 29's cleanliness assumptions over the relevant horizon. On R1 all these are supplied. The seven-step bound is conservative: completed tests in §6 saw no capture taking more than four steps, but no general four-step proof is claimed. This is a theorem about a value of a red run, not survival of all individual markers.

## 5. Provenance and near-resonance of large red mergers

In any clean step, a positive output of magnitude >=20 is either an unfed green that flipped or the emitted value of a surviving old red run. Counts <=3 cannot create it, and all fusion products are negative. Trace a large red backwards choosing an original red in its surviving ancestral run whenever it did not arise as a flip. Red magnitudes are nonincreasing along such a forward path. At a run merger several paths may join, but a single surviving input red cannot produce two large red values.

**Recent-flip corollary.** At time T>=31, any unprotected red of magnitude >=20 has a red ancestry starting at a green flip in [T-6,T]. If its ancestry could be continued as a red back to T-7, that red would have magnitude >=20 and would have captured by T. While the tracked descendant has magnitude >=20 it cannot have expired from that protected countdown. This contradicts being unprotected at T. Thus any chosen ancestry must terminate at a flip within the stated seven-generation window. Distinct unprotected large reds at T have disjoint ancestries, since one old red cannot have two large positive descendants. Consequently the number of such unprotected reds is at most the number of flips of magnitude >=20 in that window. In particular no old large red can remain indefinitely loose in an irregular region.

**New large-cut birth corollary.** Every newly captured cut of magnitude >=20 at generation v>=32 comes from a large flip at u with v-7<=u<=v; its nominal deadline u+c (c is the flip magnitude) lies within the five-integer band D in [u+c-3,u+c+1]. To see this, follow its value back from the pre-capture red at v-1, which cannot itself have been captured (the cut would still exist while the value is large). Apply the recent-flip corollary and forward capture. Alternatively, a red already present at t=24 must have captured by t=31 if it stayed large. No distinct old protected value can become the same large new cut through expiry. This statement is about first capture of a large value, not about a fresh reproduction of the same (1,B) reservoir in its ordinary countdown.

**Large red-merger corollary.** Suppose a clean transition T->T+1, T>=31, has an equal surviving red run of size >=2 and common surviving value >=20. None of its original reds can have been in a protected cut: the large member of such a cut has a green on the right and a unit eaten on the left, and cannot join another surviving red. Thus each participating red has a recent flip origin u_i in [T-6,T], of magnitude c_i>=20. Choose one backward red path for each input token; these origins are distinct. The forward paths coalesce at the equal-run merger. Each is captured by the deadline-band theorem from its own flip, and neither can have captured before this merger (capture would prevent merger until expiry). They therefore share the same absolute expiry D after coalescence, and

    |(u_i+c_i)-(u_j+c_j)| <= 4,    |u_i-u_j| <= 6.

Thus every large red-value merger requires both temporal proximity of flips and a near-resonance of nominal expiry values. This is not the same as a positive deadline plateau and does not establish a logarithmic frequency of mergers. It also does not count green-green fusions or red fusions at small magnitudes. But it removes arbitrary old-red identity loss as an independent obstruction: large losses through equal-red grouping can be charged to the restricted class of near-deadline recent-flip coincidences.

## 6. Finite verification, separate from symbolic proof

`check_ancestry.cpp` uses the inherited independent literal C++ rule. It tests A->B->C on all 122,221 normalized words of lengths 1..5 over {-6,-5,-4,-3,-2,1,2,3,4,5,6}, plus 100,000 random normalized words. It checks C has O whenever A has C,H and B has C,H,O. 182,236 such conditioned two-step tests passed (102,902 exhaustive), out of 222,221 inputs. 11,289 first outputs contained an oscillator trap, illustrating why the ancestral condition cannot be dropped. These are not seed-reachability tests.

`check_capture.cpp` replays the original seed through t=100000, checking C,H,O at all 100,001 states and final magnitude 2 for t>=24. It tags and follows every unprotected red >=20 in each state t>=24, finding 5,931 such observations; all captured within the theorem's bound. These are observations, not distinct red births. Synthetic trials: 80,000 attempted random words, 32,048 admitted normalized clean H,O inputs with final token +/-2 and an unprotected designated red >=20. Of these, 20,399 completed capture, 11,649 interrupted when one of the explicit continuation hypotheses failed. Combined with the seed checks, 26,330 successful captures; 78,473 tagged transitions compared exactly with the inherited independent literal step. Maximum observed right-face acquisition 3, capture 4. No theorem failure. Completed deadline offsets D-(t+b) were -3:10601, -2:4952, -1:10510, 0:266, 1:1. One preliminary compile attempt had a duplicate function name in the ancestry verifier; corrected before running the successful tests. The 100k replay is an audit of a previously explored range, not a new record. No exhaustive all-time coverage or formal proof checker is claimed.

Run with C++17, no dependencies:

    g++ -O3 -std=c++17 check_ancestry.cpp -o ancestry && ./ancestry
    g++ -O3 -std=c++17 check_capture.cpp -o capture && ./capture

Logs, unchanged prior independent rule, Python reference and proof dependencies are included. The previous proofs have not been independently peer reviewed.

## 7. Remaining attack

The next task is to combine the new large-value provenance theorem with the spatial charge recurrence to control the rate of near-deadline recent-flip coincidences, not just equal initial deadlines. Small-value defects and green-green fusions require separate accounting. The new theorem provides a finite age bound for every unprotected large red, but no uniform bound on the number of recent large flips, the number of small tokens in an irregular island, frontier admission, or the total signed population error. N(t)=4 sqrt(t/3)+O(log t) remains open.
