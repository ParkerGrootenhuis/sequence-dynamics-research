# RG-F: exact cumulative dissipation criterion and high-value collision ancestry

## Scope and status
Original rules, symmetric shared-unit conflict rejection, red-run reproduction, green decay, recursive fusion, and single R1 seed unchanged. See `rgf_work/reference.py` and original rule handoff. This short investigation builds on `rgf_cycles/CYCLE_REPORT.md`. No full population extension, no polynomial fitting. The algebraic arguments below are proofs under the stated hypotheses; the archive checks are finite regressions, not a proof of asymptotic hypotheses. No external review.

## 1. Exact red/fusion accounting
Let N,M,R,G be length, total absolute value, and red and green counts at time t. Primes denote t+1, delta N=N'-N. Let E be the number of deleted red donors; J the total length reduction from every fusion pass; F the number of accepted feeding greens. P and D are positive and negative reproduction mass contributions, respectively, so delta M=P-D. Normalized G1-free inputs have postfeeding red runs of lengths at most three. Classify them as follows: S singleton runs, U2 and U3 runs of length 2 and 3 with value 1, Z zero-increment runs (length 2, value 2), K2 and K3 destructive runs of length 2 and 3. Write K=K2+K3. Each positive increment equals 1, so P=S+U2+U3; K<=D. Red count and length balance give

R=E+S+2U2+3U3+2Z+2K2+3K3,

delta N=S-U3-K3-E-J.

Adding these equations appropriately gives the exact identity

R+J=2P+2Z+2K-delta N. (1)

Each zero run emits two consecutive R2s, forcing at least one fusion length loss; disjoint pairs imply Z<=J. Also J<=P-delta N. Hence

R<=3P+2D-2 delta N,
R+J<=4P+2D-3 delta N. (2)

These sharpen the earlier bound R<=5P+3D-2 delta N. No assumption of one-pass fusion is used.

## 2. Stronger two-step potential
Each accepted green needs two red donor incidences and each red can supply at most two, so F<=R. Every green after normalization descends from a feeding green or a first-pass red fusion; green fusions only reduce the number of greens. The number of first-pass red fused runs is at most J. Thus G'<=F+J<=R+J. Apply (2) at times t and t+1:

N(t+1)<=4P(t)+3P(t+1)+2D(t)+2D(t+1)-3 delta N(t)-2 delta N(t+1).

Define the positive potential

V(t)=4M(t)+3M(t+1)-3N(t)-2N(t+1).

It is positive since M>=N, and substitution of delta M=P-D gives

V(t+1)-V(t)>=N(t+1)-6D(t)-5D(t+1). (3)

For any periodic nonempty normalized G1-free configuration of period p, summing (3) over a period telescopes V and yields sum D >= (sum N)/11. This improves the previous 1/26 threshold to 1/11. The natural R1 orbit also has the certified 36-phase clock, so any eventual configuration period is a multiple of 36. Neither statement excludes all finite cycles.

## 3. Cumulative inequality from the R1 seed
For T>=1 put S_T=sum_{s=0}^{T-1}N(s), L_T=sum_{s=0}^{T-1}D(s). At t0 and t1 the words are R1 and G2, so V(0)=5, N(0)=1, D(0)=0. For T>=2 sum (3) from t=0 to T-2:

V(T-1)>=5+S_T-1-11 L_T+5D(0)+6D(T-1).

Because M(T-1)<=M(T)+D(T-1), the definition of V gives

V(T-1)<=7M(T)-2N(T)+4D(T-1)-3N(T-1).

Combining, discarding nonnegative extra terms, and checking T=1 directly proves

7M(T)-2N(T)>=S_T-11L_T+4. (4)

This is unconditional for the R1 orbit. In particular if liminf L_T/S_T<1/11, then M is unbounded, since S_T>=T. Deterministic integer words of bounded total absolute value form a finite set; if the orbit visited any bounded-mass set infinitely often it would eventually repeat and have bounded mass. Hence in this case M(T)->infinity and no eventual finite configuration cycle exists. This is conditional on the stated cumulative loss hypothesis, not on bounded mean value.

Suppose for all sufficiently large T we have L_T<=delta S_T with delta<1/11 and M(T)<=B N(T) for some B>=1. From (4),

