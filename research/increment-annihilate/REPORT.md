# Increment-and-annihilate: boundedness investigation

Dec 18, 2026 · @Parker

## Verdict

Unresolved. Neither boundedness nor unboundedness is proved. The problem reduces exactly (Theorem 4 below) to a counting statement about “wrap” events. All the evidence (2×10⁹ exact generations, random and periodic seeds, damage spreading) points to a bounded, statistically stationary regime. That regime is a global attractor, not something special to the seed 1.

Labels used: **\[Theorem\]** proved here; **\[Finite\]** exhaustively/exactly computed; **\[Empirical\]** observed; **\[Heuristic\]**; **\[Conjecture\]**.

## 1. Verification of the reported claims

I ran an independent C simulator (asserting both identities at every step for the first 10⁷ steps and the length identity for all steps) for 2,000,000,000 generations, about 30 minutes on one core.

- **Confirmed \[Finite\]:** max length 549 first reached at n = 16,202,449, within the first 5×10⁷ generations.
- **Superseded:** new records 555 (332,517,872), 556 (421,585,686), 558 (759,807,478), 560 (810,905,792), 567 (1,602,261,091), 568 (1,929,771,492). S at 2×10⁹ has length 399.
- **Typical length:** mean 384.4, sd 34.2, 1%–99% quantiles 298–457 (window means per 2.5×10⁸ steps: 384.0–385.1, no trend). The stated 300–420 band is about right.
- **No cycle \[Finite\]:** exact Brent check (full string compare against S at n = 2ᵏ). For every k ≤ 30, S at 2ᵏ never reappears before 2ᵏ⁺¹ (or 2×10⁹). So there is no cycle of period ≤ 9.26×10⁸ entered by time 2³⁰.
- **“Nine-phase”:** real, but it is a lineage effect, combined with a 10-step label cycle (Section 3). The prefix periods are 720·2ʲ = 90·2ʲ⁺³, not 9·something alone.
- Your attached inc.cpp output matches mine exactly where they overlap (it stops at 2.6×10⁶). The archive contains no 5×10⁷ log; the 549 claim is now verified independently.

## 2. Identities (all verified, then strengthened)

**\[Theorem\]** ΔL = B − A, ΔD = L − 9B − Σk(d+1), ΔW = L − Σk(d+10) with W = D + 9L, and 9L ≤ W ≤ 18L: all correct. Proof: a singleton d<9 adds 1 to the digit sum, a singleton 9 adds −8 and 1 digit, an erased run removes k digits and kd. The number of non-9 singletons is L − A − B. Bounded ⇔ eventually periodic is correct (finite alphabet, deterministic). Checked numerically at every step to n = 10⁷.

## 3. Co-moving labels (the key change of variables)

**\[Theorem 1\]** Give each digit at time n the label λ = (digit − n) mod 10. Every surviving particle keeps its label forever, since all singletons advance by 1 together and the 0 of “10” continues the 9’s phase. The rule becomes:

- At step n, every singleton with label ℓ(n) = (9 − n) mod 10 inserts a new particle with label ℓ(n)+1 immediately to its left.
- Every maximal run of equal labels of length ≥ 2 is deleted.

Consequences:

- A particle fires every 10 steps.
- A child fires exactly 9 steps after its parent’s firing. This gives 9-step lineages and the 90-step (9×10) structure at the left end.
- Equal adjacent digits ⇔ equal adjacent labels. Collisions are purely combinatorial events in the label string.

**\[Theorem 2: collision lemma\]** For n ≥ 1:

- (a) Every 0 in S\_n is immediately preceded by a 1. So S\_n never starts with 0, and “00” and “x0” (x≠1) never occur.
- (b) If two adjacent singletons a≠b both survive, their images differ unless a = 0, b = 9 (“09” → “110”).
- (c) Hence every run in S\_{n+1} is either “11” created by a “09” birth, or was created by bridging across an erased run.
- Runs of 0 never occur. Runs of 2 need bridging of “1…1”.

**\[Empirical\]** Over 2×10⁹ steps, 99.97% of erased runs are “11”; length-3 runs are 3×10⁻⁴ of the total, length 4 about 3×10⁻⁷, and length 5 occurred 6 times.

