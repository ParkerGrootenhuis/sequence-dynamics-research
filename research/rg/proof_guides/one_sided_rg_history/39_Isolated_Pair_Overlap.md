# One-sided RG — checkpoint 39: exact cancellation of isolated distinct-deadline pair overlaps

17 December 2026. Original normalized one_neighbor rule, R1=(1,), generation zero. Target: `N(t)=4 sqrt(t/3)+O(log t)`. Continues CP38 and CP36/37 ledgers, conditional on the inherited global clean-feeding, genealogy, bulk, and fixed-tail theorems. Those global dependencies have not been independently fully rederived. The full asymptotic remains OPEN. Subjective full-proof completion 92% (CP38 91%); not a probability or a measured fraction of a proof. No other sequence project is altered.

## 1. Theorem (exact computer-assisted, unbounded magnitude domain)

Use positive magnitudes in green colonies; the literal signed encoding uses negative green and positive red entries. At generation e, let the local core have the form

    L | (1, B1) | M | (1, B2) | R,

where each of L,M,R has width 1 or 2; each initial green magnitude is >=13; adjacent greens in a double are unequal (normalization); `{B1,B2}={2,2+h}` with integer `1<=h<=4`. Both exterior guards are protected cuts, with magnitudes >=11 at e, so neither expires before e+9. Both guards are bounded by green faces, and the core is a bounded interior segment. In the original orbit use CP26/31 clean feeding and protected persistence. In the isolated padded literal model the same hypotheses suffice for the calculation. There is no upper bound on any green magnitude or exterior guard magnitude.

Then there is a first regular core return at e+t, after both original expiries, with `h+2<=t<=9` (in fact t-h>=3 in the certificate). The core begins and ends with green and consists solely of green singleton/double colonies separated by protected cuts. Write H for green population and C for the number of protected cuts inside the core, excluding its exterior guards. If n=|L|+|M|+|R|, then

    H(e+t) <= n = H(e),
    H(e+t)+C(e+t) <= n+2 = H(e)+C(e).

Every returned protected cut has B>=6. Every internal protected face throughout the relaxation is mature (CP38 x+B-1>=7), and every surviving exterior guard retains maturity by the CP38 monotone-face argument. The local core has at most 12 entries at every generation in the interval. There are exactly the two specified expiries inside the window, with no premature newborn cut expiry. All flip words throughout the window have E2=Es=0 (CP36/37 definitions). The regular return has no pending local birth/capture genealogy, live expiry mark or promised fusion debt. In particular CP36 Y=H and CP37 Z=H+C for this core at both endpoints under the inherited ledgers. Thus this isolated two-expiry window has net nonpositive Y and Z charge, without requiring a bound on its frequency. This is an endpoint statement for Z, not a claim that every step has nonpositive sigma. When several disjoint guarded windows coexist the local calculation applies separately; no decomposition of the actual global orbit into these windows is claimed.

## 2. Proof by complete affine equality branching

`symbolic_overlap.py` is a finite exact proof certificate, not a bounded-magnitude search. Its proof domain consists of 64 input families: 8 choices of widths, 4 delays, 2 orders. A core has at most 6 independent initial green magnitudes, written x_i=13+u_i, u_i nonnegative integers. An affine form is stored as an integer tuple `(a_0,...,a_5,b)` denoting sum(a_i*u_i)+b. A state is a sequence of signs and affine magnitude forms. All input double inequalities are imposed as disequalities. For each family we explore all possible unresolved equality branches for at most nine steps.

A. Feeding. For every green, compute adjacent red donors from signs, including one external donor if it is the first or last core site. At each step the certificate checks these two outer sites are green. Each guard can supply its inner unit: the surviving left cut donates from B, the right cut from 1, and the far side is green under protected persistence. The guarded local core is thus independent of the evolution beyond the two cuts. All internal red demand inequalities are checked from coefficient nonnegativity and the constant lower bound of the affine magnitude. In every reached branch the inequalities hold. Each fed green gains its number of donors; every unfed green flips with unchanged magnitude; the red donors lose the requested units. Magnitudes are nonnegative affine forms after donation; a form is identically zero or has a positive constant lower bound in these branches (a variable red is never near zero). Zero reds are removed. For auditability all reached state magnitudes are checked to have nonnegative coefficients and positive constants. Green constants are >=2; any variable green has lower bound >=13.

