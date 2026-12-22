# One-sided RG: exclusion of the residual recurrent cycle

Continuation of SPATIAL_WAIT_CONTINUATION.md. All results are conditional on the inherited separated, protected grammar, coherent labeling, untouched cuts, interior ancestry at z0,z,P,Q and fixed-site asymptotics. No new trajectory levels were computed. The global target N(t)=4 sqrt(t/3)+O(log t) remains open. We analyze only the hypothetical infinite alternating A,C nonadmission tail at one fixed admitted parent. All normalized relations have errors o(1); exact physical timer inequalities are distinguished below. The computations verify strict limiting affine gaps, not the inherited physical hypotheses.

## 1. Notation and ancestry bounds

Use the preceding report's B0 box for beta,J, scale ratio S=phi^5, and j,mu,lambda,R' from new(beta,J). Let a=(z-z0)/b_next=j-lambda_old/S. Let G,v be the singleton magnitude and remaining lifetime entering z DS, normalized in next scale. Let q=Ulo/S and qhi=Uhi/S, where Ulo is inherited and Uhi=max_B0 (R'-2lambda-4mu-4j)/5, by g0>=mu+j and R'=2lambda+4g0+5u. Exact extrema give Ulo=.48145926882378..., Uhi=.66019413132399..., q=.04341315518764..., qhi=.05952966768518.... The input at z0 has preceding D-anchor age at least u_old/S>=q. The anchor for the input at z0 is the final D of the mandatory SS history in the preceding P_old->Q_old interval, as established in section 2 of the preceding report. Consequently its age is also at most (mu_old+u_old)/S. With Mhi=max_B0 mu=.3951246935102..., the upper age is q_age_hi=(Uhi+Mhi)/S=.09515803907306.... This uses the full preceding interval, not just u_old/S; its precise bound is needed below.

If z0 DD, the inserted singleton's initial lifetime H>=q; its ledger at z gives G=2a-W and v=H+Sigma+W-a. Sigma>=W gives

    G >= (3/2)a+q/2-v/2.                  (I)

If z0 DS, let G0,T be input singleton magnitude and remaining lifetime at z0. The earlier age bound gives 2G0+T>=3q. Its converted double has executed at least one own D by z, since the input at z is S. Then G=2a-T-W and v=G0+2T+Sigma+W-a. From G0+2T+2W >= (3/2)q+(3/2)(T+W),

    G >= (4/3)a+q-(2/3)v.                (II)

These bounds hold with arbitrary completed renewals and O(1) birth offsets. They do not require a quiet ancestry.

## 2. P DS impossible

The preceding theorem leaves only one own D between z DS and P DS. At P its right singleton has magnitude G_P=2j-v and lifetime v_P=G+2v-j. The mandatory SS budget (7) of SPATIAL_WAIT_CONTINUATION.md gives

    R' >= 2lambda+3mu+(25/2)G_P+(27/2)v_P
       = 2lambda+3mu+(23/2)j+(27/2)G+(29/2)v.

Substitute (I), discard the nonnegative remaining coefficient (31/4)v. The lower bound is 2lambda+3mu+(23/2)j+(81/4)a+(27/4)q. Its minimum excess over R' is .219408325496... . Substitute (II) instead, discard (11/2)v: the excess of 2lambda+3mu+(23/2)j+18a+(27/2)q over R' is at least .263224901495... . All gaps checked at four exact corners, replacing a by j-Lhi/S. Thus P DS impossible.

## 3. P DD: rightmost singleton ledger and active ancestry exclusion

By the preceding report P DD meets the quiet double converted by z DS; v>=j in normalized variables. For the exact physical time argument let z_phys be the time of z, j_phys=P_phys-z_phys, v_phys the lifetime inherited by that double. At P its first green is j_phys-1, its second G_phys+j_phys+2, and outer reservoir v_phys-j_phys+2. The DD trace inserts two singleton colonies. Name the immediate one M and the rightmost one O. M first expires at x=z_phys+2j_phys-1, while O's inherited deadline is e=z_phys+v_phys. Protected separation implies v_phys>j_phys. In normalized variables the charge of O relative to P is G+v; its deadline relative to z is v. The mandatory SS at x meets O singleton; let Sigma_O,W_O be its completed-renewal ledger and w its remaining lifetime at x. The second magnitude inherited by M is K=G+v+j+Sigma_O in limiting units. Therefore the exact limiting mandatory SS budget is

    R'=2lambda+3mu+10j+5G+5v+5Sigma_O+w.    (III)

Suppose O is active, i.e. at least one own event has completed before x. Its first S expiry is e<x. Its right partner Z is the same group immediately beyond the outer reservoir of the singleton entering z. z DS and P DD preserve that outer reservoir countdown and its right endpoint: both local trace boundary greens feed normally. Thus neither z nor P resets Z's age. If the singleton entering z was a DD birth at z0 with no own event, Z was regular at the z0 DD return, no later than z. Otherwise, if its last own event was a D, Z was D-anchored at that event s<=z. In an interior protected history a last S->D transformation without a completed D cannot present a singleton to z. A terminal S- as last own event leaves a terminal green as Z. A terminal green remains terminal until acted on from its left; an interior group retains a following reservoir at protected returns. These facts justify the older anchor for Z, conditional on the inherited cut and regular-return hypotheses.

If Z is an interior D at e, the old anchor gives its first green at least v_phys-1 (regular anchor is stronger). An SD at e therefore schedules O's own D at or after z_phys+2v_phys-1, strictly later than x=z_phys+2j_phys-1, since v_phys>j_phys. This exclusion is exact, including the limiting equality v=j; an asymptotic estimate alone would not suffice. O could not be singleton at x.

If Z is an interior S, its lower charge-age bound at its deadline V>=e implies that O's SS inherits second magnitude at least (3/2)v_phys-O(1). To be singleton at x it must complete the subsequent D; the gain is at least that magnitude, up to bounded offsets. Other completed gains nonnegative.

If Z is the terminal green with oscillator, the regular protected countdown gives its gain at least (3/2)(e-z_phys)-O(1): it feeds from the left every generation and from the right on alternating generations. The outer cut is untouched. For S+ the new D expiry is e+h+3, hence strictly later than x at late phases since h>=1.5v_phys-O(1), v_phys>j_phys. For S- the immediate singleton renewal gains h+5>=1.5v_phys-O(1). Thus terminal branches are also covered, conditional on the regular oscillator and protected terminal traces. An interior Z that was once regular but executes own events in the interval is handled by its inherited age inequality, not by assuming it remains quiet.

In every possible active singleton return of O at x, Sigma_O>=1.5v in the normalized limit. Then (III) implies

    R'>=2lambda+3mu+10j+5G+12.5v.

Apply (I) and v>=j: excess of 2lambda+3mu+20j+7.5a+2.5q over R' at least .180824873646... . Apply (II) and v>=j: excess of 2lambda+3mu+(115/6)j+(20/3)a+5q over R' at least .044290322091... . Contradiction in both. No active O ancestry possible.

## 4. P DD, quiet O: final exclusion

If O has not expired before x, then v>=2j in normalized units. Equation (III) requires R'>=2lambda+3mu+20j+5G.

If z0 DD, then G>=a+q: when quiet G=2a and a>=q; when active W<=a-H (the sum of completed waits fits between its first S and z), so G=2a-W>=a+H>=a+q. If z0 DS and at least one additional own renewal after the first D completed by z, then W<=a-G0-2T, since the first S expiry after the first D is z0+G0+2T. Thus G=2a-T-W>=a+G0+T>=a+1.5q. Either history gives R'>=2lambda+3mu+20j+5(a+q), whose strict excess over R' is at least .012444182150... .

The final quiet branch is z0 DS with only one own D before z, so G=2a-T and v=G0+2T-a, T<=a. The D anchor for the singleton presented at z0 is the final D of the mandatory SS history after P_old and before Q_old. Its age is at most (mu_old+u_old)/S <= q_age_hi (see section 1), because z0=Q_old+u_old*b_old. The two-sided age bound gives G0<=2q_age_hi. Therefore v<=a+2q_age_hi. The strict minimum of 2j-(j-Llo/S)-2q_age_hi over B0 is .065077905466... . Thus v<2j in the limiting system, contradicting the quiet O requirement v>=2j. The proof uses both ends of the older anchor interval; replacing its age by u_old/S alone would be invalid.

**Conditional cycle exclusion:** P DS is impossible, P DD with active O is impossible, and P DD with quiet O is impossible. By the inherited alternating A,C reduction and the intervening-z theorem, no infinite unsuccessful recovery at a fixed admitted parent can satisfy all the inherited hypotheses. This is a conditional eventual-admission/liveness result, not a proof of those hypotheses for the original seed or a bound uniform in spatial position. In particular, timer collisions, guard failure, lost spatial labels or failure of the inherited fixed-site asymptotic conditions are not ruled out.

## 5. Verification and scope

Run python verify_final_cycle.py with the inherited scripts. All 32 exact affine corner comparisons pass; display decimals are not used in sign tests. No new simulation or physical verification counts. The argument relies on all prior reductions, including the mandatory SS and older D-anchor geometry, and the untouched outer reservoir in the z DS -> quiet P DD trace. These are conditional local-composition assumptions; the global realization is not proved. Global guard/timer separation, unconditional frontier advancement, quantitative admission delays and counting remain open. The conditional exclusion of the final recurring reset cycle closes the inherited fixed-site liveness subproblem, assuming its hypotheses indefinitely. It does not establish uniform admission rates, the logarithmic remainder, or the main growth asymptotic.