N(T)>=(1-11delta)/(7B-2) S_T.

Since S_(T+1)=S_T+N(T), induction proves

liminf N(T)^(1/T) >= 1+(1-11delta)/(7B-2)>1. (5)

The same conclusion holds with delta strictly between limsup L_T/S_T and 1/11; no pointwise destruction bound is needed. If only liminf L_T/S_T<1/11 and the mean is bounded along the corresponding subsequence, (4) gives unbounded population along that subsequence, not necessarily a lower exponent.

For delta=1/1000 and B=13, the conditional exact factor is 89989/89000=1.01111235955056..., the positive root of 89000*x-89989. Previous pointwise criterion gave 113491/113004=1.00430958... for the same numbers. Neither auxiliary polynomial is the characteristic polynomial of RG-F. The new proof is stronger and assumes only a cumulative loss condition. The archived data satisfy L_T<=S_T/1000 for T=120..400 and M(T)<=13N(T) for T=320..400. No proof of either condition for every sufficiently large T has been found.

## 4. Ancestry restriction on high-value destructive runs
In every normalized output of RG-F from a normalized G1-free word, any red of value >=4 immediately preceded by a red of value >=4 must be an unfed green that decayed during the preceding transition. Indeed all red symbols that survive normalization are singleton symbols in the pre-fusion word. If two such red survivors are adjacent, they were adjacent before fusion: no fusion erases a run completely. A reproduced red of value >=4 can only be the second symbol R_v of a run output (R_k,R_v) since k<=3. It is immediately preceded by R_k with k<=3 in the pre-fusion word, and so cannot be the right-hand member of an adjacent high-red pair in the normalized output. The remaining possible source is decay. This is independent of any further recursive green fusions.

For a destructive postfeeding run of value v>=4 and length k=2 or 3 at transition t>=1, all original participants have value >=4. They were adjacent before feeding (deleted donors can only be red gap endpoints). Therefore the second, and if present third, original participants must be decayed greens from t-1. Their values before that decay are the same as their original red values at t. A decay of magnitude q>=4 is assigned charge q-2. A pair destruction v-2 is bounded by the charge of its right participant (magnitude v or v+1). A triple destruction 2v-3 is exactly the sum of charges of its middle and right participants (magnitudes v and v+1). Distinct destructive runs have disjoint participants. Thus, if D_high(t) is the destruction from postfeeding values v>=4,

D_high(t) <= sum_{q>=4, green q decayed at t-1}(q-2). (6)

This is a broad upper bound, not a proof of small dissipation. The decay involved must have been caused by a missing red neighbour (including a physical boundary) or a rejected shared-unit conflict. This local ancestry may narrow an inductive study of near-equality collisions. Low-value destructive runs (v=2 or 3) are not covered. The independent replay through transition 160 finds 63 destructive runs, all high-valued, with total destruction 296; their exact postfeeding magnitudes and counts are 5:15, 6:40, 11:5, 14:1, 19:2. These frequencies do not prove exclusion of low-value collisions later.

## 5. Verification and reproducibility
`python3 rgf_cumulative/verify_cumulative.py` (from archive root) uses stdlib only. It independently instruments feeding, red runs, and all fusion passes, compares the output with the original reference simulator, tests 5,686 normalized two-transition cases (exhaustive short finite alphabet and seeded random tests), checks the new ancestry lemma, replays transitions 0..160 from R1, and tests the earlier census through generation 400. The new potential passes all 399 two-step checks, and (4) all 400 cumulative checks. Output: `rgf_cumulative/verify_cumulative.log`. At T400 L_T=623200, S_T=1888678901, so ratio 0.00032996609411479837 (0.0329966%). This is a pooled historical observation, not an asymptotic bound. Nothing pending.

## 6. Next proof target
Prove a sufficiently small long-run cumulative loss budget, rather than bounding every transition. The ancestry lemma identifies a necessary precursor of high-value destruction; an exact classification of the decayed-green near-equality motifs might control how often this happens. Separately prove a uniform mean-value bound (or replace it with another bound on M in terms of N). The new condition would establish exponential population growth, but not the exact exponent or its algebraicity. Unconditional unboundedness, unconditional positive lower exponent and exact population characteristic polynomial remain open. Prior exact upper bound and finite-window effective polynomials are unchanged.
