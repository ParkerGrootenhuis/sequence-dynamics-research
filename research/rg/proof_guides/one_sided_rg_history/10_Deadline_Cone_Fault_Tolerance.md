# One-sided RG: interlaced deadline cones and fault-tolerant upstream protection

Continuation of `One_Sided_RG_Spatial_Charge_Handoff.zip`, preserved unchanged. The target is still the R1 asymptotic `N(t) = 4 sqrt(t/3) + O(log t)`. No new full-seed or reduced-map levels have been generated. This update establishes an all-phase, arbitrary-width timing certificate for a consistently labeled protected lattice, and a robustness theorem allowing arbitrarily many isolated double-double events at a frontier site. It does NOT prove that the R1 trajectory always satisfies the boundary and admission hypotheses, the global normal form, or the unconditional growth constant 1.

## 1. Absolute-time interlacing cone

Use the prior spatial-position notation. Write `D_m(k)` for the absolute deadline at site m, phase k, and `J_m` for its conserved charge. For consistently labeled protected leftward swaps, the preceding theorem gives

    D_m(k+1) = D_m(k) + J_m + D_(m-1)(k-1) + 2.

Set

    A_m(k) = D_(m-1)(k) - D_m(k),
    B_m(k) = D_m(k) - D_(m-1)(k-1),
    Delta_m = J_m - J_(m-1).

Subtraction yields the exact recurrences

    A_m(k+1) - A_m(k) = A_(m-1)(k-1) - Delta_m,
    B_m(k+1) - B_m(k) = B_(m-1)(k-1) + Delta_m.

Here the predecessor's own recurrence uses constant `J_(m-1)` and its predecessor. The base input m=1 is explicit below.

**Cone theorem.** Suppose the predecessor margins are at least 3 and both increase by at least 1 each phase from phase s onward. At some phase z>=s+1 of the newly seeded site m, assume

    A_m(z) >= 5, B_m(z) >= 3,
    A_(m-1)(z-1) - Delta_m >= 1,
    B_(m-1)(z-1) + Delta_m >= 1.

Then both A_m and B_m increase by at least 1 for all phases k>=z. In fact their increments increase by at least 1 per phase, because their increments are predecessor margins plus a constant. In particular

    A_m(z+h) >= 5 + h(h+1)/2, B_m(z+h) >= 3 + h(h+1)/2, h>=0.

Proof: substitute the four initial inequalities into the recurrences; use monotonicity of predecessor margins, and sum the increasing lower bounds on the increments. This argument is inductive in spatial position and phase, with no upper bound on the number of admitted sites, and no small-perturbation hypothesis. All times are exact integers. The formal deadline sequences strictly increase, since `D_m(k+1)-D_m(k)=A_m(k)+B_m(k+1)`.

For the explicit interface, take `D_0(k)=T_k=D_k(k+10)` (nominal profiles), `D_1(k)=D_k(k+8)+2k+1`, and `J_1=J0_1+2`. As in the previous handoffs, `q_k=32 F_(k+3)`, `Q_j(y)=D_j(j+y)+R_j(j+y)+1`, `S_j=Q_j(8)-q_(j+1)`. Then

    A_1(k)=q_(k+1)+9-2k,
    B_1(k)=S_(k-1)+2k-9, k>=1,
    S_(j+2)=S_(j+1)+S_j+q_j, (S_0,S_1)=(346,526).

These are algebraic consequences of the translated profile recurrences in the inherited uniform perturbation theorem. Both margins are >=5 at k=1 and increase by >=1 at each later phase (the A increment is q_k-2; S is positive and strictly increasing by its recurrence). This supplies the all-phase induction base. The Python grid checks are additional implementation checks, not the justification of the infinite theorem.

### Why interlacing ensures all internal swap guards

At a scheduled event t=D_m(k), in a coherent leftward-swap history the current double at site m was formed by the left-neighbor event s=D_(m-1)(k-1), and the right singleton was formed at D_(m+1)(k). Its two green magnitudes are

    a = t-s-1 = B_m(k)-1,
    b = J_m+s+1.

Subtracting using the recurrence gives

    b-a = A_m(k)+B_m(k+1)-B_m(k) >= 5.

Thus a>=2, b>a. The right singleton is positive and >=2 because it was formed at a previous legal swap (birth magnitude >=6) and has grown since. The two required neighboring deadlines are D_(m-1)(k) and D_(m+1)(k+1). They exceed t by A_m(k) and B_(m+1)(k+1) respectively. Both are >=3, sufficient for the literal three-generation leftward swap, provided the regular guards are present and the exterior endpoints keep feeding normally. The adjacent predecessor and successor events cannot overlap this event: the four neighboring times interlace with margins at least three. In a consistently initialized fixed-position interval, a chronological induction realizes its internal schedule if its boundary inputs/guards follow the designated histories. Before the event m, the previous event m-1 has changed site m from singleton to double, and the right site has changed from double to singleton. The interlacing ensures neither is changed again by an adjacent event before the scheduled one. Nonadjacent overlapping swaps have disjoint central words; if separated by just one protected gap, both of their boundary-facing greens feed from their respective ends of that gap at every step of the literal trace. Hence the shared gap countdown is unchanged and the local maps compose. No accidental magnitude equality invalidates the interior map with a,b>=2, a!=b, c>=2. This establishes a sufficient schedule-gluing theorem, not a global proof that every future site is admitted or that its boundary inputs are correct. In particular, a site beyond the certified interval may not yet have supplied its required singleton.

