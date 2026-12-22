# One-sided RG: a conditional uniform growing-strip theorem

Continuation of `One_Sided_RG_Perturbation_Conservation_Handoff.zip`, preserved unchanged. This update removes the fixed-width limitation of the preceding perturbation estimate, conditional on explicit admission bounds and protected sweeps. It does not prove the far-right injection or singleton-arrival mechanism, the global glue, or even the unconditional growth constant 1 for the original R1 seed. No new full-seed simulation.

## 1. Exact weighted induction

Use the prior notation: j is Fibonacci entry level, i is the perturbed column (virtual cell 0 included), z_i is its first level, K_i=d_i+l_i+r_i, and q_j=32 F_(j+3). The preceding protected sweep equations give

    d_i(j+1)=d_i(j)+K_i+d_(i-1)(j-1),
    l_i(j)=-d_(i-1)(j-1),
    r_i(j)=K_i-d_i(j)-l_i(j).

These are used only where the column is present and the sweep is legal. For i=0 take d_0=2j+3,l_0=0,r_0=-2j-1. Assume new columns are admitted consecutively with their preceding column present at z_i-1, with the indicated l_i identity at admission, and satisfy the two numerical admission bounds

    E_i(j)=800*(7/5)^j*2^i,
    |d_i(z_i)| <= E_i(z_i),
    |K_i| <= (3/70)*E_i(z_i).

The second bound holds at later levels with E_i(j) since E increases. All 24 previous columns satisfy these conditions. Since E_(i-1)(j-1)=(5/14)E_i(j), the scalar recurrence implies

    |d_i(j+1)| <= [1+3/70+5/14] E_i(j) = (7/5) E_i(j)=E_i(j+1).

Cell 0 obeys the bound directly (its ratio of successive deadline errors is at most 9/7 for j>=2). This proves the envelope by induction for any number of admitted columns. The remaining error components satisfy |l_i|<=E_i and |r_i|<=3 E_i, hence |r_i-l_i|<=4 E_i. The actual l/r bounds are tighter; these coarse bounds suffice.

For i<=floor(j/8)+2, using (23/21)^8>=2 gives

    E_i(j)<=3200*(23/15)^j.

The nominal Fibonacci ratios q_(j+1)/q_j stay in [8/5,13/8] for j>=2 (check the initial ratio and invariance under x->1+1/x). At J=202, exact rational arithmetic checks 3200*(23/15)^J <= q_(J+2)/1000. The ratio of envelope growth to the lower Fibonacci ratio is 23/24<1, so this holds for all later levels. In addition 3j^2<=q_(j+2)/1000 for all j>=202, by the same induction. Thus the error is uniformly small relative to the nominal spacing, not merely for a fixed i. The width bound itself can be deduced from positive birth countdowns (section 2).

## 2. Normalized nominal deadlines; automatic width bound

Let T_j=D_j(j+10), Q_j(y)=D_j(j+y)+R_j(j+y)+1, S_j=Q_j(8)-q_(j+1), u_j=S_j/q_(j+2). The previous profile identities give Q_j(y)=Q_j(8)+(y-8)q_j/2 and S_(j+2)=S_(j+1)+S_j+q_j. The nominal depletion time of cell i minus entry time, and its perturbed version H_i(j), are

    H_i(j)=h_i(j)-T_j=S_j-i*q_(j+2)+3i^2-7i-10+d_i(j).

Let w_j=u_(j+1)-u_j. The exact normalized recurrence is

    w_(j+1)= -(q_(j+2)/q_(j+4))*w_j + q_j/q_(j+4).

The interval [9/100,1/8] is invariant: the lower endpoint estimate is (8/13)^4-(5/8)^2/8 >=9/100 and the upper is (5/8)^4-(8/13)^2*(9/100)<=1/8. The base w_3 lies in this interval, and u_3=779/336>0. Thus these bounds hold for all j>=3. They follow exactly from the nominal recurrence, not a fit.

Suppose at level 202 the existing strip obeys the width bound (the saved reduced state does). For each future birth require H_i(z_i)>=3; this is a positive countdown at time T_j+3, not a new global reachability assertion. If a first forbidden column i=floor(j/8)+3 appeared at level j>=202, it must be a new column since the width bound is nondecreasing. Then i>=j/8+17/8, while u_j<=u_3+(j-3)/8. The doubled envelope at this first forbidden index gives |d_i|<=2q_(j+2)/1000; also |3i^2-7i-10|<=3j^2<=q_(j+2)/1000. Therefore

    H_i(j)/q_(j+2) <= u_3-5/2+3/1000 < 0,

