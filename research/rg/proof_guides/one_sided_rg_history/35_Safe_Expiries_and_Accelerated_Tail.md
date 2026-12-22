# One-sided RG — checkpoint 35: local safe-expiry theorem and exact accelerated tail audit

Target: `N(t)=4 sqrt(t/3)+O(log t)` for the R1 seed and the one_neighbor rule. This continuation uses the global clean-feeding theorem, autonomous red genealogies and compensated green ledger (26,31,32), terminal reset clock (29), and the protected bulk/tail reduction (34). All mathematical statements below inherit those dependencies; no independent formal verification of those earlier proofs is claimed. The upper asymptotic remains open.

## 1. Local safe-expiry theorem

At generation e, call a bounded expiring cut `(1,2)` safe if its immediately adjacent maximal green blocks have one or two tokens each, each of those greens has magnitude at least 7, and each of their outside red blocks is a protected cut `(1,B)` with B>=3. For the rightmost cut, allow the right group instead to be the terminal singleton G_c (c>=7) followed by oscillator +/-2. In the negative oscillator phase this means that the maximal terminal green block has two tokens, one of which is the oscillator. The left guard remains required. Safety is a local property, not an assertion that all other cuts in the word have distinct deadlines or that the whole word is regular. The threshold 7 is conservative.

**Theorem.** If a safe cut expires, its marked G2 in generation e+1 lies in a unique flip block in generation e+2. That block has exactly one mark. If bounded, its prospective completed charge q=b-k+m is zero. If terminal, its charge is at most one (in fact one by the terminal charge formula). Here b is the number of non-expiry raw green births before the red genealogy is protected or extinct, k is flip-block width and m is number of consumed expiry marks. Charge is defined before any subsequent green fusion losses.

Proof: The outside guards at e have B>=3 and at e+1 have B>=2, so the outermost greens at e+1 feed in the next transition even if a guard expires then. Both expiry faces feed at e, the expiring cut gives the marked G2, and no local green equality fusion can remove it (all adjacent greens have magnitude >=8 at e+1). Each old double has both members fed by one donor in the transition from e to e+1, and preserves their inequality. Hence the green block at e+1 formed by the two adjacent colonies and the mark has its outermost greens fed, with all other greens unfed. For the interior case the newly flipped block is one of

    W=(2), (a,2), (2,b), (a,2,b), a,b>=8.

There is exactly one mark, since the other guards remain red at e+1 and separate this block from all other expiry-born greens. The genealogy of (2) is extinct on the next feed and has b(W)=0. The block (a,2) produces `(1,a-1),G2`, so b(W)=1. The block (2,b) produces `G3,(b-1)`; the bounded singleton b-1 feeds its two faces and produces protected `(1,b-3)`, so b(W)=1. The block (a,2,b) emits `(1,a-1,1,2,1,b-1)` in its first red-only step. In the next red step its outer units are eaten/decremented at the boundaries as usual: the leftmost unit disappears, the last b-1 decreases to b-2, and the resulting run emissions are `(1,a-1,1,1,1,2,1,1,1,b-2)`; normalization yields `(1,a-1),G3,(2),G3,(b-2)`. The bounded singleton 2 disappears; the other singleton becomes protected `(1,b-4)`. Thus exactly two raw non-expiry births. In every bounded case b=k-1, m=1 and q=0. No pairwise magnitude separation is used, and a=b is allowed. Any later negative green fusion only decreases compensated population.

For a terminal safe cut, if the oscillator is G2 at e, it flips to R2 at e+1. The terminal green has increased by one and feeds from that R2 at e+1. The marked flip block is (2) or (a,2) and the preceding calculation gives q=0. If the oscillator is R2 at e, it changes to G2 and the terminal green increases by two. In e+1 the terminal green and oscillator are unfed; the newly flipped block is `(2,c+2,2)` or `(a,2,c+2,2)`. Its sole mark is the middle expiry-born 2; the rightmost 2 is the oscillator. On the actual post-8687 orbit every terminal reset has magnitude >=14 by checkpoint 29. Thus checkpoint 32 gives q=m=1. The statement for terminal cuts is used only on that orbit; synthetic checks include smaller terminal values but no general extension is needed. This completes the theorem on the orbit under the inherited hypotheses.