## 2. Formal cones for 121 reconstructed seeds, and a negative result

`verify_schedule.py` reconstructs the absolute schedules from `phase_seeds.csv` and the formal recurrence, and finds the first eligible cone phase z using only exact integer inequalities. From m=2..122 there are 121 such formal certificates. 111 pass at their selected seed phase; 10 need 1..4 more formal phases, including two sites whose formal bases are beyond the observed range. Min A,B,incrementA,incrementB at these bases are respectively 1454,222,586,766. An additional 22799 finite site-phase checks verify the recurrence identities, magnitude inequalities and triangular margin. The proof of continuation beyond the finite grid is Section 1. The seeds are inherited retrospective fits; the formal extrapolations do not assert physical reachability.

A critical negative test: does observing the cone inequalities and the expected left intercept at a site identify its permanent stabilization? Given the retrospectively reconstructed predecessor history, test the observed candidates in order until finding one that matches every later saved entry, or exhausting its entries. For a singleton the intercept test is inapplicable. Among 312 passing candidates tested, 193 fail later (59 affected sites); 119 have no later mismatch in the available data. The cone is therefore NOT a sufficient recognizer of permanent constant-charge stabilization. Some observations at the terminal sites do not yet have observed cone bases. This is a retrospective diagnostic, not an online algorithm with known future predecessor charges. All 193 first failures happen within four entry advances. Their first changed charge is precisely +1, and their deadline is precisely one later than that predicted by the fixed-charge recurrence. This motivates the theorem below.

## 3. Exact double-double identity and unit fault

Use G_a for a positive-magnitude green, and bare positive integers for reds. Consider the protected isolated central input

    G_a G_b 1 2 G_c G_d

with a,b,c,d>=2, b>=3, c>=5, a!=b, c!=d. The two exterior reservoirs have magnitude >=7 and their other bounding greens feed normally through five generations. The trace is exactly

    G_(a+1) G_(b+1) G_2 G_(c+1) G_(d+1)
    G_(a+2) (b+1) 2 (c+1) G_(d+2)
    G_(a+4) 1 b 1 2 1 c G_(d+4)
    G_(a+6) 1 b G_3 2 G_3 (c-1) G_(d+6)
    G_(a+8) 1 (b-1) G_10 1 (c-3) G_(d+8).

The assumptions are sufficient for each branch of the literal rule: the first adjacent green magnitudes are distinct (b+1,c+1>=3); at step 3 surviving red b,2,c are unequal when adjacent; step 4 has two three-unit fusions; at step 5 central red 2 is consumed by both G3, c-1 by two greens, and the two G5 fuse to G10. Remaining red b-1 and c-3 are >=2. Both boundary-facing greens continue consuming the external guards. These are symbolic steps, not interpolation of sample outputs.

Compare the ordinary DS (double-singleton) swap at the same time t, with c>=2 and protected guards. At time t+3 it emits G_(a+4) 1 b on the left. At time t+5, if b>=4 and the gap stays protected, its left output is G_(a+8) 1 (b-2). Thus the DD event has the SAME left singleton magnitude as the ordinary swap after five generations, and a reservoir deadline precisely one generation later:

    D_DS' = t+b+1, D_DD' = t+b+2.

The spatial charge of the left site initially is `a+b-t`; after DD it is `a+b-t+1`. DS preserves it. DD inserts one more singleton site to the right of this left site (two original colonies become three), while the total number of greens decreases by one. Its new middle and right sites need not retain any prior labels; no invariance to the right is claimed.

### Robust left-interface lemma (arbitrary number of unit faults)

Fix a frontier site m with the preceding site's legal schedule and charge held fixed, and a formal constant-charge cone from phase z of m as above. Assume its actual state at phase z is coherently seeded, and that at every scheduled actual own event its double meets either a singleton (the protected DS map) or a double (the protected DD map just proved). The right guard and regular boundary-facing feeding must be protected; no other event may alter the frontier site or insert/delete positions to its left, except the scheduled predecessor DS swap. The predecessor schedule must be initially compatible, and its other guards protected. These are hypotheses on the dynamics, not conclusions of the cone.

Let f_k=0 for DS and 1 for DD at the frontier's actual phase k; define J^*(k) and D^*(k) as actual site charge/deadline. DD adds one to both the local charge and the deadline update, hence

    J^*(k+1) = J^*(k)+f_k,
    D^*(k+1) = D^*(k)+J^*(k)+D_(m-1)(k-1)+2+f_k.

