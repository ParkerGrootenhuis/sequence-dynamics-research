# One-sided RG — checkpoint 37: weighted reservoir/fusion budget and young-edge witnesses

17 December 2026. Target: N(t)=4 sqrt(t/3)+O(log t), normalized one_neighbor, R1=(1,). This checkpoint continues the original rule without alteration. It inherits CP26 clean feeding/no trapped G3, CP29 terminal clock, CP31 autonomy, CP32 birth counts and green ledger, CP33 protected-reservoir counts, CP34 fixed tail and CP36 promises. These dependencies have not been independently fully audited. The upper asymptotic is OPEN. Previous sufficient target E2+Es=O(log T) remains valid; the new weighted budget below is an alternative, not an unconditional improvement in every clean configuration.

## 1. New small-edge theorem (computer-assisted)

For a bounded flipped word W of width k, entries are 2 or >=4 with adjacent magnitudes distinct. b(W) is the completed raw nonexpiry green birth count from CP32. In addition to b<=k and b=k implies last magnitude <=6, we prove

    b(W)=k and W[-1]=2  =>  k>=2 and W[-2]=4.

For k>=6 the CP32 exact right fragment formula is b=k-5+R, with A,B,C the last three entries, R=2 if B=C-1 and A=2; R=4+[B=5] if B=C-1 and A!=2; R=4+[C=5 or (C=2,B=4)] otherwise. With C=2, B cannot equal 1 and the last case applies. Thus b=k iff B=4. For k<=5 we rerun the exact CP33 representative certificate, adding the asserted implication. This is not a magnitude sampling experiment: the CP32 compression preserves all entries <=11 and caps gaps above 11 at 9, retaining all differences of absolute size <=8 and every comparison with small counts after at most four red-only transitions. In particular 2 and 4 and the predicate b=k are preserved. The code also checks the unchanged protected-capture certificate and end fragments. All 21,707,694 representative short words/fragments completed, no excluded words, no failed assertions (see edge_certificate.log). Thus the assertion applies to arbitrary magnitudes, subject to the inherited relaxation and width reduction.

### Young green witness

For every Es event at flip generation u, choose the rightmost original entry if it is not 2 (it is 4,5,6); otherwise choose the preceding entry, which is 4 by the new theorem. This is an unmarked green of magnitude <=6 at u-1, and magnitude exactly 4 in the second case. Trace this individual green back through consecutive transitions in which it survives as the same green, without fusion. Every such transition increases its magnitude by >=1, by the rule: an unfed green would flip red, not survive as a green. Every green is born with magnitude >=2. Therefore its uninterrupted episode began no earlier than u-5; in the second case it began no earlier than u-3. The episode must begin with a nonexpiry positive-run seed or negative green fusion, not an internal expiry mark, since CP32 marks flip immediately at the next transition. For the physical orbit external births are allowed; at the fixed-tail bookkeeping boundary one may alternatively charge an imported episode to the import. Each witness is consumed by the flip, hence no episode can witness two Es events. At the starting state at most a constant number of episodes predate the accounting origin.

Consequently Es(T) is bounded by the number of nonexpiry green-birth/fusion episodes that end in a flip within four green-survival transitions, whose final magnitude is <=6, plus a fixed initial/boundary correction if counting only internal episodes. A right-end 2 forces the corresponding stricter two-survival-transition, magnitude-4 witness. This is a precise age condition, not yet an O(log T) bound on young episodes. Counting all raw births would not suffice. At a regular expiry packet whose pre-expiry old greens all have magnitude >=7, every old green feeds in the expiry transition, and the witness cannot exist.

## 2. Combined reservoir/fusion potential

To avoid overloading CP36's p, write f(W) for its selected promised interior fusion pairs; write c(W) for CP33's distinct eventual protected descendants, stopping each branch at first capture. Let H be green population, Phi pending nonexpiry raw green births, M live expiry marks, C live protected cuts, Psi pending first captures in current red genealogies, and B pending CP36 fusion promises. All counts are nonnegative integers. As in CP36 let X=H+Phi-M, Y=X-B. Define

    A=C+Psi+M,
    Z=Y+A.

At ordinary transitions E expiry cuts die, P first captures occur, and every old mark is consumed by its flip. Thus Delta C=P-E, Delta Psi=sum c(W)-P, Delta M=E-sum m(W), giving Delta A=sum(c-m). Combine with CP36 Delta Y=sum(b-k+m-f)-(L-due), where L is actual green loss and due is number of promises paid. We obtain the exact identity

    Delta Z = sum sigma(W) - (L-due),
    sigma(W)=b(W)-k+c(W)-f(W).