**\[Theorem 3: ramp/wave lemma\]** “1 1 0 9 8 … d” maps to “1 1 0 9 8 … (d+1)”. A “110” defect moves right one particle per step and eats a descending ramp (consecutive labels, i.e. a genealogical chain), at net −1 digit per step. It dies at the first non-ramp digit. This is the dominant visible mechanism: lineages build ramps leftward; waves erase them.

## 4. The gap charge: an exact conservation law

Define Σ(S) = Σᵢ ((xᵢ − xᵢ₊₁) mod 10), the integer lift of the label drop from left to right.

**\[Theorem 4\]** For every string and every step:

Σ\_{n+1} = Σ\_n + β\_n − 10·m\_n − ρ\_n, with m\_n ≥ 0 an integer,

where:

- β\_n = 1 iff the first surviving particle is a singleton 9,
- ρ\_n ≥ 0 is the sum of gaps dropped by runs erased at the two ends.

Also L − 1 − Z ≤ Σ ≤ 9(L − 1), where Z is the number of equal adjacent pairs.

Proof idea: interior births split a gap δ into (δ−1, 1) and preserve the sum. Deleting interior particles merges gaps into their sum mod 10, so the sum drops by a multiple of 10. Only the left end can add charge.

So Σ is a “winding number” that is injected only at the left boundary (+1) and destroyed only in quanta of 10 (“wraps”: a merged gap sum ≥ 10).

**\[Finite\]** Verified exactly at every step to n = 2×10⁷ from seed 1, and on random seeds:

- ρ\_n = 0 always after step 0;
- β\_n = 1 exactly when n ≡ 8 (mod 9) (the leftmost digit is (n mod 9)+1);
- wraps: m = 1 in 98.8% of wrap steps, m = 2 in 0.6%, m = 3 nine times;
- mean gap Σ/(L−1) ≈ 1.79.

**\[Theorem 5, conditional\]** If the boundaries are never erased (ρ ≡ 0) and the leftmost lineage fires every 9 steps (both verified to 2×10⁷ and for random seeds), then

Σ\_n = ⌊(n+1)/9⌋ − 10·M\_n, where M\_n is the number of wraps before n.

Therefore:

- M\_n ≤ (n+1)/90 for all n (rigorous given ρ ≡ 0);
- **the orbit is bounded ⇔ sup\_n ((n+1)/90 − M\_n) < ∞.**

Check: at n = 2×10⁷, 2,222,222 − 10·222,152 = 702 = Σ. Unboundedness would mean wraps lag the left-boundary pump by an unbounded amount.

**Left-boundary lemma (partly proved).** The leftmost particle is never erased provided S\_n never begins with a·(concatenation of runs)·a, where the second a is a singleton. Theorem 2(a) excludes every other way it could be erased. The excluded pattern was never observed. I did not find a full proof of the exclusion; this is the cleanest open local lemma.

## 5. Mechanism: two periodic engines and a subcritical middle

**Right engine \[Empirical/Finite\]**

- The seed particle (label 1) is never erased.
- The last k labels have exact minimal periods 1, 80, 160, 320 (k = 3–10), 640 (k = 14–20) and 1280 (k = 30–46), over windows of 2×10⁷ to 2.6×10⁸ steps. This is a binary-counter hierarchy that stops at depth about 46.
- Autonomy: if only the last 45 digits are kept and evolved alone, their last 30 digits agree with the true orbit for >2×10⁵ steps. Single-digit perturbations 200–380 places from the right end never disturb the last \~100 digits within 20,000 steps.

**Left front \[Empirical\]**

- The first k labels have minimal periods 720 (k = 5), 1440, 2880 and 5760 (k = 40–60).
- Over 4×10⁷ steps, the first 45 labels always match the state 5760 steps earlier (mean matching depth 80.6). The last 42+ labels always match the state 1280 steps earlier (mean 71.6).
- The left front is attracting: after a perturbation, the first \~140 digits re-converge within 20,000 steps.
- These explain the repeated 40-digit prefixes and suffixes in your logs: they recur every 36×10⁶ steps exactly (36×10⁶ = lcm-compatible with 5760 and 1280), while the length differs.

**Middle zone \[Empirical\]**

- Mean 232 digits, carrying the fluctuations (corr(L, middle) = 0.967).
- Chaotic: perturbations there persist.

**Universality \[Empirical\]**

