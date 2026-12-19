# Difference-and-say: global degree-489 growth polynomial

## Theorem and scope

Let the initial word be `(1)`, and replace every maximal run of `k` copies of `v` simultaneously by `(1+|k-v|,v)`. Write `N_n` for the number of integers at generation `n`. The polynomial `A` in `DS_core_minimal_degree489.csv` is monic and irreducible in Z[x], of degree 489. Let rho be its unique root in the certified rational bracket

    1.106976476268867506569710894266
      < rho <
    1.106976476268867506569710894267.

The theorem is

    N_n = Theta(rho^n),  hence  lim_{n->infinity} N_n^(1/n) = rho.

In particular A is the minimal polynomial over Q of the global exponential growth constant. This is a computer-assisted proof, combining finite exact certificates and the mathematical induction below. It is NOT a claim of an exact constant-coefficient recurrence for the entire sequence N_n, or of convergence of the ratio N_(n+1)/N_n. It has not been externally peer reviewed. The lower bound and irreducibility are inherited from the archived exact core and factorization certificates; the new proof supplies the missing global upper bound at the exact root, with no numerical LP or assumption that disturbance gaps are bounded.

## 1. Previously proved ingredients (all included in the nested archive)

Use the anchored-run rule and independent certified cuts from `prior/core/START_HERE.md`. A state is a finite run word with its left-edge flag, external anchor value and exact periodic or ultimately periodic driver. Every original anchor persists, and its physical cell consists of all its descendants strictly before the next original anchor. These cells partition the physical population exactly, including every newly inserted run and all pieces cut off later. An anchored run evolves only using its own and its right neighbor's state. A cut with a certified infinite driver does not change physical evolution, nor discard the cut fragment's population. The guards in the reference scripts certify their infinite drivers by repeat of a known prefix evolving independently of unknown continuation. The entire alphabet and all run lengths stay in {1,2,3}.

The finite safe subsystem has a unique reproductive strongly connected component, of 3,673 states, with Perron root rho. Other cyclic components have spectral radius 1 (including inert singletons, whose populations are at most three). Finite acyclic extensions of this system are safe. Thus each state in any of these certified finite safe collections has population O(rho^t); uniform constants can be taken over finite collections. Indeed Perron-Frobenius gives the upper and lower exponential bounds within the irreducible core, and the finite transient and spectral-radius-1 portions only give convergent geometric/polynomial-exponential convolutions at rho>1. The core is reachable from the seed and its population with exits discarded gives N_n >= c rho^n for all sufficiently large n. Its exact annihilator and irreducibility/factor-degree certificates isolate A, as documented in the original handoffs. The finite initial graph has only one unresolved active frontier (inert unresolved states do not affect this bound); all earlier emissions are safe. The permanent-anchor theorem splits its right inert part, with O(t) population, from a left residual with external anchor value 3. By generation 2189 the left residual begins in the certified event set S.

Write T for two external emissions (3,2), H for four emissions (3,2,3,1); each update uses guard-only cuts and retains emitted fragments separately. T(r) and H(r) denote the surviving right residual word. After the first H, the actual frontier follows blocks T^k H, k>=1, or an indefinitely compatible final trajectory. V=H(S) contains 79 words. For the nested bootstrap R of 48 words (including r0), k>=0 is also allowed. Every completed H from an admissible start in V or R returns to V union R, for arbitrarily large k. This is the unconditional reset theorem, proved by finite synchronization and the fixed right suffix. Let U=V union R, so |U|=127. From each word r in U, the T-only residual orbit either repeats in the finite exceptional set or reaches q93 after d_r>=182 individual updates. Here q_j=T^j(q_0) and q_0=H(S[0]). All pre-q93 compatible emissions and all admissible H emissions from the finite exceptional words are safe. These claims are the earlier reset and nested-anchor theorems, and their finite exceptional portions are also checked afresh by `verify_terminal_bootstrap.py`.

The word q93 is exactly

    ((2,2),(3,3)) G(b_1)...G(b_24),
    G(b) = ((1,2-b),(2,2+b)), b in {0,1}.