The preceding site can swap with the new singleton using the ordinary DS map, independently of its magnitude c, as long as its timing and guards hold. It preserves the new charge at site m. Thus with equal initial formal/actual values, the exact excess deadline and charge at phase k=z+h satisfy

    C(k) = J^*(k)-J_m = sum_(r=z)^(k-1) f_r,
    E(k) = D^*(k)-D_m(k) = sum_(r=z)^(k-1) (k-r) f_r,
    0<=C<=h, 0<=E<=h(h+1)/2.

The cone theorem absorbs the worst delay for ANY binary fault sequence, not just sparse faults. Indeed `D_(m-1)(k)-D^*(k)=A_m(k)-E(k)>=5` and `D^*(k)-D_(m-1)(k-1)=B_m(k)+E(k)>=3`. A DD has completed before the preceding site is due. Its renewed guard at that preceding swap's right exceeds D_(m-1)(k) by `B_m(k+1)+E(k+1)>=3`. At the actual own event of site m the two magnitudes are a+E and b+C, using the same prior left-event time. The difference is `(b-a)+C-E >= A_m(k)-E(k)+1 >=6`, and a>=2, so the own double is still positive, distinct, with b sufficiently large for the DD map. The exterior right green magnitude conditions remain hypotheses. The singleton produced is >=6 at regular return, and persists by the regular countdown assumption. Therefore the preceding site's swap and all upstream outputs protected by its schedule are unchanged, regardless of the binary choices at m. Induct on k: perform the actual own map, verify that the predecessor can perform its scheduled DS swap, and then use the charge-preserving DS map to recover the correct double intercept at site m for the next phase. In particular this is stronger than requiring every downstream arrival to be a singleton. It does NOT cover an unexpected rightward swap or singleton-singleton event involving the frontier itself, a simultaneous adjacent expiry that breaks the protected local trace, arbitrary relabelings, or any exterior guard failure. It is not a proof that every actual future frontier event is DS/DD. A separate birth/admission theorem for successively moving this frontier is still needed.

## 4. Archived premature-admission histories fit the fault model

For each of the 193 premature candidates in Section 2, compare every successive saved observation at the same site to the variable-charge formula, given the reconstructed predecessor history. Across a phase span L>=0 with total charge change f, the recurrence requires 0<=f<=L and the extra deadline beyond the constant-current-charge update to equal a sum of f distinct weights from 1..L. The possible sums are exactly all integers between f(f+1)/2 and f(2L-f+1)/2 (choose the f increasing weights and move them one at a time from the minimal consecutive choice to the maximal choice). We test this arithmetic compatibility and the left intercept at every later double snapshot. In fact every nonzero interval has L=f=extra=1, so its fault placement is uniquely determined in phase coordinates. The first mismatch of each candidate has total +1 and extra +1 even if multiple phases have elapsed from candidate to mismatch.

All 193 histories pass, representing 7890 distinct later adjacent-snapshot intervals (histories overlap). 7765 have zero charge/deadline correction; 125 have the exact unit-fault signature. These are reduced-map snapshot intervals, NOT an independent census of physical DD events. A different local history could in principle have the same endpoint signature; only the actual event traces would settle that. Still, the negative results for constant-charge admission now have a precise alternative algebraic explanation. `fault_compatible_intervals.csv` records the exact data. No new trajectory levels are claimed.

## 5. Implications and remaining work

The previously proved uniform growing-train theorem required numerical admission bounds, early stabilization and protected sweeps. For timing and guard positivity of a coherently seeded chain, the cone offers an alternative without the explicit weighted small-error bounds. Moreover, it is not necessary for a frontier site to have acquired its FINAL charge before it can protect the preceding schedule; an arbitrary succession of isolated DD failures is tolerated. The new proof does not establish that such a seed is eventually available at every future site, that DD is the only type of fault, or that the boundary remains regular and guarded. We have not proved the geometric right clock or protected left injection apply indefinitely. The existing conditional suffix-count and population identities are unchanged. The exact asymptotic coefficient and the unconditional growth polynomial x-1 remain open. Further work should instrument the reduced suffix event histories (not just entries) to identify the physical origins of the 125 unit signatures; prove an invariant excluding adjacent timer collisions and other faults at the moving frontier; and prove that new sites satisfy a cone base and preserve upstream input compatibility. The all-time global startup/glue and excursion bound must then be established.

## Reproduction and checks

Python 3, standard library. Run `python verify_schedule.py` and `python verify_fault_tolerance.py` from this directory. Inputs are inherited `phase_seeds.csv`, `entries_3_201.jsonl`, `entries_202_260.jsonl`, profile/reference implementations and the 16 recorded DD island words extracted unchanged from the earlier local-event archive. The local literal tests cover 860 small DD cases, 1000 large parameter traces, all 16 archived DD islands and 1000 two-event upstream-repair experiments with concrete protected guards. The arithmetic script additionally checks 1000 binary fault strings. The first draft of a two-event test used wrong output offsets for the prefix/guard; the output showed the predicted one-unit difference at the correct index. This bookkeeping assertion was corrected and all checks rerun. The first draft of the timing test used an unnecessarily late base phase 4 at m=1; the exact base identities justify phase 1, which is used in the final checks. There is no claim of exhaustive physical trajectory verification beyond the inherited levels. All previous research is preserved unchanged in the nested archive.