- Random strings of length 10³–6×10⁴, and every spatially periodic seed with period ≤ 4 (1,915 classes, length 1000, 3×10⁴ steps; slowest ones run to 10⁶), end in the same regime (L ≈ 250–450).
- Large strings first grow about 2.8×, then the bulk decays geometrically: ×0.59 per 1000 steps, independent of size (6×10⁴ → 9.5×10⁴ → … → 300).
- So the bulk is **subcritical**: births fall short of annihilations at a rate ≈ 5×10⁻⁴ per particle per step.

**\[Heuristic\]** Population stability = bounded-rate sources (the left lineage pumps 1/9 charge per step; the right engine emits periodically) + a subcritical bulk that destroys material at a rate proportional to its size. Equilibrium L\* ≈ source/κ. Growth beyond \~500 needs a long coherent run of under-annihilation in the middle zone. That is why records rise only slowly and the tail is lighter than Gaussian.

## 6. Certificates attempted

**Boundedness (failed, with counterexamples)**

- No potential can decrease along every arbitrary string: random strings grow 2–3× before collapsing.
- On *reachable* states, LP (HiGHS) over weights in \[0.1, 10\] found no pair potential (100 weights) with V(F⁹⁰S) < V(S) or V(F⁹⁰⁰S) < V(S) on all sampled orbit states of length ≥ 420 or ≥ 440: infeasible, best margins −1.55, −3.44, −0.91, −1.47.
- Triples (1000 weights) are also infeasible for F⁹⁰⁰ and F⁹⁰⁰⁰ at length ≥ 420.
- Where the LP was feasible (small training sets), held-out orbit states violated it 8–32% of the time. The counterexamples are reachable states from the seed orbit (see lp.py).
- Plain length decreases over 900 steps from L ≥ 440 in only 87% of cases.
- Conclusion: any certificate must be non-local in time (≥ the 2–3×10⁴-step correlation time) or use the front/middle decomposition.

**Unboundedness (none found)**

- No self-replicating or expanding structure appeared in any experiment.
- Both counter hierarchies are truncated (right at depth \~46, period 1280; left at \~60, period 5760). If either kept adding levels, L would grow like log n; window means show no trend over 2×10⁹ steps (384.0–385.1), which argues against this.
- Spatially periodic seeds of period ≤ 4 all collapse.

## 7. Statistics \[Empirical, 2×10⁸–2×10⁹ steps\]

**Drift and autocorrelation**

- Conditional drift E\[L\_{n+τ} − L\_n | L\_n\] is linear and mean-reverting. Regression slope: −0.03 (τ=1), −0.19 (τ=10 and 90), −0.28 (900), −0.54 (9000), −0.92 (90000). For example, from L ∈ \[460, 500) the mean change over 9000 steps is −63.
- Autocorrelation: 0.97 (lag 1), 0.82 (lags 10 and 90), 0.72 (10³), 0.47 (10⁴), 0.30 (3×10⁴), 0.06 (10⁵). That is a fast \~10-step oscillation plus a slow mode with correlation time \~2.5×10⁴ steps.

**Tails**

- P(L ≥ 450) = 2×10⁻², P(L ≥ 500) = 8×10⁻⁵, P(L ≥ 540) = 8×10⁻⁸.
- That is lighter than Gaussian (the Gaussian value at 540 would be about 3×10⁻⁶).
- Lower tail: P(L ≤ 250) = 1.7×10⁻⁴; minimum after n = 10⁶ is 155.

**Phase dependence**

- Mean L varies by 1.7 over n mod 9, 1.2 over n mod 10, and 24 over n mod 720 (the left-front period).

**Run lengths**

- Annihilated runs: 3.49×10¹⁰ of length 2, 1.1×10⁷ of length 3, 1.08×10⁴ of length 4, 6 of length 5.

**Why stationarity is not a proof.** A finite record cannot exclude rare growth excursions, a counter level with period ≫ 2×10⁹, or a drift of order 1/log n. Bounded ⇔ eventually periodic, and the reachable state space allows periods of order 10⁵⁰⁰. No finite simulation decides it.

## 8. Acceleration

**\[Theorem\]** F(AB) = F(A)F(B) iff the last digit of A ≠ the first digit of B, since a child is inserted inside its parent’s block.

