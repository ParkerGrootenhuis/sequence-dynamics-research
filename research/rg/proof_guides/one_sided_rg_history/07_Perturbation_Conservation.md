# One-sided RG: conserved perturbations and all-future protected strip certificates

Continuation of `One_Sided_RG_Left_Injection_Right_Suffix_Handoff.zip`, included unchanged. No new full R1 trajectory simulation. The global asymptotic and even unconditional subexponential growth remain unproved. This update gives an exact polynomial model of the perturbed leading right-suffix train and finite-to-infinite arithmetic certificates for its protected continuation. It does not prove that the far right supplies the required singleton forever.

## 1. Notation and perturbation evolution

Use the original one-sided RG rule, R1 seed, nominal quadratic profiles D_j,L_j,R_j, and entry times T_j=D_j(j+10) from the preceding archive. In translated coordinates y=x-j, use Q_j(y)=D_j(j+y)+R_j(j+y)+1 and K_j(y)=D_j(j+y+2)-D_j(j+y)=3y-14+q_(j+1), q_j=32 F_(j+3). Q_(j+2)=Q_(j+1)+Q_j+q_j, valid at every fixed integer y by the preceding polynomial identities (including negative y as algebra, not as a global profile assertion).

At entry U_j, x=j+10, the nominal double at x is followed by an irregular singleton at x-2. Its magnitude error is delta_j=-(2j+1), and outgoing deadline error epsilon_j=2j+3, in all archived/reduced entries j=3..201. Its first repair at T_j+3 creates a virtual cell i=0 at nominal level j+1, coordinate x-1, with deadline, left and right intercept error vector (d_0,l_0,r_0)=(2j+3,0,-2j-1). Subsequent consecutive doubles in U_j have indices i>=1, coordinates x-1-2i. Their error vectors are measured relative to the nominal level j+1 profile, even for negative translated y. Stop at the first singleton. These are local coordinates; do not silently equate them to a global charge coordinate in the presence of exceptional events.

Subtract the nominal sweep identities from the actual protected sweep identities:

    d_i(j+1)=2 d_i(j)+r_i(j)
    l_i(j+1)=-d_(i-1)(j)
    r_i(j+1)=l_i(j)+d_(i-1)(j)-d_i(j).

Hence the charge K_i=d_i+l_i+r_i is conserved along a cell undergoing such a sweep (distinct notation from the nominal spacing K_j(y)). The scalar recurrence is

    d_i(j+1)-d_i(j)=K_i+d_(i-1)(j-1)  (i>=1).

After a protected sweep of cell 0 the outgoing singleton's magnitude error is l_0-d_0, and its following deadline error is 2d_0+r_0. Thus the interface error pair has the exact map (delta,epsilon)->(-epsilon,2epsilon+delta); delta+epsilon=2 is invariant, giving delta'=delta-2 and epsilon'=epsilon+2. In particular the observed linear laws are preserved under the specified sweep and do not require a numerical fit. **This is conditional on the sweep occurring.**

Replay U_3 through U_201 with the original guarded suffix map, matching every one of the 20 full-word suffix checkpoints (j=3..22) and the final saved reduced U_201. Extract the leading consecutive train. There are 2627 cell entries including virtual cell 0, 2405 applicable adjacent-level transitions for i>=1, all exact matches. Width grows from 2 to 24 (including virtual cell 0). No extra full-seed replay was performed. The complete reduced suffix snapshots are saved as entries.jsonl.

## 2. Polynomial error hierarchy

For every fixed cell i, once its initial vector is fixed and the protected sweeps continue, d_i(j) is a polynomial of degree i+1 with leading coefficient 2/(i+1)!, by induction on the scalar forward difference recurrence. With n=j-i, the shifted variables satisfy a simple triangular discrete integration rule Delta dtilde_i(n)=K_i+dtilde_(i-1)(n). Store exact polynomials in Newton's binomial basis about each cell's first observed level. Their coefficients follow from forward differences of K_i+d_(i-1)(j-1), not from least-squares fitting. All 2627 entries match these polynomials; the 24 formal polynomials and charges are in perturbation_polynomials.json. For virtual cell 0 the polynomial origin is 2 to allow the first recurrence at j=3.

Cell 1, first observed at j=3, has K_1=-175 and

    d_1(j)=j^2-175j-253,
    l_1(j)=-2j-1,
    r_1(j)=-j^2+177j+79.

For any fixed finite set of columns the errors are polynomial in j, while Fibonacci margins are exponential, so relative errors vanish. This argument is not uniform in a growing strip width. The initial charges of future cells beyond i=23 are unknown; there is no all-width conclusion.

## 3. All-future arithmetic certificate for the 24 fixed formal columns

Let h_i(j)=D_(j+1)(j+9-2i)+d_i(j), y_i=8-2i. This is the proposed depletion date after first repair. Let A_i,B_i be the proposed two positive green magnitudes at T_j+3. The adjacent gap is exactly

    h_(i-1)-h_i = q_(j+2)+10-6i+d_(i-1)(j)-d_i(j).

