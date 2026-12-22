# One-sided RG — checkpoint 32: exact injection and compensated population theorem

Target N(t)=4 sqrt(t/3)+O(log t), original R1 seed and normalized one_neighbor rule. This continuation relies on checkpoints 26 (clean feeding and no trapped G3), 27 (quadratic prefix certificate), 29 (terminal clock), and 31 (red-block autonomy, four-step relaxation, expiry marks, and population identity). It gives an exact moving-cut ledger, a sharp all-width bounded flip charge bound including equal-run mergers, and an exact all-width terminal flip charge. The logarithmic defect and singleton budgets remain open; no new record-length simulation is claimed.

## 1. Exact moving-cut injection

Write a=100+2n, n>=0, and t(a)=3a^2/4+11a/2+3. Let P(a) be the 38-token prefix of checkpoint 27, ending in a protected cut. Its 16 greens and all signs are fixed on this affine ray. The exact seed at t(100)=8053 has 214 tokens, 100 greens including its negative terminal oscillator; the suffix after P(100) has 84 greens, all its red blocks protected, and no expiry-marked G2. The only G2 is the terminal oscillator. At each date t(a), split the physical word after P(a). Keep its last protected cut for the whole cycle, assigning that cut to the prefix and its right green to the suffix. Its B=13a-228 exceeds 3a+14+2 throughout the required parameter range; it remains protected by checkpoint 26, so no normalization crosses it. Both sides evolve independently given the appropriate feeding on the cut. In particular the first suffix green always feeds and remains green (possibly merging with another suffix green).

`moving_prefix.py` reruns the exact affine certificate with n>=0, 31 literal transitions and 7 exact countdown jumps. The entire prefix at the end of the cycle, before its old cut's right face, is exactly

    P(a+2), -(3a+95), -(22a-19), 1, 10a-242.

The final four tokens are a double followed by the still-protected old cut. The new cut, the end of P(a+2), is also protected and has the exported double's first green on its right. The proof checks all signs and every relevant equality on the entire affine ray, not just two clock dates; it also gives prefix length <=43 and prefix green count between 13 and 19 throughout. The regular jumps do not change population or color counts. The affine goal is checked coefficient by coefficient. The exact starting word and prefix are independently replayed in the C++ audit.

At the end of a cycle move the accounting boundary left to the end of P(a+2). This adds exactly two greens and one already protected block to the suffix. Both green magnitudes exceed 2, so no expiry marks are imported. No pending unprotected red genealogy is imported. Thus the deterministic cumulative green export is exactly 2n. This is a moving accounting boundary, not a claim that either of these two markers survives forever or that a fixed regular frontier advances. Any subsequent population loss or increase in the suffix must be charged in the exact ledger below. All frequent prefix fusions are automatically accounted for by the affine prefix rather than included in the suffix loss budget.

## 2. Sharp all-width bounded flip-block charge theorem

Consider a bounded block W=(w_0,...,w_(k-1)) of newly flipped greens at generation u. Each magnitude belongs to {2} union [4,infinity) by no trapped G3, and adjacent magnitudes differ. Let m count its immediately preceding protected-expiry G2 marks. Let b(W) be the total number of raw positive-run green births among its red-only descendants before they are protected or extinct, not counting protected expiries, and before subsequent negative fusions. By checkpoint 31 the recursion resolves in <=4 steps. Its signed completed green charge is q(W)=b(W)-k+m.

**Theorem.** For every such block, including first-feed equal-red grouping,

    max(0,k-3) <= b(W) <= k,
    b(W)=k implies w_(k-1)<=6.

For k>=6 a stronger exact formula holds. Put A=w_(k-3), B=w_(k-2), C=w_(k-1), and

    R = 2                         if B=C-1 and A=2;
        4 + [B=5]                 if B=C-1 and A!=2;
        4 + [C=5 or (C=2,B=4)]    otherwise.
    b(W)=k-5+R.

In particular for k>=6 only b-k in {-3,-1,0} occurs. A left endpoint merger does not change this birth formula. The smaller widths are covered by the exact finite certificate, not asserted to satisfy the large-width formula.

### 2.1 Width reduction for k>=8

