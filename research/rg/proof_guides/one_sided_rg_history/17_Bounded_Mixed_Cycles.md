# One-sided RG: bounded mixed recovery cycles

Continuation of the Mixed Reset Continuation. Target N(t)=4 sqrt(t/3)+O(log t) is open. No new trajectory levels. All dynamic theorems assume the inherited separated protected event grammar, coherent labeling, parent schedule, and fixed-site asymptotics. Late means sufficiently late at a fixed admitted parent, after any finite admission buffer. Neither arbitrary regular words nor the original seed are asserted to satisfy the grammar forever.

## 1. Positive-Y single-expiry lemma

At a DS seed t,a,b,c,L,B define delta=c+B+1-a-b, A=b+1-B, Y=a+1+delta. Parent next expiry u=t+b+1; child first expiry r=t+B. If child expires safely before parent, its magnitudes are B-1,c+B+2. With unit fault e, renewed child deadline v=t+c+2B+3+e. Thus v-u=B+Y+e. For Y>=2,B>=3, the child is singleton until u, with guard at least five. The next parent event is DS. Exactly one child event intervenes, delta'=delta+e, Y'=Y+a'-a+e. After the parent's finite buffer, a'-a>=1 by its expanding B margin. Thus Y is then increasing and persists. During a parent's finite nonmonotone buffer the identity still holds but growth is not guaranteed; the extra sufficient condition Y+a_h-a_0>=2 throughout the buffer ensures persistence (or use the certified lower bound on a_h).

The only alternatives in such a DS run are DS with exactly one child expiry, a missed reset if B>b+1, admission, or failure of the required separation. Exact scalar equations at a DS->DS bridge: B'=B+Y+e=c+2B+2-b+e, A'=A+L-2-delta-e, delta'=delta+e. In particular, if A+L-2-delta<0 then any separated next DS seed must be a missed-expiry seed. No multiple-renewal approximation is used.

## 2. Exact short-window DD escape bounds

At DD t,a,b with right double c,h and guard R, v=t+c, u=t+b+2, d=u-v. Under 0<d<M=c+h+R-2, a renewed-child DS exit requires SS followed by a double expiry at V strictly inside (v,u). Set w=V-v, and K=J_R+v+1 for the right singleton charge J_R at v. The right group's initial charge and deadline are j0=h+R-t-3, r0=t+R-2. The charge/time ledger gives K>=M and K<=h+c+V-t. At the child's second event its second green is K. If its unit fault is f, its renewed deadline is V+K+1+f. At the next parent DS the exact magnitudes, lifetime and charge difference give

    c_exit=2b+4-w,
    B_exit=w+K+1+f-d,
    delta_exit=c-a-b+K+1+f,
    Y_exit=c-a-L+5+K+f.

Since 1<=w<=d-1 and V<=u-1,

    M-d+2 <= B_exit <= h+c+b+2,
    delta_exit>=2c+h+R-a-b-1,
    Y_exit>=2c-a-L+h+R+3,
    A_exit<=a+L-h-R+2d-1.

These are valid even with multiple protected right-group renewals before v. The bound K<=h+c+V-t follows from J_R-j0<=V-r0; no bound on the number of renewals is assumed.

## 3. Late recurrent reset cycles have at most two DS events

Suppose an infinite nonadmitting protected history at a fixed admitted parent exists. The previous theorem shows infinitely many missed resets and, sufficiently late, inter-reset words DD^r DS^s with r=1 or 2, s>=1. We strengthen to s<=2. Throughout use b/a->phi, b_next/b->phi, L=o(b), and bounded phase shifts. All comparisons are asymptotic inequalities along candidate cycles, not estimates uniform in site. At a missed reset start denote the DS input by t,a0,b0,c0,L0,B0. B0>b0+1. The first DD has a1=b0-L0+2,b1=a0+b0+L0-1,c1=b0,h1=c0+b0+3,R1=B0-b0+1,d1=a0+L0+1. The next DD (if any) has b2=a0+2b0+L1+1, d2=L1-L0-Sigma1. A late nonadmitting DD2 escape has 0<d2=O(L0) and c2=b2+2-d2. M>d at both possible escape points, by the previous theorem. Both exits have Y_exit>=2 eventually: the lower bound in section 2 and c1=b0~a1, c2~b2, L=o(b) prove this. Hence every DS bridge in each such run is a single-expiry bridge. Every sufficiently late reset seed also satisfies c0>=b_previous+3: after a separated DS->DS bridge c0=2b_previous-B_previous-1>=b_previous+3 (A_previous>=5); after DD->DS, c0=2b_previous+4-w>=b_previous+5 since d<=b_previous. The late inter-reset DS runs start at the short-window exits, so the preceding argument can be used on all but the initial reset. It also gives c0<=2b_previous+4, from the earlier magnitude ledger. Therefore liminf c0/b0>=1/phi and limsup c0/b0<=2/phi.

