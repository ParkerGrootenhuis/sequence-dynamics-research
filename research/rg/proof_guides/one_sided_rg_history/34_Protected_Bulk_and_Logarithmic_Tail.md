# One-sided RG — checkpoint 34: birth-indexed protected bulk and logarithmic-tail reduction

Target: N(t)=4 sqrt(t/3)+O(log t) for the original seed R1 and normalized one_neighbor rule. The results below are mathematical deductions from checkpoints 25, 26, 29, 31, 32 and 33. The inherited proof dependencies have not been independently peer-reviewed or machine-checked. The new result proves the conjectured lower bound within that proof framework, and reduces the upper bound to a fixed right tail. The upper bound remains open. No new record-length physical trajectory is claimed; the 1M literal audit is within the earlier 50M record.

## 1. Exact birth labels and the first two deadlines

Use the moving prefix P(a) of checkpoint 32, at t(a)=3a^2/4+11a/2+3, a even and >=100. At the end of the preceding cycle, at t(a) for a>=102, its old prefix has exactly four additional tokens after the new P(a). The affine certificate `moving_prefix.py` of checkpoint 32 gives those tokens as

    G_(3a+89), G_(22a-63), 1, 10a-262.

This follows by writing the certificate's parameter n=(a-102)/2: the extra magnitudes are 395+6n,2181+44n,758+20n. Call the exported site a. Spatial order is decreasing a from left to right; its left site a+2 will be exported at t(a+2). The right cut of site a is protected on export, and its first expiry date (state containing 1,2, not the transition out of that state) is

    D_a(1)=t(a)+10a-264.

The left cut, initially the prefix's last cut with B=13a-228, has deadline

    t(a)+13a-230 = D_(a+2)(1).

By the moving-prefix theorem it is the right cut of the next exported site after migration. Also D_a(1)>t(a+2), since the difference is 7a-278>0. Thus the left site has already been exported before site a's first event. The first double grows by one per member per generation while its cuts are protected. Its two magnitudes at D_a(1) are x=13a-175 and y=32a-327, both >=3 and with y-x=19a-152>0.

Define the spatial charge I_a as the sum of the two green magnitudes minus 2t plus the following absolute cut deadline in double mode, and as the singleton magnitude minus 2t plus that deadline plus 1 in singleton mode. The initial charge is

    I_a=35a-238-t(a).

A normal DS event preserves both participating sites' charges and advances the left site's own deadline from u to u+y+1. At phase 1 this gives D_a(2)=t(a)+42a-590.

## 2. Formal all-phase birth-indexed schedule

Define for every even a>=102 and k>=2

    D_a(k+1)=D_a(k)+I_a+D_(a+2)(k-1)+2.

Indeed, if the preceding left event was at s=D_(a+2)(k-1), a double created by that event has first magnitude u-s-1 and second magnitude I_a+s+1 at its own expiry u. This uses the exact local trace below and constant charge. Consequently the renewed deadline is u+I_a+s+2.

Write D_a(k)=t(a)+p_k a+q_k. Substitution gives

    (p_1,p_2)=(10,42), (q_1,q_2)=(-264,-590),
    p_(k+1)=p_k+p_(k-1)+38,
    q_(k+1)=q_k+q_(k-1)+2p_(k-1)-222.

These formulas are initially formal, not assertions of physical realization. We next prove their margins and then realize the schedule by induction.

Let A_a(k)=D_(a+2)(k)-D_a(k), and for k>=2 let B_a(k)=D_a(k)-D_(a+2)(k-1). Directly,

    A_a(k)=3a+14+2p_k,
    B_a(2)=29a-360, B_a(3)=45a-564.

For k>=3, subtract the two deadline recurrences to obtain

    B_a(k+1)-B_a(k)=3a-56+B_(a+2)(k-1).

Here I_a-I_(a+2)=3a-56. Since both base B's exceed 5 and B_a(3)-B_a(2)=16a-204>0, simultaneous induction over phase for all a>=102 proves B_a(k)>5 and strict increase in k. For A, delta p_1=32, delta p_2=48, and subsequent differences satisfy the Fibonacci recurrence. Induction yields delta p_k>=16k. Hence

    A_a(k)>=3a+34+16k(k-1) > 5+k(k-1)/2.

The formal deadlines interlace strictly: D_a(k)<D_(a+2)(k)<D_a(k+1). At a phase k>=2 expiry the magnitudes predicted by the formula above have

    x=B_a(k)-1,
    y-x=A_a(k)+B_a(k+1)-B_a(k).

