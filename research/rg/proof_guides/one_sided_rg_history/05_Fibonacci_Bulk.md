# One-sided RG — exact Fibonacci bulk hierarchy

## Scope and status
Continuation of `One_Sided_RG_Local_Event_Catalogue_Handoff.zip`, preserved unchanged. The rule, R1 seed, 50M simulation endpoint, and protected quadratic/geometric boundary clocks are unchanged. No new full-trajectory simulation beyond 50M. This update discovers exact quadratic bulk profiles, proves their arbitrary-level protected interface dynamics and a uniform deadline-separation inequality, and checks the formulas against archived snapshots and local event words. It does **not** prove the global normal form or the exact population asymptotic. The all-time injection of the profiles at the left, and the behavior near the right boundary, remain open.

## 1. General isolated leftward singleton sweep (all parameters)
Use positive magnitudes G_a for green. Consider a double colony G_a G_b followed by (R1,R2) and a singleton G_c, with the two outside reservoirs protected for three generations. Assume a,b,c>=2, a!=b. Both external greens feed from the outside of the guards, and no interference occurs there (equivalently use explicit guarded finite words with endpoint greens and outside reservoir magnitudes >=5). The central trace is

    G_a G_b R1 R2 G_c
 -> G_(a+1) G_(b+1) G2 G_(c+2)
 -> G_(a+2) R_(b+1) R2 G_(c+3)
 -> G_(a+4) R1 R_b G2 G_(c+5).

The two surviving red singletons at step 3 are b and 1; their reproduced word (1,b,1,1) has its final ones fuse. All sign/equality decisions are valid for the stated range; outside guards stay intact and their bounding greens remain feeding. Thus a singleton moves left through one double, with the outgoing double on its right having a newly created G2. No extra generic pairwise separation assumption is required for this particular map. The test script checks 448 small examples with the independent literal reference.

Take a train of m>=1 doubles (G_(a_i),G_(b_i)), i=0..m-1, with a singleton G_c on its right; one reservoir (1,B_i) follows each double. At reference time zero let D_i=B_i-2 be its absolute expiry time. Assume initial positive green magnitudes >=2, a_i!=b_i, D_i-D_(i+1)>=3, D_(m-1)>=0; the two external guards are protected until T=D_0+3. Suppose 2D_i+b_i+1>=T for each i. Then the entire isolated train sweeps once, from right to left, at the original deadlines D_i, returning after T steps. The new expiry dates are

    D'_i = 2 D_i + b_i + 1.

The leftmost cell is now a singleton G_(a_0+D_0+4). At position i=1..m-1 the new double has magnitudes

    a'_i = T-D_(i-1)-1,
    b'_i = T+a_i+D_(i-1)-D_i.

At position m they are T-D_(m-1)-1 and c+D_(m-1)+T+2. These identities follow by tracking the three-step swap and the intervening countdown (double greens increase by one per step; singleton greens by two). The assumptions ensure no previously renewed gap expires before T, and no adjacent events overlap. This is an induction on the right-to-left event order, with the explicit guard realization providing a literal model. The script checks 600 independently generated complete guarded trains.

For an arbitrary absolute reference time use double green intercepts L_i=a_i-t, R_i=b_i-t. On the interior of a completed sweep:

    D'_i=2D_i+R_i+1,
    L'_i=-D_(i-1)-1,
    R'_i=L_i+D_(i-1)-D_i.

Let s_i=D_i-D_(i+1), u_i=L_(i+1)-L_i, v_i=R_(i+1)-R_i. Then s'_i=2s_i-v_i, u'_i=s_(i-1), v'_i=u_i+s_i-s_(i-1). Define p_i=s_(i-1)-u_i, q_i=s_i-v_i. The spacing margins obey p'_i=q_(i-1), q'_i=p_i+q_i, and s'_i=s_i+q_i. The cone p_i,q_i>=0 is preserved in the interior under the formal completed sweep map, and spacings cannot decrease. If D has constant spatial second difference +6, L and R have second difference -6, then p,q are spatially constant and follow (p,q)->(q,p+q). The profiles retain their curvatures. This is a statement about legal sweeps, not a proof every arbitrary configuration makes such a sweep.