The final 24 good pairs are an exact physical suffix. In compatible evolution under T they retain their run count and their bits evolve by XOR with the next bit, with complement of the rightmost bit. They have a 32-phase cycle, no internal T-cuts, and their first-anchor signal is a concatenation of pairs (X,2), X in {1,2}. At an H from any phase, the first internal cut of the fixed suffix at the fourth step proves an independent full first-anchor driver. Its normalized tail lies in the original set Y of 74 signals. All suffix-origin H-emitted pieces (excluding the surviving right residual) are safe with uniform rho bounds. These are the previous 32-phase suffix and 74-signal certificates; see `NEXT_EVENT_RESET_START_HERE.md` and `NEXT_CORRIDOR_SIGNAL_START_HERE.md`.

Use C for the input class consisting of any concatenation of pairs (X,2), X in {1,2}, possibly followed by one of the 74 normalized tails Y; an infinite compatible input is also allowed. Removing a compatible prefix always removes an even number of emissions and preserves the exact phase of the remaining tail. The inherited good-pair transfer theorem says any number of good pairs with external anchor value 1, driven by C, has uniform O(m rho^t) population and produces an output in C. The inherited nine-state one-3 theorem says an initial cell ((3,3),) with external anchor value 1, driven by C, has uniform O(rho^t) population. Its first-anchor output lies in E0, the four-state labelled language with start state 0:

    state 0: emits (1,3), next 1 or 2;
    state 1: emits (2,3), next 3 or 2;
    state 2: emits (2,3), next 3 or 2;
    state 3: emits (2,3), next 0.

At any state a, instead of another pair, the path may terminate with one of the exact state-dependent full ultimately periodic terminal signals from the 296 base cases for states 0..3 and Y. Their union L has 44 distinct signals. (No arbitrary truncation of a preperiod is allowed.) The output characterization holds for arbitrary compatible-prefix duration because partitioning off new good pairs preserves the one-3 prefix state and the compatible-prefix-plus-Y class, and the inherited proof by induction on horizon bounds its whole population. See `NEXT_SINGLE_ANCHOR_START_HERE.md`, sections 2–4. The only previous missing bound E2 was uniform O(rho^t) for the physical descendants of the single initial run ((2,2),) with external value 3 driven by E0.

## 2. New exact finite certificates

Let Z be the 44 full signals obtained by prepending symbol 3 to each member of L, with canonical normalization that preserves the entire infinite waveform. Do not discard the leading symbol even if canonicalization absorbs it into the cycle.

(a) Finite early E0 paths. `verify_terminal_prefix.py` checks the product of guarded residual and E0 automaton with a counter allowing at most 32 successive (2,3) pairs. The start is ((2,2),), external value 3, state 0. All 687 product states and their 186 distinct prefix emissions are safe in the sense that the residuals are bounded and the emissions are safe. All 6,388 allowed terminal roots (state-dependent tails) are verified via 2,041 distinct original-run cell computations. Every tracked leftmost state repeats, with all other fragments retained. The 124 previously unclassified emissions close into a 976-state DAG into the safe set. Hence all paths in this bounded-gap subclass, including arbitrarily many disturbances and their terminal tails, have population uniformly O(rho^t). In the final proof we only need the very short paths (no emitted pair, or exactly one emitted pair) and the verified finite cell records shared with (c); no gap cutoff is imposed on E0 in the theorem.

(b) Whole-block transfer, the decisive closure. At any of the 32 phases of the fixed physical 24-pair suffix of q93, apply any driver z in Z with external anchor value 3. Transfer from right to left across the actual 24 pairs in that phase. The rightmost pair has external value 3, all other pairs have external value 1. For each pair preserve its complete output signal; any compatible prefix can be transferred exactly using the XOR law, before the finite normalized-tail cell computation. All 32*44=1,408 combinations have been checked, with direct integer encoding used in construction and anchored-length evolution in verification. Their final normalized outputs form a set of 35 signals, ALL in the original Y. Intermediate normalized tails need not lie in Y: 138 distinct intermediate tails occur, including 87 outside Y. This is why arbitrary independent pair-by-pair closure was not necessary, and why keeping the full fixed block matters. Every finite cell computation repeats; all emitted states are safe, including the 40 new roots closed by a 94-state DAG. This gives a uniform full-population bound C_Z rho^t for the 24-pair block under each of the 44 terminal drivers and 32 phases. For an arbitrary preceding compatible interval, the pairs remain inert, their bits run through exactly these phases, and their output is compatible throughout that interval. Thus the whole-block theorem holds for arbitrary interval length: the suffix remains O(rho^t), and the first-anchor output belongs to C. No statement about arbitrary blocks of 24 independent bits is needed. See `verify_block_transfer.py` and its log.

