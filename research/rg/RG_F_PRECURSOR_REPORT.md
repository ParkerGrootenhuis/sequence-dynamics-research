# RG-F: local ancestry budgets for destructive reproduction

## Scope
Exact original RG-F, symmetric original-candidate unit-conflict rejection, simultaneous feeding, red-run reproduction, unfed green decay, repeated fusion, single R1 seed. See `rgf_work/reference.py` and `rgf_work/START_HERE.md`. This continuation uses short tests rather than extending the generation-400 full simulation. No polynomial fitting. The mathematical deductions below are self-contained modulo the previously proved run-length bound and cumulative inequality (recalled below). Proofs have not received external review.

## 1. A local precursor budget (theorem)
Use normalized G1-free finite words. Write D_hi(t) for mass destroyed by postfeeding red runs with common value v>=4, D_lo(t) for the remaining destruction (v=2 or 3). For a word s and its accepted feeding set f, define B(s) by scanning consecutive original pairs with right symbol G_y, y>=4, not in f.

* RG case: the left symbol is R_r. Put x=r-1 if the green immediately to its left feeds, and x=r otherwise. (The right green is unfed, so this red can lose at most one.)
* GG case: the left symbol is G_x. Both adjacent greens are unfed, automatically.
* Charge y-2 if x>=4 and |x-y|=1; otherwise charge zero.

