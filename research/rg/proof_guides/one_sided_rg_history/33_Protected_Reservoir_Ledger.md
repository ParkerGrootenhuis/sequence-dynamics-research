# One-sided RG — checkpoint 33: protected-reservoir ledger and local density reduction

Target: N(t)=4 sqrt(t/3)+O(log t) for normalized one_neighbor and seed R1=(1,). This continuation inherits checkpoints 26–32, especially clean feeding, bounded red-only relaxation, the moving protected prefix, and green birth charges. It proves a companion reservoir ledger, an exact direct length identity, a reduced sufficient density bound, and a width-independent one-sided pending correction. The quantitative logarithmic bounds remain open. The audit is within the previously explored trajectory, not a new record.

## 1. Count eventual protected red descendants

For each bounded newly flipped green block W of width k, all its magnitudes are 2 or >=4 (no trapped G3 and all greens >=2) and adjacent magnitudes differ. Define r(W) as its number of entries >=4. As in checkpoint 32, b(W) counts raw nonexpiry green seeds in its red-only genealogy before stopping at protected descendants or extinction. Define p(W) to count the distinct protected descendants at their first capture, stopping those branches at that time. Count them even if they subsequently expire while another branch is still unresolved. By red-block autonomy and protection this count is well defined without tracking neighboring greens or later flip blocks.

**Theorem.** max(0,r-3)<=p<=r. Put lambda=r-p. For k>=6 use one-based indices and set A=w_(k-2), B=w_(k-1), C=w_k. Then

    lambda = [w_1=w_2+1] + lambda_R,
    lambda_R = 1+[A!=2 and B<=5]            if B=C-1,
               [C=4 or C=5 or (C=2,B=4)]   otherwise.

In particular 0<=lambda<=3 regardless of width. For an ordinary oscillator block W=(2) at the right endpoint, b=1,p=r=0. For a terminal reset W=(w_1,...,w_(k-2),c,2), c>=14, k>=2, b=k and p=r-[w_1=w_2+1]. The latter equality is automatically false for k=2.

### Proof of bounded count

Use the width reduction of checkpoint 32 §2: for k>=8, safe unit counts at the second reproduction split the red genealogy into the left fragment of the first three original entries (append a safe unit after partial raw reproduction), the right fragment of the last four original entries (right-only feed), and the intervening original values, now independently bounded singleton red blocks. A singleton of original value 2 disappears and a singleton >=4 yields one protected block. The fragment cut changes at most the magnitude of a new green separator, which cannot affect the red child blocks, hence also cannot affect p. The middle contribution to p is exactly its count of original values >=4. The left fragment gives p_L=r_L-[w_1=w_2+1], and the right fragment gives p_R=r_R-lambda_R. Both identities are proved by the exact finite certificate below. The three portions partition the original entries, so their sum proves the formula. For k=6,7, insert 8-k new distinct large original values between indices 2 and 3, as in checkpoint 32 §2.2. Each inserted value adds one independent bounded singleton of value >=4 and thus one protected descendant. The endpoint fragments and their loss formula are unaffected, proving the same formula for widths six and seven.

For widths 1..5 and both fragments, the complete magnitude compression in checkpoint 32 §2.3 is unchanged: red values over the four-transition horizon are either input values decremented by at most 8 or small count values decremented by a nonnegative amount. Retain low input values <=11 and compress consecutive gaps above 11 to at most 9, anchoring at 11. Every equality, decrement, zero, normalization, forbidden-pattern and protected test is preserved. Tests for r and the formula also are preserved, since they use constants <=5 or a difference of one. `reservoir_certificate.cpp` extends the old exact recursion to return both b and p, with (b,p)=(0,1) at protected capture. It enumerates all normalized assignments to compressed distinct magnitudes and checks the bounds and fragment formulas. There are 21,707,694 exact representative cases, none excluded, all passed. For small widths the reservoir-loss frequencies 0,1,2,3 are 19,476,032; 1,722,524; 56,738; 744, respectively (not physical orbit frequencies). This is a computer-assisted proof using the explicit inherited width/magnitude reductions, not a random test.