(c) Finite exceptional terminal interruptions. The pre-q93 T orbits from U, stopping at q93 or first repeat, involve 365 distinct words W. The verifier checks all 127 starts, including the single repeat, and d_r>=182 for each join; the 286 eligible finite H inputs reset into U, with 430 distinct combined T/H emissions all safe. Every possible terminal interruption r in W, z in Z (365*44=16,060) is certified via original-run decomposition. There are 5,443 distinct cell computations, all repeating, including 5,379 new records relative to (a). Their 1,266 distinct emissions include 312 not previously safe. A closed 4,456-state DAG into the older safe base proves these roots safe. The DAG constructor used the smaller safe base before the one-3 tail and bounded-gap terminal DAG additions, so it redundantly expands some already-certified states. Its verifier uses the same smaller base for checking rows, and the larger safe base for classifying which cell emissions are new; neither a changed cut nor a missing descendant is involved. Thus every finite terminal root has population uniformly O(rho^t), with a constant over the finite set of 16,060 roots. See `verify_terminal_bootstrap.py` and its log.

Every bound in (a)–(c) counts the entire physical population. A tracked leftmost cell state repeats exactly including its driver phase. Its own size and number of other fragments emitted per step are bounded; the other fragments have uniform O(rho^age) population, so the geometric sum over all emission times gives O(rho^t) for the cell. For the finite roots in (c), sum over their original run cells. For the 24 pairs in (b), transfer their exact signals and sum over the 24 original pair cells. The proof does not substitute a bound on residual size for a bound on all descendants.

## 3. The simultaneous induction (unbounded gaps and terminal delays)

We use the two families of population envelopes below, where population is the number of integers, including every descendant of all emitted pieces. At each fixed horizon the suprema are finite: every step at most doubles the run count, every run has at most three integers, and the starting words come from finite sets.

- E(t): supremum of the population of the single run ((2,2),) with external anchor 3, driven by any E0 signal, at age t.
- B(t): supremum for starting word r in U, external anchor 3, at age t, under any admissible sequence of episodes T^k H (k>=1 on V, k>=0 on R), optionally ending in T forever or T^k z with k>=0 and z any member of Z. The final driver z runs forever. Terminal choice is intentionally overapproximated: all 44 signals are permitted at a T boundary, regardless of the E0 automaton state. Guard cuts are bookkeeping only; count all physical descendants. For convenience omit any expression B(v) with v<0.

### 3.1 Exact bridge from E to B

If the E0 path emits no pairs or exactly one pair before its terminal signal, certificate (a) gives a uniform rho bound. Otherwise the first three symbols are necessarily (1,3,2): the first pair is (1,3) and both possible successor states emit (2,3). At age 3 the exact residual is r0 in R, with no other emissions (verified FAE bridge). The remaining complete pairs are (3,2) or (3,1). Between two (3,1) pairs there are at least two (3,2) pairs, by the four-state graph. At the start after the bridge there is at least one (3,2) before a possible (3,1). Group each (3,1) together with its immediately preceding (3,2) as H; the other (3,2) pairs are T. Thus before a first H from r0 k>=0, and subsequent H's have k>=1. For a finite E0 path of at least two pairs, the last pair's final 3 remains after the complete (3,X) grouping; the remaining driver is exactly 3 followed by the state-dependent terminal, hence a member of Z. It can begin immediately after an H or after any number of T pairs. If the path is infinite the grouping gives infinitely many H episodes or a final indefinite T. This is an admissible B schedule. The cases t<3 cost only a fixed constant. Therefore for some C_E,

    E(t) <= C_E rho^t + B(t-3).                         (1)