Use checkpoint 31's autonomous block substitution, subtracting one from each endpoint, grouping equal surviving runs, emitting (count,value), and fusing equal positive raw runs. No zeros occur at the first feed for k>=2. A first-feed equal grouping is confined to the first two or last two original entries (the only three-run case occupies the entire block, impossible at these widths). All other counts are 1. First-step positive fusions can affect only the extreme initial 1-pair and its following count, the final 1-pair, or a last count 2 meeting the preceding value 2. No other internal fusion is possible, because unchanged original values are >=2 and all intervening counts are 1.

The count 1 preceding original index 3 and the count 1 preceding original index k-4 are distinct safe units (zero-based). Neither is consumed in the second feed, and their adjacent original values are nonunit and not at a depleted boundary. All count units between them have the same property. Each emits a raw (1,1) green-producing run in the second transition. These units split the red genealogy into disjoint end fragments and bounded singleton middle values. Raw counts adjoining a unit fusion can lengthen it but cannot change the number of births, and no positive genealogy crosses a new green separator. Each middle singleton has its original value 2 or >=4, hence disappears or becomes protected at the next step with zero additional births. Distinct safe-unit fusions are counted before any subsequent negative fusion. There are k-8 strictly intervening safe units.

To compute the left fragment's total, take original indices 0,1,2, apply first reproduction with only the left decrement, append a raw 1 (the count for index 3), then normalize positive runs. Treat the artificial right boundary as not fed. The appended unit is safe; when it emits its seed in the second transition the actual following raw count can only enlarge that seed, not change any red children or birth count in the fragment. The left fragment contributes exactly L=3 births (certificate below). For the right fragment take the last four original values and apply first reproduction with only the right decrement. The initial count is the safe unit before index k-4. Its artificial left boundary is not fed. Its preceding actual raw value is nonunit, so the cut does not change its births or surviving red children. The fragment contributes exactly R as above. Therefore b=L+R+(k-8)=k-5+R. The construction handles small values and first-feed merges at either end.

### 2.2 Reduction of widths six and seven

In k=6 or 7, the count before original index 2 is a safe unit for the second step: first-feed grouping can only merge indices 0,1 or k-2,k-1, and neither this unit nor its following value at index 2 can be removed by the possible right count-2 fusion (that affects index k-3>=3). Its preceding value from index 1 survives and is >=2, even when it has become the left endpoint: this only happens after stripping an initial 2, when index 1 was >=4 and decreases to >=3. Its following value is also nonunit and unchanged. Insert 8-k new distinct large values between indices 1 and 2, different from the adjacent original values. They do not alter the endpoint grouping or any original value's feeding. In the second step the old safe-unit split is replaced by a chain of safe-unit splits. The red descendants on either side are the same, as are the numbers of births at the two original fragments, except for exactly one additional unit-fusion seed per inserted value. Each inserted value then appears as a bounded singleton of magnitude >=4, so produces no further precut birth. The left and right external descendants are unchanged; the new middle descendants are all protected or extinct and satisfy the ancestry hypotheses. Hence b increases by exactly 8-k, and the last three original values are unchanged. Applying the k=8 formula proves the stated formula for k=6,7.

### 2.3 Finite exact certificate for the end fragments and k<=5

The proof checks all possible short inputs and fragments, not a magnitude sample. For a computation of at most four red-only transitions, every extant red value is either an original input value minus an integer from 0 to 8, or a count (<=3) minus a decrement. Preserve all original values <=11, sort the distinct values above 11, anchor at 11, and clamp every consecutive gap to 9. All differences with magnitude <=8 are unchanged; differences larger than 8 remain larger. High values stay >11. Thus all equalities after decrements, all zero/sign tests, and all comparisons with counts and the forbidden bounded patterns (1), suffix (b,1,2) or (b,2,1), and protected tests (1,B>=2), are preserved. The formula's additional endpoint tests use values <=6 or difference 1 and are also preserved. The finite sets are all low subsets of {2,4,...,11} with up to five distinct values, followed by successive high gaps 1..9, using each chosen distinct value at least once and all normalized permutations/repetitions to the specified width. This domain is complete even for unbounded magnitudes. For fragments the first partial feed and appended unit are included in the four-step horizon.

