# One-sided RG: two-cycle ancestry exclusion

Continuation of RENEWAL_BUDGET_CONTINUATION.md and AGE_RESET_REDUCTION.md. Goal N(t)=4 sqrt(t/3)+O(log t) remains open. No new trajectory levels computed. All conclusions below are conditional on the inherited separated, protected grammar, coherent labels, untouched cuts, fixed-site asymptotics, alternating A,C reduction, and two-DS/three-ancestry theorem. In particular this analysis concerns a hypothetical infinite late alternating tail at a fixed admitted parent, not an arbitrary configuration. All limiting equations below mean equality up to o(1) along that tail, and all inequalities allow o(1). The positive gaps are independent of phase along the fixed-site tail. No observed trajectory in the archive exhibits this recurrent tail.

## 1. Connecting the P and Q anchors across cycles

Use the notation of the previous report: the quiet one-DD word A at t, scale b, and the next two-DD word C. Write beta=B/b, x for C's inherited deadline parameter. At A's child DS at r, the right singleton has charge J_phys and deadline P_phys. It was converted by the preceding C child DS at tau=t+o(b); its unique own D before r occurred at z=tau+p0_phys (the preceding report's p). After r, it has its next own D at P_phys. The next C's inserted right group consumes the singleton by SS and itself executes D at Q_phys. The anchored group to its right is untouched by the SS and intervening left conversions, as in the previous report's P_old,Q_old geometry. Crucially, the right partner at P_phys was itself last created/converted by the own D at z. The A child DS at r only converts the group on its immediate right, not that partner. Consequently the partner at P_phys has D-anchor z. This uses the inherited coherent-label and untouched-cut assumptions.

Write J=(J_phys+t)/b, P=(P_phys-t)/b, q=(Q_phys-t)/b. The preceding report gives

    S=5 phi+6-3 beta,
    P+2J=S, q=P+J+beta=phi^2(1+x),
    J=5 phi+6-2 beta-phi^2(1+x).

Also J=g+p0, P=g+2p0, where g,p0 are normalized magnitude and lifetime at tau. Thus (P_phys-z)/b=J. The next A seed scale b' has b'/b -> phi^5. Normalize quantities for the P_phys -> Q_phys bridge and the subsequent Q_phys -> tau' bridge by b'. Suppressing physical subscripts, define

    j=J/phi^5,
    mu=(J+beta)/phi^5 = (Q-P)/b',
    lambda=(2phi^2-x)/phi^3 = (tau'-Q)/b',
    beta'=beta/phi^5+(3/phi+1+3phi^2-x)/phi^3,
    R'=5phi+6-3beta'.

The first age is (P-z)/b'=j. These identities give a new lower age bound for the input to P, in addition to the inherited ages at Q and tau'. Write lambda_-,lambda_+ for the old age bounds. The three surviving Q ancestry patterns all have g>=lambda_old (at tau, g=2lambda_old minus the total wait time before tau, which is <=lambda_old). Also g<=2lambda_old by the D-anchor upper age bound. Since 4J=S+g,

    Jlo=(5phi+6-3beta_+ + lambda_-)/4 <= J
    J <= Jhi=(5phi+6-3beta_-+2lambda_+)/4.

In particular beta>J and beta<2J, both with uniform strict gaps; thus 2j<mu<3j. The equality g=2J-P=15phi+18-5beta-4phi^2(1+x) gives the additional parameter bound

    x <= xmax(beta)=(15phi+18-5beta-lambda_-)/(4phi^2)-1.

For the sign comparisons it suffices to enlarge the limiting feasible domain to the trapezoid beta in [beta_-,beta_+], x in [x_*,xmax(beta)]. Every affine expression attains its minimum at one of the four corners. The script verifies the exact signs at all corners in Q(sqrt(5)), including the nonempty upper/lower intervals. Bounded trace offsets and o(1) asymptotic errors do not affect strict gaps.

## 2. Exclude Q DD regardless of P type

By the three-ancestry theorem, Q DD must be followed by exactly SS,D at its new right singleton before tau'. Let h be its input first green (also first own expiry offset after Q), w>=0 the wait in SS, K its inherited second green at the own D. The normalized singleton state at tau' has magnitude g'=2lambda-w and lifetime p'=h+K+w-lambda. Hence

    R'=3g'+4p'=2lambda+4h+4K+w.

The rightmost singleton created by Q DD has a regular anchor Q+5 (not necessarily a D anchor with an upper age bound). Its lower charge bound at the SS, with inherited deadline Q+h+w, gives K>=1.5h+w/2. Therefore

    R'>=2lambda+10h+3w>=2lambda+10h.             (I)

P is an interior D event by the inherited cut geometry, so P is DS or DD.

* P DD: its immediate right singleton was born with first deadline offset h_P>=j (D-anchored input partner at P). To be double at Q it must have undergone at least one own S event; the charge ledger gives h>=h_P+mu>=j+mu. Then (I) contradicts 2lambda+10(j+mu)-R'>=0.030435326398... .
* P DS, renewed right double at Q: let g_P,v_P be the singleton magnitude and remaining deadline presented at P, with 2g_P+v_P>=3j from its prior D anchor z. After the first D of that DS-created group, its singleton charge relative P is g_P+v_P (up to bounded offsets), and all later gains are nonnegative. To be D again at Q it must have undergone an own S event. Hence h>=mu+g_P+v_P>=mu+1.5j, and the same contradiction applies.
* P DS, quiet right double at Q: the group has never executed its inherited D, so h=mu, its second magnitude at Q is g_P+mu, and remaining lifetime v_P-mu>0. At Q DD its rightmost singleton O has initial deadline P+v_P and charge relative Q equal to g_P+v_P (bounded offsets suppressed; exact formula is h_second+R-Q-3, with R=v_P-mu+2). At the SS of the newly inserted singleton at Q+mu, O has deadline V>=Q+mu=P+2mu. Its charge gain Sigma>= (V-(P+v_P))/2 by the renewal premium, also valid for zero renewals. Thus its inherited second magnitude K>=g_P+v_P+mu+(2mu-v_P)/2 = g_P+v_P/2+2mu >=1.5j+2mu. (The inequality also holds when v_P>=2mu.) Substitution into R' gives R'>=2lambda+12mu+6j, contradicting the minimum strict gap 0.073813594920... .

All possible Q DD branches excluded. Therefore Q is DS on every sufficiently late cycle of a hypothetical infinite tail.

## 3. Exclude Q DS -> D,SS,D ancestry

Let g0,u denote the singleton magnitude and remaining lifetime presented to Q, so 2g0+u>=3mu (prior D anchor P). If it executes one D, then SS then D before tau', let w be the wait in that SS, K the inherited second green. The SS occurs at Q+g0+2u, with right partner D-anchored at Q+u. The lower age bound gives K>=1.5(g0+u)+w/2. At tau', the normalized magnitude and lifetime are

    g'=2lambda-u-w,
    p'=g0+2u+w+K-lambda.

Therefore

    R'=2lambda+4g0+5u+4K+w
       >=2lambda+10(g0+u)+u+3w
       >=2lambda+15mu+6u.                       (II)

* P DD: input double first h_P in [j,2j]. Since 2j<mu, its inserted singleton cannot be quiet at Q. Its first completed S->D->S renewal has renewed deadline at least P+2.5h_P, by the regular-anchor age lower bound on the next group. Later deadlines only increase. Thus u>=2.5j-mu. (II) contradicts a minimum gap 0.554885964693... .
* P DS and exactly one own D before Q: at Q, g0=2mu-v_P, u=g_P+2v_P-mu. Since 2g_P+v_P>=3j, v_P<=(2u+2mu-3j)/3. Hence g0+u >= (4mu+3j+u)/3 >=(4mu+3j)/3. The first bound in (II) now gives R'>=2lambda+(10/3)(4mu+3j), contradicting minimum gap 1.316376379613... .
* P DS and additional completed renewal before Q: after the first D at P+v_P, the first S occurs at P+g_P+2v_P. Its next partner was D-anchored at the first D. SD cannot complete before Q: its D expiry >=P+2g_P+3v_P>=P+3j>Q. If SS completes, the new singleton deadline is >=P+2.5g_P+3.5v_P>=P+3.75j, so u>=3.75j-mu. Subsequent deadlines can only increase. First S partner is interior by the protected trace and cut, ruling out terminal S branches here. The last bound in (II) contradicts minimum gap 1.881375697198... .

This proves the new two-cycle ancestry theorem: at every sufficiently late Q in the residual alternating tail, the event is DS and its immediate right group executes exactly one own D before tau'. No further renewal at that group before tau'. Combined with the previous report, the following chain on that group is now forced: Q DS, one own D, tau' DS (left conversion), one own D, r' DS (left conversion), own D at P', with the intervening parent events unchanged. These are not all events in the suffix.

## 4. Additional three-cycle restriction: a mandatory SS between P and Q

Once only Q DS -> one D survives, its input singleton at Q satisfies

    g'=2lambda-u, p'=g0+2u-lambda,
    J'=g'+p'=lambda+g0+u,
    R'=2lambda+4g0+5u.

As g0<=2mu, this yields

    (R'-3lambda)/4 <= g0+u,
    J' <= (R'+3lambda+2mu)/5.                  (III)

The first inequality follows from g'>=lambda and 4J'=R'+g'. The second from 5(g0+u)=R'-2lambda+g0.

If P DD, we already know its inserted singleton expires before Q. Its first S->D->S cycle is the only possible such completed cycle before Q: renewed deadline >=P+2.5j>Q, because beta<1.5J (exact global gap 0.5985478326...). If that cycle is SD, the waiting w is also the gain (up to bounded offsets) and h_P+w<=mu. Therefore g0+u=mu+h_P+w<=2mu. But (R'-3lambda)/4>2mu follows even from independent global extreme bounds (strict gap 0.2771114178...). Thus P DD requires SS,D before Q.

If P DS, the case of just one own D before Q would give g0+u=mu+g_P+v_P<=2mu+2j, since g_P<=2j and v_P<=mu. It can be excluded using (III) from the *previous* cycle: let beta,J refer to that cycle, and define

    F(beta,J)=(R'-3lambda)/4 -2mu-2j,

where x=(5phi+6-2beta-J)/phi^2-1 is substituted into the affine next-cycle formulas. F is strictly decreasing in J (slope 121/4-(55/4)sqrt(5)=-0.49593469...). The upper bound J<=(R+3lambda_old+2mu_old)/5 from (III) consequently gives a lower bound on F, affine in the previous-previous cycle beta_old,x_old. Its four trapezoid corner values are 0.0038021392449, 0.0365886659160, 0.0036391635768, 0.0299474074441. They are all positive exactly. Thus one own D is impossible. A further SD cannot complete (expiry >=P+3j>Q), whereas an SS,D renewal leaves the next deadline >=P+3.75j>Q. Therefore P DS requires D,SS,D before Q.

New mandatory-SS theorem: between each sufficiently late P and the next Q in the residual alternating tail, the group inserted or converted to the right of P must complete exactly one SS event and its subsequent D; if P was DS there is one additional own D before that SS. No further own S can occur in that interval. This is a new deeper spatial constraint, not yet a contradiction. The two possible P types are not excluded, and the partner consumed by this mandatory SS needs its own ancestry and timing analysis. No claim is made that these histories can be linked into a physical infinite orbit.

## 5. Verification and limitations

`verify_two_cycle_constants.py` verifies 4 auxiliary comparisons and 20 affine corner comparisons for sections 1-3, then 7 additional comparisons for section 4, all in exact Q(sqrt(5)) arithmetic. Decimal displays are explanatory only. No physical simulations or new trajectory counts. No numerical fitting. The proofs use the inherited conditional two-DS/three-ancestry and anchor theorems, not an independent derivation of all previous lemmas. In particular separation/guard closure, coherent spatial labels, global startup and uniform counting bounds remain open. The new theorem eliminates two of the three Q ancestries, and forces a deeper SS, but does not eliminate the final alternating recovery cycle or prove the global target.
