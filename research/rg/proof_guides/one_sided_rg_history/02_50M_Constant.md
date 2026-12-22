# One-sided RG: square-root coefficient investigation, 50 million generations

## Status
Original seed R1, exact one-neighbor feeding rule; definitions and earlier theorems are in the included `One_Sided_RG_Research_Handoff.zip`. No changes to the ecosystem rules. No proof of unbounded population, subexponential growth, existence of the square-root coefficient C, or natural immortal greens. The finite trajectories provide stronger evidence, not an asymptotic proof.

At generation 50,000,000: N=16,349, total mass=136,745,964,401, N/sqrt(n)=2.312097753123773, M/n^(3/2)=0.38677599491136533. Oldest living green ID 5339971 was born at 10,498,647 and is aged 39,501,353, magnitude 56,701,899 (the largest individual). The former record candidate ID 842953, born 1,620,364, is present at the 17M checkpoint but absent at 18M: not immortal. No claim of an exact death generation for this individual. At 50M there are 4097 red reservoirs, 4056 double-green clusters, 42 single-green clusters, and terminal R2. All interior red regions are (R1,Rb), b>=2. Green proportion 0.4987461.

## New exact acceleration theorem
A regular word has singleton green clusters at both ends, interior singleton or double green clusters, gaps (R1,Rb_i), b_i>=3, and a single terminal token R2 or G2 after the rightmost singleton. The rightmost singleton's magnitude is >2. The word is fusion-normalized (no equal adjacent signed tokens).

For any integer L satisfying 1<=L<=min_i(b_i-2), the following is exactly L applications of the original rule:
- every reservoir b_i decreases by L;
- each member of a double green cluster gains L; each internal singleton gains 2L; the leftmost singleton gains L;
- the rightmost singleton gains L+floor((L+e)/2), where e=1 if terminal R2, otherwise 0;
- the terminal token alternates R2,G2. There are floor((L+e)/2) newly created terminal green identities in this interval, all other green identities persist. If the final terminal is G2, it was born at the final time.

Proof: in one step every green in a cluster feeds on its adjacent reservoir donor(s); the unit red is removed, each other red singleton b_i is reduced to b_i-1>=2 and reproduces to (1,b_i-1). A double cluster's two magnitudes gain equally, so their initial inequality persists. No green fuses across a red gap. The leftmost singleton has one donor, the rightmost has the donor on its left and a second donor exactly when the terminal is R2. Terminal R2 is reduced to R1, reproduces to two R1 and fuses to G2; terminal G2 has no adjacent red, so decays to R2 without reproducing. The neighboring singleton's magnitude stays >2. No other fusion or donor conflict arises. Induction on L proves the result; stop before a b_i=2 reservoir is consumed. The simulator uses this acceleration only on checked regular words and executes literal ordinary steps otherwise. A skipped transition is exact, not approximated. No claim that all future words eventually have this form.

## Exact mass budget
Feeding and fusion preserve unsigned mass; color change also preserves mass. Each red run of k tokens of magnitude v after feeding and before reproduction contributes k+v-kv to the change in mass. Let A(T)=sum_{t=0}^{T-1}N_t. During a jump with d reservoirs, S singleton green clusters and duration L, the population is N=4d+3-S, and mass increases by dL+floor((L+e)/2). In particular,

    4 delta M - N L = (S-3)L + 4 floor((L+e)/2).

Sum over all jump intervals, and separately accumulate each ordinary step's mass gain from the exact red-run formula. This yields the exact identity

    4(M_T-1)-A(T) = S_area - 3 J_time + 4 B + E_ord,

where S_area=sum S L, J_time=sum L, B counts new oscillator identities during jumps, and E_ord=4 M_gain_ord - A_ord. All recorded budget rows pass both identities.

At T=50M: A=545179659013; J_time=49716484; S_area=1844168797; B=24882868; E_ord=9647770; 4(M_T-1)-A=1804198587, or 0.3309365% of A. Thus M_T/(T N_T)=0.16728358, near 1/6. Regular jumps account for 99.432968% of all transitions; ordinary steps may include other regular steps, so this is a lower bound for regular coverage over this finite interval. This proves a CONDITIONAL theorem: if N_t~C sqrt(t), S_area=o(T^(3/2)), and E_ord=o(T^(3/2)), then M_T~(C/6) T^(3/2). Here J_time,B=O(T) automatically. The mass formula follows by summation of sqrt(t). The error assumptions have not been proved for arbitrary T. Mass growth is an independent measured statistic but its numerical coefficient is not an independent determination of C given this relationship.

## Estimating C
Raw ratio falls from 2.324 (1M) to 2.313206 (10M) to 2.312098 (50M). OLS fits N=C sqrt(n)+b with uniform samples in n give C=2.310129 on [5M,50M], 2.309756 on [20M,50M], 2.311190 on [40M,50M]. On [40M,50M] unconstrained log-log slope=0.49979094. These fits assume a particular finite-size correction and are not confidence intervals; time-series residuals are correlated. Working estimate C≈2.310, roughly 2.31, not an established constant. D fits after a linear-in-n correction are about 0.3852–0.3855, consistent with C/6. No justified exact algebraic identification. For illustration, 4/sqrt(3)=2.3094010768 would fit the data with a modest offset but there is no theoretical basis to single it out; other nearby constants work as well. Do not claim this is the answer.

## Reproducibility
`explore.cpp` and `explore_budget.cpp` extend the inherited C++ simulation with the exact jump. They take (last generation, sampling stride, fast flag default 1). Build in a temporary run directory (they write/overwrite history.csv, checkpoints.txt, tracked_events.csv and, for budget version, budget.csv). Example: `g++ -O3 -std=c++17 explore_budget.cpp -o explore` then `./explore 50000000 10000`. `history.csv` and `checkpoints.txt` here are the 10M run (stride 1000), `history_50m.csv` and `checkpoints_50m.txt` the 50M run (stride 10000); `budget.csv` from a repeated 50M run, with exact mass accounting. `reference.py` contains the original Python step. `python verify_extension.py` checks all 10992 overlapping old rows, 277 full-word/identity checkpoints, 11001 overlapping new rows at different sample strides, 2000 random regular words against literal independent Python simulation, and all exact budget rows. `python analyze.py` (NumPy) reproduces the fits. Full 50M trajectory not independently evolved step by step. Jump theorem is symbolic; regression tests supplement it. The archive carries the previous one-sided research archive byte-for-byte. Data integrity is not a proof of conjectured limiting behaviour.

## Next steps
1. Use event-level description to prove or disprove N=Theta(sqrt(n)), then prove convergence of N/sqrt(n). Need structural control of simultaneous reservoir expirations, accidental equalities and all nonregular episodes. Avoid treating the shrinking observed fraction of nonregular steps as an inductive fact.
2. Track the singleton defect S (mean over jump times 37.09 at 50M vs 28.64 at 1M); growth events are dominated by the local pair-pair mechanism in the old notes only if a suitable global event count is proved. The exact mass identity removes one independent asymptotic unknown conditional on subleading defects, but does not determine C.
3. Seek a renewal equation or invariant fixing the coefficient. A scaling equation of the form d'(t)=d(t)/(2t) alone fixes only the exponent, not its amplitude.
4. Track individual longevity, including the ID 5339971 candidate. Do not infer immortality from any finite survival.