B. Reproduction and normalization. Group adjacent surviving *originally red* values, not greens that just flipped. Each run of k equal red magnitudes a emits (k,a). Feed/flip greens are preserved as individual entries. Repeatedly merge each maximal run of k>=2 equal signed values into a green of magnitude k*a, stopping when no equality remains. Both operations require only equality comparisons of affine forms. This is exactly the original rule. A run merge uses its first representative; on the equal branch all its constituent affine forms are equal. All update operations stay affine. Every fusion pass strictly decreases length, so it terminates.

C. Exhaustiveness of branching. For a comparison a=b, form d=a-b and reduce it by the current equalities. The equality system is stored in row-echelon order using integer row operations and primitive normalization (nonzero integer scaling is harmless for a zero test). A zero reduced form gives equality. A form with positive constant and all variable coefficients nonnegative, or the opposite sign condition, cannot be zero on u_i>=0. A known disequality also excludes equality. Otherwise the algorithm explores both d=0 and d!=0. In the equality branch it reduces all prior disequalities by the augmented equality system; if one becomes identically zero that branch is inconsistent and discarded. The new equality has a pivot distinct from those already present. A branch is never discarded merely because it fails a magnitude sample or a floating-point feasibility test. Some infeasible branches could be retained, which is safe for a universal assertion. Every actual integer input follows at least one explored branch; the disjoint equality/disequality decisions give a unique path. Induction on the rule steps now proves the literal state is the evaluation of that branch's affine state for that input.

D. Return certificate. For every state, check the face maturity bound by the constant lower bounds of the two affine magnitudes. Detect protected pairs by their literal form with green neighbors; a variable red has lower bound >1 so cannot be the count 1. Check the expiry count is exactly one at times 0 and h, zero otherwise. Recognize a regular core only when every colony has width 1 or 2 and each intervening red pair is (1,B), B>=2. Stop at the first recognized return after the later expiry; all leaves satisfy the bounds in section 1. At every return, each B is >=6 by its constant lower bound. Every state has length <=12. The results are obtained by exact integer comparisons and linear operations, no numerical solver. The code visits 565 nodes and 110 leaves (292 fusion passes); it checks 1,240 internal faces. All assertions pass. The full finite branch tree, terminal constraints and affine traces are exported in `symbolic_leaves.json`; `symbolic_results.json` gives one row per input family. This provides a reproducible, computer-assisted proof of the stated local theorem.

E. Endpoint and ledger checks. Clean feeding means the flipped blocks are exactly the maximal runs of greens that have no red neighbor (outer sites are fed by the guards). At every branch trace identify all such bounded blocks. A potential marked entry must have magnitude 2; every variable green is >=13. Overapproximate marks by treating all G2 as possible marks. E2 would require a block of width>=2 with both endpoints equal to 2. By CP37, Es would require a marked endpoint plus final magnitude 4/5/6, or final magnitude 2 and penultimate magnitude 4. The singleton W=(2) has b=0 and cannot be Es. The code excludes both candidate patterns on every branch, with 228 block checks (including repeated shared prefixes). Thus neither endpoint event occurs, even without tracing the actual marks. Exactly two expiries and the return time t>=h+2 ensure no original expiry mark is still live (CP31 mark flips the generation after birth). The regular red pairs have no pending raw births or captures. A promised fusion comes from an interior marked 2 of a block born at local time s+1, and is paid at s+4. The certificate conservatively counts every interior G2 in every flip word as a possible promise, and verifies s+4<=t for all of them (36 candidate positions counted across branch traces). No prior promise can lie in the regular starting core (CP36 ages 0/1 require unprotected red genealogy, age 2 requires G3,R2,G3); none crosses the protected guards. By the inherited paid-promise theorem all actual promises are settled by return. This proves the stated local Y and Z endpoint identities. No global assumption that all nearby deadlines are separated is used.

## 3. Complete internal double-adjacency classification at these returns

Let the signed deadline gap be the right new cut expiry minus the left new cut expiry. Since both cuts are inspected at the same return date, it is simply the right B minus the left B. If the middle colony M is a singleton, no internal new-new double adjacency is produced. If M is a double, write M=(x,y) from left to right. If L is a double write its rightmost magnitude q; if R is a double write its leftmost magnitude p. The following cases are the only internal double adjacencies at return; each listed case has exactly one. They are verified as affine identities on every branch (16 double-adjacency leaves):

| Order and widths | Signed deadline gap |
|---|---|
| Left expires first, M and R doubles, L arbitrary | p-x+2h |
| Right expires first, L and M doubles, R singleton | y-q-2h |
| Right expires first, L, M, R all doubles | y-q-2h+1 |

