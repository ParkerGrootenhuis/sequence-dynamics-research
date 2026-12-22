# One-sided RG: mandatory SS and exclusion of the intervening DD

Continuation of TWO_CYCLE_ANCESTRY.md. Target N(t)=4 sqrt(t/3)+O(log t) is open. We work only in the hypothetical infinite late alternating A,C nonadmission tail at one fixed admitted parent, retaining the inherited protected separated grammar, coherent labels, untouched cuts, two-sided age inequalities, fixed-site Fibonacci asymptotics, and all previous necessary ancestry conditions. Every normalized equality below is up to o(1), with all local bounded offsets divided by a scale tending to infinity. A strict uniform gap in the limiting inequalities excludes the corresponding branch at every sufficiently late cycle. No new reduced-map trajectory or physical event was simulated.

## 1. Notation and mandatory SS timing

Use the prior report's A seed t,b, normalized beta,J and x. Q_old DS is followed by exactly one own D at z0=Q_old+u_old*b, the next left conversion tau DS, exactly one own D at z=tau+p0*b, the A child conversion r DS, and own D at P. Between P and the next Q the inserted/converted group executes exactly one SS and its subsequent D (also a first own D before that SS if P is DS). This is the mandatory SS theorem of the previous report. The next Q is DS and its right group undergoes exactly one D before tau_next. Denote the scale ratio by S=phi^5, where phi=(1+sqrt(5))/2. The normalized variables for the P->Q->tau_next bridge in the next scale b_next are

    j=J/S=(P-z)/b_next,
    mu=(J+beta)/S=(Q-P)/b_next,
    lambda=(2phi^2-x)/phi^3=(tau_next-Q)/b_next,
    beta'=beta/S+(3/phi+1+3phi^2-x)/phi^3,
    R'=5phi+6-3beta',
    x=(5phi+6-2beta-J)/phi^2-1.

At Q, let g0,u be the input singleton magnitude and lifetime. The simple Q ancestry gives

    J'=lambda+g0+u,
    R'=2lambda+4g0+5u,
    g0=5J'-3lambda-R', u=R'+2lambda-4J'.             (1)

