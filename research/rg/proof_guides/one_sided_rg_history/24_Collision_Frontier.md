# One-sided RG — collision-tolerant frontier and reset resonances

Continuation of STRUCTURAL_CLOSURE.md. The target remains N(t)=4 sqrt(t/3)+O(log t). No new original-seed or reduced trajectory levels were simulated; the archived reduced map ends at level 400. New results are exact affine local case certificates (with separate concrete checks), elementary algebra, and a scan of the saved 36,332 events. This is not a proof of all-time reachability or the conjecture.

## 1. Three-gap complete bursts

Use the inherited one_neighbor rule, signed negative greens, positive reds. Three consecutive internal reservoirs (1,2+l_i), i=1,2,3, have l_i in 0..7 and min l_i=0. Four interior colonies have lengths in {1,2}. For the terminal family the last colony is a singleton and followed by oscillator +/-2; the other three lengths are in {1,2}. Initially each core green and outer guard magnitude >=40. The original affine verifier assumed pairwise separation >=40 of distinct core variables, which is sufficient for its exact sign and equality decisions. Guards need not be separated. There are (8^3-7^3)*16=2704 cases for each family.

First regular return: all 5408 cases certified; interior durations <=11, terminal <=14. Interior H changes +1/0/-1/-2: 53/1443/1119/89. Terminal changes: 321/1762/617/4. 10816 independent literal comparisons on clustered values satisfying the case inequalities. 14 nonreset terminal-patch positive cases preserve the terminal reservoir and oscillator exactly; their gain is upstream. Some first regular returns still contain an initial small reservoir. Thus first-return certificates alone do NOT cover the entire burst if a subsequent input has small newborn greens.

Complete burst: continue until a regular return at which every internal reservoir's second entry is a large-variable affine atom (not a small constant). This covers intermediate early returns and any intervening small newborn values, with no renewed large-input assumption. All 5408 cases pass with clean feeding, singleton surviving red runs and exact exterior cut countdowns at every step. Maximum durations 12 interior, 14 terminal. Interior changes +1/0/-1/-2: 62/855/1656/131. Terminal changes: 310/1766/622/6. 10816 further independent literal comparisons. At the complete return every original core variable occurs exactly once, with coefficient +/-1, magnitude increment <=2*duration; constants have absolute value <=28. The regular return test ensures large-derived reservoirs >=2. Hence the linear maximum magnitude bound M(t)<=2t+C (C>=28 and appropriate initial/exterior bounds) survives these complete maps and their independent compositions at returns.

The exact domains can be relaxed: the code records every comparison of distinct variable atoms with equal coefficient and signs as Xi-Xj != d, where d is the exact offset difference divided by the coefficient. Since all initial magnitudes >=40, constant/variable decisions are already strict; same-variable comparisons are exact. Inductively the same branch is valid on the conjunction of the recorded exclusions, without global pairwise separation. Every recorded comparison involves neighboring original green indices. First returns: at most 5 exclusions per case, |d|<=6 interior or <=8 terminal. Complete bursts: at most 5, |d|<=8 both. Thus a sufficient domain for complete bursts is adjacent-in-green-order magnitudes differing by >=9. Even this is unnecessary if the particular exclusions in complete_exact_domains.csv hold. The exact domains do not cover small initial magnitudes below 40 or cases failing the non-equalities.

## 2. Frontier binary fault survives complete bursts