`charge_certificate.cpp` evaluates the exact recursion, stopping at protected blocks. A forbidden bounded descendant implies the entire input is not reachable, so can be excluded for a population-charge assertion (unlike a universal per-branch theorem). In fact no short case was excluded. Assertions check the two inequalities and upper-end small-edge necessity for widths 1..5, and exact L and R values for both fragments. All 21,707,694 cases passed: short widths 18, 396, 11,592, 440,064, 20,803,968; left fragments 11,592; right fragments 440,064. This is a computer-assisted finite proof with explicit magnitude and width reductions; it is not a formal theorem-prover certification. The sharp endpoints are attained by synthetic bounded blocks, e.g. W=(4,5) gives b=k, and W=(4,2,4,5) gives b=k-3.

### 2.4 Consequences for the resonance budget

    m-3 <= q(W) <= m,
    q(W) <= m-1 if last magnitude >6.

More usefully define the small-edge event indicator s(W)=[m>=1 and b(W)=k]. For every bounded flip block,

    max(q(W),0) <= max(m-1,0)+s(W).

No separate positive-charge budget for equality mergers is needed. Equality mergers still matter to negative charges, singleton counts and dynamics; this does not exclude them or bound their frequency. The new small-edge event includes equality cases, but necessarily ends at magnitude <=6. For k>=6 the formula explicitly includes the case of a right merger B=5,C=6. The old coefficient 121 multiplying a generic equality exception count is eliminated from the positive ledger. A negative charge has magnitude <=3. Sharp bounds are on precut seeds, not on subsequent green fusion losses, which remain separately counted.

## 3. Exact terminal flip-block charge, arbitrary width

After the t=24 bootstrap of checkpoint 29, the terminal suffix is G_g,+/-2 except in the three reset generations. In the moving suffix the first green is always fed, so every flipped-green block has a left green boundary. A flipped block at the right endpoint is either (2) from the ordinary oscillator, or a terminal reset W=(w_1,...,w_(k-2),c,2) with k>=2 and c>=14. All original values except the last are interior greens before flipping, so they are 2 or >=4, and adjacent values differ. The last oscillator is unmarked. The terminal reset red-only genealogy has exactly b(W)=k nonexpiry positive-run green births and all red-only descendants become protected or extinct within three transitions. Thus its charge is exactly q(W)=m. An ordinary oscillator flip (2) has b=1,m=0,q=0, resolving in one step.

Proof of b=k: the first red feed decrements only the left endpoint. The last 2 survives, and the terminal c is large. If there is no initial left equality and w_1>=4, the first raw word is (1,v_1,1,v_2,...,1,v_k), where v_1=w_1-1>=3, other v_i=w_i and v_k=2; there is no fusion. On the second step the leading 1 is consumed, and each of the k-1 internal unit counts produces a seed. The first value is now protected (1,v_1); every other value is a bounded singleton except the last 2, which touches the right endpoint. The interior singletons are 2 or >=4 so disappear or protect on the third step, while the last 2 is decremented once by its bounding green and produces G2, one more seed. Total k.

If w_1=2, necessarily k>=3 and w_2>=4. Its first-step unit pair fuses, absorbing the next count to give one seed. The remaining alternating positive block starts with v_2=w_2. Its left endpoint is consumed once in the second step, leaving v_2-1>=3 and a protected first pair. Its k-2 internal units produce seeds, and again the last 2 produces one seed in the third step. Total k. If the first two values become equal after the left decrement, their common value is >=4 (3 is forbidden before the flip) and their run count is 2. There are r=k-1 remaining distinct-adjacent run values. The raw word begins (2,v,1,...), with last value 2. In the second step its leading 2 becomes 1, which emits a seed just like the r-1 internal units, giving r seeds. All remaining values are bounded singletons 2 or >=4 except the final 2. The latter gives one seed in the third step, total r+1=k. These cases exhaust the possible first-feed grouping since only the left endpoint decreases. All second-step unit seed counts are before green fusion. Checkpoint 29 independently gives stable terminal reset and geometric reset count K(T)=O(log T), with no regular collision cover.

For a terminal reset m may exceed one, but all marks are simultaneous protected expiries. The same visible-birth charging proof as checkpoint 31 works for a flip block touching the right endpoint: no larger-deadline protected cut can have remained between its marked greens. Thus the sum of max(m-1,0) over bounded and terminal flip blocks in the moving suffix is <=V(T), counting visible births globally, including cuts originally created in the prefix. Different marks consume distinct cuts; charges to later-born parents are injective. Terminal q=m <=1+max(m-1,0). Consequently the positive-charge sum over the whole suffix obeys

    Q_plus(T) <= V(T)+S_small(T)+K(T).

