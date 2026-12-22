# One-sided RG — checkpoint 36: deferred fusion potential and endpoint-resonance reduction

Target: N(t)=4 sqrt(t/3)+O(log t), for the R1 seed with the normalized one_neighbor rule. This checkpoint inherits the global clean-feeding/no-trapped-G3 theorem (26), red-block autonomy (31), sharp raw-birth counts and compensated green ledger (32), geometric terminal clock (29), protected bulk/fixed tail (34), and safe-expiry result (35). No independent formal verification of the inherited results is claimed. We obtain a strictly weaker sufficient tail condition than bounding all unsafe expiries. The complete asymptotic upper bound remains open.

## 1. Forced fusion from interior expiry marks

Use positive integers for red magnitudes and G_v=-v for green. Let W=(w_0,...,w_(k-1)) be a newly flipped green block, at generation u, bounded by greens or reaching the terminal endpoint. Every entry is 2 or >=4, and adjacent entries are distinct, by the inherited normalization and no-trapped-G3 result. In a terminal reset block the last two entries are c,2 with c>=14 and the oscillator 2 unmarked. The ordinary terminal oscillator (2) is treated separately. Marked entries are 2 and are the greens born from a protected expiry immediately before the flip. Let m be their number. The inherited raw-birth charge is q(W)=b(W)-k+m.

Call a marked position interior if 0<i<k-1. Select every interior marked position, except the following possible right-edge exception in a bounded block:

    k>=4, i=k-3, w_(k-3)=2, w_(k-2)=w_(k-1)-1.

The last two magnitudes in this exception are B,B+1 with B>=4. Write p(W) for the number selected (this p counts promised fusions, NOT the protected-reservoir count p used in checkpoint 33). Every selected position forces a distinct green-fusion loss exactly at generation u+3, independently of the exterior, on the clean orbit.

Proof. First-feed changes are confined to the endpoints of W (one decrement each, or only the left in the terminal case). Equal surviving runs can occur only at those edges, since original neighbors differ. In width >=3 an interior 2 cannot join a neighboring run: its neighbors are >=4, and a decremented endpoint neighbor remains >=3. Its own emitted count-value pair is (1,2). Its following count is 1 except if the following two original values join at the right endpoint, the exception just excluded. In that exception the following count 2 would fuse with the selected value 2 itself. No left-edge grouping has this effect. A terminal block has no right decrement, so no analogous right-edge exception. For k=3 with an interior mark the neighbors are >=4 and neither grouping occurs. Width one and two have no interior marks.

For a selected position, its local red word after first feed/reproduction/normalization (generation u+1) is

    a,1,2,1,b       with a,b>=3.

Here a,b are its neighboring original large values after any endpoint decrement. They stay red through the first normalization: their neighboring counts are 1 or 2, and a,b>=3. A left endpoint originally 2 can consume the count preceding a, and a right endpoint originally 2 can emit a seed next to b, but neither removes these displayed red values or the displayed two internal counts. The entire displayed word belongs to one red block. At the next feeding step its internal 1,2,1 are untouched, and a,b can lose at most one each (if either is now a red-block endpoint). They are still >=2. They occur as individual surviving runs: the only possible neighboring count-2 grouping is at a block end, where an adjacent high value inside that block cannot decrement to equal it. In particular the right neighbor b emits its count 1. The second reproduction therefore emits, locally,

    ...,a', 1,1,1,2,1,1,1,b',...   with a',b'>=2.

The two triple runs of units fuse to distinct G3s. At u+2 the local pattern is

    R_(a'),G3,R2,G3,R_(b').

No green normalization at this step can merge these G3s with exterior greens because red values separate them on both sides. Both G3s feed from two donors on the next step: the shared R2 supplies exactly its two requested units, and global clean feeding accepts their other donors. They become G5 and G5 while the R2 disappears, and at u+3 the two adjacent G5s necessarily fuse. A larger same-value green run can only add to the loss. This proof needs no regularity of either outside green face. They continue to feed while an adjacent red block exists, by the clean-feeding theorem and red-block autonomy.

Different selected 2s are separated by at least one original nonunit large value. The G3 pairs associated to them are disjoint, even if neighboring pairs share an exterior red donor; all requested feeds are accepted. Distinct W blocks have disjoint red-only genealogies. Promises from different birth dates have different due dates. In particular no required loss is counted twice: at a given transition the pairs are disjoint sets of two fed greens, and each same-value normalization run loses at least as many greens as there are disjoint forced pairs in that run.

## 2. Exact treatment of the right-edge exception

