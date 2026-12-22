# One-sided RG: finite-horizon buffers and multiple-renewal recovery

Continuation of `One_Sided_RG_Buffered_DD_Recovery.zip`. Target N(t)=4 sqrt(t/3)+O(log t) remains open. No new levels: exact reanalysis of archived event census. All physical results are conditional on protected local composition, correct spatial labels, event magnitude conditions and surviving guards. In particular, a proof of that grammar for all future times is still needed.

## 1. Finite-horizon buffered cone

At the previous DS seed use A,B,delta from FRONTIER_ADMISSION.md. While the proposed child/parent alternation holds, the parent and all its upstream neighbors have constant charges and execute DS. Let P_A(h),P_B(h) be its predicted interlacing margins h phases after the initial parent DS. The child can have any binary fault sequence. At phase h, accumulated charge correction C_h is between 0 and h. The exact margin increments are P_A(h)-delta-C_(h+1) and P_B(h)+delta+C_(h+1). Define

    A_low(0)=A, B_low(0)=B
    A_low(h+1)=A_low(h)+P_A(h)-delta-h-1
    B_low(h+1)=B_low(h)+P_B(h)+delta.

The sums give lower bounds for every fault sequence. If both margins meet 5,3 respectively for 0<=h<=H, and A_low(h)+P_B(h)+delta>=5 for the same phases, the own-double magnitude conditions follow from a_child=B_actual-1, b_child-a_child=A_actual+P_B(h)+delta+C_h. At H require P_A(H)-delta-H>=2 and P_B(H)+delta>=2; the generalized expanding cone then applies. For the physical induction, B_low(h+1) guarantees the child becomes singleton with surviving guard at the next parent event, and A_low(h+1) guarantees the following child timing. This is conditional on the right-hand traces and guard preservation, including the inherited overlapping D- repair lemma.

Past-only parent prediction: record the last DS time T_i(0), its second magnitude b_i and constant charge J_i. Then T_i(1)=T_i(0)+b_i+1. For k>=2, T_i(k)=T_i(k-1)+J_i+T_(i-1)(k-1-e_i)+2, where e_i=1 if the last recorded event at i-1 is later than T_i(0), and 0 otherwise. The upstream alternation makes the indicated predecessor event lie strictly between T_i(k-2) and T_i(k-1). The program checks this. At seed n, P_A(h)=T_(n-1)(h+1)-T_n(h), P_B(h)=T_n(h)-T_(n-1)(h). The finite scan tries H<=8, never looks ahead in the event list, and refuses a certificate when past history is insufficient. A buffered site cannot seed another until H+1 own events have occurred. This is an exact conditional predictor rather than an assumption of future archived agreement.

Results: 119 new sites, 104 immediate, 14 one-phase, one two-phase (site 89, entry 190, event 8607). Failed attempts 18 rather than 19. All 14,344 own events and 14,314 parent events pass, including 133 binary faults. The scan remains DS-only, not combined with direct birth admissions. The horizon-two case is proved safe for arbitrary binary child faults under the stated hypotheses, not merely the observed zero-fault path.

## 2. Terminal singleton traces

With protected left guard, g,h>=2 and for the negative oscillator branch h!=g+2, explicit central traces are as follows. S+ starts G_g 1 2 G_h 2:

    1: G_(g+2) G_2 G_(h+2) G_2
    2: G_(g+3) 2 (h+2) 2
    3: G_(g+5) G_3 (h+2) 1 2
    4: G_(g+6) G_4 1 (h+1) G_3 2

S- starts G_g 1 2 G_h G_2:

    1: G_(g+2) G_2 G_(h+1) 2
    2: G_(g+3) 2 G_(h+2) G_2
    3: G_(g+5) G_(h+3) 2
    4: G_(g+6) G_(h+4) G_2
    5: G_(g+7) (h+4) 2
    6: G_(g+9) 1 (h+3) 1 2
    7: G_(g+11) 1 (h+3) G_3 2

The traces follow directly from the one-neighbor feeding and reproduction rule; the exceptional equality in S- would fuse two adjacent greens. S+ joins SS and SD as a singleton-to-double renewal with first magnitude minus time equal to g-v+2, where v is the singleton expiry. S- instead renews a singleton. If its precharge is j=g-v+1, its new deadline V=v+h+8 and new charge j'=j+h+5=j+(V-v)-3. The left guard must survive the entire trace; there is no global claim that this happens. 4,398 literal S+/S- traces passed (both phases for 199 archived singleton terminal inputs and 2,000 randomized magnitude pairs).

## 3. Multiple-renewal charge/time ledger

Start with a singleton of charge j and own expiry v. Allow SS, SD, S+, S- and protected double events DS, DD, D+, D- at this site, with no left neighbor event until u and with labeling/guards preserved. A singleton at its own expiry has g=j+v-1. If SS/SD/S+ makes it double, the first green at any later time r is j+r+1. If that double expires at r before u, with second magnitude b and fault f, its renewed singleton deadline is V=r+b+1+f. Its charge is j'=j+(V-r), by the double charge formula. S- as above contributes V-v-3. Thus total charge gain Sigma is the sum of V-r over completed double expiries and V-v-3 over completed S- renewals. Waiting reserve W is the sum of r-v for completed singleton-to-double-to-singleton cycles, plus 3 per S- renewal. Every constituent is nonnegative under protected trace hypotheses. If the current mode is singleton, the exact ledger is

    J=j+Sigma, V-v=Sigma+W.