For terminal reset blocks use the three-case proof of checkpoint 32 §3. In the no-merge case with w_1>=4, the first surviving value w_1-1 is the value in the first protected pair; the remaining original values become bounded singletons except for the endpoint oscillator 2, which produces a green but no cut. Every bounded singleton of value >=4 yields one protected cut, and every 2 disappears. If w_1=2, the first unit pair creates a green and the next original value, >=4, decreases by one and gives the first protected pair; the remaining singletons have the same rule. If the first two entries merge after the initial feed, their common magnitude is >=4 and produces just one bounded singleton and then one cut. Other original values remain distinct-adjacent and unaffected; the endpoint oscillator again yields no cut. This is exactly one lost reservoir candidate. The test `terminal_check.py` verifies 74,898 normalized synthetic terminal blocks, including the three cases; this corroborates the all-width proof.

## 2. Exact companion ledger on the moving suffix

Retain checkpoint 32's moving suffix, starting at t0=8053. It begins with a feeding green and is separated from the prefix by a protected interface cut that does not expire during its accounting cycle. At a migration it imports precisely two green tokens and one protected cut. Let n be the number of migrations, H the suffix green count, C the number of protected red blocks entirely in the suffix, U the number of remaining red tokens, and M the current number of expiry-marked greens. Then N_suffix=H+2C+U. Initial H=84,C=46,U=0,M=0, and the prefix length is 38. Phi is checkpoint 32's remaining nonexpiry green-birth potential of currently unprotected red genealogies. Define Psi similarly as their remaining protected-capture count, summing p_remaining across every unprotected red block, including any endpoint red genealogy. Both vanish initially. No protected block contributes to Psi (it is already counted in C); an eventual cut is counted only once at first capture. Both state potentials are determined by the present red words through the constant-horizon recurrence.

For a transition with E expiries and P new protected captures, C'-C=P-E. By autonomy and stopping, Psi'-Psi=sum_new_W p(W)-P. From the mark recurrence M'=E, and all old marks flip, so sum_new_W m(W)=M. Therefore

    Delta(C+Psi+M)=sum_new_W (p(W)-m(W)).

Here and below the transition is before any moving-cut migration. At each migration C increases by one; Psi and M remain unchanged. Write A(T) for cumulative number of flipped greens of magnitude >=4 in the suffix, Z(T) for cumulative consumed expiry marks, and Lambda(T)=sum lambda(W) for reservoir losses (all measured from t0). The resulting exact identity is

    C+Psi+M=46+n+A-Z-Lambda.

Combining with checkpoint 32's H+Phi-M=84+2n+Q-L gives the compensated length ledger

    H+2C+Phi+2Psi+M=176+4n+J,
    J=Q-L+2(A-Z-Lambda),
    J= sum_W j(W) - L,
    j(W)=b(W)-k+2p(W)-m(W).

L counts all green fusion population losses in the suffix since t0. The total actual word length obeys the exact formula

    N(t)=176+4n(t)+|prefix(t)|+J(t)+P(t),
    P(t)=U(t)-Phi(t)-2Psi(t)-M(t).

Equivalently, at clock parameter a=100+2n, N=2a+14+(|prefix|-38)+J+P. Thus N(t)-4 sqrt(t/3)=J(t)+P(t)+O(1). No singleton count or independent frontier-admission assumption enters this identity. It is a reorganization of the problem, not a proof that J or P is small. At a fixed cut, J changes only by local j charges and green fusion losses. The deterministic +4 length units at every migration are exact.

For a generic isolated reservoir event with one marked G2 and zero reservoir loss, b=k-1. The completed genealogical length charge is then j=2r-2: -2,0,+2 for r=0,1,2, respectively. The ordinary DS and SD flips have r=m=1 and j=0; DD flips have r=2,m=1,j=2 before subsequent green fusions, and SS have r=0,m=1,j=-2. Equality losses always subtract 2lambda from j for fixed b,k,r,m. The positive length budget is not controlled by positive green charges alone: a DD may have q=0 and positive j. For bounded W, 2r-m-9<=j<=2r-m; for terminal resets j=2r-m-2lambda. These are local facts, not global estimates on event frequency.

