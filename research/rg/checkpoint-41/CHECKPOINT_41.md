# One-sided RG — checkpoint 41: parity capacity, permanent shielding, and mixed triple overlaps

17 December 2026. Normalized `one_neighbor` rule, R1=(1,), generation zero. Target N(t)=4 sqrt(t/3)+O(log t). Full asymptotic OPEN. The inherited global clean-feeding (26), block genealogy (31–33), bulk and fixed-tail interface (34), countdown (35), deferred-fusion ledger (36), small-edge witness (37–38) are used explicitly and have not all been independently rederived. Subjective research estimate 94% (RG40 93%), not a measured fraction of a proof or probability. Only the lightweight RG-only handoff is updated.

## 1. Arbitrary-width parity capacity for protected cuts (new analytic theorem)

Consider the protected cuts of the physical fixed tail in their spatial order, excluding the site-104 interface cut belonging to the bulk. A protected cut (1,B) with B>=2 and green faces at time t has absolute deadline d=t+B-2. By inherited clean feeding and protection, its identity persists at every state through time d, its deadline is invariant, and the relative spatial order of surviving cuts is unchanged. It expires in the transition d -> d+1, producing a marked G2 at d+1. By CP31/36, the mark belongs to a flipped block at generation d+2. Every protected cut captured in the next state is a new identity, distinct from prior expired identities. These properties apply at nonregular states as well as regular ones; CP34 supplies the protected-left interface and the first tail cut stays protected through each external three-step macrostep. We count the actual internal cut identities during those macrosteps; the artificial/external bulk cut is not included. No overlap-window cover is assumed.

Let D(t)=(d_1,...,d_n) be the ordered live deadlines. For each value d delete all entries <d and partition occurrences of d into maximal runs, separated by entries >d. Call these the d-components. For a component of k occurrences assign capacity floor(k/2). Define

    P(t) = sum over distinct d and their components of floor(k/2).

P is a nonnegative integer and <=n/2. A pair inside a component has no intervening live cut with strictly later deadline. These are exactly the pairs not excluded by a currently existing protected barrier. Such pairs need not ever generate a resonance; this is an upper-capacity ledger, not an assertion of actual paired dynamics.

### Lemma 1: expiry capacity bounds endpoint events

At generation e every live deadline >=e. Let Q_e be the sum of floor(k/2) over e-components at e. Each CP36 two-ended event at e+2 uses two distinct marked G2 endpoints, both originating in cuts with deadline e. If a live cut with deadline d>e lies between these parents at e, then it is still protected at e+1 (B=d-e+1>=2), separating the two marks into different green runs. The two marks cannot be endpoints of the same maximal unfed block. Therefore their parents lie in one e-component. Distinct flipped blocks consume disjoint marks; each uses two distinct parents. It follows that the number of E2 events at e+2 is <=Q_e. This also handles arbitrarily wide and nonregular expiry geometries. Even if the list of protected cuts fails to detect another unprotected red barrier, that only overestimates the capacity. E2 events involving the external macrostep are treated as in CP36: only deeper-tail ordinary bounded blocks are counted there. Both of their parents belong to the counted tail. Fixed initial marks, if present in another initialization, would give a fixed additive constant (none at t0=8687).

### Lemma 2: exact insertion identities

Insert a new cut of deadline d anywhere in the ordered list. For any deadline x, let a_x and b_x be the numbers of cuts of deadline x encountered scanning left and right from the insertion point, respectively, stopping at the first cut of deadline >x. (Cuts of smaller deadline are ignored.) Before insertion, if a_x+b_x>0, these cuts belong to the same x-component, because no larger cut separates them at the insertion point.

For x=d the insertion increases that component's size by 1 (or creates a singleton). Thus the capacity increases by

    b = floor((a_d+b_d+1)/2)-floor((a_d+b_d)/2)
      = (a_d+b_d) mod 2.