The straightforward simulator already runs at about 1.1×10⁶ generations/s, about 2.6 ns per digit. The useful exact speedup suggested by the data is front splitting: the right \~45 digits are exactly 1280-periodic and could be tabulated, saving \~12%. A Hashlife-style memo would mostly miss in the chaotic middle zone, where single changes persist. I did not implement either. The claim beyond 5×10⁷ rests on the plain exact run to 2×10⁹.

## 9. Strongest reduction

The question is equivalent to each of the following:

1. sup\_n W\_n < ∞ (your reduction);
2. sup\_n Σ\_n < ∞, with Σ the gap charge;
3. (given the left-boundary lemma, verified to 2×10⁷) the wrap count satisfies M\_n ≥ n/90 − C for a constant C.

The most specific open propositions are:

- **(P1)** The pattern a·(runs)·a never begins a reachable string, so the leftmost lineage fires every 9 steps forever. This is a finite-state statement about the left front and looks provable by a computer-assisted invariant.
- **(P2)** Wraps keep pace with the left pump. Mechanistically: the middle zone, driven by a 5760-periodic left front and a 1280-periodic right engine, is subcritical.

P2 is the real problem. I see no route to it without a quantitative mixing statement about the middle zone.

## 10. The gap view (ported from the triple-reduction study)

In ChatGPT’s triple-reduction look-and-say study, the useful coordinates were run lengths: runs never die and new runs are born only at the left edge. Here runs are erased at once, so the right analogue is the **gap** g = (digit − next digit) mod 10. The first digit plus the gap word rebuild the string exactly.

**\[Theorem\] Firing rule in gaps.** A lone 9 “fires” (becomes “10”). Let g be the gap to its left.

- **g ≥ 2 (split):** the gap becomes g−1 followed by a new gap of 1. One digit is born.
- **g = 1 (merge):** the left neighbour is a 0, and every 0 sits right after a 1, so the gap before it is 1 as well (unless that 1 is itself being erased). The pair (1, 1) becomes one gap of 2. One digit dies.

Both moves keep the total of the gaps, Σ, unchanged. So ordinary births and deaths never destroy charge. Charge enters only at the left edge (1 every 9 steps) and is destroyed only by **wraps**: an erasure that brings together gaps adding up to 10 or more.

**\[Empirical, 2×10⁷ steps\]**

- Gaps are close to a coin-flip law, P(g) ≈ 2⁻ᵍ: 52.4%, 21.8%, 10.8%, 5.5%, 2.7%, … The far tail is lighter (g = 9 is 0.087% instead of 0.20%). Neighbouring gaps are nearly independent (within about 5–10%). Mean gap 1.787, so L ≈ Σ / 1.787.
- Firings: 50.02% split and 49.98% merge. The firing rate is 0.09091 per digit per step, equal to 1/11 to four digits (exactness unknown).
- Wraps occur at 0.011111 per step, exactly balancing the 1/9 per step injected at the left edge. **98.7% of wraps are the single pattern 0 \[11\] 0**: a “110” wave eating a descending ramp, passing a 9 that fires on its left.
- No wraps occur in the left front or in the right engine. They are spread over positions 60–320 from the left end, peaking 160–200 digits in.
- Restoring force: wraps per step are 0.0101 at L ≈ 290, 0.0111 at L ≈ 385 (the balance point), 0.0120 at L ≈ 460. That is only about 18% more wraps for 60% more length.

|  | Triple-reduction look-and-say | Increment-and-annihilate |
| --- | --- | --- |
| Persistent quantity | Run count R | Gap total Σ |
| Injected at | Left edge, 2 per leading-“11” event (every 3–5 steps) | Left edge, 1 every 9 steps |
| Destroyed by | Nothing | Wraps, 10 per event (98.7% are “0\[11\]0”) |
| Length relation | L = R × digits per run (≈ 1.83) | L ≈ Σ / mean gap (≈ 1.79) |
| Result | Linear growth, proved | Bounded iff wraps keep pace with 1/90 per step |

## 11. Attempt to prove boundedness, and an obstruction

**Goal.** Bounded ⇔ the wrap count keeps up with n/90 (Section 4). The natural certificate, modelled on the triple-reduction enclosure, would prove a positive lower bound on wrap density per digit for every “locally consistent” window distribution. That would give at least a bounded time-average of the length: the left edge injects at most 1/9 per step, so a wrap density ≥ ε per digit forces the average length ≤ 1/(90ε).