For one, two, or three adjacent active gaps, restrict first lag to zero (frontier's gap is earliest or tied) and first colony to a double G_a G_b; other lags 0..7, remaining colonies arbitrary of the above types. There are 1092 certificates including interior and terminal variants. For every case, at the complete regular return of duration L, the left core begins

    G_(a+2L-2) 1 (b+3+f-L) G_...

where f in {0,1}. Further, starting at generation 3+f, the first cut is already formed as G_(a+4+2f) 1 b G_..., and in EVERY intermediate step through completion its two-red reservoir follows ordinary countdown and the left singleton grows by two. Counts f=0:478; f=1:614. Maximum burst duration 14, but latest cut formation 4. The script verifies each affine prefix at every step; it also checks literal prefix formation with a shortened left guard B=7 (left deadline t+5) on an independent concrete input for each case. The shortening is valid symbolically by the inherited protected-cut argument: exterior guard is needed only through formation, and the core-facing green consumes it as certified, without any comparisons to the exterior variables.

At original expiry t, charge J=a+b-t. The renewed deadline is D'=t+b+1+f. At return, singleton charge J'=g-2(t+L)+D'+1=J+f. These are exactly the old DS/DD/terminal binary-fault laws. Since the renewed cut is ready by t+4, the existing predecessor separation A>=5 suffices for the upstream repair. When the predecessor's DS begins before the remaining right trace is finished, the renewed cut can glue it to the certified right trace, provided its residual lifetime covers both remaining local pieces. The right piece already certifies the cut until its return; the upstream DS needs the inherited B>=3 margin. This is an extension of protected-site safety, not a proof of the collision geometry from R1 or of child admission through arbitrary collisions. It does not cover a collision beginning to the left of the frontier expiry, a change of spatial labels upstream, a non-DS predecessor, >3 gaps, larger offsets, or exceptional magnitudes. Old recovery liveness uses isolated-event histories and has NOT been extended wholesale to the collision grammar.

## 3. Robust right clock and positive-interior resonance

At the complete terminal return, 2600 cases reset the terminal green to a constant 3..15 with new reservoir B=c+k, k>=-7, where c is the old terminal green. The remaining 104 cases keep the original terminal green with gain >=duration and nonpositive total green increment. All 310 positive complete terminal bursts are resets; each contributes at most one. This corrects the misleading first-return classification in which upstream positive events may occur before a pending terminal timer fires.

Assume a terminal history covered by the single/pair/triple complete maps (with a protected countdown between touching bursts), each touching burst starts with last reservoir <=9, and a reset reservoir B>=72. As in the earlier geometric proof, after B-9 countdown steps c>=3+(B-9)+floor((B-9)/2)>=1.5 B-11. Nonreset bursts only grow c. Next reset has B_new>=c-7>=1.5 B-18>=1.25 B. Thus O(log t) positive terminal increments still follow. This assumes a valid decomposition into touching bursts; arbitrary larger collision histories are not covered. For pair maps one may use first returns only if the next input again meets the catalogue; alternatively the complete pair versions can be certified with the same routine (frontier pair subset checked). Do not treat an upstream-only early return as a terminal reset.

All 62 positive complete interior triple cases require a tie among the initial three expiry offsets. None with pairwise distinct initial timers gains a green. This is a finite exact theorem on the generic three-gap domain, not a theorem for arbitrary widths. It shifts the positive-collision budget towards excluding or counting exact deadline resonances. A bound on the number of such positive bursts is still needed for the suffix ledger; the shape-only grammar does not bound it.

## 4. Exact reset-resonance table for isolated events

At original expiry t, write L,R for exterior guard magnitudes, b for the last left green and c for the first right green. Existing neighboring deadlines have offsets L-2,R-2 from t. The isolated local maps give new internal deadline offsets:

    SS: none
    SD: c
    DS: b+1
    DD: b+2, c
    S+: c+3
    S-: c+8
    D+: b+2, c+3
    D-: b+1, c+8

Terminal maps have only the left guard. This table was independently regenerated from the exact affine traces. It gives a finite list of reset strips to exclude in an isolation induction: insert the new offsets between surviving neighboring offsets, and require every successive difference to have absolute value >=9. For example DS needs |b-L+3|>=9 and |b-R+3|>=9, DD additionally has internal difference |b+2-c|>=9 and outer differences |b-L+4|>=9, |R-c-2|>=9. SS removes a gap and needs |L-R|>=9. Unaffected neighboring differences remain unchanged in absolute deadlines. The spacing test is sufficient, not necessary: its violation is a potential collision, many of which are covered above. For an already expanding admitted parent the left-side reset difference b-L+3+f is the next parent B interlacing margin, and eventually >=9. The unresolved reset inequalities are largely on the right side or after SS deletion. The generic large-magnitude counterexamples in the previous report show these strips cannot be excluded by initial timer spacing alone.

## 5. Forecast-floor transfer lemma for isolated events

At a regular idle colony at time s let d be the time until its earliest adjacent deadline. For each green magnitude g define F=g+v*d, v=1 for a member of a double, v=2 for an interior singleton, and v=1 (conservative) for terminal nonoscillator singleton. Under ordinary countdown F is constant (or nondecreasing for terminal). Suppose F>=40 for every idle green, initial doubles have unequal members, and adjacent deadlines differ by >=9. Then the next expiring gap has both core colonies at magnitudes >=40. The isolated generic maps need only unequal initial double members; additionally SS needs its singleton magnitudes unequal and S- needs right magnitude != left magnitude+2. These exact equalities are the only extra variable-variable tests for the eight isolated maps. Require protected cuts and correct external feeding as before.

At return the surviving large greens have only grown. The newly created small greens are not required to be >=40 yet; they must have forecast >=40. The three outer cooldown conditions needed are:

    DS: R>=43 (new G2)
    SD: L>=42 (new G4)
    S+: L>=42 (new G4).

For DS the new G2 has earliest remaining deadline min(b-2,R-5), hence forecast >=2+min(38,38)=40. For SD G4 the remaining deadline is min(c-4,L-6)>=36, hence F>=40. For S+ G4 the corresponding bounds are min(c-1,L-6)>=36. DD creates an interior G10 at return 5 with next deadlines at least 35 away, so F>=80. Terminal S+ and S- create terminal G3 at returns 4,7 with lifetimes at least 39,41; terminal D+ creates G5 at return 5 with lifetime >=38 and middle G10 with both lifetimes >=37; D- creates G3 at return 7 with lifetime >=41 and G8 with both lifetimes >=34. (These use b,c>=40 and the exact table.) SS creates no small green. Output doubles are unequal automatically (large vs small), except SS, which uses its equality exclusion. An unaffected colony has the same incident deadlines and countdown, so its forecast property persists. Certified disjoint patches can be composed using the protected cuts; supplied external/injected colonies must also satisfy their own forecasts. This is a local inductive transfer theorem for isolated histories, not for general collision bursts. The first departure from this *sufficient isolated induction* must be a reset-margin failure, an equality exception, a cooldown failure, or an external/gluing failure, rather than a separate inexplicable loss of large green magnitudes. A complete collision burst can have a weaker next-event forecast (the threshold 40 need not persist), so further work is required for collision-mode induction.

## 6. Archived audit

The exact saved 36,332 event inputs pass 72,372 new adjacent reset-difference comparisons. Minimum by type: DS 613, DD 100, SD 2138, SS 37, S+ 2718, S- 1002, D+ 5935, D- 2607. All >=9. Minimum event core green 98. DS right guard >=101; SD left guard >=102; S+ left guard >=2609. Equality exclusions: SS difference >=303; S- shifted difference >=58. All 67,076 conservative forecasts at the 398 archived entries U_3..U_400 are >=292 (first suffix colony's right gap is already active, hence no left guard needed for the forecast). These are finite checks only; they do not prove future inequalities or extend full-seed reachability beyond the inherited checkpoints.

## 7. Remaining objectives

Major progress: complete-burst coverage and binary-fault safety for generic right-side collisions. Unlike first-return coverage, the complete certificates include short-lifetime leftovers and newborn green interactions. The exact target for separation is now a finite set of timer reset resonances plus the small number of magnitude/cooldown exceptions. The next task is proving reachability inequalities (or a quantitative budget for resonances), extending the full-burst grammar to wider and exceptional inputs, and proving the fixed-site liveness argument or an alternative quantitative admission bound in that grammar. Full global glue/startup and the logarithmic population remainder remain open. No new trajectory beyond level 400 and no unconditional proof of N(t) claimed.

## Reproduction

Python 3 standard library. Extract with sibling directories closure/ and closure_next/. From closure_next run explore_three.py, verify_extended.py, explore_complete.py, verify_complete.py, verify_frontier.py, verify_complete_frontier.py, verify_resets.py. The last script reads the included inherited event and entry archives. The earlier STRUCTURAL_CLOSURE.md and its reference/affine code are included. All exact-domain claims derive from symbolic branch checks; concrete witnesses are supplementary.