## 3. Density reduction: only large flips need a separate bound

Let A_s=A(s)-A(s-1) count large flips in the suffix transition arriving at s; no magnitude-2 oscillator flip is counted. Let z_s be the number of bounded new flip blocks consisting solely of (2). Every nonterminal all-small block is exactly (2) by normalization and no trapped G3. Its b=p=0, so j=-1-m<=-1. For every other block with r>=1, j<=2r by the above theorem. Its width is k<=2r+1<=3r, because no two 2 entries can be adjacent. The only remaining endpoint all-small block is the ordinary oscillator (2), with j=0 and width one. Negative green fusion losses can only decrease Delta J. Hence

    Delta J(s)<=2 A_s-z_s,
    F_suffix(s)<=3 A_s+z_s+1<=5 A_s+1-Delta J(s).

The moving prefix has length <=43 (checkpoint 32). At every transition the actual flips in the suffix and prefix partition the full flips; migration is not a transition. Thus

    F_full(s)<=44+5 A_s-Delta J(s).

In particular two sufficient conditions for the conjecture are now

    |J(t)|=O(log t),  A_t=O(log t).

Indeed the displayed inequality yields F_full(t)=O(log t). Checkpoint 31's recent-flip bound controls U by O(1+max F_full over a fixed window), and b_remaining<=15 times current unprotected red length by the bounded horizon. Likewise p_remaining<=16 times that length (at most 2^4 red descendants, including protected branches stopped before the horizon; each capture uses at least one token). This bounds Phi and Psi by O(1+max F); M is bounded by next-generation flips. Hence |P|=O(log t), and the exact length formula gives the target. Neither sufficient condition is claimed proved on the seed. The reduction removes small-flip density as an independent requirement as well as singleton counts.

## 4. Width-independent upper bound on pending red correction

There is a useful asymmetry in the transient term. For one newly flipped genealogy W, at age h let

    T_h(W)=U_h-b_remaining,h-2p_remaining,h,

where protected branches are stopped and excluded from U_h and both remaining counts. Then for bounded W and all h, T_h<=10 regardless of k; if r>=1, T_h>=-5r. For the endpoint reset T_h<=3 and T_h>=-5r; ordinary oscillator contributes zero. Bounded W=(2) has T_0=1 and later T=0.

Proof: at age zero, T_0=k-b-2p<=3. For age one write g for first-feed surviving run-group losses, l for total number of positive raw tokens involved in the first-step fusions, and b1 for the number of their births. For k>=2 no original value is zero at first feed; total raw length is 2(k-g). If k=1, that length is at most 2(k-g) with g=0. Subtract 2 times the protected captures from U_1; the same captures subtract from p_remaining, so cancel. Thus T_1<=2k-2g-l+b1-b-2p<=2k-b-2p<=k-2r+9<=10, since l>=b1 and k<=2r+1. At ages two and three use the same safe-unit decomposition as section 1. The certificate now also sums T_h recursively (stop at protected). For k<=5 it verifies T_h<=2 for all ages. In the left fragment it verifies T_2<=1 and T_3=0; in the right T_2,T_3<=2. At age two every middle original value is a bounded singleton, whose T is +1 for value 2 and -1 for value >=4. A contiguous normalized middle list has no adjacent 2, so their total is <=1. At age three all middle values resolve. Thus for k>=8, T_2<=4,T_3<=2. For k=6,7, the same safe insertion adds one singleton >=4 at age two, changing T_2 by -1 per insertion, and leaves T_3 unchanged. The original T_2 is <=6. Age four and later is zero by relaxation. For any age T_h>=-b-2p>=-k-2r>=-5r when r>=1. A terminal reset has T_0=-2p<=0 and T_1<=2k-b-2p=k-2r+2lambda<=3. At age two the terminal proof gives a consecutive list of bounded singleton values (from original entries, possibly a left merged value >=4), no adjacent 2, apart from a first already protected pair if present and the endpoint oscillator 2; the endpoint oscillator contributes zero, so T_2<=1. At age three all resolve. The same lower bound applies. The ordinary oscillator's sole positive token equals its sole pending green birth; hence zero.