For each of the 23 adjacent pairs, the script proves this is >=3 for EVERY j >= the first level of that column. The finite prefix ends no later than j=271. For the infinite tail, for a polynomial sum c_k binomial(j-z,k) use the nonnegative envelope with abs(c_k). When j-z+1>=3k, its summands each grow by at most 3/2 per increment (or are constant). The Fibonacci q grows by at least 3/2: the ratio stays in [3/2,2] by its recurrence. At a finite checked domination base, q dominates the sum of the two absolute polynomial envelopes, the absolute constant and 3. Induction proves the bound thereafter. All finite prefix gaps are checked exactly in spacing_certificates.csv.

Additional 72 infinite-tail certificates (3 for each formal column) give

    h_i-T_j >=3,
    A_i>=2,
    B_i>A_i.

The exact identities used are

    h_i-T_j-3 = Q_j(y_i) -(i+1)q_(j+1)+d_i -(i+1)(10-3i)-3,
    A_i-2 = i q_(j+1)+13i-3i^2+l_i,
    B_i-A_i-1 = Q_(j-1)(y_i)+2q_(j+1)-q_j+3y_i-15+r_i-l_i.

The first and third expressions satisfy a forced Fibonacci recurrence, with second Fibonacci difference q_j or q_(j-1) plus the corresponding polynomial second Fibonacci difference. The same envelope argument proves that the forcing is nonnegative after a checked finite base; checking two consecutive nonnegative values there closes induction. The second expression is handled directly by domination (i=0 is identically zero). All certificates cover all j from their respective origins, including arbitrarily large j, for these fixed polynomials. The largest cutoff is 271. The algebra is obtained by substituting the preceding profile identities; the script cross-checks the expressions and recurrence on the finite range. Renewed gaps have deadline h_i(j+1)>=T_(j+1)+3 by the same certificate. Also h_0(j)<=T_(j+1)-3, since T_(j+1)-h_0=q_(j+2)+7-2j>=3. Thus a protected train of any prefix of these known columns, supplied with a singleton and protected outside reservoirs, can complete its sweep without internal timer collision or premature renewed-gap expiration. This result only concerns the formal protected train, not whether its actual right boundary supplies the necessary input. For 6 small artificial protected trains, full literal iteration confirms the output; 30 further artificial protected tests use exact countdowns, through formal level 500, and match every retained predicted cell.

## 4. The leading two-cell arrival reduction

For j>=5, set x=j+10, v=D_j(x+2), h_0=D_(j+1)(x-1)+2j+3, h_1=D_(j+1)(x-3)+j^2-175j-253. The new proof of ordering is

    f_j=h_1-v-3=Q_j(6)-3q_(j+1)+j^2-175j-286,
    f_(j+2)-f_(j+1)-f_j=q_j-j^2+177j+114.

Bases f_5=484 and f_6=1630; q_j>=j^2 for j>=5 by the Fibonacci recurrence and j^2+(j+1)^2 >= (j+2)^2. Hence f_j>=3 for every j>=5. Further

    h_0-h_1=q_(j+2)-j^2+177j+260>=3,
    T_(j+1)-h_0=q_(j+2)+7-2j>=3.

The new h'_1-T_(j+1)=f_(j+1)+K_(j+1)(6)+15>3. New h'_0-T_(j+1)=G_(j+1)(8)+2j+5>3 by earlier G separation. The general strip certificate also establishes positive distinct green magnitudes throughout regular countdowns. Therefore, after the nominal repairs at T_j and v, if the right-hand region provides a singleton of magnitude >=2 at h_1 with a protected external reservoir, the next two sweeps at h_1,h_0 yield the new interface errors and cell 1 polynomial exactly. This follows from the 3-step identity and preserved countdowns; the outgoing singleton from h_1 has the correct positive magnitude irrespective of its incoming singleton's magnitude. Renewed guards must still be noninterfering from the exterior until T_(j+1). This is a reduction of the interface problem to supplying one appropriately timed singleton and keeping cuts protected, NOT a proof that the right region supplies it. Small levels j=3,4 do not satisfy the h_1>v+3 ordering and are covered only by archived replay.

## 5. Implications and next proof targets

The perturbation formula is no longer just an observed linear pattern: it is an invariant of protected sweeps. A new exact polynomial hierarchy accounts for the leading right-suffix train; all known 24 formal columns have all-future spacing and magnitude certificates. This separates the algebraic timing problem from the genuinely unresolved reachability/arrival problem. Do not claim global suffix closure: arbitrarily many new columns are introduced farther right, their initial charges are not controlled, and the existence of the required singleton arrivals and noninterfering guards is still open. Need derive a terminal injection mechanism for new columns (possibly by extending the geometric right-clock theorem), bound the number of new columns/charge changes by poly(j), and prove the global glue/startup. The fixed-width theorem does not imply a uniform bound in a growing width. Only after these steps can the square-root coefficient 4/sqrt(3) or even the unconditional growth polynomial x-1 be claimed.

## Reproduction

Run python examine.py (reconstructs entries.jsonl with arbitrary precision, verifies overlapping full-seed suffix checkpoints and the final archived reduced U_201), python verify_perturbed_train.py (requires SymPy), python verify_guarded_strip.py. The original entry_suffix.txt and suffix_level201.txt are included. The replay script initially used a previous absolute path; changed to bundled paths. The polynomial code initially set cell 0's origin to 3, inconsistent with accessing its known value at j=2; corrected to origin 2, all checks passed. No global new simulation or literature claim. The previous archive is preserved unchanged. Logs show exact results.