## 2. Exact profiles in a charge coordinate
At a recorded regular state let A(t) be the prior left-clock advancement, and let x=A(t)-h, where h counts all nonoscillator greens strictly to the left of a colony. Moving right across a double decreases x by 2, moving right across a singleton decreases x by 1. A profile double of level j at x has magnitudes t+L_j(x), t+R_j(x); its following reservoir is (1,D_j(x)-t+2). The base profiles, discovered from the archive, are

    D_0(x)=(3x^2+158x+716)/4
    L_0(x)=(-3x^2-106x-584)/4
    R_0(x)=(-3x^2-30x+24)/4.

The all-level polynomial recurrences are

    D_(j+1)(x)=2D_j(x-1)+R_j(x-1)+1
    L_(j+1)(x)=-D_j(x+1)-1
    R_(j+1)(x)=L_j(x-1)+D_j(x+1)-D_j(x-1).

They follow from the completed sweep formulas and the charge coordinate: after a singleton has swept across two consecutive doubles, the second double's charge increases by one (the preceding double became a singleton). The definition is valid for any j>=0, and integer on x congruent to j modulo 2; integrality follows by induction from the x+/-1 shifts. A singleton S_j(z) between level j to its left and level j+1 to its right has magnitude

    2t + L_j(z) - D_j(z) - 2,

and following reservoir (1,D_(j+1)(z+1)-t+2). It represents a singleton formed at D_j(z)+3 and not yet moved at D_j(z+2). This is the exact interface formula whenever the neighboring cells and guards match, not a global assertion. A leftward swap at t=D_j(x) across the level-j double at x and S_j(x-2) sends them to S_j(x) and level-(j+1) double at x-1; the newly created gap has absolute date D_(j+1)(x+1), and the right double's outgoing gap remains the former singleton's date D_(j+1)(x-1). All these are identities by the three-step rule and the polynomial recurrence. The charge coordinate is unaffected by unrelated events to the left only if their total green-count change is exactly the scheduled A change (or if one uses a local charge origin with the corresponding shift). Do not assume that global property without proving it.

## 3. All-level separation theorem
Write translated profiles D,L,R at x=j+y. Introduce

    P=D+L, Q=D+R+1, K=D(y+2)-D(y), G=Q-K, H=G-K-6.

In the shifted coordinate the next level is (D+Q,-D(y+2)-1,L+K). Thus

    P'=G-1,
    Q'=P+Q+K+1,
    K'=K+q,
    G'=P+G+K+1-q,
    H'=H+P+K+1-2q,

where q=Q(y+2)-Q(y), p=P(y+2)-P(y)+6. Since K(y+2)-K(y)=6, p'=q, q'=p+q. Base p=32, q=64, so p_j=32 F_(j+2), q_j=32 F_(j+3) for F_1=F_2=1. The base quantities are

    P0=13y+33, Q0=32y+186, K0=3y+82,
    G0=29y+104, H0=26y+16.

K_j=3y-14+q_(j+1) by summation. For all y>=0, H0>=16 and H1=42y+4>=4. For j>=1 assume H_(j-1),H_j>=4. Then P_j=G_(j-1)-1>=K_(j-1)+9, hence

    P_j+K_j+1-2q_j >= 6y-18+q_(j-1)>=46.

Thus H_j>=4 for every j>=0,y>=0. In the original coordinate this yields the all-level exact inequality

    D_(j+1)(x+1) - D_j(x+4) >=4   (x>=j).

Also D_j(x+2)-D_j(x)=K_j>=82. The quantity G_j=H_j+K_j+6 is at least 92 (indeed at least 104 by the G recurrence); it measures the right guard margin D_(j+1)(x+1)-D_j(x+2). Positivity and distinctness of the event greens hold: at expiry a=P>=2, b=Q-1>a, since at the next level b'-a'=P+2K+1>0. The singleton S_j(x-2) has magnitude >=2, because it was formed at D_j(x-2)+3 with magnitude P_j(x-2)+4 and then grows by two. For x>=j+2 with correct parity, the left guard has expiry D_j(x+2) and the right guard D_(j+1)(x-1), both safely beyond the 3-step event, provided they are present with the indicated boundary greens and not disturbed externally. The inequality also ensures the previous-level wave has passed the neighboring position before the next-level wave arrives, when those waves are present. This proves all-level local compatibility and bulk spacing; it does not prove the surrounding profiles are present along the true R1 orbit. The symbolic verifier checks the identities and induction arithmetic exactly, plus 483 large-parameter literal interface examples at 69 levels.