The last equality follows by substituting the recurrence for D_a(k+1). Thus x>=3, y>x with a margin exceeding 5+k(k-1)/2. These are uniform bounds, not a finite grid test.

## 3. Local trace and the single fault-tolerant frontier

The ordinary leftward swap DS, with a double followed by a singleton, at expiry u has core trace (the two exterior cuts count down throughout):

    G_x G_y 1 2 G_c
    G_(x+1) G_(y+1) G_2 G_(c+2)
    G_(x+2) (y+1) 2 G_(c+3)
    G_(x+4) 1 y G_2 G_(c+5).

This is exact when x,y>=3 are distinct, c>=3, and the two exterior cuts survive the three steps; there is no shared-unit rejection by checkpoint 26. The emitted left singleton has new cut deadline u+y+1. Its charge is preserved; the right singleton becomes a double with first magnitude 2 at u+3 and second c+5, preserving the right charge and right cut. In particular at any later time v before its next own event the first magnitude of this right double is v-u-1. Nonadjacent active swaps can compose because their shared exterior cut (if any) stays protected and both faces feed, regardless of dynamics beyond it.

For the rightmost exported site a0=102, do not assume its right partner is a singleton, nor any regularity in the original right suffix. Use checkpoint 25's arbitrary-width first-cut formation lemma and checkpoint 26's persistence theorem. At its own expiry u, for a double of magnitudes x,y>=3 distinct and left guard B>=6, the lemma gives at u+3+f, f in {0,1},

    G_(x+4+2f), 1,y,G_...

and absolute next deadline u+y+1+f. Its right face at expiry has magnitude >=3: the preceding state of the protected cut had B=3, and a green of magnitude at least 2 consumed one unit in that transition. All initial and renewed cuts here have B>=3, so that preceding state exists. This verifies the c>=3 hypothesis without restrictions on the rest of the suffix. The singleton grows by two while its left and right cuts survive, and its spatial charge increases by f. Its predecessor site a=104 will eventually execute an ordinary DS with this singleton; that DS preserves the charge and deadline of site 102, and sets the next first magnitude intercept as above.

Let D^*(k), I^*(k) be the actual frontier deadlines and charge before its phase k event. As soon as the indicated local steps are valid, their recurrences are

    D^*(1)=D_102(1), I^*(1)=I_102,
    D^*(2)=D_102(2)+f_1,
    I^*(k+1)=I^*(k)+f_k,
    D^*(k+1)=D^*(k)+I^*(k)+D_104(k-1)+2+f_k   (k>=2).

Put C_k=I^*(k)-I_102 and E_k=D^*(k)-D_102(k). By induction,

    C_k=sum_(i=1)^(k-1) f_i,
    E_k=sum_(i=1)^(k-1) (k-i) f_i,
    0<=E_k<=k(k-1)/2.

For every binary fault sequence, the margins to the left events are

    D_104(k)-D^*(k)=A_102(k)-E_k>5,
    D^*(k)-D_104(k-1)=B_102(k)+E_k>5 (k>=2).

At phase k>=2 the actual frontier magnitudes are x+E_k and y+C_k. The difference remains >5 by the A and B bounds in section 2. At phase 1 the exact original magnitudes are already large and unequal. These inequalities also show the next frontier deadline exceeds its phase-k left event by >5. Thus the frontier first-cut formation has completed before that left event; both of the frontier singleton's cuts remain protected while it waits for the left event; and the left event's right guard survives its entire three-step trace. The frontier does not need to return to any regular form farther right.

## 4. Chronological realization of the entire infinite growing bulk

**Theorem.** On the R1 orbit every exported site a>=104 follows its nominal schedule exactly, with only ordinary DS events; site 102 follows the above binary-fault schedule. This statement includes overlapping events in nonadjacent regions. The rest of the right tail is unrestricted apart from the inherited all-orbit theorems.

Proof by chronological induction on migrations and event starts/ends (finitely many within each finite horizon). Initially the t(100)=8053 prefix certificate is exact; site 102 is exported at t(102). Each later migration introduces the next exact double and right cut; its own left cut is protected by the prefix and has the next site's first deadline, as shown in section 1. Before any own event of an already exported site, its left neighbor exists because D_a(1)>t(a+2). All as-yet-unrenewed left/right cuts have the calculated first deadlines. Every subsequent cut has the deadline set by its renewal, because clean feeding guarantees persistence. Between the scheduled events, a double has one fed green at each end and equal increments, and a singleton has two protected donors; thus their magnitudes and colors evolve exactly by countdown, and adjacent unequal double members remain unequal.