Case r=1. The section 2 floor is M1=b0+c0+B0+2, so delta_exit>=c0+B0-a0+2. Also A_exit<=2a0+b0+L0+L1-c0-B0-1<=2a0+L0+L1-c0-3. Thus liminf delta_exit/b0>=1, limsup A_exit/b0<=1/phi. The exit parent guard is L2=o(b0). Consequently A_exit+L2-2-delta_exit<0 at sufficiently late phases. If the exit DS itself misses, s=1; otherwise the next DS must miss, so s=2 (collisions excluded).

Case r=2. First child expiry after DD1 must be exactly one SS or SD because M1>d1 and the next parent is DD. The second green of the double presented at DD2 is h2=d1 for SD (born G4 at v1+4, then ordinary countdown); for SS it is g_right+d1+2>=d1. Hence h2>=d1 and liminf h2/b2>=phi^(-3). The general bounds above, d2=o(b2), a2/b2->1/phi, imply

    liminf delta_exit/b2 >= 1-1/phi+phi^(-3)=1/phi,
    limsup A_exit/b2 <= 1/phi-phi^(-3)=1/phi^2.

Again L3=o(b2), hence A_exit+L3-2-delta_exit<0. The DS segment has length at most two. All asymptotic gaps are strict. Thus the only possible sufficiently late unsuccessful inter-reset words (starting at the first missed DD and stopping before the next missed DD) are DD DS, DD DS DS, DD DD DS, DD DD DS DS. This conditional finite-word reduction strengthens the previous O_m(log k) bound. It does not exclude infinite concatenations of these four words.

## 4. Reservoir bounds and required right activity

If a missed reset follows a nonmissed DS->DS bridge, then B_new=c+2B+2-b+e<=c+b-5 (A>=5). Since c<=2 b_previous+4, limsup B_new/b_new<=(1+2/phi)/phi=3-phi<2. If it immediately follows a one-DD escape, B_exit<=h1+c1+b1+2 yields limsup B_exit/b_exit<=3/phi<2. If it immediately follows a two-DD escape whose first child event was SD, h2=d1, c2=b2+o(b2) give limsup B_exit/b_exit<=(2+phi^(-3))/phi=3-phi<2. Here b_exit in denominators denotes the second green of the parent at the DS exit, not B_exit.

Thus, in all these cases, eventually b+1<B<2b+1 at the missed DS. For that reset the right group's initial deadline is r0=t+B, and the newborn first expiry v=t+2b+1. Necessarily r0<v; a right-group event must occur before the newborn expiry. This is true even when the first DD continues to DD2, not merely if it exits immediately. The uncovered case of an immediate two-DD escape preceded by SS has no comparable upper bound from the current ledger (h2 can be large). The fact that right events must occur in the other cases is not itself a contradiction. There is no proof of a global bound on their availability.

## 5. Verification and correction

Run `python verify_single_expiry.py` on the included inherited raw census and bridge CSVs. Of 14,339 DS bridges, 14,329 meet Y>=2 and B>=3. Exactly 14,318 have one child expiry then DS; 11 miss. Ten are outside the test hypotheses. All exact identities pass. One bridge (parent 103, events 11180->11307) has a'<a during the parent's one-phase buffer: Y remains positive but decreases. This corrects an initial overly strong monotonicity assertion; only the post-buffer expanding cone guarantees a'>a. All six archived short-window DD-to-DS exits satisfy the new exact bounds and positive Y. All eleven archived missed resets obey B<2b+1 and have the required right-group event (8 SS, 3 SD). In the eleven complete missed-reset three-DD chains, first child events are 7 SS, 4 SD; h2>=d1 holds in all eleven, with equality in the four SD cases. The archived chains admit rather than recur, so the new late recurrent-cycle theorem is a mathematical implication, not an observed repeated-cycle test. No new reduced-map levels or full-seed simulations.

Next target: exclude concatenations of the four finite inter-reset words by a genuinely right-suffix invariant. In particular, constrain the SS-inherited second magnitude in the immediate two-DD escape and the necessary right renewal costs in the other cases. Also still open: collision/guard closure, startup/global gluing, unconditional frontier advancement, and the global asymptotic. The new result does not establish the growth constant.