No assertion of a uniform rho bound for E or B has yet been made.

### 3.2 Indefinitely compatible population from an episode start

Let I_r(t) be the whole population from r in U under T forever. If the residual repeats among W, all emitted states are from a finite safe set and the residual is bounded, so I_r(t)<=C rho^t. Otherwise it reaches q93 at age d_r>=182. All prior emissions are safe. Under indefinite T, the physical q93 suffix is inert and gives its preceding 3 cell a C driver. By the inherited one-3 theorem the 3 cell contributes <=K_3 rho^(t-d_r), and its first-anchor output is E0. The original 2 cell at q93 is exactly the E system. The three physical regions partition all descendants. Thus by (1), for uniform C_I (all r are in a finite set),

    I_r(t) <= C_I rho^t + B(t-d_r-3).                  (2)

The delayed term is omitted for a repeating orbit and whenever t<d_r+3. This does not assume that E is already bounded.

### 3.3 Population of H emissions after an arbitrary compatible interval

For a completed H at the end of T^k H from r in U, let J_r(k,t) count the descendants at horizon t>=2k+4 of just those pieces emitted during the four H steps (not the surviving residual). If the H input occurs before the q93 join or in the repeating orbit, it belongs to the finite eligible set from (c), and the emissions are safe, uniformly bounded at rho (shift in age only helps).

Otherwise the orbit reached q93 at d_r<=2k and its suffix passed through some number of T pairs. The H suffix certificate (Section 1) applies at its current phase. The full first-anchor waveform of the original 24-pair suffix, from q93 onwards, belongs to C: a compatible prefix followed by the independent H suffix driver, whose normalized tail is in Y. This remains true regardless of subsequent external driver, since the H cut strictly inside the fixed suffix certifies the first-anchor signal forever. In particular the 3 and 2 original cells at q93 have population at age t-d_r bounded by K_3 rho^(t-d_r) and E(t-d_r), respectively. This bounds every H-emitted descendant of either original cell; they need not still be present in the guard-only residual, since physical ancestry is exact. The H-emitted descendants of the original 24 pairs themselves are bounded uniformly by the finite H suffix certificate (the surviving right residual is explicitly excluded). Consequently (1) gives, for uniform C_H,

    J_r(k,t) <= C_H rho^t + B(t-d_r-3).                (3)

Again omit the delayed term in finite-exception cases. This is a delayed estimate for H emissions, NOT an assumption that they have already been proved O(rho^t).

### 3.4 Terminal interruption after arbitrary T duration

Let P_r(k,z,t) count the entire population from r under T^k followed by z in Z. If the terminal switch precedes the q93 join or is in the repeating orbit, the compatible emissions up to the switch are from a finite safe collection and the residual at the switch is in W. By (c), its full terminal population has a uniform rho bound. The geometric sum of pre-switch emissions is uniformly bounded at rho even for arbitrary duration in the repeating orbit. The same bound holds for horizons before the switch in this case.

If the switch is at or after d_r, the entire q93 word has a compatible prefix until the terminal switch, followed by z. Its fixed 24-pair suffix obeys the whole-block theorem (b) and produces a C driver; the 3 cell has uniform rho population and gives the 2 cell an E0 driver. By (1), and adding the finite pre-q93 emissions,

    P_r(k,z,t) <= C_P rho^t + B(t-d_r-3).             (4)

with the same omissions as above. For horizons before d_r only the finite prefix is relevant. This is the crucial new estimate for arbitrarily long terminal delays. Treating individual intermediate tails as if they all belonged to Y would be incorrect; the 1,408 whole-block checks are what establish this estimate.

### 3.5 Close the induction

