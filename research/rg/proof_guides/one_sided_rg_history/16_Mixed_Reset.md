# One-sided RG: mixed recovery and missed-expiry resets

Continuation of `One_Sided_RG_Quantitative_Recovery.zip`. Target N(t)=4 sqrt(t/3)+O(log t) remains open. This note proves a joint charge monotonicity theorem and a right-neighbor restriction on mixed-cycle escape. All physical claims retain the protected, separated event grammar, coherent labels, and parent schedule hypotheses. No new trajectory levels were computed. In particular, fixed-site asymptotics are conditional and not uniform in site.

## 1. A joint charge difference across all event types

At a double event of an admitted parent, time t, parent magnitudes a,b, right first green c, define q as the renewed parent charge, j as the charge of its new child state, and Delta=j-q. For DS write B=R-2 for the child's double deadline offset. The exact values at the regular return are

| parent event | q | j | Delta |
|---|---|---|---|
| DS | a+b-t | c+B-t+1 | c+B+1-a-b |
| DD | a+b-t+1 | c-t+1 | c-a-b |
| D+ | a+b-t+1 | c-t+4 | c-a-b+3 |
| D- | a+b-t | c-t+3 | c-a-b+3 |

Parent D+ and D- are birth cases. After an interior child is present, DS/DD preserve its existence under the protected grammar: the child retains a right reservoir, and its rightward events cannot consume the protected preceding gap. We consider DS/DD thereafter. Let Sigma be the nonnegative completed-renewal gain of the previous ledger, and e the first child double-expiry fault for a DS start. At consecutive parent events the exact difference changes are:

* DS->DS: e+Sigma.
* DS->DD after the child actually expired: e+Sigma+1.
* DD (or terminal birth)->DS: Sigma.
* DD (or terminal birth)->DD: Sigma+1.
* DS->DD with no child expiry: Delta_new=-a-b-1, so change=-c-B-2.

The first two use conservation of the charge of the double created by the parent DS through its first own double event. For the next DD in a nonmissed bridge, the child double (now created by its own singleton event) has first green j_current+u+1 at time u. The DD birth charge is j_current+2, while the parent gains one. If there has been no child expiry, the first green instead equals b and u=t+b+1, so the new child charge is -t; subtract q+1=a+b-t+1. All claims use the exact inherited trace and ledger, not a guessed phase assignment.

Thus the *only* downward jump of this joint charge difference is a missed child expiry. Between such resets Delta is nondecreasing, even through arbitrary completed child renewals and DS/DD switches. This is a piecewise monotone quantity, not a globally monotone potential.

## 2. Infinite mixed recovery requires infinitely many missed resets

At DS, if the next parent event is DD after an actual child expiry, the previous theorem gives kappa=c+B+3+e+Sigma. Hence the first DD deficit is

    d1=a+L+1-kappa <= L-b-Delta-1.

If b+Delta>=L+2 this implies d1<=-3. The earlier DD reserve bound then certifies the newborn under its physical hypotheses. In a reset-free infinite tail Delta is bounded below, while the fixed-site admitted parent has b-L tending to infinity. Thus every sufficiently late DS->DD switch on such a tail gives admission. If the tail contains finitely many switches, it is eventually pure DS or pure DD, already excluded by the pure-run theorems (DS requires A>=5,B>=3; these margins are assumed on the nonmissed separated bridges). This proves: at a fixed admitted site with the inherited separation, asymptotic, and cone hypotheses, infinite nonadmission implies infinitely many missed-expiry resets. It does not exclude those resets.

## 3. Late inter-reset words have a restricted form

Consider a missed reset from DS at phase 0 (t,a,b,L) to DD at phase 1. With guards L1,L2 at subsequent phases, the exact parent recurrences imply

    Delta1=-a-b-1,
    a1=b-L+2, b1=a+b+L-1,
    b2=a1+b1+L1=a+2b+L1+1,
    b2-L2+Delta1=b+L1-L2.

At a sufficiently late phase of a fixed admitted site the last expression is >=2, by L2-L1=o(b). Also b_k-L_k is eventually increasing by the fixed-site asymptotics. Until another missed reset Delta>=Delta1. Therefore every subsequent nonmissed DS->DD switch admits. The first DD run itself cannot continue to a third DD without admission, because d3=L2-L1-b-3-Sigma1-Sigma2<=-3 for late phases (notation for the two subsequent guards as in the previous continuation). A late nonadmitting interval between consecutive missed resets must therefore consist of one or two DD events followed by a positive number of DS events, ending immediately before the next missed DD. The final DS in that block must have B>b+1 (and all nonmissed DS-to-DS bridges retain the assumed margins). The prior conditional DS run bound is O_m(log k) at fixed site. This leaves an explicit class of reset cycles rather than arbitrary mixed words. A collision or broken guard remains outside the theorem.

## 4. The right-neighbor ledger and a restricted escape theorem

At interior DD at t with right double G_c G_h and its right guard R, the newborn child is G_10 at t+5, with deadline v=t+c. The next right group is G_(h+8), with deadline r0=t+R-2 and singleton charge j0=h+R-t-3. Until the first child event at v, that right group is free to renew under its own protected ledger, with charge J=j0+Sigma_R>=j0. At v the right group remains interior (it has a following reservoir); its first green, if double, is J+v+1. Define the floor

    M=j0+v+1=c+h+R-2.

Write u=t+b+2 and d=u-v for the parent deadline and newborn deficit. Suppose 0<d<M, and the first child expiry at v and later events are protected. Then:

