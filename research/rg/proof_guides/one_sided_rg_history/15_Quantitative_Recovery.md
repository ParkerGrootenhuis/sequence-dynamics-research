# One-sided RG: quantitative recovery and DS exit potential

Continuation of `One_Sided_RG_Multirenewal_Continuation.zip`. Target remains N(t)=4 sqrt(t/3)+O(log t). No new trajectory levels. All dynamical claims assume the inherited protected event grammar, spatial labeling, magnitude conditions and predecessor schedule; the all-time physical hypotheses remain unproved. This continuation proves two finite-run mechanisms but not their global combination.

## 1. General DS-to-DD initial deficit

At parent DS at t write a,b,c,L as before and B=R-2, A=b+1-B, delta=c+B+1-a-b. The parent next event is u=t+b+1, with a1=b-L+2, b1=a+b+L-1. If the child is a double there, the parent executes DD. Write c1=b+kappa for its first green.

If the child's initial double has not expired, its first green at u is u-t-1=b, so kappa=0. Otherwise its first expiry is r=t+B with magnitudes B-1,c+B+2 and binary fault e. It becomes singleton with charge j=c+B-t+1+e and deadline v=t+c+2B+3+e. Apply the previous multiple-renewal ledger from (j,v). If the child is double at u, c1=j+Sigma+u+1, with 0<=Sigma<=u-v. Hence

    kappa=c+B+3+e+Sigma >=0,
    kappa<=b-B+1.

In both cases the first DD deficit is exactly d1=b1+2-c1=a+L+1-kappa. The DD admission reserve H1=a1+L1+d1 equals a+b+L1+3 when kappa=0; otherwise H1>=a+L1+B+2. Thus H1>=5 under the ordinary guards. In an expanding parent cone, d1<=-3 immediately gives the direct DD newborn certificate. The four quantities are H1+b1+1,-d1,H1-3,b1-a1-L1+6-d1; the last is Delta B_parent+3-d1. No assumption of a single child event is necessary.

## 2. Three-DD cancellation

If the next parent events are DD, let L1,L2 be its guards at DD1,DD2; Sigma1,Sigma2 the respective nonnegative extra charge gains of the completed child renewal ledgers. With the parent DD magnitude recurrence a_next=b-L+3, b_next=a+b+L, and d_next=d-(a_next-a)-1-Sigma, algebra gives

    d2=L1-L-kappa-Sigma1,
    d3=L2-L1-b-3-kappa-Sigma1-Sigma2.

In particular L2-L1<=b guarantees d3<=-3. The inherited reserve bound H_next>=a_previous+L_next-1 applies at each reset, so the separated crossing is an admission. This is a bound on a continuing DD chain, not a guarantee that DD2 or DD3 occurs; DS exits and timer collisions can interrupt it. If d2 lies in the small collision band, the assumed grammar may fail. For the 11 archived missed-expiry chains kappa=Sigma1=Sigma2=0; all three exact identities and the guard inequality hold. The one further DS-to-DD bridge has intervening DS and SS at the child (parent site 17, indices 470->503). It has d1=-19978459948, H1=34746077875; all four direct newborn numerical inequalities pass. The forward recognizer in the earlier handoff admitted its child site 18 at event 528, rather than using this birth. The new numerical check is not a new combined online recognizer.

## 3. Fixed-site asymptotics make the guard inequality eventual

Conditional on the inherited all-phase site-1 interface, let phi=(1+sqrt(5))/2. From START_HERE.md, A1(k)=q_(k+1)+9-2k, q_k=32 F_(k+3); B1(k)=S_(k-1)+2k-9, S_(j+2)=S_(j+1)+S_j+q_j with positive initial values. Binet's formula gives A1(k)~C_A phi^k. The Fibonacci convolution for S has k terms whose leading contributions are the same positive multiple of phi^k; the subleading geometric terms and homogeneous solution are O(phi^k). Thus B1(k)~C_B k phi^k with C_A,C_B>0.