If the exceptional right triple (2,B,B+1) occurs with its 2 interior (k>=4), the sharp raw-birth formula from checkpoint 32 gives b(W)-k=-3 for k>=6. The widths 4 and 5 have the same value, by the following direct traces of the red genealogy. In width 4, W=(a,2,B,B+1), a>=4. First reproduction produces (1,a-1,1),G4,B. The two bounding unit counts of the left red fragment disappear in the next feed; a-1>=3 becomes a protected pair. The singleton B produces a protected pair as well. Thus b=1=k-3. In width 5, W=(a,c,2,B,B+1), c>=4. The first step produces G4,B at the right edge. The left fragment is (1,a-1,1,c,1) if a>=4 with no grouping, or G3,(c,1) if a=2, or (2,c,1) if a=c+1. In the first case its next feed produces a protected pair followed by one G3 and a bounded large singleton c; in the second case it produces a protected pair; in the third case it produces one G3 and a bounded singleton c. In each case there is one additional raw green birth, counting the initial G3 when present, and no further nonexpiry births; the B singleton protects. Thus b=2=k-3. These red genealogies are stopped at first protection, not at the later expiry of a small cut. This gives the exception formula at all relevant widths.

## 3. Corrected block charges

Let e(W) be the number of marked distinct endpoint positions (for a width-one word count its single position only once). Let d(W)=1 if the exceptional interior mark of section 1 is present, otherwise 0. Then

    p(W)=m-e(W)-d(W),
    q_eff(W)=q(W)-p(W)=b(W)-k+e(W)+d(W).

For a bounded block with d=1 we have b-k=-3 and e<=1, so q_eff<=-1. Otherwise q_eff=b-k+e. For k=1, the only marked possibility is W=(2), with b=0 and q_eff=0; other singleton blocks have nonpositive charge by checkpoint 32. For k>=2 use b<=k and b=k only if w_(k-1)<=6. Set

    E2(W)=[k>=2 and both endpoints marked],
    Es(W)=[at least one endpoint marked and b(W)=k].

Then for every bounded block

    max(q_eff(W),0) <= E2(W)+Es(W).

Indeed if b<k, positive charge requires e=2 and is at most 1; if b=k, e<=2 is bounded by the sum of those two indicators. The exceptional d=1 case is already nonpositive. In particular a single interior mark, or arbitrarily many interior marks, cannot cause positive corrected bounded charge, regardless of simultaneous expiries. Even a marked endpoint with other interior marks is nonpositive unless b=k. The small-edge case Es requires last magnitude <=6. The two-end case requires two simultaneously expiring parent cuts with their marked greens at the two ends of the flipped run. These are stricter conditions than unsafe expiry or visible resonance. If both indicators hold for one block, count both.

For a terminal reset, b=k, the oscillator is unmarked, d=0 and e<=1, so q_eff=e<=1. Ordinary oscillator flips have zero charge. Thus ALL terminal charge, after promised fusions, is bounded by the number K(T)=O(log T) of terminal resets, with no resonance assumption and no width restriction.

## 4. Deferred-fusion potential (pointwise, not merely at regular returns)

Use the fixed tail from checkpoint 34, beginning at t0=8687. Its adjusted compensated green count is X=H+Phi-M (use the deeper-tail +1 convention during external three-step macrosteps). Initially X0=86, with no marks and no pending births or promises. Let B(t) be the number of forced fusion pairs from blocks born since t0 for which the promised loss at u+3 has not yet occurred. When a block is born add p(W) to B, and on its due transition subtract p(W). Define Y=X-B.

Key pointwise bound:

    2B(t)<=X(t),    X(t)/2<=Y(t)<=X(t).

For a promised pair aged 0 or 1, the two distinct future nonexpiry G3 seeds are included in Phi, because their red genealogy has not stopped at protection and the seeds will be born at age 2. For a promised pair aged 2 the two actual G3s are distinct current unmarked greens, included in H-M. They cannot be expiry-born marks (which are G2). Distinct pending pairs at ages 0/1 count distinct raw births in disjoint genealogies or different positions within a genealogy. At age 2 the pairs are distinct actual greens; they cannot be also counted as a future birth. Thus each pair can be assigned two distinct units of H-M+Phi. This is a multiplicity bound on the state potential, not an assumption that the physical length stays near its regular return.

In an ordinary transition let d_t be the number of due pairs and L_t the total actual negative fusion loss. Section 1 gives L_t>=d_t. Checkpoint 32 gives Delta X=sum q(W)-L_t. By definition Delta B=sum p(W)-d_t, hence

    Delta Y=sum q_eff(W)-(L_t-d_t).

For the external site-104 macrostep use the checkpoint-34 decomposition. Its first tail singleton and own following cut are protected for the duration of the macrostep. No pending pair crosses a protected cut: at ages 0/1 its relevant segment is an unprotected red block; at age 2 its two greens are separated by a singleton R2. The removed first site cannot contain a pending pair, and none of its interface tokens is part of such a pair. Therefore all deeper promises remain in the deeper tail and evolve autonomously. At macrostep completion the only additional change of Y is the established +1 import, exactly as for X. Intermediate adjusted X includes 1 plus the deeper X, which preserves 2B<=X. There is no unaccounted promise crossing the interface.