* If the right group at v is double, the child executes SD, with its next double deadline v+(J+v+1)>=v+M>u (SD trace: 4 steps, renewed red h_input-2, hence expiry v+h_input). No further child event before u; the parent returns DD.
* If the right group is singleton with deadline V, the child executes SS and inherits V. If V>u it remains double at u. If v<V<u, it expires at V with second green J+v+1>=M: from singleton magnitude J+2v-V-1 at v, the SS trace adds five and subsequent double countdown adds V-v-3. Its renewed singleton deadline is V+J+v+2+f>u. Thus it cannot expire a third time before the parent's event.

Therefore a DS exit involving renewed child in this regime requires exactly two child events, SS and a double expiry, and a right singleton with a deadline strictly in (v,u). This result allows arbitrary completed right-group renewals before v; it is stronger than merely observing that some event must interrupt the DD chain. Boundary collisions are excluded rather than resolved. The initial child cannot perform terminal S- because the right group after the interior DD has a following reservoir which survives (or is renewed) under the protected grammar.

At the first missed DD reset, c=b_previous and d=a_previous+L_previous+1, so c>d eventually. At the second DD reset, d=L1-L-Sigma1=O(L) if positive, while c=b1+2-d grows on the b scale. Hence M>d at both possible escape points for sufficiently late phases. In particular the second-DD escape requires two adjacent events within a window of width at most L1-L=o(b1). To exclude infinite mixed cycles one must now control these right-side singleton deadlines (or handle collisions). This is not yet a proof that the window is never occupied.

## 5. Exact DS exit magnitude and an immediate-cycle restriction

A useful cancellation in the charge/time ledger: if a newborn with initial charge j and deadline v is singleton at its parent's next expiry u, then its magnitude is

    g=J+2u-V-1=j+2u-v-1-W,

independent of its remaining lifetime B=V-u. Therefore after a parent DS-to-DS bridge the right singleton magnitude is 2b-B-1-W. After a DD/D+/D- birth-to-DS bridge, with birth offsets alpha,beta and parent fault f, it is 2(b+1+f)+alpha-beta-1-W. In particular the magnitude at every sufficiently late DS is <=2 previous parent second magnitude+O(1); unlike B it has a parent-controlled upper bound.

Apply this to an immediate DS->missed DD->DS block, starting at t with magnitudes a,b,c and B>b+1. Set u0=t+b+1, w=t+a+2b+L+2, v=t+2b+1. At DD the right second magnitude is c+b+3, its guard is B-b+1. The initial right singleton charge and deadline are j0=c+B-t-b and r0=t+B. In the escape theorem, the right singleton at v has charge J=j0+V-r0-W_R, with v<V<w. The child SS inherits V, expires there, and its next deadline is V+J+v+2+f_child. Thus the next DS seed's child lifetime is exactly

    Bnew=2V-w+c+b-t+3+f_child-W_R
        <= a+3b+L+c+6.

Its parent second magnitude is b2=a+2b+1+L1. Therefore Bnew<2b2+1 whenever a+b-c+2L1-L-3>0. The latter is eventually true at a fixed admitted site: b/a->phi, previous b/b->1/phi, and c<=2 previous b+O(1), so (a+b-c)/b has liminf >=1-1/phi>0; L,L1=o(b). If the next DS immediately misses again (Bnew>b2+1), its inherited right-group deadline is earlier than the newborn's first expiry, since Bnew<2b2+1. A further immediate one-DD escape must thus involve a *renewed* right singleton at that first child expiry (an S- or completed singleton/double renewal), not a quiet inherited right group. This is a restriction on consecutive minimal mixed cycles, not a bound on all mixed cycles. The archive contains no consecutive missed resets at one admitted parent, so this specific return bound has no observed full-cycle instance; it is an algebraic consequence of the conditional local trace equations.

## 6. Verification and remaining gap

`verify_mixed_resets.py` uses the inherited physical census, previously checked multiple-renewal/DS bridge ledgers and the same admitted-parent seed filter. It checks 14,481 consecutive parent bridges: 14,327 DS->DS, 12 DS->DD (11 missed, one nonmissed), 142 DD or terminal birth bridges. All 14,470 nonmissed differences are nonnegative, all 11 missed reset formulas match exactly, the one nonmissed DS->DD satisfies the automatic certificate, and 14,394 DS exit magnitudes match (14,327+67). Eleven distinct admitted parents each have one recorded missed reset; none has two. This is finite evidence only.

`verify_right_exit.py` independently reconstructs the right-neighbor ledger on all 68 DD birth bridges with at least one intervening child expiry from the previously checked census. All 68 have M>d. 32 right groups are double, 36 singleton at the child's first expiry; 65 have at least one own intervening event. All six DS exits in this set have exactly two child events with inherited V strictly inside (v,u); the 32 SD cases all continue DD. No discrepancies. The other 30 SS cases continue DD. The census is exact only for the archived reduced-map trajectory, not independent full-seed verification at later levels.

Next: a right-suffix invariant excluding recurrent occupation of the escape windows, including repeated renewed right singletons; collision and exceptional trace closure; global guard/injection/sweep proof; quantitative population control uniform in site. Neither unconditional frontier advancement nor N(t)=4 sqrt(t/3)+O(log t) is established. No new reduced-map levels simulated.

Reproduce in rg_work with `python verify_mixed_resets.py` and `python verify_right_exit.py`, using the inherited input CSVs. The preceding continuation is preserved unchanged in the archive.