## 4. Census against archived 50M trajectory
`bulk_profiles.py` checks 52 regular checkpoints after 2082 and every recorded leftward-swap island from the prior catalogue. Among 137049 doubles, 136514 match all three polynomials at their actual charge coordinate, with unique j>=0 and x>=j. Matched levels are nondecreasing spatially. All 1036 singleton cells between two matched doubles match consecutive levels and the exact singleton formula including outgoing deadline. There are 1052 quadratic trains of at least 3 doubles, 136397 doubles in them; every one has margins (32 F_(j+2),32 F_(j+3)). Levels 0..22 occur. Of 50286 archived leftward interior swaps (including delayed island starts), 46085 match the exact scheduled date and all three event-green magnitudes. Remaining 4201 are listed, not claimed covered.

All 535 unmatched checkpoint doubles lie within the first 10 colony positions or last 17 positions (zero-indexed distances <=9 and <=16, respectively, measured from the nearer half's endpoint). At most 14 unmatched doubles at any checkpoint; at 50M exactly 9 unmatched of 4056. This is a finite observation, not an all-time boundary zone invariant. `boundary_zones.csv` gives the per-checkpoint counts. `scan_trains.py` independently checks spacings and sweep preconditions in sampled trains: 1140 trains >=3 doubles; 1052 satisfy the quadratic profiles and spacing cone (136397 of 136761 train doubles), 1094 pass the numerical whole-sweep deadline/guard-date conditions (136368 doubles). Numerical guard dates alone do not guarantee external noninterference. No new global simulation was performed.

## 5. Why this helps prove the coefficient
The bulk event S_j swaps through a double without changing green-count charge or singleton count. The hierarchy has only logarithmically many possible levels in its valid range x>=j: D_j(j) grows at least geometrically since D_(j+1)(j+1)=D_j(j)+Q_j(0), Q_j(0)>=K_j(0)>=q_(j+1)-14. A level j>=1 double with positive left green requires t>=D_(j-1)(x+1)+2 >= D_(j-1)(j-1)+2 by the left-intercept formula. Thus j=O(log t), an exact consequence for matched profiles. If a global normal form with bounded endpoint zones and one ordered block of each level separated by one singleton is proved, its bulk singletons number O(log t). This does not by itself bound unmatched singletons or prove the global normal form. Together with the prior protected clocks, localized negative-charge corrections O(log t), and bounded or o(sqrt t) excursion errors, it would imply N_t=4 sqrt(t/3)+O(log t) if all correction bounds are O(log t) and bounded excursion errors (or the weaker asymptotic with o(sqrt t) errors).

## 6. Next proof targets
- Derive injection into the level-0 polynomial profile from the left 13-token quadratic clock and the few following unmatched cells. Check that external events do not change the charge coordinate to its right except the scheduled clock increments.
- Derive a moving finite-parametric right-end closure where x<j or the next wave is not yet present, preserving the bounded endpoint zones and the geometric tail clock. The reverse recurrence produces a few matches for level -1 (17 additional doubles in an exploratory check); this is not needed for the stated bulk theorem and not a proved left-zone description.
- Prove all-time profile order, one singleton per level interface, and noninterference between the boundary zones and bulk. Handle simultaneous events and nonregular excursion bounds. The small finite unmatched zones are encouraging, not a certificate of closure.
- Only then apply the earlier exact population balance to obtain the coefficient and the global growth polynomial. No global growth constant is claimed here for R1.

## Reproduction
Python 3 and SymPy. Run `python verify_bulk.py`. Run `python bulk_profiles.py checkpoints_50m.txt island_words.txt` and `python scan_trains.py checkpoints_50m.txt`. The two raw input files are included here for convenience; original previous archive preserved unchanged. The new CSV/log outputs and reference.py are included. `verify_bulk.py` is an independent literal implementation cross-check plus symbolic identity verifier, not a standalone certificate of global closure. The explicit proofs above justify the all-parameter local results. The primary simulation is inherited, not independently repeated in full. Initial random-test generator once allowed equal adjacent greens, violating the distinctness hypothesis; corrected to produce valid input words before rerunning. The observed exact coefficient is still a conjecture for the original R1 seed.