The residual loss is nonnegative. Unlike a bound on physical length at regular returns, this holds at every intermediate state. CP36 supplies 2B<=X, so Z>=Y>=X/2 and CP34 gives tail length R<=10X<=20Z.

At the site-104 interface macrostep the omitted first tail site and its following protected cut contribute one unit each to X and A at the start. The cut is protected throughout; at the end that left portion contains two greens and the same single protected cut. It carries no live marks, pending births/captures, or promises at the two ends. During the two intermediate states use X=1+X_deep and A=1+A_deep; promises evolve in the autonomous deeper tail. The new potential has precisely the same +1 import at macro completion as Y. The length bound follows as in CP34/36. Initially X=86, A=47, B=0, Z=133 at t=8687. Therefore

    Z(T)<=133+B_ext(T)+sum sigma(W)^+,
    R(T)<=20 Z(T).

This direct upper bound inherits the CP34 prefix asymptotic and logarithmic external count.

## 3. Resonance packets and cancellation

An algebraic bounded packet is a normalized bounded flip word with m>=1 marked 2s, no other 2s, every other entry >=7, zero or one large entry before the first mark and after the last mark, and one or two large entries between consecutive marks. Let j count gaps between consecutive marks containing TWO large entries. Let e be number of distinct marked endpoints and r number of large entries. If k>=2 then r=m+1-e+j. No exceptional CP36 right triple is possible: with final mark the last entry is 2; with final large entry the penultimate is marked 2 and cannot be the last minus one. Hence f=m-e. By the new edge theorem b<=k-1, and CP33 c<=r. Consequently

    sigma<=-1+r-m+e=j.

For the degenerate packet W=(2), b=c=f=0 and sigma=-1<=j=0. This case must not count its single position as two marked endpoints.

In particular EVERY bounded packet with singleton-only interiors (j=0) has nonpositive weighted charge, even if it has two marked endpoints and arbitrarily many simultaneous expiry marks. Its E2 need not be bounded to apply this alternative ledger. For example W=(2,a,2) with a>=7 has b=2,c=1,f=0, sigma=0 while CP36's q_eff=1. Thus the new cancellation is genuinely different from CP36's deferred green-pair fusion.

### Geometric origin of packets

At expiry generation v, take a contiguous maximal chain of m expiring protected cuts (1,2), with exactly one or two greens in every intervening and outer adjacent colony. Suppose their old magnitudes are >=7 and both exterior guard cuts are protected (1,B), B>=3. The step to v+1 gives one distinct G2 mark per cut. Each old green feeds; a singleton between two reds gains two and each member of a double gains one. No green equals an adjacent mark and each old double stays unequal. At v+1 the exterior guard cuts remain red; the farthest outer green on each side feeds in the next transition while the internal greens, the near member of each outer double and the marks flip. This creates precisely a packet at v+2. Its two endpoints are marks iff the two outer colonies were singletons (and the marks are distinct, requiring m>=2). The statistic j is precisely the number of internal double colonies. The proof uses only this local chain, not global separation of deadlines. If guards are insufficient or a colony is nonregular, the algebraic packet test may still apply; otherwise use the exceptional budget below.

### Terminal packets

An algebraic terminal packet has the same mark/gap structure and left-end condition, but its suffix after the last mark is exactly (c0,2), c0>=14, with oscillator 2 unmarked and all other unmarked entries >=7. If l is the number (0 or 1) of leading large entries, then r=m+j+l and e=1-l; CP32/33 give b=k, c<=r; CP36 gives f=m-e. Therefore sigma<=j+1. Include ordinary oscillator (2), sigma=0, and mark-free terminal (c0,2), sigma<=1, as packets with j=0. Other terminal resets are exceptions, not automatically claimed to have bounded weighted charge (CP36 still bounds their Y charge by one). The geometric clock bounds the number of all nonordinary terminal resets by O(log T), not their widths.

## 4. Alternative global target (conditional implication)

Let D(T) sum j over the bounded and terminal algebraic packets. Let F(T) sum max(0,sigma(W)) over all nonpacket bounded or terminal flipped words. Both counts use the same deeper-tail convention during external macrosteps. Ordinary oscillator is a zero-charge packet. Then

    Z(T)<=133+B_ext(T)+K(T)+D(T)+F(T),
    N(T)<=4 sqrt(T/3)+O(log T+D(T)+F(T)).

