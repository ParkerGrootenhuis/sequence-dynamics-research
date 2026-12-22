# One-sided RG: spatial charge and early-phase seeding

Continuation of `One_Sided_RG_Uniform_Perturbation_Handoff.zip` (included unchanged). No new full-seed simulation and no new reduced-map levels. This update discovers a charge conserved at a **spatial colony position**, not just in a leading double train, and obtains a phase-indexed deadline recurrence spanning successive perturbed trains. It replaces the numerical large-column admission requirements by sufficient early-seeding conditions and derives a conditional suffix-size budget. The global asymptotic and unconditional exponential growth constant remain open. All references to later states are to previously computed reduced states unless explicitly marked as full-word checkpoints in the preceding archive.

## 1. Spatial charge theorem

Use the established one-sided RG rule and protected three-generation interior swap. At a regular time t, let a colony contain one or two greens of magnitudes a (or a,b), with following reservoir (1,B) and absolute deadline D=t+B-2. Define

    J = sum of green magnitudes - 2t + D + indicator(singleton).

During ordinary protected interior countdown both a singleton and a double colony gain two units in total per generation, so J stays constant. At expiry t=D_L, the protected leftward swap is

    (G_a,G_b,1,2,G_c) -> (G_(a+4),1,b,G_2,G_(c+5))

in three generations. Let D_R be the right singleton's following deadline; both outside gaps remain protected. Before the swap the two spatial charges are a+b-t and c-2t+D_R+1. Afterwards the left singleton's deadline is t+b+1 and the right double's deadline stays D_R. Substitution gives the same two charges individually. Thus each *position* retains J when its colony changes between a singleton and a double. It is not necessary to follow the same individual green, or to restrict to a consecutive train of doubles. Assumptions: the protected swap conditions in the previous handoff, with no insertion/deletion at or before the relevant position that would change its label. Rightward swaps, double-double events, singleton-singleton mergers and other exceptional events are not covered by this invariance. This is a local theorem, not a global reachability assertion.

## 2. The phase-indexed lattice recurrence

At the guarded right-suffix entry U_j assign zero-based colony positions m=0,1,... from the left (the terminal oscillator excluded). Site m is eligible for this representation if it has a following regular reservoir. Put

    y_m = 10-2m,
    k = j + number of singletons in positions 0..m (inclusive).

The nominal deadline is D_k(k+y_m), for both a double and a singleton (for a singleton the phase is its next scheduled level). The nominal spatial charge is

    J0_m = (-3 y_m^2 + 22 y_m +156)/4.

This follows by summing D,L,R for the base profile and using the exact shifted polynomial recurrence; their sum at fixed y does not depend on level. For the nominal singleton at prior level k-1, the formula for its magnitude and following deadline gives the same J0_m. Define K_m=J_m-J0_m, and e_m(k)=actual deadline - D_k(k+y_m). K_m is conserved in a stable positional labeling under legal leftward swaps.

If a double at site m was formed by the preceding left-neighbor swap at absolute time s, its left green's magnitude intercept is -s-1 (it is born G2 at time s+3). When its own deadline t comes, its right green magnitude is J_m+s+1, so the new absolute deadline is t+J_m+s+2. In the consistent phase indexing above, s is the left neighbor's deadline at phase k-1. In the nominal recurrence the same relation holds with J0 and nominal dates, since L_k(k+y)=-D_(k-1)(k-1+y+2)-1. Subtracting gives

    e_m(k+1)=e_m(k)+K_m+e_(m-1)(k-1).

The left magnitude intercept error for a double in phase k is -e_(m-1)(k-1). Its right error follows from conservation. A singleton's magnitude error is K_m-e_m(k). During a legal swap at position m, its phase advances by one, while the phase of the right neighbor remains fixed. This explains how to use the recurrence even when a singleton separates two trains. The phase origin at successive guarded entries is consistent when the established entry repairs and leftward swaps apply; this consistency must not be assumed through unrelated exceptional insertions. For site 1 the preceding interface law is e_1(k)=2k+1, K_1=2 (k=j+1). For leading train column i>=1, site m=i+1 and phase k=j+1, so e_m(k)=d_i(j) and K_m equals the previous column charge. This is exactly the previous recurrence extended to a region with singletons and several trains. This representation is conditional on a legal positional history, not a proof that such a history persists.