Summing and using the previous section, with E2(T),Es(T) cumulative indicators of newly flipped bounded tail blocks, gives

    Y(T)<=86+B_ext(T)+E2(T)+Es(T)+K(T).

The two external clock counts B_ext,K are logarithmic. Checkpoint 34's all-state length inequality R<=10X, including the interface convention, now implies

    R(T)<=20[86+B_ext(T)+K(T)+E2(T)+Es(T)].
    N(T)=4 sqrt(T/3)+O(log T+E2(T)+Es(T)).

So only E2(T)+Es(T)=O(log T) is needed for the asymptotic upper bound. This is weaker than checkpoint 35's sufficient U(T)=O(log T): by the safe-expiry theorem, each block counted by E2 uses at least two unsafe parent marks; each Es block uses at least one unsafe parent mark (b=k and m>=1 gives positive raw q). If both indicators apply the two unsafe marks suffice to charge both. Distinct blocks consume distinct parent marks. Up to the fixed starting-state constant and the time shift from expiry to flip, E2+Es<=U. This theorem does not prove the new bound. It does not require a separate upper bound on unsafe interior marks or simultaneous terminal expiries, and it accounts for the transient delay before a forced loss is realized.

## 5. Sharp synthetic obstructions

The remaining event types cannot be discarded in arbitrary clean configurations. For example the core (G100,1,2,G100,1,2,G120) with large protected exterior guards creates W=(2,102,2) two generations later. It has m=2, b=2, q_eff=1, no interior marked 2, and retains its +1 green gain after four generations. The initial full example is (-1000,1,10000,-100,1,2,-100,1,2,-120,1,10000,-1000); its green count goes 5,7,4,6,6. A small-edge example is the full word (-1000,1,10000,-100,1,2,-3,-50,1,10000,-1000). It creates W=(2,4) at generation 2, with b=k=2, m=1, q_eff=1. Its green count goes 5,6,4,5,6; another flip follows later, so this does not assert persistent long-term growth from that charge. Both are synthetic clean local examples, not known reachable from R1. They demonstrate why neither endpoint event class can simply be declared impossible by cleanliness alone.

## 6. Verification

`verify_fusion.py` enumerates all normalized words of widths 1..5 over {2,4,5,6,7,8}, and checks 10,000 seeded random bounded words up to width 80 plus their eligible terminal versions, marking every 2 (except oscillator), and five targeted cases. It verifies the corrected bounds via inherited raw-birth evaluator; compares the independent marked evaluator to the literal reference for each of three transitions; finds at least the required number of disjoint G3,R2,G3 patterns at age 2; and checks the third-step actual fusion loss. The bounded synthetic words have large protected external guards. All 14,691 bounded and 9,871 terminal cases completed: 73,686 literal comparisons, 139,141 selected pairs, 236 right-edge exceptions, 491 two-marked-end cases, 601 small-edge cases, no failures or interrupted nonclean runs. These tests support the local proof, not all-time reachability.

`verify_ledger.py` independently identifies flip blocks and exact marker positions, schedules each promised fusion at its due date, and audits both potentials, actual losses and the 2B<=X inequality at every literal transition and exact countdown jump, including external macrosteps. The reduced-tail replay reaches exactly 10^12, conditional on checkpoint 34. There are 2,042 countdown jumps, 6,348 literal steps (including interface deeper steps), 1,977 bounded blocks, 46 terminal resets, 40 external imports, 38 promised and paid losses, no E2/Es events, maximum pending count 1. Final X=Y=114, Q=26, L=38; max Y=114, max tail length 236. There are 15 positive corrected charges in this run, all terminal. This horizon is shorter than checkpoint 35's 10^25 audit; it is a new diagnostic of that same trajectory, not a new record. No all-time bound on E2 or Es has been proved.

Reproduce with Python 3:

    python verify_fusion.py
    python verify_ledger.py 1000000000000

## 7. Next target and handoff

Attack the endpoint events, rather than insisting on a globally isolated expiry schedule. An endpoint mark means its adjacent outer surviving green was already the end of the whole unfed interval; in regular expiry neighborhoods a two-ended event therefore needs simultaneous cuts with surviving outer singleton faces. The interior geometry can be arbitrary. Seek a deadline/age inequality for these endpoint faces at cut birth, or an amortized budget for the number of such two-ended events using the logarithmically many boundary inputs. Small-edge events require a newly flipped endpoint <=6, a short-age constraint; the required frequency remains open. A general proof of safety is no longer required for this route. All inherited assumptions must be independently scrutinized before calling the final result complete.