contradicting the admission countdown. Since columns are consecutive, this excludes any first violation. Thus no independent asymptotic width hypothesis is needed if admission size/charge and positive countdown are established. The previous finite-width assumption is genuinely replaced by an all-width conditional induction. This argument does not show that a new column will be admitted or that a singleton reaches it.

## 3. Uniform internal guards after admission

For j>=202 and all allowed i, write q=q_(j+2). For each cell its relative error |d_i|/q is at most 1/1000. The nominal formulas from the preceding handoff give

    h_(i-1)-h_i=q+10-6i+d_(i-1)-d_i,
    A_i-2=i*q_(j+1)+13i-3i^2+l_i,
    B_i-A_i-1=Q_(j-1)(8)-i*q_(j-1)+2q_(j+1)-q_j+9-6i+r_i-l_i.

Here A_i,B_i are the actual green magnitudes at T_j+3. The first is >= (1-3/1000)q>=3; the second for i>=1 is >= (8/13-2/1000)q>0, and for virtual cell 0 it is zero. For the third, the lower bound on normalized deadline increments implies Q_(j-1)(8)/q_(j-1) >= (8/5)^2*(9/100)*(j-4) >=j/5 >= i, for j>=202. The remaining terms are >= (8/13-5/1000)q>0. This proves positive distinct green magnitudes and internal deadline separation for every column, including arbitrarily many future births.

For a retained cell compare its normalized countdown across adjacent levels:

    H_i(j+1)/q_(j+3)-H_i(j)/q_(j+2)
      >=9/100-1/1000-2/1000 >0.

This follows from the normalized recurrence, the absolute bound on P_i=3i²-7i-10 (its normalized change is bounded by |P_i|/q_(j+2)), and the two error envelopes. Since q increases, H_i>=3 at admission implies H_i>=3 at every subsequent level. Old columns already have positive countdowns at the base, verified in the saved reduced state and by the preceding fixed-column certificate. Finally T_(j+1)-h_0=q_(j+2)+7-2j>=3 for all j>=202. Every retained column has h_i<=h_0 by the spacing inequality. Renewed deadlines stay beyond T_(j+1)+3 by the same countdown argument at the next level.

These are uniform internal arithmetic guards for a growing train, given admission and the formal recurrence. The existing three-step sweep theorem can be applied if the far-right supplies the necessary singleton at the rightmost deadline and exterior guards remain protected. This is not a proof of those dynamical hypotheses, and it does not cover unrelated exceptional suffix dynamics. The first 201 levels retain their prior finite/fixed-column verification scope.

## 4. New reduced-map tests (not global simulations)

Starting from the saved U_201, `extend.py` applies the inherited guarded suffix map with arbitrary-precision integers and checks the interface error law, every retained cell's sweep recurrence, all admission inequalities and the positive countdown. The time-limited run completed 59 additional transitions through U_260. Six new columns i=24..29 entered at j=209,218,228,237,247,256. The suffix has 465 organisms and 30 leading formal columns (including the virtual cell). Scheduled T_260=16833341247260161649757575083025389097452020178550996141449. This is a reduced-map date, not an independently verified full R1 generation. `extension.csv` and `extension_entries.jsonl` contain all completed outputs. The intended loop to level 281 was stopped after 15 seconds; no assertion failure was recorded. No claim about the incomplete next transition. `verify_uniform.py` checks exact finite bases and bounds, and cross-checks nominal identities over a finite grid. The infinite conclusions follow from the displayed mathematical induction, not from the finite grid. All previous archive data preserved unchanged.

## 5. Remaining proof tasks

The key new sufficient birth bounds are now explicit: a new column must have |d|<=800*2^i*(7/5)^z, |K|<=(3/70) of that envelope, positive countdown, and its predecessor's prior deadline must give its left-intercept error. Prove these from far-right dynamics, along with correct singleton arrivals and exterior noninterference. The width then follows automatically and all internal timing inequalities hold. Still need control of the entire exceptional suffix's charge, singleton count, event excursions and global left/bulk/right gluing/startup. The proposed coefficient remains 4/sqrt(3); the stronger O(log n) remainder and even the exponential growth polynomial x-1 are not unconditionally established for R1. A weaker poly(log n) bound on exceptional contributions would suffice for the asymptotic coefficient. No new bound on the global sequence is claimed in this update.

Reproduce in this directory with Python 3: `python verify_uniform.py`, `python extend.py` (the latter writes new outputs and attempts more levels than completed here). The preceding archive contains the previous proof and reference implementation. All new arithmetic uses exact Python integers or Fraction.