Fix any admissible B schedule and horizon t. Split the history into completed T^k H episodes and one final episode (possibly just a residual at the horizon). The start times tau of consecutive episodes differ by at least 4. The population at t is the sum of descendants of pieces emitted in completed episodes and the whole population from the final residual. A guarded cut certifies the emitted piece's entire future independently of later continuation. Thus the descendants at age u=t-tau of emissions from the T part of a completed episode form a subset of the population under the hypothetical indefinitely compatible continuation from the same start; bound them by I_r(u). For the H emissions use J_r(k,u). Equations (2),(3) bound a completed episode's contributions by C rho^u plus at most two copies of B(u-d_r-3). The right residual itself is counted in the next episode, not as a safe emission. If the last episode ends within its compatible part or the first three H steps, its evolution to the horizon agrees with T forever (H begins 3,2,3). Use (2). If the final driver is Z after some T's, use (4); if it is T forever, use (2). A completed H exactly at the horizon is followed by the next residual at age zero. All cases are therefore covered by

    B(t) <= sup_schedules sum_tau [C rho^(t-tau)
                                 + 2 B(t-tau-d_r-3)],

with omitted delayed terms as above, and one fixed finite C. In particular every B argument on the right is <= t-185 and every tau is at least four generations after the previous one. Assume by strong induction that B(v)<=K rho^v for every nonnegative v<t. The geometric series bound gives

    B(t)/rho^t <= C/(1-rho^(-4))
                  + [2 rho^(-185)/(1-rho^(-4))] K.

The bracket is strictly less than 1. In fact using only rho>11/10 it is less than 2*10^(-7), verified by exact rational arithmetic in `verify_contraction.py`. Choose K>=C/(1-rho^(-4)-2 rho^(-185)), increased for any finite initial base. This proves B(t)<=K rho^t for ALL t. By (1), E(t)=O(rho^t) as well. There is no circular use of an unproved E2 estimate: the induction uses only smaller horizons, with a strict 185-generation delay. No condition on the number or length of compatible intervals was used.

## 4. Conclusion for the original sequence

The isolated active frontier is governed by the permanent 3 anchor. The actual left boundary emissions after the finite initial bridge are T^k H blocks with k>=1 (or a compatible tail); the first H from S has finitely certified safe emissions and its residual is in V, by the inherited event and reset certificates. The actual future therefore lies in the B family with no terminal switch needed. The right inert population is O(t). All other pieces from the finite path from the seed to this isolated active frontier have a finite uniform rho envelope, by the safe graph and the inert states. Thus N_n<=C' rho^n for all n. Reachability of the positive irreducible reproductive core gives N_n>=c' rho^n for all sufficiently large n. Taking n-th roots proves the theorem. The archived irreducibility and exact root-isolation certificate identifies the global minimal polynomial as A of degree 489.

In particular neither the earlier upper bound 1.1071 nor any bound on the actual period-doubling event gaps is used for the equality. The infinite boundary memory is handled by the exact whole-block transfer and delayed induction, not by pretending the complete reproduction graph is finite.

## 5. Reproduction and review

The archive nests `prior_single_anchor_handoff.zip` unchanged. Extract its contents recursively as described in the earlier notes; run the inherited verifiers for the core graph and recurrence, modular factorization, frontier, reset, corridor and one-3 theorems. All earlier source and data are retained. The new scripts and exact data are at the outer archive root. From that working directory run:

    python verify_terminal_prefix.py
    python verify_block_transfer.py
    python verify_terminal_bootstrap.py
    python verify_contraction.py

Requires Python 3 and networkx. The construction scripts are `terminal_prefix_graph.py`, `terminal_cells.py`, `close_terminal_cells.py`, `explore_block_transfer.py`, `close_block_transfer.py`, `explore_terminal_bootstrap.py`, `terminal_bootstrap_cells.py`, `close_terminal_bootstrap.py`; the recorded construction time cutoffs were not reached. The independent verification scripts check the saved finite data without those wall-clock cutoffs. The constructors and verifiers use the inherited sound guarded and driven cut routines; their independent step computations switch between direct integer encoding and anchored-length formulas. The infinite arguments in this note are mathematical, not a formally mechanized proof-assistant derivation. External scrutiny of the inherited certificates and Sections 1–4 is appropriate.