B(s) is the sum of these charges. The accepted feeding flag is local (a green's candidate and shared-unit rejection depend on at most three original positions on each side). In the RG case the adjusted red depends on one further position to the left. The definition does not require evaluating recursive fusion.

**Theorem.** D_hi(t+1)<=B(s_t) for every normalized G1-free input s_t.

Proof. In a normalized configuration, each postfeeding red run has length <=3; changes in a multi-red gap affect only its original endpoints. Surviving red runs are contiguous in the original red gap, since removed donors are endpoints. A destructive pair of common value v originally consisted of (v+1,v) or (v,v+1); a triple was (v+1,v,v+1). Each adjacent edge in such a run therefore has two red values >=4 differing by one. In a normalized output of the previous step, both high red symbols of an adjacent edge must have been singleton red symbols in the previous pre-fusion word. Any fused run becomes green, and no entire run disappears. Therefore the edge is also adjacent in the previous pre-fusion word. The right red must be a decayed green G_y: every reproduced red >=4 is a tail R_v immediately preceded by its head R_k, k<=3, which cannot be the left high red. The left high red is either a decayed green or a reproduction tail. If it is a decay, the two original greens must be consecutive. If it is a tail, the last red of its source run must be immediately left of G_y in the original input. No intervening green can disappear; if an intervening red were deleted, it would have to be the right endpoint of a red gap next to the unfed G_y (impossible when the gap has multiple reds). A singleton red gap cannot intervene between the source run and G_y without an intervening green. Thus the claimed original adjacency holds, and the left value x in B is precisely the output red value. This proves every collision edge corresponds injectively to a charged original right green. Distinct edges have distinct right members; red survivors have unique decay origins. For a pair, the charge y-2 is >=v-2. For a triple, the two charges (v-2)+(v+1-2)=2v-3 equal the destruction. Sum over the disjoint runs. QED.

In fact, there is an exact accounting: take the charges y-2 over only the edges in actual high destructive runs. Subtract one for each *two-member* run whose right red was the larger value (and hence fed). The result is D_hi. No subtraction is necessary for triples. This separates orientation from the size-dependent weights.

## 2. Explicit predecessor language
In the RG case, if r>=4 and G_y is unfed, its left high red cannot be a conflicting unit donor. Hence one of exactly these mutually exclusive possibilities explains its decay: (i) right physical boundary; (ii) right neighbour green; (iii) right neighbour R1 shared with another original candidate, yielding the context R_r G_y R1 G_z R_b, b>0. In (iii) both candidates are rejected, even if some other conflict also exists. In the GG case the two consecutive greens are both unfed.

The raw magnitude difference for the RG predecessor belongs to {-1,0,1,2} since r-y=(x-y)+d and d in {0,1}. The sign/orientation refines this: a right-fed collision pair requires r-y in {-1,0}, a left-fed pair requires r-y in {1,2}. GG predecessors have |x-y|=1. A high destructive triple additionally needs two consecutive decayed greens of magnitudes v,v+1 in the predecessor (its left participant is either a decay or a tail). These are necessary precursor conditions, not a reachable-language exclusion or a sufficient condition for collision. They are much more specific than charging every high-valued decay.

## 3. A tighter budget needing only one fusion pass (theorem)
Let U(s) be the word obtained after feeding, reproduction/decay, and precisely the first simultaneous fusion pass (perform the identity pass if no fusion is required). Define C(s) by scanning adjacent red pairs (x,y) in U(s) with x,y>=4 and |x-y|=1. Charge y-2 if either (a) x>y and the immediate left neighbour of x exists and is green, or (b) x<y and the immediate right neighbour of y exists and is green. Otherwise charge zero.

Then

`D_hi(t+1) <= C(s_t) <= B(s_t)`.

Proof: after the first pass all red symbols are singleton survivors, and no subsequent fusion introduces a red. Thus they remain unchanged and none can ever fuse again. The color of each red's immediate neighbor on either side, or absence of neighbor, is unchanged by further green fusions: a green run only combines into another green, and no red disappears. For a collision edge at the next transition, the larger red must receive one unit of feeding decrement on its outward side, so the required green must be present already in U(s). In a triple the two edges meet their separate respective outward conditions. Thus every edge charged in the preceding proof occurs in C, with the same weight. Conversely, any high adjacent pair in U(s) has the same singleton-red ancestry and unique original right green as in the preceding proof, regardless of whether a later collision occurs. Its charge occurs in B. This proves both inequalities. QED.

C is deliberately an upper budget, not a new fusion rule. It ignores whether the candidate green in the next step actually accepts feeding, so it can overcount. The true trajectory always performs every recursive fusion pass. This theorem is valid even if a second pass occurs. B is a fixed-width local statistic of the original word, whereas C requires first-pass normalization, which need not be local over a uniformly bounded number of symbols in arbitrary words.

## 4. Cumulative consequences
The preceding checkpoint proves, from the single R1 seed, with S_T=sum_{t<T}N(t), L_T=sum_{t<T}D(t),

`7 M(T)-2 N(T) >= S_T-11 L_T+4`.

For reference its two-generation potential was V(t)=4M(t)+3M(t+1)-3N(t)-2N(t+1). See `rgf_cumulative/CUMULATIVE_REPORT.md` for the full derivation. This also supplies the necessary periodic-orbit threshold sum D >= sum N/11.

Set A_T=sum_{t<T}(C(s_t)+D_lo(t)). Because D_hi(0)=0, the one-step budget gives L_T<=A_T (more precisely L_T<=A_T-C(s_{T-1})). The same inequality holds with B replacing C. Therefore

`7 M(T)-2 N(T) >= S_T-11 A_T+4`.

In particular if liminf A_T/S_T<1/11, the total mass is unbounded: along a subsequence the lower bound diverges, because S_T>=T. Bounded mass gives a finite set of integer words; determinism then implies no finite configuration repeats and M(T)->infinity. This does NOT alone prove N(T)->infinity.

If eventually A_T<=delta S_T, delta<1/11, and M(T)<=K N(T) for finite K, the previous theorem now gives

`liminf N(T)^(1/T) >= 1+(1-11 delta)/(7 K-2)`.

This is a sufficient condition in terms of a precursor budget, rather than the destructive events themselves. In particular a uniform cumulative C+D_lo budget of 1/1000 and mean value bound K=13 give the earlier auxiliary lower-bound polynomial 89000*x-89989. This does not improve the numerical bound; it gives a different concrete route to prove the dissipation hypothesis. No proof of the future budget or mean value bound is obtained. Also, on ANY finite periodic orbit (not only R1), summing the shifted one-step budget around its period implies sum(C+D_lo)>=sum N/11, and similarly for B.

## 5. Parameterized obstruction to unweighted counting
A large value collision can destroy arbitrarily much mass even with one event. For any integer q>=5, take the normalized auxiliary word

`(2,-3,q,-q,1,-8,2)`.

Its exact first two transitions are

`(-2,-5,1,q-1,q,-2,8,1,2)`

`(2,5,-2,2,q-1,-4,1,7,-3,2)`.

Derivation: in the first step G3 feeds, while G_q and G8 are both rejected by their shared unit. The red2 left donor becomes R1 and its reproduction fuses to G2. The q donor becomes q-1, reproduces as (1,q-1), the unfed G_q becomes R_q, and the intervening shared R1 reproduces/fuses to G2. G8 decays to R8, and the right boundary R2 reproduces as (1,2). In the second step the middle G2 feeds on R_q and R8; the other two adjacent greens decay. R_(q-1) and R_q become a double R_(q-1), which reproduces to (2,q-1), destroying q-3. The final R1,R2 reproduce as (1,1,1,2), fusing to G3,R2. The red1 preceding the destructive pair emits G2, and R7 emits (1,7). These runs are separated from one another by the destructive pair and fed G4. Thus the stated final word follows (with no additional green fusion).

The second transition has a single destructive run and destroys q-3 units, with input length always nine. Consequently no universal bound D<=constant times number of destructive runs, independent of values, is possible. This example is NOT shown reachable from R1; its purpose is to reject a general counting shortcut. The example is verified for q up to 10^50, but its formula is symbolic and valid for every q>=5.

## 6. Exact finite replay
`python3 rgf_precursors/verify_precursors.py` tests 23,408 normalized inputs (exhaustive lengths <=5 over {1,2,3,4,-2,-3,-4,-5}, and 1,000 seeded random cases). It compares the independent instrumented transition with the original arbitrary-precision reference and verifies the ancestry injection, the RG decay condition, and both budget inequalities. It then replays the R1 orbit for predecessor transitions 0..209 and checks their next-transition high losses through transition 210. See CSV and log. No new full simulation beyond generation 400 is performed.

Pooled results, indexed by predecessor transition t (D_hi is measured at t+1, D_lo at t):

| t | sum N | sum B | sum C | sum D_hi(next) | sum D_lo |
|---|---:|---:|---:|---:|---:|
| 0-39 |1470|29|5|4|0|
| 40-79 |21214|311|62|52|0|
| 80-119 |117195|1074|70|59|0|
| 120-159 |510416|3965|332|181|0|
| 160-199 |2043506|18462|1128|722|0|
| 200-209 |1105404|10192|651|293|0|
| 0-209 |3799205|34033|2248|1311|0|

The full pooled C/N is 0.0591703%, compared with B/N=0.895793% and shifted observed high destruction/N=0.0345072%. From t160-199 C/N=0.0551993%, B/N=0.903447%, actual shifted high destruction/N=0.0353314% (rounded). The cumulative C+D_lo budget is <=S_T/1000 for T=120..210 (finite checks only). The observed C is not a bound on D(t) in the same generation; use the one-step shift. No low-value destruction is encountered through transition 209; the log of high next events does not claim this for later generations.

All 244 high destructive runs at transitions 1..210 have length two and their left red originates from a singleton reproduced run, with a decay as right participant. Two categories: 163 right-fed pairs with prior shared-unit conflict, destroying 981 units; 81 left-fed pairs with prior right green neighbour, destroying 330. These exhaust the observed collisions, NOT the general possible collision language. GG precursors occur even in this replay, but none causes a high destructive run in the checked interval.

## 7. Next proof objective and limitations
The remaining precise task is to bound the long-run weighted frequency of these near-equal precursors (or the more selective C statistic) plus low-value collisions. The parameterized obstruction shows why value tails must be controlled as well as event counts. A feasible next step is to track the two observed types through earlier countdown events, while retaining the unobserved cases in any rigorous invariant. An eventual bound on mean values is still independently needed for the exponential lower bound. Neither unconditional unbounded population, positive lower exponent, limiting exponent, nor exact global characteristic polynomial is established. All computations for this checkpoint are completed.