## 2. New sufficient global estimate

Let U(T) count **unsafe individual internal tail cut expiries** through T, using the local test above at their expiry generation. During the three-step interface macrosteps of checkpoint 34 use the deeper tail with its still-protected left guard; the site-104 expiry itself is accounted for as an external input and is not an internal expiry. Let K(T) count actual terminal resets (O(log T) by checkpoint 29).

For any bounded flip block, q<=m by checkpoint 32. If q>0, it cannot contain a safe expiry mark: the local theorem would force m=1 and q=0. Therefore its positive charge is at most the number of unsafe parent expiries used by this block. A terminal reset block has q=m by checkpoint 32; if a safe parent is present it is its sole mark and q=1, charged to that terminal reset. If all marks are unsafe, charge q to those parents. The ordinary terminal oscillator has zero charge. Each expiry mark is consumed in exactly one flip block, so the charging is injective per parent. Initial marks at the fixed starting state, if any, are only a constant (at t=8687 there are none). Consequently

    Q_tail^+(T) <= U(T)+K(T).

By checkpoint 34, with adjusted green potential X and initial X0=86,

    X(T) <= 86+B_ext(T)+U(T)+K(T),
    R(T) <= 10[86+B_ext(T)+U(T)+K(T)],
    N(T)=4 sqrt(T/3)+O(log T+U(T)).

Thus U(T)=O(log T) is sufficient for the full conjecture. This alternative target does not require counting all visible resonant births. Distant simultaneous expiries are harmless if their local tests pass. The new theorem does not prove the U bound. In particular, clean feeding alone cannot establish it. The required global reachability induction is open.

## 3. Exact accelerated tail simulation

Checkpoint 34 makes the fixed-tail input at site 104 entirely nominal, regardless of the binary frontier faults at site 102. Starting at t(104)=8687, the literal seed suffix after the 38-token prefix and four-token site 104 has 180 tokens and X=86. `dump.cpp` obtains the exact suffix using the inherited C++ literal implementation. The stored `tail8687.txt` is that output.

The stable-state test in `event_tail.py` requires all bounded red blocks to be protected `(1,B)` with B>=2; nonterminal green colonies have one or two tokens, and the terminal is a singleton of magnitude >=5 plus the alternating oscillator. A protected left guard from the nominal site-104 schedule is supplied. In a regular countdown of h steps, where h is no greater than any live protected cut's remaining time B-2 (including the external guard), the exact update is:

* subtract h from each B;
* add 2h to the magnitude of each interior singleton and h to each member of each double;
* add h+floor((h+[oscillator initially red])/2) to the terminal green;
* toggle oscillator sign iff h is odd.

This follows from protected-cut persistence, both greens of each double gaining equally, and the terminal oscillator alternating. All inequalities in the double and terminal persist. No green can merge across a live protected cut. The update stops at the expiry state, not after it. Thus it is an exact arbitrary-integer acceleration, not an approximate asymptotic map. The initial suffix and literal steps are evaluated by the same original rule; the code also contains an independent marked clean-step evaluator with per-literal-step comparison against the original Python rule.

At each site-104 deadline, take the exact left DS inputs from checkpoint 34, replay its three literal steps using the protected left guard from site 106, and compare the deeper tail against independent ordinary protected-boundary steps. The tail begins with the newly imported double at the macrostep end. The adjusted X during the first two intermediate states is 1+X_deep; their tail lengths are checked as 4+len(deep). Each completed external macrostep adds one to X plus any ordinary deeper charges minus fusions, as proved in checkpoint 34.