This is an odd-pair birth. For x<d, the new cut is a larger barrier, splitting the existing component at the insertion point. Its capacity decreases by

    floor((a_x+b_x)/2)-floor(a_x/2)-floor(b_x/2)
      = 1 if both a_x,b_x odd, and 0 otherwise.

This is an odd-barrier split. For x>d the new cut is ignored in the filtered list; its components do not change. Therefore the exact change in P is b-s where s is the number of smaller deadlines with both side counts odd. One insertion can cancel several capacities at once. A newly inserted larger barrier is protected until its strictly later deadline, so the pair(s) it separates cannot again become visible during the smaller deadline's remaining lifetime. This is permanent shielding, not just a favorable finite snapshot.

The expiry transition removes all cuts of the minimum current deadline e=t (or none), which are ignored by all components of strictly larger deadline. Its exact P decrease is Q_e. Births in the resulting state are then inserted in any deterministic order; the individual b and s counts can depend on the order, but their difference does not. If births are ordered in descending deadline and then spatial order within ties, every odd-pair birth also satisfies the visible-resonant birth criterion of CP28/31/34, since all larger same-generation barriers are already present. So the net birth-split budget can be no greater than the corresponding visible-birth count. The audit uses spatial order within each generation instead; the net identity is unchanged.

### Theorem: exact resonance-capacity ledger and new sufficient asymptotic criterion

Write A(T) for cumulative odd-pair births, S(T) for cumulative odd-barrier splits, and Q(T)=sum_{t0<=e<T} Q_e. Count births in states t0+1 through T, and count initial cuts via P(t0) instead of A. The identities above sum to

    P(T) + Q(T) = P(t0) + A(T) - S(T).

Since E2(T) counts events through generation T and their parent expiries occurred by T-2, Lemma 1 yields E2(T)<=Q(T); counting through T-1 in Q is a safe one-step overcount, even at intermediate nonregular states. Hence

    Y(T)+P(T) <= Y(t0)+P(t0)+B_ext(T)+K(T)+Es(T)+A(T)-S(T).

Here Y is CP36's deferred-fusion potential, B_ext the completed bulk imports and K the terminal-reset count, both inherited O(log T). This is obtained by adding P(T) to the existing pointwise bound Y(T)<=Y(t0)+B_ext+K+E2+Es and using the capacity identity. No assumption of isolated expiries, distinct deadlines, maturity, marker separation, or bounded collision width is made for the resonance portion. It does rely on the inherited protected-cut persistence/mark and tail ledger theorems.