With CP34's inherited lower bound, D+F=O(log T) suffices for the conjecture. The old CP36 criterion E2+Es=O(log T) remains available, so a pointwise upper remainder may use min(E2+Es,D+F) plus O(log T) (take the better of two separate uniform bounds). Neither is shown logarithmic on the orbit. In particular the new criterion need not follow from CP36's criterion and is not globally stronger: large unmarked flips can carry positive weighted charge. No assumption of globally regular returns is used in the inequality; nonpacket transitions have been charged explicitly.

A local deadline/age formulation of D: whenever two live adjacent protected cuts have exactly two greens between them, their intervening double persists unchanged in width and magnitude difference until the earlier expiry, because each green feeds once and both cuts persist. The absolute expiry difference is constant. A resonant adjacent double counted at a regular packet can therefore be charged to the onset of the uninterrupted two-cut/double adjacency (later cut capture or intervening gap clearance, or initial state); this onset already has equal absolute deadlines. Each such interval expires once, so charging is injective. A logarithmic estimate for births of equal-deadline *double adjacencies*, together with F, suffices; singleton adjacencies need not be excluded for this route. This is a localization of the target, not its proof. In an algebraic packet arising without the regular geometric hypothesis one must separately account for D; no assertion is made that every packet has that geometric origin.

## 5. Exact computation and obstructions

- `edge_certificate.cpp`: CP33 exact short-width and fragment certificate with strengthened edge implication; 21,707,694 cases, no exclusions, PASS.
- `verify_packets.py`: 2,040 synthetic regular chain configurations (every colony width pattern for 1..8 marks, two orientations), 10,200 literal reference comparisons, 14,344 marks; 64 singleton-interior patterns, 1,976 positive weighted charges with internal doubles. Checks marked evaluation, exact b and c, sigma=j except W=(2), and actual promised fusion losses. Finite corroboration only; all-width packet theorem above is algebraic.
- `verify_weighted.py 10000000000000000000000000`: completed exact accelerated fixed-tail audit to 10^25, conditional on CP34. Independently marked literal steps compared with unchanged reference; checks X,Y,A,Z and exact charge identities at every step and countdown jump, 2B<=X, packet bounds, and macrostep adjustments. 6,423 jumps; 19,858 literal comparisons (including 306 macrostep deep comparisons); 6,263 bounded blocks, 120 terminal resets, 102 external imports, 87 promised/paid losses. All nonoscillator flip words pass the algebraic packet test, max packet marks=1; E2=Es=D=F=0. Initial Z=133, final X=Y=160, A=87, Z=247; max Z=247, max tail length 335, final tail length 334. This matches the CP35 time horizon, substantially extends the CP36 10^12 deferred-promise diagnostic, and is not a new full-word record. A 10^50 attempt was interrupted by the execution limit; its partial log is retained, not a completed audit.

Synthetic obstruction: with large protected exterior guards, the core (-100,1,2,-110,-111,1,2,-120) gives W=(2,111,112,2), marks at both ends, b=3,c=2,f=0, sigma=1. The actual five-step trace in packets.log shows surviving extra green population. Thus arbitrary clean large regular packets cannot be claimed to have nonpositive sigma when an internal double is present. This example is not known reachable from R1. The CP36 small-edge and singleton-interior resonance examples remain valid for Y; the latter is absorbed by Z. A negative loss later might still cancel a positive sigma; this checkpoint does not assert otherwise.

## 6. Reproduction and next proof task

Python 3 standard library, C++17 assertions enabled:

    g++ -O3 -std=c++17 edge_certificate.cpp -o edge_certificate
    ./edge_certificate
    python verify_packets.py
    python verify_weighted.py 10000000000000000000000000

All source files are included. The preceding proof guides and original source archives are in the complete combined handoff. This checkpoint preserves all other projects unchanged. We audited the master index, guide inventory, relevant mathematical dependency reports and package integrity; we did not independently reprove every historical theorem or rerun every prior nested program. The full asymptotic and all-time seed-specific event budget remain open. Next attack: prove no frequent equal-deadline double adjacency entries using exact birth deadlines and spatial genealogy; prove a bound on young green witnesses via recent local cut events; or establish cancellation of exceptional weighted charges by residual green fusion. The 10^25 audit suggests D=F=E2=Es=0 on the post-8687 orbit, not a theorem. Subjective progress 89% vs 87% at CP36, conditional on validity of inherited proofs; not a measured probability.