**\[Theorem\] Wraps stop on a cycle.** Evolve a string on a circle (first and last digits neighbours). There is no edge, so Σ is a multiple of 10 and only wraps change it. Hence every cyclic string either dies or reaches a wrap-free periodic orbit. In tests, random cyclic strings of length 30–250 all died or settled at Σ = 10–40.

**\[Finite\] A wrap-free crystal that looks locally real.** The cyclic block 65418 has a time-period of 7:

65418 → 76529 → 876310 → 987421 → 1098532 → 21109643 → 3110754 → (65418, rotated)

Repeated forever along the line, it is an exact wrap-free orbit of F with Σ = 10 per block. **Every window of width up to 12, in every one of its 7 time-states, occurs in the real orbit within the first 3×10⁶ rows.** At width 13, 40 of its 44 windows occur; at width 14, 34 of 44.

**Consequence (rigorous).** Any certificate that uses only window constraints of width ≤ 12 also admits this crystal, which has zero wrap density. So no such certificate can prove positive wrap density, or boundedness, even on average. A proof needs windows of width ≥ 13 or a non-local argument.

**\[Empirical\] Crystal stretches in the real orbit are short.** The longest stretch of each row that matches the crystal is typically 7–8 digits. Its frequency falls by roughly half per extra digit. The record is 22 digits, by 4×10⁶ steps. Records creep up slowly, like the length records.

**\[Conjecture\]** Wrap-free domains (the crystal and its relatives) never grow long or persist in the real orbit. That would keep the wrap rate tied to the length and the length bounded. This is now the most concrete form of the open problem P2.

## 12. Catalogue of crystals

**\[Theorem\]** On a circle, Σ is a multiple of 10 and never increases, and it is constant along any periodic orbit. So the crystals (wrap-free periodic configurations) are exactly the periodic orbits of F on circular strings, and each has a definite charge Σ = 10k.

**\[Finite\] Exhaustive for Σ = 10 and Σ = 20.** Every circular string with all gaps 1–9 and that charge (5,110 starts for Σ = 10; 5,181,450 for Σ = 20) was run until it died or repeated.

| Charge | Crystal | Time period | Length range | How many |
| --- | --- | --- | --- | --- |
| 10 | **A**: 18654 | 7 | 5–8 | 1 |
| 10 | **B**: 18 (a single ramp that grows and is eaten) | 127 | 2–10 | 1 |
| 20 | A+A | 14 | 7–15 | 2 |
| 20 | B+B | 254 | 4–19 | 25 |
| 20 | A+B | 1778 | 4–20 | 16 |
| 20 | AA, BB (A or B written twice) | 7, 127 | — | 2 |

86.6% of Σ = 10 starts and 81.3% of Σ = 20 starts die.

The names A+A, B+B and A+B are inferred from the periods (14 = 2×7, 254 = 2×127, 1778 = 2×7×127). I have not checked that each such crystal literally splits into an A part and a B part.

**\[Empirical\] Sampling higher charges** (random gap words; not exhaustive):

- Σ = 30: in 800,000 starts, no new primitive crystal. Everything died, fell to Σ ≤ 20, or became BBB (B written three times).
- Σ = 40: new primitive crystals with periods 3556 (2 × 1778) and 508 (4 × 127); at least 57 and 4 of them.
- Σ = 50 and 60: no new primitive crystals in 30,000 starts each.

**Structure.** Charge comes in quanta of 10, and there are two elementary crystals: A (period 7) and B (period 127 = 2⁷ − 1). Every period found is a product of 7, 127 and a power of 2: 7, 14, 127, 254, 508, 1778 = 2·7·127, 3556 = 4·7·127. Primitive crystals were found only at Σ = 10, 20, 40.

**\[Conjecture\]** Primitive crystals exist only at Σ = 10·2ʲ, built hierarchically from A and B, with periods 2ʲ·7ᵃ·127ᵇ.

**Which crystals threaten a proof.** The question is whether every short window of the crystal, at every stage of its cycle, also appears in the real orbit (rows ≤ 3×10⁶).

- B fails at width 6: its short stages such as “29” repeat in a way the real orbit never shows.
- A (18654 / 65418) passes up to width 12.
- One A+A crystal (0743197621) also passes up to width 12, with 175 of 176 windows at width 13.
- Most A+B and B+B crystals fail at width 6–8.