By CP36's pointwise R<=20Y and CP34's bulk estimate, either of the following is sufficient for the desired asymptotic (with CP34's inherited lower bound):

    Q(T)+Es(T)=O(log T),
    A(T)-S(T)+Es(T)=O(log T).

The second controls Y+P as well. Using CP38's Es<=I+E_far+O(1), an alternative sufficient condition is

    A(T)-S(T)+I(T)+E_far(T)=O(log T).

This is a refinement of the previous visible-birth charging: it can tolerate arbitrarily many visible ties if permanently shielded with matching parity credit. It is still sufficient only, not necessary: capacity can expire unused, and a large pending P(T) makes the second criterion stronger than Q+Es alone. The actual all-time budget A-S (or Q) and small-edge budget remain OPEN. No claim is made that maturity or no-resonance follows from the parity identity alone.

### Independent arithmetic certificate

`parity.py` computes capacity with a decreasing stack of unmatched deadlines. At each scanned deadline d, discard smaller unmatched entries (closed by a larger barrier); if d is atop the stack, pair the two equal deadlines and pop it, otherwise push d. For each component this is just greedy pairing of its occurrences; a larger deadline closes its component. Thus this computes P in linear time. `slow_capacity` independently implements the filtered-list definition. `insertion` computes the left and right counts by scanning weak record maxima outward from the insertion point. These operations use integers only. Exhaustively verified all lists of lengths 0..8 on four ordered deadline values: 87,381 lists, 3,029,220 insertion identities, 87,380 minimum-deadline removal identities. These finite checks supplement the unrestricted analytic proof.

## 2. Exact identity-tracked orbit audit through 10^35

`deadline_audit.py` uses the unchanged literal reference evaluator plus an independent signed-word transition that attaches a positive label to the second red of every protected cut. A surviving value emits a singleton count-value pair carrying that label, and its label and deadline must persist at the same relative order in the next state. At expiry the remaining value is 1; the two ones fuse to G2 and the label becomes negative, marking its unique parent. The next flip consumes it. Every tag-bearing reproduction/fusion has its permitted form asserted, each literal result is compared with the original reference evaluator, and every new protected cut gets a fresh positive identity. All cut face maturities are checked at each inspected state. At a macrostep use the original CP34 guarded full trace and the actual physical tail slices, retaining all internal labels. Only deeper-tail blocks are counted during the external step. The inherited exact countdown formula advances regular states up to the next expiry or boundary event; no identity changes during a jump, and face maturities cannot decrease. The first 100 jumps additionally have up to five literal prefix steps independently checked. All arithmetic is arbitrary-precision integer arithmetic. This audit is conditional on CP34's bulk and boundary schedule and the inherited CP35 countdown theorem; it is not a literal full-word replay of 10^35 transitions.

At each snapshot the ordered surviving labels and all absolute deadlines are verified. Compute Q_e on expiry, remove expired labels, then insert new labels in spatial order, independently computing odd births and odd splits and checking capacity from scratch and the cumulative ledger. The E2 and Es diagnostic uses exact parent marks and the inherited autonomous raw-birth evaluator. Initial cuts=47 and P(8687)=0. The completed audit `parity35.log` / `deadline_audit_result.json` gives:

- Exact final generation 10^35, extending the RG37–38 horizon by ten orders of magnitude.
- 10,985 countdown jumps; 33,786 literal comparison transitions; 496 additional literal jump-prefix checks; 44,772 inspected states (initial included).
- 10,901 new cut captures; 149 external imports; 176 terminal resets; 10,751 bounded flipped blocks; maximum live cuts 111; maximum tail length 425.
- 7,227,160 internal protected-face checks; minimum observed maturity 1460; zero immature faces/captures.
- E2=Es=0; one equal-deadline birth, also visible; maximum live multiplicity 2.
- A=1, S=1, Q=0, P_final=0, max P=1. No failed assertions.

The sole observed tie illustrates the new theorem: at generation 57,712 a cut with absolute deadline 94,355 was captured while another such deadline was already live and visible. A=1, P=1. At generation 61,696 a cut of deadline 101,845 was captured between them, splitting their component into two singletons. S=1, P=0. The new barrier survives the tied expiry date 94,355 and Q receives no charge. This identifies the precise cancellation missed by simply counting visible births. The full ordered deadline snapshot and shielding event appear in `deadline_audit_result.json`. The finite run does not establish that all future ties are shielded or that no future immature captures occur.

## 3. Mixed tied/distinct triple-overlap theorem (new exact affine certificate)

A bounded regular core has four colonies of width 1 or 2 and three initial protected cuts. Normalization requires unequal within-double magnitudes. All initial greens >=14. Both exterior guards have B>=11 and green exterior faces. The three internal deadline offsets are any permutation of (0,0,h) or (0,h,h), 1<=h<=4. All magnitude variables are unbounded above.

Then by generation 9 there is a settled regular return, with all initial expiries completed and no additional expiry in the window; all internal protected faces are mature throughout, all newborn cuts at the return B>=7, maximum core length 18. At most one conservative E2 candidate and no Es candidate occur. At return Delta H<=candidate_E2<=1 and Delta(H+C)<=1. By the inherited CP36 ordinary local ledger, since actual E2 is bounded by the conservative candidate and Es=0, and promises have settled, Delta Y=Delta H<=actual E2<=1. At regular states Z=H+C, so Delta Z<=1. A genuine two-ended event must consume the original equal-deadline parent pair, since no new cut expires during the window. This does NOT assert nonpositive Delta Z for all mixed windows, even when E2=0; some leaves have Delta Z=1 without a candidate E2. The more useful control is the Y ledger.

Proof: `mixed.py` reuses the CP39/40 exact affine engine and CP40's protected-face and promise-time checks, setting BASE=14, eight independent nonnegative variables, and requiring initial normalization. The 16 width patterns, 4 values of h, 6 distinct spatial patterns give 384 families. All unresolved affine equalities in red grouping and signed fusion branch both ways; infeasible possibilities may be included, but no valid integer input is omitted. Every retained red remainder has strictly positive affine lower bound or is identically zero and removed, all coefficients remain nonnegative, the exterior green lower bound is 14, variable-bearing entries remain >=7, and the internal expiry count matches the initial multiplicities at each inspected state. The guards are protected for the entire 9-step horizon, since B>=11. Interior promise detection conservatively treats every G2 within a flipped block as a potential mark. Every unfed bounded block is inspected for CP36 E2 and CP37 Es necessary conditions, treating all G2s as potential marks; not all such G2s actually are marks. Candidate E2<=1 and candidate Es=0 in every leaf. All conservative promises settle by return, every return B>=7, and all recorded profiles have dZ<=1. In particular, actual Delta Y<=actual E2 follows via the inherited CP36 ledger, not by identifying every G2 as an expiry mark. No terminal or interface contribution occurs in this isolated guarded core.

The exact computation covers 3,658 nodes, 633 leaves, 2,178 fusion passes, 12,598 maturity checks, 1,623 block checks, 98 conservative E2 candidates across leaves and zero Es candidates. `replay_mixed.py` independently constructs integer witnesses for all 633 leaves and replays every trace, with 1,220 assignments (594 with magnitudes exceeding 10^90), 7,972 literal transitions; no infeasible leaves or failed assertions. Full traces and witnesses are included. This is a genuine reduction from RG40's uniform 25 threshold for the distinct-triple class, but it is a separate mixed class, not a reduction of the distinct-triple theorem's hypotheses. The test at BASE=13 hit the conservative variable-magnitude >=7 assertion (`mixed13.log`); this is not a counterexample to the desired local result at 13 or proof that 14 is optimal. The analytic parity ledger does not require any of these local threshold hypotheses.

## 4. Remaining attack

The most direct remaining resonance target is now to bound the cumulative unshielded odd-pair capacity A-S (or the smaller due capacity Q). The exact arithmetic of the protected deadline births, particularly old-new and cross-family adjacencies, must be controlled on the actual R1 orbit. RG40's neutral-triple counterexample remains valid; no universal claim that all newborn ties are self-financing or shielded is made. Try to derive an ancestor/interlacing inequality ensuring that new equal-deadline components either consume a logarithmically bounded boundary import or are split by a larger deadline before expiry. For Es, CP38's immature short-cut captures and nonadjacent witnesses remain the target. Four-or-more overlaps, small-magnitude cascades and boundary exceptions remain uncovered by the local mixed theorem. The global capacity theorem itself handles arbitrary widths and does not require proving a complete local cover. Inherited global proofs still require independent scrutiny before claiming the full asymptotic.

## 5. Reproduce

Python 3 standard library, assertions enabled, from this directory:

    python parity.py
    python mixed.py
    python replay_mixed.py
    python deadline_audit.py 100000000000000000000000000000000000

The last command uses the 10^35 horizon and rewrites deadline_audit_result.json; the full completed log is parity35.log. `deadline_audit_v1.py` and `deadline35.log`/`deadline35_result.json` preserve the earlier completed identity-only run, prior to adding the parity ledger. `mixed13.log` records the rejected weaker certificate threshold. The prior RG40 working handoff and optional historical archives are preserved separately. No unrelated research is included or modified.