At any fixed admitted site m, the binary-fault recurrences give charge differences O(k), and A_m(k+1)-A_m(k)=A_(m-1)(k-1)-delta_m(k+1), B_m(k+1)-B_m(k)=B_(m-1)(k-1)+eta_m(k+1). Summing, the polynomial error O(k^2) is negligible. Geometric summation proves inductively A_m(k)~C_(A,m) phi^k and B_m(k)~C_(B,m) k phi^k, with positive constants (equal to the predecessor's constants when phase origins are aligned). The same argument works with arbitrary allowed binary faults at the frontier. This is a fixed-m conditional assertion, not a uniform-in-m estimate.

At parent phase k, L=A_m(k)+2, a=B_m(k)-1, and b=A_m(k)+B_m(k+1)-1-f_m(k). Consequently b/a tends to phi, L/a tends to zero, and L(k+2)-L(k+1)=O(phi^k)=o(b(k)). Therefore the three-DD guard inequality is automatic at every sufficiently late DS of a fixed admitted parent, conditional on continuing protected DD resets. In the missed-expiry single-renewal case kappa=Sigma1=Sigma2=0, d2=L1-L tends to positive infinity, d3 tends to negative infinity; there is no parent/newborn near-collision at those endpoints for sufficiently late k. This does not exclude other suffix collisions.

More generally an arbitrary initial DD birth has d0=b+2-c<=b (c>=2). Three further DD resets give d3<=d0-(a3-a0)-3. Since a3/a0 tends to phi^3 and b/a0 tends to phi, this is eventually <=-3. Thus every sufficiently late uninterrupted protected DD run ends by its fourth DD in admission or a departure from the DD grammar. The same late bound holds starting with a terminal D+ or D- birth and then three DD resets, with a bounded additive correction from alpha-beta. No all-site uniform bound is claimed.

## 4. DS-to-DS recovery potential (arbitrary completed renewals)

For consecutive parent DS events, the child's first double expiry must occur before u, with the same r,j,v as in section 1. It is singleton at u. Use the ledger J=j+Sigma, V=v+Sigma+W and B'=V-u. At the next parent DS let delta'=J-(a+b-t), A'=b1+1-B', X'=L1-2-delta', Y'=a1+1+delta'. Direct cancellation gives

    delta'=delta+e+Sigma=B'-a-B-1-W,
    X'=A'-A+L1-L+W,
    Y'=b+A+1-A'-W.

In particular delta is nondecreasing across DS-to-DS bridges, even with multiple child renewals. Define P=A+L. Then X'=P'-P+W, W>=0. At a failed seed with adequate temporal margins A'>=5,B'>=3 and Y'>=2, failure of the immediate cone forces X'<=1. Hence P'<=P+1-W<=P+1.

Theorem: under the protected separated grammar, a fixed admitted parent cannot have an infinite consecutive DS run with no child admission, if all those seeds have A>=5,B>=3. Indeed delta is bounded below by its initial value, and a tends to infinity, so Y>=2 eventually. At every remaining failed seed P grows at most linearly, while P>=L+5 and L grows exponentially. Contradiction. This eliminates infinite DS-only failure runs even with arbitrary extra completed child renewals; no quiet-run restriction is needed.

Quantitative version for sufficiently late starting phase k at fixed m: at initial DS, c>=2,B>=3 give delta>=6-a-b. Since b/a->phi and a(k+3)/a(k)->phi^3>1+phi, Y>=2 by three further DS phases if the run continues. At that phase P<=b+1+L=O(k phi^k). If failures continue, P increases by at most 1 per phase, whereas L(k+3+h) is bounded below by a positive multiple of phi^(k+h). Thus within ceil(log_phi k)+O_m(1) further phases either admission occurs or one of the run/guard hypotheses ceases. The implied constant and late-phase threshold depend on the fixed site. This is not an O(log t) population remainder.

Verification: 14,327 DS-to-DS bridges of previously certified parents, including one with extra child events; 12 DS-to-DD bridges, one with intervening child events. All ledger and potential identities pass exactly. The record scan only uses the finite archived trajectory; proofs above are algebraic.

## 5. Exact robust finite-buffer lower envelope (minor strengthening)

For formal DS alternation with constant parent charge, C_h=sum_{r<h} f_r. The exact A_h=A+sum PA(r)-h delta-sum_{r=1}^h C_r, B_h=B+sum PB(r)+h delta+sum C_r. Thus the lower envelopes from the previous continuation are sharp coordinatewise: all ones minimizes A, all zeros minimizes B. The double magnitude gap M_h=A_h+PB(h)+delta+C_h has minimum A_low(h)+PB(h)+delta+h, since C_h cancels the final summand. This improves the earlier sufficient test A_low+PB+delta>=5 by h. Tested against 51,100 finite formal binary histories with arbitrary integer initial data/margin inputs. Coordinatewise minima are attained by possibly different histories, which suffices for a certificate required to hold for every history. These are formal fault sequences, not claims of physical realizability. No updated online admission count was computed using the sharpened test.

## 6. Mixed-cycle obstruction

Under the separated grammar, infinite nonadmission at a fixed parent now cannot remain in either DS-only or DD-only runs. It must repeatedly switch modes (or leave the assumed grammar). At a DD run originating at DS, the newborn reserve is sufficient throughout. Thus an exit to DS without admission cannot simply wait with the unrenewed newborn singleton at u: if that singleton survives with V>=u+3, d<=-3 and it is admitted. It must have renewed, returning to singleton before u. This requires either a negative terminal singleton renewal or at least a singleton-to-double event followed by a double expiry (possibly more). These are the concrete mixed-cycle escape mechanisms to exclude.

The scalar ledger alone does not currently bound their remaining lifetime B. At a DD birth with positive deficit d and a formally allowed S- renewal of right magnitude h, W=3, Sigma=h+5, and the DS exit has B=h+8-d. Choosing h large makes B exceed the next parent's full period, forcing another missed-expiry DS-to-DD reset in the formal reduced equations. The availability of S- and such h at each repetition is not established physically; the suffix topology and guard dynamics are precisely missing. This is not an actual RG counterexample. The point is to expose the need for a genuine right-suffix invariant beyond nonnegativity of Sigma,W.

Remaining: rule out recurrent mixed DS/DD cycles (including terminal effects), prove small timer collisions and global guard failures are impossible or harmless, and derive uniform quantitative frontier/population control plus global startup and sweep closure. Neither the unconditional asymptotic nor growth constant is proved. No new reduced-map levels or full-seed simulation were performed.

Reproduce in this directory with Python 3: `python verify_quantitative_recovery.py` and `python verify_ds_recovery.py`. Both use the inherited exact census and seed/bridge files. The previous continuation is included unchanged.