All other patterns have no internal double. There is no claim about old-new or old-old exterior guard adjacencies, which require separate equality tests. The gap formulas follow by subtracting the two return affine forms; the code asserts the expressions exactly, not just after evaluating samples. A future simultaneous expiry of such a double is possible precisely when the corresponding affine gap vanishes, by CP37's persistence of a protected double. These equalities are explicit new sources for the resonant-double onset budget.

## 4. Two verified obstructions (synthetic, not claimed reachable from R1)

(i) Distinct expiries can *create* a resonant double. With exterior guard B=1000 on each side, take

    G100,1,2,G110,G120,1,3,G108,G130.

This satisfies the full theorem, with h=1, p-x+2h=108-110+2=0. After 5 steps the exact core is

    G107,G5,1,107,G126,G4,1,107,G137.

The new cuts have equal expiry dates and a double between them. The pair window itself has no positive H or H+C charge, but the newborn resonant double can cause later positive charge. This refutes a universal claim that distinct-expiry overlaps never create a resonant double. It does NOT prove the same happens on the original orbit.

(ii) Maturity alone is insufficient for the nine-step return statement. Take mature protected faces and guarded core

    G5,G6,1,2,G6,G12,1,6,G10.

The initial expiring faces have maturity 7; the later faces exceed 7. At generation 9 its core is G21,G2,G17,G49, not regular. It first becomes regular after both expiries at generation 12: G25,G4,1,14,G54. Extra newborn cuts can expire before the first return. Thus it is invalid simply to replace the >=13 green hypothesis by CP38 maturity. This example does not refute eventual cancellation; it refutes the specific nine-generation return assertion with maturity alone. Both traces are reproduced by `obstruction.py` using the independent literal rule.

## 5. Independent exact computation

`literal_verify.py` imports the untouched literal `reference.py` via `event_tail.py`, independently of the symbolic transition implementation. It selects the unique certificate leaf satisfying the exact integer equality/disequality system and compares every state against literal simulation, including the two guards. It uses all normalized assignments from {13,14,15} for each pattern, deterministic random assignments including offsets 10^20 and 10^100, and exact backwards row-echelon integer solves to exercise every previously untested branch. Completed 15,563 concrete assignments (10 targeted after the initial tests), 98,728 literal step comparisons; all 110 symbolic leaves exercised. No assertion failure. The certificate is universal within its hypotheses because of exhaustive symbolic branching, not because of this numerical cross-check.

Reproduction (standard Python 3; assertions must be enabled; run from this directory):

    python symbolic_overlap.py
    python literal_verify.py
    python obstruction.py

The previous CP38 conditional fixed-tail audit to 10^25 is preserved in the combined archive, including zero immature faces and zero bounded guard delays <5. CP39 does not claim a longer orbit horizon or a new exhaustive full-seed computation. Its new independent verification concerns the exact local overlap branches.

## 6. Implication and remaining global tasks

The CP36 sufficient target E2(T)+Es(T)=O(log T) now permits arbitrarily many isolated pair overlaps covered by this theorem, since they contribute zero to both counts. The CP37 endpoint potential also tolerates these completed windows without positive net charge. This is a reduction of the proof obligations, not a proof that such windows cover the actual orbit. Retain all exceptional events outside the hypotheses in the budget; do not silently classify a larger collision as a pair. In particular:

1. Control simultaneous-expiry double intervals on the actual seed. CP38 handles isolated returns and CP39 adds the three explicit new-new double deadline-gap formulas; old-new and old-old resonance conditions remain. The counterexample proves a universal local maturity argument cannot exclude resonance birth.
2. Handle chains of three or more nearby expiries, including distinct deadlines and mixtures with simultaneous cuts. The finite certificate uses exactly two original internal cuts and exterior guards lasting nine steps; it does not apply to overlapping windows without those guards.
3. Control small-magnitude mature configurations outside the >=13 hypothesis. CP38's adjacent-witness charging theorem still applies. Extend the exact affine certificate with low-magnitude branches and repeated short-cut cascades, or charge these to the boundary events or a separate bounded potential.
4. Extend the analysis to terminal/interface/nonregular clusters, or prove a seed-specific admissible covering with only logarithmically many exceptions. The inherited terminal and external logarithmic budgets do not themselves bound all internal collisions. For pointwise length continue to use CP36/37 ledger inequalities, not just the regular-return potential.

The complete square-root asymptotic is not established. The next promising proof target is a seed-specific arithmetic exclusion or amortized cost for the three explicit resonant-double birth equalities, plus arbitrary distinct-deadline clusters. The progress estimate is subjective and has increased from 91% to 92%; no new global convergence claim is made.