The audit checks the exact compensated identity X=86+external+Q-L at every literal state and macrostep substate, counts marks and safety at every expiry, and checks that X is unchanged by every countdown jump. No cut expiry is skipped. The endpoint T=10^25 is outside an active external macrostep. The script is intended for endpoints outside those three-generation macrosteps; it will assert rather than claim an incorrect endpoint otherwise. The seven requested snapshot times also avoid these macrosteps.

## 4. Completed numerical results

The `audit_25.log` run reaches exactly 10^25 from t=8687, with arbitrary-precision integers. It is a finite exact reduced-tail replay conditional on checkpoint 34, not a full physical sequence of 10^25 literal steps. It gives:

* 6,423 exact countdown jumps; 9,999,999,999,999,999,999,971,455 generations skipped by the exact jump identity.
* 19,552 ordinary literal tail steps, each independently compared with the original Python rule; 102 external macrosteps (306 extra literal steps).
* 6,322 individual internal protected expiries at 6,321 distinct dates, including those in deeper tails during macrosteps.
* One simultaneous date, e=94,355 (two spatially isolated safe cuts).
* Six consecutive distinct expiry-date gaps <=8: all before generation 61,694. The minimum among later distinct gaps exceeds 8 on this finite run. This is not an all-time separation proof.
* Zero unsafe individual expiries, including the two cuts at the simultaneous date.
* 6,263 bounded flip blocks, all q=0. 120 terminal reset blocks (excluding ordinary oscillator flips): 59 q=1, 61 q=0. No positive bounded charge, no negative bounded charge.
* 87 green fusion losses; Q=59; X_final=86+102+59-87=160; maximum adjusted X=161.
* Final tail length 334, maximum 335 including the intermediate external macrostep states. Initial tail length 180.

`audit_1M.log` is a completed independent marked audit through 10^6, with seven exact snapshot words stored in `snapshots.txt`. `snapshot_check.cpp` independently replays the entire literal seed orbit through 10^6 and checks the suffix token-for-token at generations 10000,20000,50000,100000,200000,500000,1000000. All seven pass. The code for the longer audit was subsequently augmented to count safe expiries and intermediate lengths; this does not change its transition rules. `local_checks.py` passes 6,000 synthetic safe-cut checks (both oscillator phases, all four interior colony types, equalities between different colonies, outside guards as small as B=3) and 1,000 randomly generated exact countdown comparisons against literal replay. Those checks are corroboration, not proofs of global safety.

A preliminary longer exploratory run was interrupted by its execution time limit and is not used for any completed-horizon claim. Neither its partial output nor the earlier literal trajectory record is needed for the 10^25 results.

## 5. What remains and how to attack it

The finite audit suggests the stronger conjecture that every internal tail expiry after t(104) is locally safe. If true, U(T)=0 there and the complete upper asymptotic follows immediately. The finite data do not prove it. It is not necessary to prove that strong conjecture: an O(log T) unsafe-cut count suffices. The next useful invariant should be formulated at births and changes of the neighboring cuts, using absolute deadlines and green age/intercept bounds. Spatially distant simultaneous dates must not be excluded, as the actual tie at 94355 shows. An invariant that guarantees the safe neighborhood at each expiry (or charges its failures to the logarithmically many external or terminal events) would close the proof. This is a global timing/age problem, not another red-block genealogy problem.

## 6. Reproduction

    g++ -O3 -std=c++17 dump.cpp -o dump && ./dump > tail8687.txt
    python local_checks.py
    python audit_tail.py 1000000 snap > audit_1M.log
    g++ -O3 -std=c++17 snapshot_check.cpp -o snapshot_check && ./snapshot_check
    python audit_tail.py 10000000000000000000000000 > audit_25.log

`reference.py`, `verify.cpp`, and the main previous proof documents are included; other earlier certificates remain in their respective checkpoint packages. No complete asymptotic theorem is claimed.