Here S_small counts bounded blocks with m>=1 and b=k, and K counts natural terminal resets. No equality-merger term appears. This statement is relative to the inherited invariants, not to collision coverage. It does not establish V or S_small are logarithmic.

## 4. Exact compensated suffix population identity

At generation t>=8053, define a(t) as the last even clock parameter whose clock date is <=t; after each clock date use the newly moved cut. H(t) is the suffix's green population, including the oscillator when green; M(t) is the number of its currently marked G2s born from immediately preceding protected expiries within the suffix. They are all trapped and flip in the next step by checkpoint 31. No marks are created by the interface cut because it does not expire during the accounting cycle. At a migration no marks are imported. Let L(t) accumulate all negative fusion losses in the suffix, counting k-1 for fusion of k greens on any normalization pass, since t0=8053. Let Q(t) sum the *completed prospective* charges q(W) of every newly flipped suffix block since t0, including the ordinary oscillator blocks (q=0) and terminal reset blocks. All terms count before fusion and are independent of later collision overlap.

Define the nonnegative state potential Phi(t) by summing b_remaining(W) over every unprotected red block currently in the suffix. Here b_remaining is its total future precut green seed births in its autonomous red-only genealogy, excluding protected expiries. For bounded blocks this is defined with horizon four (checkpoint 31); for a right endpoint block it is defined by the ordinary oscillator or terminal-reset genealogy just proved. After t0 every unprotected endpoint block belongs to such a genealogy; the initial suffix is entirely protected on the red side. Stop at protected blocks, giving them potential zero. Phi is computable from the present red blocks alone; it does not depend on predicting future green flips or fusion losses. At an accounting migration the imported red block is protected, so Phi does not change.

In an ordinary transition within the fixed cut, let E be the current protected expiry count, B the other positive-run green births, F the flipped-green count, and l the negative fusion loss. By the exact red genealogy, H' - H=E+B-F-l. Every existing expiry mark flips, so M'=E, and the sum of marks in newly flipped blocks equals M. Red-block autonomy and the recurrence for b_remaining give exactly

    Phi'-Phi = -B + sum_new_W b(W).