Consequently P(t)<=10 times the number of active nonoscillator flip genealogies (the nonnegative mark count is subtracted), irrespective of their widths. Its negative part can instead be bounded by five times the number of large flips in the previous four arrival generations plus M(t). These sharper asymmetric estimates explain why an upper bound on transient population inflation can be based on event count rather than event width, although the lower bound still requires large-flip density or an alternative cancellation argument. The audit does not certify all future counts.

## 5. Explicit obstruction to relying on the signed ledger alone

For any integer m>=1 build a regular synthetic word from m disjoint DS islands: each is a double, a depleted protected cut (1,2), and a singleton; insert a long protected cut between islands and at each end. Choose green magnitudes a_i=100+20i, b_i=200+20i, c_i=500+20i for i=0..m-1; guards B_i=10000+100i and leftmost B=10000+100m. Use green outer faces. All isolated DS events have the exact checkpoint-5 three-step trace and no fusion loss. Each has k=2,r=m_mark=1,b=p=1, j=0. The intervening large-deadline cuts separate the initially equal deadlines: they are not visible resonances. Renewed absolute deadlines b_i+1 are mutually distinct and cannot equal a guard expiry (the latter end in 98). Thus no visible resonance is born in the three-step episode. But at the second generation there are 2m flips, and at generations one and two the total length is m below its initial value. At generation three it returns exactly. This family proves that local cleanliness, a zero completed signed charge, and lack of visible resonance do not imply a uniform local flip-density bound. It does not purport to be reachable from R1. `counterexample.py` checks m=1,2,10,100,1000 using the independent literal reference and verifies the charges and length traces. A genuinely seed-specific spatial/deadline argument remains necessary (or an argument proving a cancellation of J and P).

## 6. Verification and status

`reservoir_certificate.cpp`: 21,707,694 representative cases; previous b theorem, new p bounds and formulas, short and fragment pending upper checks, PASS. `terminal_check.py`: 74,898 cases, PASS. `audit33.cpp`: 191,947 transitions from 8053 through 200000, exact literal full-word comparison, moving interface/migration, independent mark accounting, both compensated ledgers, p loss and density inequalities and exact length formula at every step, PASS. Initial suffix H=84,C=46,length=176. 206 cycles, bounded j=-2:8, j=0:1325, j=+2:4. Terminal reset j=1:2, j=2:4, j=3:2; ordinary oscillator j=0:95,958. No reservoir losses. Cumulative A=1343,Z=1341,Lambda=0,Q=4,L=6,J=2 at t=200000. J range -1..7, max absolute pending correction 4, max Psi=2,max U=8,max absolute reservoir ledger defect 4, max suffix flips 4. These are finite checks in a previously audited time range. They do not establish logarithmic growth of J or local A_t.

Reproduce (C++17 with assertions, Python 3 standard library):

    g++ -O3 -std=c++17 reservoir_certificate.cpp -o certificate && ./certificate
    python terminal_check.py
    g++ -O3 -std=c++17 audit33.cpp -o audit && ./audit 200000
    python counterexample.py

The exact finite proof relies on the preceding clean-feeding, width and magnitude compression, relaxation, terminal clock, and affine moving-prefix proofs; their validity is inherited, not independently peer-reviewed or theorem-prover certified here. The main remaining problem is quantitative reachability. The next attack should target the imbalance A-Z-Lambda and its coupling to Q-L, and a spatial packing bound for simultaneous large flips using the actual injected deadline profiles, not attempt to infer them from clean feeding alone. Subjective progress estimate: roughly 80% full proof completion, versus 78% at checkpoint 32; this is not a measured probability, and no logarithmic estimate has been closed in this checkpoint.