The mandatory SS adds a stronger lower bound on g0. If P DD with input double first magnitude h, its right singleton's first S is at P+h. It executes SS, waits w to its D, and is S at Q. Thus h+w<=mu and g0=2mu-w>=mu+h>=mu+j (D anchor z). If P DS with input singleton magnitude G and lifetime v, its first D is at P+v, first S at P+G+2v, then SS with wait w. Thus G+2v+w<=mu and g0=2mu-v-w>=mu+G+v>=mu+1.5j, using 2G+v>=3j. In either case g0<=2mu. Consequently

    (R'+3lambda+mu+j)/5 <= J' <= (R'+3lambda+2mu)/5.   (2)

Also the previous simple ancestry gives (R'+lambda)/4 <= J' <= (R'+2lambda)/4. These are necessary conditions, not a sufficient physical return map.

## 2. Multi-cycle interval refinement

Start with inherited independent intervals for beta,J (Jlo=(Rlo+lambda_min)/4, Jhi=(Rhi+2lambda_max)/4). Compute affine extrema of the next beta, and lower and upper J' expressions in (2) and the previous age bounds, at the four corners of this rectangle. Intersect with the current intervals. Repeat four times. Every fixed number of updates is valid on a sufficiently late tail, or equivalently on its limiting accumulation states (bounded variables and errors tending to zero). Exact arithmetic yields the following outward rational box:

    2.298 <= beta <= 2.305,
    2.033 <= J <= 2.077.                               (3)

The exact four-update endpoints before outward rounding are approximately 2.2981090458, 2.3044339411, 2.0331088035, 2.0764263343. The script verifies strict enclosure; floating point is used only to display results. In particular each preceding cycle's age and Q->z0 wait obey

    0.799362680866... <= lambda_old <= 0.804592537604...,
    u_old >= U=0.481459268824... .                      (4)

The u lower bound is the minimum of (R'-2lambda-8mu)/5 on (3), by (1) and the upper bound in (2). The normalized age at z relative to z0, in the next scale, is

    a=(z-z0)/b_next=(J-lambda_old)/S=j-lambda_old/S.    (5)

Indeed z0=Q_old+u_old*b, tau=Q_old+lambda_old*b, and z=tau+p0*b, with p0=J-g, g=2lambda_old-u_old. The right partner at z is D-anchored at z0: tau DS only converts the group on the immediate right of the C child, leaving that group's own right partner untouched. Similarly the right partner at z0 is D-anchored by the final D following the mandatory SS in the preceding P_old->Q_old interval; that event lies before Q_old, so its age at z0 is at least u_old*b. These are the same ordered-cut arguments as in the inherited P,Q analysis. All groups here are interior under the inherited geometry. Define a_lower=j-Lhi/S, where Lhi is the exact upper age in (4).

## 3. Budget at the mandatory SS between P and Q

Everything in the following formulas is normalized in the next scale; event-time differences are measured from P unless noted. If P DD, write h,k for its input right double magnitudes and v for that double's remaining lifetime. The immediate inserted singleton expires at P+h. Its next right singleton O is born with initial charge relative P equal to k+v and deadline P+v. At the required SS with O at P+h, O has deadline V=P+h+w, and the renewal premium Sigma>=W gives its charge gain at least (h+w-v)/2 (also valid if the right-hand side is negative). The inherited second green at the D at V is therefore

    K >= k+1.5h+v/2+w/2.

The mandatory SS history yields g0=2mu-w, u=h+K+w-mu. Substitute into (1):

    R'=2lambda+3mu+5h+5K+w
       >=2lambda+3mu+12.5h+5(k+v/2)+3.5w.             (6)

If P DS, write G,v for input S magnitude and lifetime. Its own D at P+v anchors the partner of the subsequent SS at P+G+2v. The inherited second green K>=1.5(G+v)+w/2 by the age lower bound. Now g0=2mu-v-w, u=G+2v+K+w-mu, so

    R'=2lambda+3mu+5G+6v+5K+w
       >=2lambda+3mu+12.5G+13.5v+3.5w.                (7)

The time inequality G+2v+w<=mu is also necessary. In (6) and (7) we deliberately retain the second-green and reservoir terms lost in the earlier scalar budget.

## 4. Exclusion of z DD

Suppose z is DD. It inserts a right singleton of first lifetime H>=a by the D anchor z0. Its next right partner is a regular anchor at z+O(1). After the first S-D renewal the next singleton deadline is at least z+2.5H, by the inherited regular-anchor age bound; 2.5a>j ensures there cannot be another S before P. This is a bound on the NEXT deadline, not a claim that the first renewal cannot complete before P. We split P's two possible types.

### P DS

If the inserted singleton remains quiet, its magnitude at P is G=2j. Equation (7) gives R'>=2lambda+3mu+25j, with strictly positive contradiction gap 0.158128725497... .

If it completes an S-D renewal before P, with accumulated charge gain Sigma and waiting w0, its S magnitude and lifetime at P are G=2j-w0, v=H+Sigma+w0-j. Thus G+2v=2H+2Sigma+w0. For SD, w0>=H and Sigma>=w0, so G+2v>=5H. For SS, Sigma>=1.5H+w0/2, so the same lower bound holds. But 5a>mu by a uniform gap 0.162669942943... . This contradicts the mandatory SS timing G+2v<=mu. Therefore P cannot be DS.

### P DD

The z-created singleton must be an unexpired double after its first S event at z+H. At P its first magnitude is h=j+H. If that S was SS, the inherited second magnitude at its eventual D is >=1.5H+(V-(z+H))/2, from the regular anchor lower bound. At P this implies k+v/2>=1.5H+(j-H)/2>=1.5H. Then (6) implies R'>=2lambda+3mu+12.5j+20H, contradicting the minimum gap 0.081993665678... . So the first S must be SD.

For SD let M be the first magnitude of its right double at z+H. M>=H by regular-anchor lower bound. At P, k=j-H and v=H+M-j. Therefore k+v/2=(j-H+M)/2>=j/2. Equation (6) implies

    R'>=2lambda+3mu+15j+12.5H.                       (8)

If z0 was DD, the singleton created there had first lifetime at least u_old/S in next scale, by the preceding D anchor. To be double at z it must have undergone an S, with nondecreasing charge, so H>=a+u_old/S. If z0 DS and its right double has already undergone its first D by z, to be double again it must have undergone S, and its charge after that D relative z0 is at least 1.5u_old/S by the age lower bound. In either case H>=a+U/S. Substitution in (8) contradicts the minimum gap 0.252206106235... .

The remaining case is z0 DS with a quiet unexpired right double at z. Write G0,T for its input singleton magnitude and lifetime at z0. Then H=a, second magnitude at z is G0+a, and remaining lifetime is T-a>0. The DD at z creates the immediate singleton (expiry z+a) and a rightmost singleton with charge relative z equal to G0+T. At the required SD at z+a, the latter is double, whose first magnitude M>=G0+T+a by the nondecreasing-charge ledger. Thus (6) with k=j-a,v=a+M-j implies

    R'>=2lambda+3mu+15j+10a+2.5M
       >=2lambda+3mu+15j+15a+2.5(G0+T-a).

The prior D anchor at z0's input gives 2G0+T>=3u_old/S. Since G0>=0,T>=a,

    G0+T-a >= (3u_old/S-a)/2.

Therefore

    R'>=2lambda+3mu+15j+(55/4)a+(15/4)u_old/S.         (9)

Substituting a>=j-Lhi/S and u_old>=U, the minimum of the right-hand side minus R' on the entire rational rectangle (3) is strictly positive: 0.010797788077... . This is the final contradiction. All comparisons are exact in Q(sqrt(5)); no choice of a floating-point tolerance is involved.

**Conditional theorem:** z is DS at every sufficiently late cycle of the hypothetical infinite alternating tail. Both DS and DD possibilities at P were analyzed. Terminal branches excluded by inherited interior cuts. This does not exclude recurrence itself.

## 5. Further ancestry restriction between z and P

With z DS, its newly converted right double inherits lifetime v_z and input singleton magnitude G_z, with 2G_z+v_z>=3a. If its first D occurs before P and is followed by S, that S occurs at z+G_z+2v_z. Its partner is D-anchored at z+v_z. A subsequent SD would complete D no earlier than z+2G_z+3v_z>=z+3a>P. If SS, the renewed singleton deadline is no earlier than z+2.5G_z+3.5v_z>=z+3.75a>P. Thus no second completed cycle can be followed by another S before P.

If P DS following a completed extra SS, its input lifetime is at least 3.75a-j. But twice this lifetime exceeds mu by a uniform gap 0.072952531122...; mandatory SS timing is impossible. Hence P DS can occur only after exactly one own D of the z-created double.

If P DD after a first own D and S, the right double has first magnitude h=j+G_z+v_z. At P its second magnitude k and remaining lifetime v satisfy k+v/2 >= (G_z+v_z)/2: for SD use its right partner's first magnitude >=G_z+v_z and nonnegative elapsed waiting time; for SS use the stronger lower age bound on its inherited second magnitude. By (6), R'>=2lambda+3mu+12.5j+15(G_z+v_z)>=2lambda+3mu+12.5j+22.5a. The minimum contradiction gap is 0.358907245142... . So P DD must meet a quiet, still-unexpired DS-created double from z.

**Remaining P ancestry:** z DS; either no own event before P DD, or exactly one own D before P DS. In both cases the mandatory SS after P still occurs. No claim that these two cases are themselves physically compatible with infinite recurrence.

## 6. Verification and next target

Run python verify_spatial_wait.py in this directory. It imports verify_two_cycle_constants.py and verify_age_constants.py, reproduces four exact interval refinements, proves strict rational enclosure, computes the age and wait extrema, and verifies 36 strict affine corner comparisons. The exact bounds permit all normalized o(1) errors on a fixed-site late tail. The output spatial_wait_verified.log records the comparisons. The narrowest new decisive gap is 0.010797788077...; it would not suffice to verify merely a midpoint or use a rounded estimate of the constants. The proof depends on the earlier two-cycle mandatory SS theorem and its D-anchor geometry; it is not an independent re-proof of that chain. No new simulation or empirical count.

Next target: constrain z0 and the two P cases using the inherited rightmost singleton at P DD and the right partner of the mandatory SS following P DS. The main global obstacles (timer separation/guard closure, unconditional frontier admission, uniform quantitative counting) remain. The refined interval is for the hypothetical late fixed-site recurrent tail only and is not a uniform-in-site estimate for actual transients.