So the dangerous family is the A family. Any window-certificate proof of boundedness must use windows of at least 13 digits to exclude A and A+A.

## 13. A-crystal domains cannot grow (empirical law, partial proof)

Test: plant k copies of an A block (k = 30–200, that is 150–1,200 digits) inside a real state or between random digits, run the rule, and track the longest crystal stretch. Measure it every 630 steps (a multiple of both the crystal’s 7-step cycle and 90).

**\[Empirical\] Erosion law.** The domain loses **exactly one A block every 90 steps**, steadily, until it is gone.

- 200 blocks: 200 → 185.8 → 171.8 → … → 59.8 blocks over 12,600 steps. That is 14 blocks per 1,260 steps, with identical numbers in a real-state context and a random-digit context.
- The same rate holds when the crystal starts at a different stage of its cycle.
- 30 random surroundings (real-orbit slices and random digits), 60 blocks, 3,150 steps: the predicted 25 blocks = 125 digits remained, observed 122–127 (the spread is edge fuzz of the matching).

**\[Empirical\] Which edge erodes.**

- **Right edge: a perfect barrier.** Changing everything to the right of the domain never changed anything from the left context through the end of the crystal (20 trials, 6,300 steps, margin 0).
- **Left edge: the only edge that moves.** Changing everything to the left changed at most the 2 digits at the edge. The rest of the crystal, and everything to its right, evolved exactly as if the left context were absent (16 of 20 trials exact, the other 4 off by ≤ 2 edge digits).

**Interpretation.**

- One A block carries charge 10, so the domain loses charge at exactly 1/9 per step. That is the same rate at which the string’s own left end pumps charge in.
- The domain’s left edge behaves like a free left end: the leftmost crystal digit’s lineage fires every 9 steps and builds new material to its left out of the crystal’s own charge.
- So an A-domain is a temporary second charge source. While it exists it feeds the region on its left at 1/9 per step, and it dies after about 90 steps per block.
- It never grows, so it cannot be the growth mechanism that unboundedness would need.

**\[Theorem\] What is proved.** Charge inside the domain changes only by flux across its two edges, because splits and merges preserve charge and wraps need a non-crystal configuration. So the erosion law is equivalent to: no flux at the right edge, and flux of exactly 1/9 per step at the left edge.

**What is missing.** Both edge statements reduce to the same front-protection property as the left-boundary lemma (Section 4). The material a lineage builds to its own left shields that lineage from whatever lies further left. Here, the A-block structure must also stop the right context from ever killing the crystal’s last digit, which happens if that digit is 0 at the moment its right neighbour is a lone 9. One lemma of the form “a lineage’s front is never penetrated from beyond” would prove the left-boundary lemma, the never-dies result, and the A-domain erosion law together.

## 14. Toward the front lemma: how a digit can die

**\[Theorem\] Two ways to die.** For n ≥ 1, a digit is erased in exactly one of two ways.

- **Birth collision.** It is a 0 whose right neighbour is a lone 9. The 9 becomes “10”, and its new 1 pairs with the 0’s image. Only the dying digit and its right neighbour are involved.
- **Bridging kill.** Everything between it and some surviving digit of equal value is erased in one step, so the two become neighbours and pair up. The merged gap is then a multiple of 10 and at least 2, so every bridging kill is a wrap.

**\[Theorem\] Birth runs are harmless to their left neighbour.** A “birth run” is the 11 made by a birth collision. It is always immediately followed by the surviving 0 of the fired 9. So if a block of erased runs ends in a birth run, the digit after the block is 0. The digit before the block is killed only if it is also 0. That is exactly the 0\[11\]0 wrap.

**\[Theorem\] Wave lemma.** In “L 1 1 0 9 8 …”, the 110 wave moves right one digit per step, eating the ramp. Its left survivor L stays the same digit-particle, and L goes up by 1 each step. If the ramp lasts until L reaches 9, L fires during the wave and the result is a 0\[11\]0 wrap. This is the mechanism behind 98.7% of all wraps.