## 3. Reconstruction of archived data from early seeds

The bundled `entries_3_201.jsonl` and `entries_202_260.jsonl` are the previously saved 258 guarded entries, only levels 3..22 checked against full-seed states. At each site m extract deadline, phase, and charge, using the actual signed word. Sequentially in m, choose the earliest observed seed consistent with the already reconstructed predecessor and all later recorded observations at that site. Starting from one deadline-error value and one charge per site, reconstruct later phase errors by the lattice recurrence (including phases skipped by the saved entry samples). The procedure is a retrospective parameter identification and verification, not a prediction of future stabilization. `analyze.py` gives:

- 16,670 total eligible site snapshots, 124 distinct site indices (0..123).
- 121 reconstructed sites (m=2..122), plus explicit interface law at site 1. Site 123 has insufficient predecessor history for this reconstruction. Several near-terminal sites have only one observation after the chosen seed, so those seeds have no subsequent verification.
- 15,396 snapshots reproduced exactly, of which 15,275 are later than their selected seed; 11,235 double and 4,161 singleton magnitude checks. For doubles the right magnitude is fixed by the verified charge and left magnitude.
- All 28 admissions of sites m=3..30 to the leading strip reproduced from seeds at earlier entry dates. Site 2 is present at the initial entry. No new admission was simulated.
- All reconstructed seeds obey k<=3m and the exact weighted admission bounds of section 4. Largest observed initial deadline-envelope ratio <0.195; largest charge-envelope ratio <0.931 (computed for the selected seeds; see rational ratios in CSV).

Illustrative rows (entry j of seed, phase k, later leading admission entry): m=10 (20,25,67); m=20 (45,52,161); m=30 (70,80,256). Thus the charges of these columns are determined far earlier than their entry into the leading train. This is a substantially stronger pattern than checking the numerical inequalities at admission.

## 4. Sufficient early-seeding theorem for large sites

Let a=13/8, b=7/5, E_m(k)=800*2^(m-1)*b^(k-1), and eta=3/70. A sufficient hypothesis for each position is a seed at phase k0 at which it is already in the consistent phase labeling and its earlier neighbor deadline/intercept relation is correct (or it is a singleton awaiting a legal swap), with |e_m(k0)|<=E_m(k0), |K_m|<=eta E_m(k0). Require the predecessor's needed phase history to have been established, and all subsequent positional updates to obey the protected recurrence without a relabeling or other event. Then

    |e_m(k+1)| <= (1+eta+1/(2b))*E_m(k) = b E_m(k).

This induction works for any number of seeded sites, by induction on m and then on phase. In particular all subsequent leading-strip admissions inherit the two previous numerical inequalities automatically. The previous countdown, positive magnitude and left-intercept checks at admission are still required; the intercept relation now follows from the assumed legal swap history, and the positive countdown follows at a genuine regular entry. Neither legal history nor regular admission is established by the arithmetic estimate.

For every m>=100 the two numerical seed bounds themselves follow from a simpler sufficient criterion. Suppose at a regular seed time t the position is already in the consistent labeling, at some phase 1<=k<=3m, with t<=T_k (automatic at an entry U_j with j<=k), and every magnitude in the colony and reservoir is <=2t+100. Use the nominal profile with y=10-2m, |y|<=2m. Put Q_k(y)=D_k(k+y)+R_k(k+y)+1 and q_k=32 F_(k+3). Then

    q_k <= 64 a^k,
    Q_0(y)=32y+186, Q_1(y)=48y+302,
    Q_(k+2)(y)=Q_(k+1)(y)+Q_k(y)+q_k.

By induction using a^2>=a+1, |Q_k(y)|<=(32|y|+186+64k)a^k. The shifted recurrence gives D_k(k+y)=D_0(y)+sum_(h<k) Q_h(y). For m>=10 and k<=3m,

    |D_k(k+y)| <= [3m^2+79m+179+(256m+186)/(a-1)]a^k <=60m^2 a^k.

The same bound holds for T_k=D_k(k+10). Since 2<=B<=2t+100, the actual deadline lies between t and 3t+98. The magnitude assumption gives |J_m|<=5t+301. Also |J0_m|<=3m^2+11m+39. Consequently both |e_m(k)| and |K_m| are bounded by 400m^2 a^k. This is <=eta E_m(k) for all m>=100, 1<=k<=3m: after cancellation the sufficient inequality is

    400 b m^2 beta^m <=400 eta,
    beta=(a/b)^3/2 < 1.