No red-only genealogies join, and protected descendants do not generate potential, while every new flipped block creates exactly its own prospective potential. Therefore

    (H'+Phi'-M')-(H+Phi-M) = sum_new_W q(W)-l.

At each clock boundary H increases by two upon reassigning the exported double, and Phi and M do not change. Initially H=84,Phi=M=0. Hence for all t>=8053,

    H(t)+Phi(t)-M(t)=84+2n(t)+Q(t)-L(t),
    G_full(t)=a(t)+[g_prefix(t)-16]+Q(t)-L(t)+M(t)-Phi(t),

where n=(a-100)/2 and g_prefix(t) is the current prefix green count. This is an exact state identity, not an average or a conditional regular-return formula. At clock dates g_prefix=16. Between them 13<=g_prefix<=19. This identity accounts for transient genealogies exactly instead of estimating the accumulated number of pending births. It requires no additional assumptions on frontier admission or survival of individual exported markers; any subsequent failure of admission is part of the signed suffix ledger, not a separate unaccounted boundary term.

## 5. Reduction of the target to a combined signed defect

Use checkpoint 31's core counts after removing the terminal +/-2 (last token is indeed always +/-2, also during the three reset states). S(t) is the number of singleton maximal green blocks in the core, X(t) the excess green block length over two, Y(t) the signed excess red block length over two, e(t) the number of red core endpoints, and I(t) the indicator the last oscillator is green. The exact population identity and the compensated ledger give

    N(t)=2a(t)+2(Q(t)-L(t))+S(t)+R(t),
    R(t)=2(g_prefix(t)-16)+2M(t)-2Phi(t)-X(t)+Y(t)-1+2e(t)-2I(t).

Let f(t)=max_{t-5<=s<=t+1} F_full(s), using full-word flips. From checkpoint 31, U_full(t)<=384+63 f(t), X<=f(t), |Y|<=U_full+2. M<=F_full(t+1), and Phi<=15 U_full: each bounded block of r tokens can produce at most r(1+2+4+8)=15r seeds in its red-only horizon, while the endpoint red genealogy resolves in <=3 steps (or ordinary oscillator in one). Every unprotected red block of the suffix is also unprotected in the full word since the first suffix token is green; hence there is no extra unprotected suffix contribution at the left interface. This yields R(t)=O(1+f(t)). The clock formula and span imply uniformly 2a(t)=4 sqrt(t/3)+O(1). In particular, the following reduction holds on the seed, relative to the inherited proofs:

    N(t)-4 sqrt(t/3) = 2(Q(t)-L(t))+S(t)+O(1+f(t)).

Sufficient remaining conditions are f(t)=O(log t) and 2(Q(t)-L(t))+S(t)=O(log t). The stronger separate bounds |Q-L|=O(log t) and S=O(log t) also suffice. The exact equation leaves open the possibility of cancellation between the signed ledger and singleton count, so separate bounds are not logically necessary. The quadratic coefficient and deterministic injection term have now been isolated without assuming a complete regular frontier-admission theorem. This is not a proof of the asymptotic: the remaining signed defect could in principle be large; proving it small is the outstanding global reachability problem. Positive Q is bounded as in section 3; the negative part, small-edge frequency, visible resonance births, suffix fusions, singletons and local flip density are not yet bounded logarithmically.

## 6. Completed verification

- `moving_prefix.py`: all-parameter affine verification; 31 literal transitions, 7 countdown jumps, prefix length <=43, green range 13..19; explicit exported double+cut coefficients, PASS. Inherited `affine_prefix.py` and `clockstates.txt` included. The base is replayed independently in `audit32.cpp`.
- `charge_certificate.cpp`: exact representative domain as described in section 2, 21,707,694 cases, PASS. Assertions enabled. `charge_certificate.log` gives breakdown.
- `verify_wide.py`: 12,000 random normalized bounded flip blocks of widths 6..100, including 20-digit magnitudes, 704 left first-feed merges and 709 right first-feed merges (overlap possible). Exact long formula passes; 250 explicit insertion comparisons; b-k frequencies -1:10982, 0:966, -3:52. This is corroboration, not the width reduction proof.
- `terminal_charge.py`: direct exhaustive synthetic check for terminal words of widths 2..7 using the listed small alphabet and terminal c=14 or 15. 74,898 cases, 6,241 with first left grouping. All b=k. This corroborates section 3. Log included.
- `audit32.cpp`: unchanged independent literal full seed from 0 to 200,000. For every generation after 8053 independently evolve the physical prefix with a sentinel and the suffix with its guard and sentinel, compare their concatenation to the literal full word, verify marked step and the exact compensated identity, and migrate at the clock dates. 191,947 suffix transitions, 206 completed clock cycles. 1,337 bounded flip blocks, all q=0; no first-feed equal mergers and no small-edge positive cases in that suffix range. Eight terminal resets, four with q=0 and four q=1. 95,958 ordinary oscillator flips. Q=4, L=6 at t=200000, max |Q-L|=2 in this range. Max Phi=4, max |M-Phi|=4, max suffix F=4, max core singleton count=33, max prefix length=43. At t=200000: a=512,N=1045,G_full=510,Q=4,L=6,S=26,Phi=1,M=0. All exact assertions pass. This is not a new record trajectory; these finite counts do not prove future budgets.

Reproduction (Python standard library, C++17, assertions enabled):

    python moving_prefix.py
    g++ -O3 -std=c++17 charge_certificate.cpp -o charge_certificate && ./charge_certificate
    python verify_wide.py
    python terminal_charge.py
    g++ -O3 -std=c++17 audit32.cpp -o audit32 && ./audit32 200000

No independent peer review or formal theorem-prover validation of the inherited proofs or the new finite reduction is claimed. The proof uses the original clean-feeding theorem and bounded-block relaxation, so any errors in those dependencies would propagate. The new strategy deliberately replaces separate regular frontier admission with a signed global accounting problem; it does not demonstrate that frontier mechanisms are completely understood. Next attack: find a quantitative invariant for the signed defect (including singletons), using spatial separation of absolute deadlines and the sharp charge classification, rather than counting all rare events separately.