If the current mode is double, and its most recent singleton-to-double event occurred at w, then w-v=Sigma+W. In that case, at time u>=w the first green magnitude is j+Sigma+u+1, and Sigma<=u-v. The number of complete cycles may be arbitrary; the identities follow by telescoping disjoint time intervals. This is a stronger statement than a one-renewal intercept identity. It does not guarantee which mode is present at u or exclude near collisions.

## 4. DD deficit drift without a single-renewal hypothesis

At protected parent event t of type DD, D+ or D-, let a,b be its double magnitudes, c the first right green, L its left guard, f its binary fault. The newborn singleton has j=c-t+alpha and v=t+c+beta, with (alpha,beta)=(1,0),(4,3),(3,8), respectively. The renewed parent time u=t+b+1+f; d=u-v. At its next event, assuming the intervening left DS, a'=b-L+2+f, b'=a+b+L-1+f.

If at u the newborn has become a protected double (possibly after any number of completed ledger cycles), the parent executes DD. Its right first magnitude is c'=j+Sigma+u+1. Therefore the new deficit d'=b'+2-c' satisfies

    d-d' = (a'-a) + alpha-beta + Sigma.

For DD->DD and D+->DD this is at least 2 in the parent's expanding cone; for D-->DD the lower bound is Delta B_parent-5, and the next event is DD so later reset drift is again at least 2. Let H=a+L+d. Direct substitution gives

    H'=H+L'-L+beta-alpha-Sigma.

The old monotonicity of H need not hold. But Sigma<=d when a double is present at u, so

    H'>=a+L'+beta-alpha.

In particular DD or D+ gives H'>=a+L'-1>=5; D- gives an even stronger lower bound. This is the needed replacement for monotonicity. At a DD reset with d'<=-3, the direct newborn certificate follows exactly as before from H'>=5 and Delta B_parent>=1. Consequently any uninterrupted chain of protected DD resets has finite length even with arbitrary extra completed singleton/double cycles and terminal S- renewals. It either reaches a safely separated newborn admission, switches to a non-DD event (in particular DS), or leaves the protected/separated grammar. Near-collision deficits -2,-1,0 and small positive gaps are still a genuine obstruction. The result is not unconditional frontier liveness.

## 5. DS exits and site 59

If instead the child is singleton at u with deadline V>=u+3, the parent may execute DS. Let B=V-u, q=a+b-t+f, delta'=j+Sigma-q. The ledger yields

    delta'=1+alpha-beta-a+B-W.

Thus the DS seed inequalities depend on just B and W, as well as the known parent magnitudes/guards. A'=b'+1-B, X'=L'-2-delta', Y'=a'+1+delta'. The formula does not imply all these automatically pass; it identifies exactly the missing bounds on remaining lifetime and waiting reserve.

For the separate site-59 path, the initial parent DS at s has child B_0, delta_0, and charge J_0=c+B_0-s+1. Its first child DD is at s+B_0, with magnitudes B_0-1 and c+B_0+2. After that DD, v=s+c+2B_0+4, j=J_0+1. The same ledger through SS then DS gives V=u+B_new and

    delta_new=B_new-B_0-a-1-W.

The archived indices are 3772 (parent DS), 3792 (child DD), 3852 (child SS), 3854 (child DS), 3864 (parent DS). All magnitudes, renewed deadlines, charge and W identity match exactly. Its exit X is negative, so the ordinary cone still fails; the one-phase buffered certificate passes and subsequent verification succeeds. This is an exact classification of the observed exceptional path, not a proof it is forced or that all such paths admit.

## 6. Archived bridge validation

For the multibuffer-admitted parents with a complete next own event after a DD or terminal double birth, 142 bridges checked: 121 DD, 11 D+, 10 D-. There are 75 DD reset endpoints, 67 DS endpoints, seven with multiple child events, 22 terminal singleton events in the intervening lists. In particular one D+->DD reset includes S- followed by S+, so the extra-charge drift genuinely occurs in the archived history. Every charge/time ledger, endpoint mode, first magnitude or singleton charge/deadline, deficit identity and reset reserve bound checked passes. Site 59 was checked separately (initial parent DS, rather than birth of a singleton by DD). The scan uses future observations only for verification, not for admission seed selection.

## 7. Remaining proof obligations

The two previous exceptional recorded mechanisms are now classified: site 89 is certified earlier using a two-phase cone; site 59 has an exact recovery ledger and buffered endpoint. The 17 other failed attempts fall in the previously identified DD recovery class. This does not prove all failed attempts terminate in an admissible site: DS exits can fail again, near-collision timers have not been excluded, and terminal magnitude exceptions and general right-hand guard separation remain unproved. Need a universal bound forcing every recurrent DS exit to pass a finite-horizon certificate, or another rank function that rules out infinite sequences of failed DS exits interspersed with finite DD chains. Need also establish global startup/injection/sweep compatibility and population bounds before concluding the asymptotic. No full-seed simulation or new reduced-map levels.

Reproduction: `python verify_multibuffer.py` and `python verify_multirenewal.py` in this directory. All scripts use Python 3 standard library and the inherited physical event census/literal rule. The preceding continuation ZIP is included unchanged.