It holds exactly at m=100, and the ratio of the left side at consecutive m is at most (101/100)^2 beta <1. The exact arithmetic checks are in `verify_charge.py`. This removes large-parameter numerical admission bounds from the list of independent hypotheses, if early seeding with consistent labels and legal continuation can be proved. The small sites must be seeded using explicit checked bases and their legal continuation established. The estimate is deliberately coarse; it is sufficient for the preceding uniform perturbation theorem.

The linear magnitude bound is itself natural under the established isolated-event catalogue: for each of its 32 non-left affine cases, every output is either a constant of absolute value <=100 or one input variable with coefficient +/-1 plus a constant of absolute value <=2 times the event duration. Therefore for legal independent event compositions and regular countdowns the bound 2t+100 persists at returns, provided injected exterior values also satisfy it. This check is on the recorded case catalogue, not proof of its all-time completeness or exterior input bound. All 258 saved entries satisfy the magnitude bound.

## 5. Suffix population and negative-event budget

Let H_j count nonoscillator greens in U_j. A legal guarded suffix map adds one green through its interface replacements: first prepend sentinel (+1); replace sentinel by sentinel and new bulk double (+2); cut off the outgoing singleton, retaining sentinel (-1); remove sentinel at end (-1). The total is +1, separate from the physical rule's charge changes. Under the previously certified isolated event grammar, ordinary swaps and singleton-singleton events preserve nonoscillator green count, interior double-double events reduce it by one, and the one positive right-clock case increases it by one. The other right-clock cases preserve it. This yields the conditional ledger

    H_j=H_3+(j-3)+R_j-D_j,

where R_j counts positive right renewals and D_j counts double-double events within the guarded map evolution (symbols R_j,D_j here are event counts, not profile polynomials). Composition must respect protected cuts and independent event boundaries; no unclassified event is covered. If the protected geometric right clock holds in these maps, its count up to T_j=Theta(j phi^j) is O(j). Since H_j>=0, both H_j and D_j are O(j). Regular suffix length is at most 3H_j+1, because each nonoscillator green cluster has at least one green and all intercluster gaps contain two red tokens. Thus a separate bound on the number of exceptional suffix cells and on cumulative negative events is unnecessary once the event grammar and protected clocks close. This is an implication, not closure. `suffix_charge_balance.csv` gives H_j-H_3-(j-3) from archived entries (range -55..0; at j=260, H_j=216), not an independent census of R_j,D_j.

If the global glue establishes that all other regions follow the proved left clock and ordered Fibonacci bulk, then the suffix budget and O(log n) active bulk levels give O(log n) singleton and charge corrections. If simultaneous nonregular events are disjoint protected islands of bounded size and duration, there is at most one active bulk swap per level, and only O(log n) tail organisms can participate in exceptional excursions, so their total population deviations are O(log n) as well. Under these additional closure hypotheses the previously derived population balance yields N_n=4 sqrt(n/3)+O(log n) and growth polynomial x-1. None of these global hypotheses has been established merely by the new recurrence.

## 6. Remaining proof targets

The precise target is now an advancing front of positional stabilization: prove that new sites enter the clean phase-indexed region with k<=3m (or another sufficient quantitative bound), that the necessary predecessor history and singleton arrivals are consistent, and that no rightward, merger or other exceptional event can penetrate the stabilized region. Prove the legal isolated-event grammar and geometric clock beyond the front, and complete global compatibility/startup. The data suggest early stabilization, but no proof that every future site has a finite stabilization date has been found. A retrospective fit with an exact recurrence is not an inductive proof of that front. The proposed coefficient 4/sqrt(3) and exponential growth constant 1 for R1 remain conjectures.

## Reproduction

Python 3 standard library. Run `python verify_charge.py` (arithmetic, local literal tests, catalogue output checks, entry ledger) and `python analyze.py` (reconstruction and exact ratios). Both run against bundled copies of earlier inputs and produce the included CSV/log files. No additional full-seed or reduced-map trajectory has been generated. In an exploratory scan, a wildcard import overwrote the output directory; corrected and rerun with bundled relative paths. The prior research archive is retained unchanged.