At a nominal phase k event of site a>=104, its predecessor a+2 has not yet acted in phase k, but has acted in phase k-1 if k>=2; its right neighbor a-2 has already completed its phase k own event, whether nominal or the fault-tolerant frontier. That neighbor is singleton and has its next cut expiry strictly after the present event by >5. These assertions are the interlacing inequalities, including the actual frontier ones. The right neighbor's previous event completed more than five steps earlier. The left guard also survives more than five steps. The ordinary DS trace applies with all magnitudes valid by the preceding inequalities. It renews exactly the nominal deadline and preserves the two charges, restoring the prescribed forms and the next phase's magnitude intercept. If the event is instead the frontier's own expiry, section 3 gives the actual cut, charge and binary recurrence, and guarantees it is ready before the left site's next event. The right suffix is never required to be regular for this action. Nonadjacent overlapping events are separated by their common protected cuts, and so are independent even when their start times coincide. The prefix certificate is valid independently of the suffix and supplies all migrations. There is no other opportunity for a change inside the labeled region: every intervening cut is protected until its specified expiry, and all idle greens feed. This closes the induction; it does not assume beforehand the permanent admission of any site or any order in the right tail.

## 5. Phase packing, lower bound and exact remaining tail problem

Let n(t) be the number of completed moving-prefix cycles (so current clock parameter a=100+2n), and let K(t)=max{k>=1:D_102(k)<=t}, or zero if empty. Put h_k(a)=D_a(k)-t(a). Since p_k>0, h_k increases in a, and

    h_(k+1)(a)=h_k(a)+h_(k-1)(a+2)+38a-222.

The initial h_1>=756, h_2>=3694, so by induction h_k>=756 F_k (F_1=F_2=1) for all a>=102. For k>=2, F_k>=phi^(k-2), hence K(t)<=2+log_phi(t/756) for t>=756, with phi=(1+sqrt(5))/2. The number of actual frontier own events has the same bound, since D^*>=D. For each fixed phase k, nominal D_a(k) increase with a with spacing >5.

Count sites a>=104 only, excluding the single frontier site 102 and everything to its right. At t>=t(104)=8687 there are n-1 such sites. At a regular site a (not in a three-step trace), its length including its following cut is 4 if double and 3 if singleton. A phase-k singleton is present at times D_a(k)+3 through D_(a+2)(k), inclusive. For fixed k these intervals are pairwise disjoint in a. The active (nonregular) phase-k DS at site a occupies times D_a(k)+1 and +2. Its time interval also does not overlap any phase-k singleton interval. If both interacting sites are in the counted bulk, the active pair includes four core tokens and its right cut of length two, for length 6 instead of the double-double baseline of 8. If site 104 is active, count only its first two core tokens as bulk; its remaining two core tokens and the right guard belong to the tail. This gives deficit 2 from its baseline 4. Other active events are disjoint and counted by their own phases. Every singleton contributes deficit 1 and every active pair contributes deficit 2, with at most one singleton or active pair per phase. Thus the exact physical bulk prefix length B(t) satisfies

    B(t)=4(n(t)-1)-delta(t),   0<=delta(t)<=2 K(t).

The preceding moving prefix P(t) has bounded length (<=43). Define R(t) as the length of the remaining suffix, including site 102 and the right tail, with the active interface convention just specified. It is nonnegative, and the exact concatenation gives

    N(t)=|P(t)|+4(n(t)-1)-delta(t)+R(t).

Since t(a)<=t<t(a+2), we have 4 sqrt(t/3)<2a+34/3, while 4(n-1)=2a-204. In particular

    N(t)>=4 sqrt(t/3)-216-2K(t),
    N(t)=4 sqrt(t/3)+R(t)+O(log t).

Consequently the conjectured leading-coefficient lower bound is proved (subject to the inherited theorems), and liminf N(t)/sqrt(t)>=4/sqrt(3). The full target is now equivalent to R(t)=O(log t). The entire bulk's large-flip density is O(log t): each ordinary DS flips exactly one large green at phase time +2, and there is at most one event per phase at any given generation. The bounded moving prefix adds only O(1). This does NOT prove a bound on the tail's density or length.