**\[Theorem\] Consequence for the leftmost digit.** The leftmost digit is never 0. So it can die only through a bridging kill, and the erased block right after it must contain a run that is not a birth run. One explicit way this happens is the prefix **101101**: “1011014” → “21125” → “336”, and the leftmost digit dies. It arises when the leftmost digit fires just as the wave it anchors reaches its last ramp digit.

**\[Theorem\] Front waves start at 2.** A pure wave anchored on the leftmost digit needs “1 0 9” at the front. A leftmost 1 occurs only right after a birth, so such a wave always starts when the leftmost digit is 2. To reach the dangerous moment it would need a ramp of 8 or more digits behind it.

**\[Empirical, rows 10⁶–3×10⁶\]**

- A wave is anchored on the leftmost digit in exactly 1 row in 12: when the leftmost digit is 2 (with 0 or 1 ramp digits left behind the wave) and when it is 3 (with 1 left).
- The leftmost digit plus the remaining ramp never exceeds 3, far below the 9 needed.
- The prefix 10110 never occurs.

**What failed.** I tried a sound abstraction in which the material beyond a window is a single neighbour digit that keeps its label until it is erased. It is still too weak: an adversary can erase that neighbour and pick a replacement equal to the window’s last digit at every step. That is a bridging kill each step, and it erodes the window faster than the front grows. Real bridging kills need exact coincidences of label, charge and timing, which an abstraction of this kind does not capture.

**Sharpest remaining statement.** The leftmost digit (and, by the same logic, the left edge of an A-domain) is safe as long as no run other than a birth run ever forms within the first few digits. Within those digits that means two things: no wave outlives its anchor’s countdown, and no other wrap type occurs. This is a statement about short ramps near the front, and it is the target for the next attempt.

## 15. Attempts at the front lemma (step 1): what failed and why

Goal: prove the leftmost digit is never erased, without assuming anything about the rest of the string.

**Attempt A: window model, assuming no bridging kill at its boundary** (front\_proof2.py). I tracked the first K digits exactly. The material beyond could do anything the rule allows except bridge-kill the last tracked digit.

- K = 10: the model closes (40,470 states). K = 15: it closes (7.7 million states). K ≥ 20: too large.
- No state ever has the leftmost digit in a run.
- But the tracked window can shrink to a single digit, so the assumption ends up being used right at the front, where it is the conclusion itself. The result is vacuous.
- Cause: the real front keeps exchanging digits with the layer just behind it. Deaths pull deeper digits forward, so no fixed window is self-contained.

**Attempt B: refill the window from the unknown side** with every digit string allowed by proved constraints (every 0 follows a 1; equal neighbours only as a birth run 11 followed by 0) (front\_proof3.py).

- K = 6: closes, but with violations (refills of up to 5 of the 6 digits give the unknown side near-total control).
- K ≥ 8: over 6 million states.

**Attempt C: unconditional block-language closure in C** (sftc.c; it reproduces the Python results for 4- and 5-symbol blocks exactly).

- With 6-symbol blocks: the first pass adds 135,016 new blocks to the 250,219 observed. The second pass already admits 3,083 starting blocks with the leftmost digit in a run.
- So block languages up to length 6 cannot prove the lemma.

**Attempt D: mixed closure** (sftmix.c): a long window for the start of the string (12–20 symbols) plus 5-symbol windows for the interior.

- The real orbit has only 545 distinct 12-symbol beginnings (809 at 20 symbols).
- One closure pass adds 59,317 (respectively 860,436) new beginnings, because the loose interior constraint lets the front be fed material it never really sees.
- The run exhausted memory before finishing.

**Diagnosis.** The front’s protection is a long-range property. It holds because the material behind the front is itself front-like, down to about 45 digits: the front repeats exactly every 5,760 steps, in a binary-counter hierarchy with periods 720·2ʲ. Any local constraint (a small window, a short block language, or a loose interior) lets in fake material that breaks the front. So a proof has to describe the front’s hierarchy explicitly. That means formulas for when each level fires, in the style of the B\_j and C\_j formulas of the log-growth example in the [handoff README](handoff/README.md), plus a proof by induction that each level is driven only by the levels next to it. What must be added is a bound on how far up the hierarchy the chaotic middle can reach. Empirically it never reaches the first 45 digits.

## Files

All programs are in [code/](code/), saved outputs in [data/](data/), and the original handoff (inc.cpp and logs) in [handoff/](handoff/). See the [folder README](README.md) for an index and build instructions.
