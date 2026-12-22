# Difference-and-say — permanent anchor theorem and binary-corridor reduction

## Status
No new decimal upper bound was sought. Inherited results: the core Perron root rho has monic irreducible minimal polynomial A of degree 489 and lies in [1.106976476268867506569710894266, 1.106976476268867506569710894267]; the global liminf is at least rho and the global limsup is at most 1.1071. Global equality remains open. The latest previous handoff is nested unchanged. This round relies on its verified graph and single-frontier reduction; it does not rerun the original polynomial or 30,000-row graph proofs. There is no new exact population census.

## Theorem 1: permanent rightmost value-3 anchor and finite interface

Use the anchored-run representation: run (v,k) emits f(v,k)=1+|k-v|. Each old anchor persists with length k'=1+[f(v,k)=v]+[z=v], where z is the next anchor's emitted symbol; insert singleton z between that anchor and the next anchor of value w iff z differs from v and w. Evolution is independent of anchors to the left. At the archived unique active frontier at generation 870 (state 30026), the final run is (3,3), external anchor has value 1, and the pure period-256 driver is an alternating free/fixed binary waveform (X,2)*, X independently chosen in {1,2}. This is checked from the archived state, not assumed.

Let T=(2,X)*, U=(X,2)*, P=(XX)* (each pair is 11 or 22 independently); these represent languages of infinite signals, not single periodic words. P2=2P, 3U=3 followed by U, 13U=1,3 followed by U. The star denotes infinite concatenation. The rightmost value-3 anchor, its immediate external anchor, and the external signal belong to one of these six states:

| State | length of 3 | external value | signal class | emits |
|---|---:|---:|---|---:|
| A | 1 | 1 | T | 3 |
| B | 1 | 1 | 3U | 3 |
| C | 1 | 2 | P | 3 |
| D | 2 | 1 | 13U | 2 |
| E | 2 | 2 | P2 | 2 |
| F | 3 | 1 | U | 1 |

Exactly the following possible symbolic transitions are sufficient (not every infinite path is necessarily realizable by the original seed):

| From | Current external symbol | To | Newly inserted inert singleton |
|---|---:|---|---|
| A | 2 | E | 2 |
| B | 3 | F | none |
| C | 1 | D | 1 |
| C | 2 | E | none |
| D | 1 | B | none |
| E | 2 | C | none |
| F | 1 | A | none |
| F | 2 | C | 2 |

Proof: the permanent 3 length evolves as k'=1+[k=1]+[z=3]. When z is neither 3 nor the old external value, a singleton of value z appears immediately to the right. Its own right driver is the shifted previous driver, with symbols exclusively in {1,2}; since the two adjacent values are 1 and 2, that new singleton remains one run forever. Its emitted output is the new external driver of the permanent 3. The finite transducer product in verify_permanent_anchor.py checks all eight transitions with exact integer arithmetic and explores every possible future input symbol, verifying no insertion in the singleton and inclusion of its output in the specified successor language. This is a finite invariant proof on infinite language classes, not a simulation over a finite prefix. For example C on input 1 inserts value-1 singleton with initial length 1 driven by 1P; it emits 1,3, then U. A on input 2 inserts value-2 singleton with initial length 1 driven by U; it emits 2 followed by equal binary pairs. All no-insertion transitions just shift the language. F is the certified base case.

Consequences: this particular 3 remains the rightmost 3 of the original isolated region forever. No insertion to its right is reproductive: every newly inserted run stays one run forever; its length is at most 3. The number of runs in the anchor-and-right sector after t generations is at most 1+t, so its integer population is O(t). This includes the permanent anchor, not the external region that was already independently accounted for. Consecutive variable outputs of the permanent anchor cannot both be 1; its output alternates fixed 3 with 1 or 2. Its allowed driver to the left is the six-state output automaton in the table. All 1,318 archived path states agree with the table (base generation 870 F, final generation 2187 C). These checks are supplemental to the induction.

Let L_t be the integer population of the region strictly left of the permanent anchor, evolving independently with right external value 3 and the actual signal generated above, and assign insertions immediately to the left of that anchor to L_t. The inherited exact reduction strengthens to global limsup=max(rho,limsup L_t^(1/t)), since the omitted sector is O(t). It suffices to prove limsup L_t^(1/t)<=rho. This does NOT yet prove that L_t has subexponential size or that all future emissions lie in the known finite safe graph.

## Theorem 2: the moving interface has provably unbounded but linearly bounded periods

The previous finite-difference height theorem now holds unconditionally for the moving external driver at this permanent anchor (not for an arbitrary alternative future fragment-cut policy). All actual signals are eventually periodic, because every new driver is the output of a singleton finite-state transducer on an eventually periodic input. More specifically, in A,F the signal is purely periodic and in C,E it is purely periodic with appropriate pairing phase; in D,B it has the indicated transient prefix followed by a periodic alternating signal. The base has no prefix. The induction follows from the exact formulas below; a value-2 singleton is an invertible binary recurrence on a purely periodic driver, so has no transient. A value-1 peel from C gives the prefix 1,3 and the periodic alternating tail.