## 6. A direct red-length versus pending-green-birth inequality

Here is a separate all-width inequality that eliminates the need for a tail flip-density estimate if its positive green charges can be controlled. Consider any normalized red block of length r with green left boundary, and either a green right boundary or the right endpoint. Assume its autonomous red genealogy terminates in protected or extinct leaves, as guaranteed for the tail by checkpoints 31–32 and the terminal theorem. Let b be its remaining number of raw nonexpiry green births, stopping each protected descendant at first capture. If already protected, b=0 and r=2. Then

    r <= 4(b+1).

Proof by reverse induction on the finite genealogy. In a clean feeding transition, at most the two endpoints decrease (by one each; a singleton can decrease by two). For r>=2, each endpoint change can reduce the number of distinct surviving runs by at most one: deletion removes one endpoint, or decrement can equal its adjacent surviving value, but not both. This also holds if both endpoints change, by applying the endpoint changes sequentially. For r=1 the lower bound on surviving runs is trivial. Hence surviving red run count >=r-2. Reproduction outputs >=2r-4 raw positive tokens. A maximal constant run of this raw word has length at most three, since any four consecutive positions of the count-value word include two successive value entries, which are unequal by maximal-run grouping. Each nontrivial such run produces one green seed. If there are b0 new seeds in the step, the sum of lengths of red child blocks is at least 2r-4-3b0. There are at most b0+1 children, as each new green seed separates at most two red parts. Subsequent green fusions cannot remove red tokens or join red parts across a green. Let b_i denote pending births of each child, including zero for stopped protected children; b=b0+sum b_i. By the induction hypothesis,

    sum r_i <= 4(sum b_i + #children) <=4(b+1).

Together with the lower bound this gives 2r<=4(b+1)+4+3b0<=8(b+1). This proves the inequality. Empty leaves have r=0 and satisfy the base bound. No width-dependent constant is needed.

For a subword with a protected left cut assigned outside it, beginning with green and extending to the actual right endpoint, let H be greens and Phi the pending raw nonexpiry green births. There are at most H maximal red blocks (every one is preceded by a green). Applying the bound to each, treating protected blocks as b=0, gives

    red length <=4(H+Phi),  total length <=5H+4Phi.

Let M be current expiry-marked greens. Such marks are distinct and separated by at least one fed unmarked green; at an ordinary protected-left suffix they have an unmarked green to their left. Thus 2M<=H. This also holds at the macrostep boundaries used below, where the newly formed leftmost green is unmarked. Therefore, with X=H+Phi-M as in checkpoint 32,

    X>=H/2+Phi,  total length <=10 X.

This argument does not bound X itself, but it makes the green potential a direct upper bound on full sequence length in the tail, without a recent-flip density hypothesis.

## 7. Tail ledger with only logarithmically many external inputs

Start at t(104)=8687, just after site 104 has been exported, when the tail begins with the frontier site 102. At all stable interface generations its left cut (the following cut of site 104) is protected, and ordinary internal steps satisfy the exact checkpoint-32 identity

    Delta X = sum_W q(W) - Delta L,  q(W)=b(W)-|W|+m(W).

Here q is the completed green charge of a newly flipped block, including its expiry marks m, and L counts green fusion losses; the autonomous pending potentials account for future births already encoded in the current red blocks. The only exceptions to this ordinary protected-left boundary are the DS events of site 104. At such an event u=D_104(k), the first tail site is a singleton G_c with its own following cut protected for more than five further steps. Split the tail just after this following cut. Its deeper part therefore evolves autonomously for all three steps of the interface DS. At the two stable ends the local first site and its cut have no pending nonexpiry births or expiry marks; the left part's green population changes from one to two. So over the three-step macrostep, Delta X equals +1 plus the deeper tail's ordinary charge ledger. At the two intermediate generations the counted tail contains just four local tokens before the deeper subword (G2 or R2, G_c',1,B'), whose length is itself bounded by ten times its deeper X. In particular define adjusted X=X_deep+1 during the macrostep's starting and intermediate states, X=X_full at other states. The ordinary charge identity and the +1 at macrostep completion then hold exactly for this adjusted quantity.

Let B_ext(T) count completed site-104 events, and Q_tail^+(T) sum positive internal green charges in the tail (using only the deeper part during these macrosteps). Then

    X_adjusted(T) <= X_initial + B_ext(T) + Q_tail^+(T),
    B_ext(T) <= K(T) = O(log T).

At stable times R<=10X_adjusted. At active times R<=4+10X_deep<=10X_adjusted. Hence for all T>=t(104),

    R(T)<=10[X_initial+K(T)+Q_tail^+(T)].

It is sufficient to bound positive tail charge only. No negative-charge, singleton, reservoir-defect, or flip-density estimate is required for this upper-bound route.

More explicitly, by checkpoint 32's sharp b<=k and b=k only if the last magnitude <=6, bounded-block positive q is at most max(m-1,0)+[b=k and m>=1]. For terminal reset blocks q=m and ordinary oscillator q=0. The global terminal-reset count is O(log T) by checkpoint 29. For each m>=2 all marks come from simultaneously expiring parent reservoirs. The checkpoint-31 visible-birth charging argument assigns m-1 distinct parent reservoirs to visible resonant births: any intervening larger-deadline protected cut existing at the later birth would persist and prevent the marks being in the same flip block. Each parent is consumed once. All such parents here lie in the fixed tail; the finitely many already alive at t(104) contribute at most a fixed initial constant. The interface cut of site 104 is assigned to the bulk and its expiry is handled by the macrostep, not counted among these parents. Define V_tail as visible resonant births of internal tail reservoirs and S_tail as bounded blocks with b=k and m>=1 (necessarily last magnitude <=6). Thus

    Q_tail^+(T)<=V_tail(T)+S_tail(T)+O(log T),
    N(T)<=4 sqrt(T/3)+O(log T+V_tail(T)+S_tail(T)).

Proving V_tail+S_tail=O(log T) is one sufficient remaining target. This bound is not proved here. The synthetic positive-charge example in checkpoint 28 remains a warning against treating arbitrary clean tails as population nonincreasing. A further proof could instead bound R directly, without bounding the two event counts separately.

## 8. Exact audits (corroboration, not proofs of infinite estimates)

`bulk_audit.cpp` independently replays the literal seed through 1,000,000 and evolves the moving prefix using a sentinel. At every generation starting 8053, it constructs the predicted bulk word from the birth-indexed deadlines, including the explicit intermediate DS traces, and compares every token to the literal word. It also checks the frontier input and first capture at each predicted actual deadline, updates the binary charge/deadline from the observed f, and checks the next guard margin. 991,948 generation-prefix comparisons passed: 984,750 with no active bulk DS and 7,198 with an active bulk DS; 3,612 bulk event starts; 525 exports; 12 completed frontier phases, all f=0. Maximum observed singleton count in the counted bulk 12; maximum bulk deficit 13; observed tail-length range 179..197 measured from first export (including the initial generations before site 104 export). These finite checks do not establish that future f=0. The mathematical margin proof covers all possible f.

`tail_audit.cpp` extends the audit with independently marked transitions, exact local protected-boundary suffix comparisons, pending green-birth calculations, red-length bounds and the compensated tail ledger (deep tail during interface macrosteps). Through 200,000 it passes 191,314 tail ledger states, initial X=86, 8 external inputs, Q=Q^+=4, fusion losses=6, maximum adjusted X=93. The nonoscillator tail flip-block charge census is 319 zero and four +1 charges. The full bulk comparison in this shorter run also passes. A longer tail-ledger invocation was interrupted by the execution timeout, so only the completed 200,000 tail audit is claimed; the separate 1M bulk audit completed successfully. `schedule_check.py` independently checks recurrence identities, margins and binary-fault formulas. The infinite statements follow from the symbolic induction, not finite simulation.

## 9. Reproduce and scope

Use C++17 and Python 3, with the supplied files beside one another:

    g++ -O3 -std=c++17 bulk_audit.cpp -o bulk_audit
    ./bulk_audit 1000000
    g++ -O3 -std=c++17 tail_audit.cpp -o tail_audit
    ./tail_audit 200000
    python schedule_check.py

The unchanged literal rule is supplied as `reference.py` and the inherited C++ implementation in `verify.cpp`; `marked_rule.hpp` is copied unchanged from checkpoint 33. The archive contains the new argument and prior proof documents used in it. The affine prefix certificate and earlier exhaustive red-genealogy certificate implementations are in the respective preceding checkpoint archives, not duplicated here. The proof of the lower bound and the reduction inherit their correctness. The full asymptotic, an unconditional upper bound with the coefficient, and the tail event budget are still open.