Encode the variable binary entries or equal pairs by x_j=1 iff the value is 1. Define D=I+E (E is cyclic shift) over GF(2) and h(x)=min{k:D^k x=0}. For a nonconstant power-of-two-period cycle, h>=2, and its minimal period is 2^ceil(log2 h), since D^(2^m)=I+E^(2^m). The time period of a nonconstant equal-pair or alternating signal is twice this. Base h=104 is independently checked from the period-256 base signal. A value-1 peel from C changes the pair-level cycle to 1+x, up to phase (the prefix 1,3 is transient), preserving h. Indeed after a pair of equal driver symbols a value-1 singleton at length 2 returns to length 2, and emits the other intermediate length (1 for driver 2 and 2 for driver 1). A value-2 singleton driven by binary input a has b(t+1)=b(t)+a(t) mod 2 in the indicator-for-1 encoding; for alternating input this gives paired output y with Dy=x up to cyclic phase. Thus h(y)=h(x)+1. A shift preserves h. These transformations preserve nonconstancy and power-of-two periodicity. In particular, h_t=104+number of value-2 peels by t.

The table proves that there is at most one value-2 peel per four consecutive transitions (verified by enumerating all four-step paths). Hence for elapsed t>=0,

    P_t = 2*2^ceil(log2 h_t) <= 4*(104+ceil(t/4)).

Every actual nonconstant paired driver in C must eventually supply a 1, causing C->D->B->F followed by a value-2 peel either directly or through A. From E one goes to C. This happens infinitely often, so h_t and P_t are unbounded. This is a proof of infinitely many period doublings of this moving external interface, not just the 256,512,1024 periods observed earlier. A graph that insists on tracking every exact signal at this interface as a distinct state cannot be finite. It is not a proof that every possible alternative grammar has infinitely many states or that the permanent 3's own output is aperiodic.

## Theorem 3: binary corridor XOR dynamics

Let a good pair G(b)=( (1,2-b),(2,2+b) ), b in {0,1}. For an arbitrary concatenation G(b_1)...G(b_m), all interior pairs transform over two generations by

    G(b_i) -> G(b_i XOR b_(i+1)),  i<m.

Proof: first step gives (1,2),(2,2+b_i-b_(i+1)); second gives (1,2-(b_i XOR b_(i+1))),(2,2+(b_i XOR b_(i+1))). No interior insertions occur because all relevant emitted symbols are 1 or 2. At time 2s at least the first m-s pairs remain in the good phase with bits D^s b, for s<m, regardless of what lies beyond the right edge. The one-sided recurrence implies finite propagation of boundary disturbance. No assumption on b is necessary. The verifier checks all eight three-bit neighborhoods, including exact guarded evolution.

There is a useful stronger boundary case: if the entire good corridor has an external value-1 anchor whose signal is (X,2)*, then the last bit has the same update with boundary bit [X=1]. The corridor remains inert forever, with exactly its original number of runs. If the external anchor has value 3 with driver (3,2)*, the last bit is complemented every two steps, and again the corridor remains inert. These claims follow by direct checking of the last pair (including absence of insertions) and induction. This is independent of corridor length and contents. A driver with occasional 1 instead of 2 in the second position can disturb the last pair; its subsequent propagation and emission of safe blocks have NOT been bounded. This distinction is essential for the global proof.

## Exploratory attempt and exact remaining task

rightmost3_explore.py removes the permanent 3 from the left subsystem, relaxes its output to every path of the new six-state automaton, and uses the inherited guarded cuts. It stops when 81 runs appear, after 1566 processed abstract states and 1568 discovered states. The largest number of value-3 anchors in the explored residual words is 4. The experiment also finds 493 emitted fragment states not literally in the previously safe state set; some may be inert or safe by further decomposition, but they were not certified. This is an overapproximation, not an actual sequence trajectory, a growth counterexample or proof of infeasibility of the approach. The long fragments have extensive binary corridors. The output archive includes the exploration and its limitations; no claim of closed left graph is made.

An additional reason not to rely on a fixed short-window signal language: among the actual archived pair-level cycles, every binary word of length <=11 occurs somewhere (exploratory check, not a future constraint). Correlating the state with the signal rather than simply restricting short binary substrings is important.

Recommended next step: construct a symbolic invariant for the left residual words using finite defect neighborhoods (value-3 anchors and nongood pairs) separated by the proved inert/XOR binary corridors. Certify that disturbances produce only known safe reproductive pieces, plus a subexponential residual. If a long corridor is emitted into a known safe subsystem, prove a uniform bound on its descendants at rho, with initial length dependence controlled; do not merely count its length as inert unless the boundary meets the theorem. Alternatively prove a direct rho-weighted bound for the left subsystem. No further approximate upper bound is needed to establish the desired theorem.

## Files and reproduction

- prior_global_bound11071_handoff.zip: the complete previous handoff, nested unchanged. Follow its reproduction instructions for the inherited polynomial, graph and numerical bound.
- verify_permanent_anchor.py and permanent_anchor_verified.log: exact finite transducer products, archived base/path check, corridor identities and four-step peel count. Extract the previous zip at the root of this new package (or place its continuation/graph.json, active_frontier_extended.json, active_frontier_new.json beside the verifier), then run `python verify_permanent_anchor.py`.
- rightmost3_explore.py, rightmost3_explore.json, rightmost3_explore.log: exploratory left-subsystem enumeration; additionally requires the previous verify_continuation.py and verify_parity.py and nested prior/core sources as in previous handoff. Not part of the proof.
- DS_core_minimal_degree489.csv: unchanged core polynomial; not yet a certified global polynomial.
