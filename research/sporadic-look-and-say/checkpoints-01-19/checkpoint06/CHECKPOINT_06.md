# SLS06 — A second descriptive rule and divergent exceptional branches

17 December 2026. This checkpoint changes strategy from Monster-directed reconstruction to comparative, bottom-up exploration. Before running the scan, PROTOCOL.md specified a second natural parity descriptor, the interval p=1..20, exhaustive enumeration, affine orbit reduction, and comparison of every Type-II distance-eight output at all represented ranks. The new rule recovers the exact Golay code by an independent route, but also produces a distinct rank-32 branch with full norm-selected shell reproduction and an explicit rank-32 Griess-type analogue (139504 dimensions, mixed axis and order-three symmetry), as well as nine inequivalent rank-40 codes and nine nonisometric rootless lattices with equal weight/shell counts.

These are results **within known families** (self-dual double-circulant codes, even unimodular lattices, lattice orbifolds); no novelty, new sporadic group, or independent derivation of the Monster from standard decimal look-and-say is claimed. This is a controlled comparative experiment, not a claim of uniform random sampling of all possible simple rules. The new rule was chosen as a natural alternative to SLS01's constant odd correlation condition; the finite scan interval and downstream lattice/orbifold recipes are explicit researcher choices. Minimum support alone selects trivial masks for the new rule.

## 1. Delta-description rule

For a binary mask f on a circle of p positions, **describe** it by the parity of its circular pair differences:

    D_f(k) = |S intersect (S+k)| mod 2.

SLS01 selected D_f(k)=1 at every k (the all-odd profile). Here select instead D_f(k)=delta_(k,0): a pattern has odd size and all nonzero offset overlaps even. Equivalently f f*=1 in R_p=F2[x]/(x^p-1), where f*=f(x^-1). **Say** the mask at each marked circle position as the double word (e_i, x^i f); close under XOR. The resulting code is

    C_f = {(a, a f): a in R_p} ⊂ F2^(2p).

No Golay or other code table is used. Since f f*=1, the cyclic images of f have orthonormal binary dot products. The p doubled generators have mutual dot products zero, have rank p by the identity first half, and hence C_f is self-dual. The generator weights are 1+wt(f); self-orthogonality means weight mod4 is additive on their span. Thus C_f is doubly even (Type II) exactly when wt(f)=3 mod4. This is the standard pure double-circulant self-dual code construction, interpreted as a second descriptor/reproduction rule.

The accepted masks form a group (the unitary units for the inversion involution on R_p), because (fg)(fg)*=(ff*)(gg*) and f^-1=f*. This is an emergent simple group-algebra relation, not a finite simple group claim.

## 2. Exact enumeration, with an all-length counting theorem

The scan covers every p=1..20. Rotating f or applying any multiplier k coprime to p merely permutes coordinates in the doubled code: rotations of the second block, or the same multiplier permutation on both blocks. Thus enumerating one representative per affine orbit preserves its weight enumerator. These need not exhaust arbitrary coordinate-code equivalence; equivalence claims below use stronger certificates/invariants.

delta_scan.cpp enumerates every p-bit mask, checks all distinct nonzero offsets, constructs each affine orbit, and evaluates the exact weight enumerator by Gray-order XOR over 2^p codewords. delta_orbits.tsv records every orbit (118 total), not just the maximum-distance cases. delta.py independently verifies every affine orbit, all counts, the Type-II count, and all enumerators and all accepted masks for p≤16. lattice_family.py independently enumerates each distance-eight Type-II representative at p=12,16,20. All calculations are exact integers.

### 2.1 Counts

| p | code length | accepted masks | affine orbits | Type II masks | maximum distance (any) | Type II distance 8 masks |
|---:|---:|---:|---:|---:|---:|---:|
|1|2|1|1|0|2|0|
|2|4|2|1|0|2|0|
|3|6|3|1|0|2|0|
|4|8|8|2|4|4|0|
|5|10|5|1|0|2|0|
|6|12|12|2|0|4|0|
|7|14|7|1|0|2|0|
|8|16|32|4|16|4|0|
|9|18|27|2|0|4|0|
|10|20|40|3|0|4|0|
|11|22|33|2|0|6|0|
|12|24|192|12|96|8|24|
|13|26|65|2|0|6|0|
|14|28|112|4|0|4|0|
|15|30|225|4|0|6|0|
|16|32|512|14|256|8|128|
|17|34|289|2|0|6|0|
|18|36|864|16|0|6|0|
|19|38|513|4|0|8|0|
|20|40|2560|40|1280|8|920|

The singleton masks always pass, giving direct sums of p repetition pairs, d=2. Thus unlike the all-odd rule, minimizing mask Hamming weight alone is trivial. Distance is measured after generation and selecting only the winners is a further mathematical constraint. At p=12 one quarter of Type-II masks give distance eight, versus one half at p=16 and 71.875% at p=20. These proportions are with respect to uniform labeled masks in the defined finite family; they are not probabilities under an unrestricted rule language.

### 2.2 Derive the number of accepted masks for every p

Let U(p)=|{f∈R_p: ff*=1}|.

For p odd, x^p-1 is squarefree. Factor it over F2. The x-1 factor contributes 1; for each nontrivial self-reciprocal irreducible of degree 2d, inversion is the order-two field conjugation on F_(2^(2d)), so its norm-one group has 2^d+1 elements. For each pair of distinct reciprocal irreducibles of degree d, one component can be any nonzero element and the other is determined, giving 2^d-1. Their product gives U(p). This generalizes the polynomial methods of SLS01 from a singular equation ff*=J to units.

For even p=2q set t=1+x^q, so t²=0 and t*=t in R_(2q). Reduction mod t folds R_(2q) onto R_q. For a unitary a in R_q, use its degree<q polynomial representative and write a a*=1+t c in R_(2q). All lifts are a+t b, and on writing b=a h mod t, the unitary equation is

    h+h* = c in R_q.

Here c*=c. The linear map h→h+h* has image exactly the symmetric vectors zero on the fixed coordinates of inversion, and kernel dimension (q+1)/2 for odd q, q/2+1 for even q. The coordinate c_0 is always zero (the representative a has no pair of positions a distance q apart). For even q, the other fixed coordinate c_(q/2) is the parity of the number of unordered antipodal pairs in the support of a. All other difference classes have even pair count by a's unitary property. Hence c_(q/2)=binomial(wt(a),2) mod2, which is zero exactly when wt(a)=1 mod4.

If q is odd, all a lift and each has 2^((q+1)/2) lifts. If q≡2 mod4, all a have weight 1 mod4: otherwise their doubly-even self-dual code has length 2q not divisible by 8, impossible. (An elementary proof of that divisibility is MacWilliams at (1,i): for a Type-II self-dual code W(1,i)=|C| and the identity yields |C|=(1+i)^n, hence 8|n.) If q≡0 mod4, exactly half the a have weight 1 mod4: complementing by J preserves ff*=1 since q is even and f(1)=1, and exchanges weights 1 and 3 mod4. Therefore

    U(2q)= U(q)*2^((q+1)/2)   q odd;
            U(q)*2^(q/2+1)     q=2 mod4;
            U(q)*2^(q/2)       q=0 mod4.

Equivalently for p=2^s m, m odd, the multiplicative factor relative to U(m) is 1 (s=0), 2^((m+1)/2) (s=1), or 2^((p-m+3)/2) (s≥2). Also the count of Type-II masks is U(p)/2 if 4|p, zero otherwise. delta.py implements this theorem from exact GF2 factorization and matches all 20 scan counts. This is an algebraic explanation for the observed abundance of accepted patterns, independent of the distance-eight cases. Unitary group-algebra counts are studied in the literature; no claim that this recurrence is new.

## 3. Two distinct descriptions lead to the same Golay code

At p=12, exactly one affine orbit (24 masks) gives a doubly-even self-dual [24,12,8] code. Least integer mask 379 = 0x17b has weight 7. The generated weight enumerator is 0:1,8:759,12:2576,16:759,24:1.

delta.py verifies that its 759 octads cover each of the 42504 coordinate pentads exactly once. More strongly, golay_bridge.py constructs, without importing any code or coordinate permutation, an explicit isomorphism to the earlier all-odd p=23 rule's generated code. The coordinate map from the delta code to the original code is

    [0,1,2,3,4,5,17,20,15,19,14,9,8,21,6,7,13,18,23,16,22,12,11,10].

An octad-incidence refinement/backtracking algorithm finds this in 43 recursive calls, and independently checks all 4096 codewords map bijectively to the original code. This is evidence that Golay structure is reachable from more than one simple descriptive setup. Neither route is wholly unconstrained; the all-odd p=23 rule and delta p=12 rule have different output formats, and the latter has many non-Golay outputs too.

## 4. Uniform lattice neighbor lift and the three divergent ranks

Use every generated Type-II d≥8 code in the scan. In integer coordinates define L0={2y: y mod2∈C, sum y=0 mod4}. Let n=2p, a multiple of eight, and choose a parity-breaking neighbor vector u by the same evenness prescription at every rank:

    u=(1,...,1) if n=0 mod16,
      (-3,1,...,1) if n=8 mod16.

Use L=L0+Z u, physical coordinates L/sqrt(8). This is the general neighbor recipe rather than a rank-24-only formula. Index of L0 is 2^(3n/2+1), since y mod2 lies in a dimension n/2 code and the sum mod4 condition removes half; 2u is in L0 (all-one codeword present, sum u divisible by 4), so L has index 2^(3n/2). Scaling gives unit covolume. L0 is even since wt(c) is divisible by 4, u has even norm, and u pairs integrally with L0 by the sum congruence. Thus L is even unimodular.

In the even sector, d≥8 excludes norm two, as in SLS02. At squared integer norm 32 the even shapes are two ±4 coordinates or eight ±2 on an octad with even negative signs. The odd minimum squared physical norm is n/8 for n=0 mod16 (all ±1), or (n+8)/8 when n=8 mod16 (all ±1 have sum 0 mod8 instead of required 4; one ±3 suffices). Since all three ranks >=24, the lattice is rootless with minimum 4.

| rank n | Type-II d8 affine reps | two-coordinate | signed octad | odd minimal | shell count |
|---:|---:|---:|---:|---:|---:|
|24|1|1104|97152|98304|196560|
|32|1|1984|79360|65536|146880|
|40|9|3120|36480|0|39600|

At n=24 we recover the Leech lattice by uniqueness; the explicit isomorphism in section 3 also identifies it with the previous lattice. The neighbor construction in ranks 32 and 40 is not a Leech reconstruction.

### 4.1 Rank 32, exact two-round difference reproduction

The p=16 scan gives one affine orbit of 128 distance-eight Type-II masks; representative f=607 (0x25f), weight 7. Its weight distribution 0:1,8:620,12:13888,16:36518,20:13888,24:620,32:1 matches the distribution of the p=31 codes of SLS01; equivalence is not established just by weight agreement.

The minimal odd vectors are O={((-1)^c_i)_i: c∈C}, with all 65536 vectors having integer norm squared 32. For each octad b, O_c - O_(c+b) is a signed ±2 vector on b. The projection of C to b is exactly the even subspace (its annihilator comprises dual words 0,b by d=8). Thus every signed octad vector is produced in one round. Two such signed vectors with signs flipped on exactly two coordinates i,j give a two-coordinate vector. The generated 620 octads cover every coordinate pair exactly 35 times; all 1984 two-coordinate vectors follow in the second round. No other minimal vectors exist. lattice_family.py generates actual differences and compares with independent shape enumeration; all 146880 vectors checked against lattice congruences and norm. The octads span C; even minimum vectors generate L0 and one odd point generates the other coset, so the shell generates the lattice.

Note the contrast with n=24: the odd template now has *no* distinguished coordinate. The same norm-selected difference rule survives in another rank; the Leech shell is not uniquely selected by it.

### 4.2 Rank 40, unequal structures behind identical weight counts

The p=20 scan gives nine affine orbit representatives (920 masks) with d=8, Type II. All share enumerator 0:1,8:285,12:21280,16:239970,20:525504,24:239970,28:21280,32:285,40:1. Their octad pair-incidence multiplicity multisets are all distinct, a coordinate-code isomorphism invariant, so the nine codes really are inequivalent under arbitrary coordinate permutations.

In rank 40 the odd minimum is 6, not 4, and hence the minimal shell contains no odd vectors. All signed octad residues span only the octad subcode D. The shell-generated sublattice is exactly 2{y: y mod2∈D, sum y=0 mod4}, since the two-coordinate vectors generate 4D_n and positive octad vectors lift generators of D. The index in L is 2^(1+20-rank(D)), and the observed octad ranks are 17,18,19,20, giving indices 16,8,4,2. Norm-selected minimum-shell differences cannot generate the missing higher-norm cosets in rank 40.

Even more strongly, all nine rank-40 lattices are nonisometric. A lattice-isometry invariant requiring no assumption of coordinate shape preservation is the histogram of valencies on the minimal shell, where a vector's valency counts all minimal vectors with absolute physical dot 2.

For a two-coordinate vector with support {i,j}, its valency is

    8(n-2) + 64 λ_ij,

where λ_ij is the number of octads containing both coordinates: 8(n-2) two-coordinate vectors overlap one coordinate, and half the 128 signs on each containing octad have aligned dot contributions. For a signed octad vector with support b, its valency is

    112 + 16 N4(b),

where N4(b) is the number of other octads meeting b in four points. The 112 comprises 56 two-coordinate vectors and 56 vectors on the same octad (two or six sign differences). Octads on distinct supports meet in 0,2,4 positions; only overlap four can give dot ±2, with 16 sign possibilities. These arguments count *signed vectors*, not antipodal lines. Thus for each pair multiplicity value λ, add four times the number of such pairs at valency 8(n-2)+64λ; for each octad add 128 at 112+16N4. The resulting nine histograms, each of total 39600, are all distinct (logged). Hence these genuinely distinguish nine lattice isometry classes within this recipe, not just nine code coordinates. We have not identified these classes in existing catalogues or determined their automorphism groups.

This is an instructive negative result for simplistic "matching numbers" arguments: identical code weight enumerators and identical shell sizes do not determine the mathematics.

## 5. Rank 32 also has a square-and-split mixed axis

To push one alternative as far as SLS04, use the above rank-32 lattice Lambda, the established lattice VOA inversion orbifold, and its standard positive real form. The twisted ground conformal weight is n/16=2 and dimension 2^(n/2)=65536; unlike rank 24, **no half-integer oscillator is needed to reach grade two**. The untwisted sectors are Sym(H) (528) and signed lines E_alpha (73440). With S the rank-32 hyperbolic Pauli ground module, the total grade-two space is

    W32 = Sym(R^32) ⊕ R[antipodal shell lines] ⊕ S,
    dim W32 = 528 + 73440 + 65536 = 139504.

This is not the Moonshine VOA or an identification of its full automorphism group. Rank-32 lattice orbifolds are an established class of VOAs.

### 5.1 Product (compare SLS03)

Keep the SLS03 metric on the even sectors and usual positive metric on S. The four even-even formulas (Jordan-type symmetric product, matrix-line action, line squares, cocycle multiplication) are unchanged. On the ground space (no oscillator direction), the mixed rules simplify to

    A*s = tr(A)s/8,
    E_alpha*s = Q_alpha s/8,

and the odd-odd product by invariant adjointness is

    s*t = <s,t>I/16 + sum_alpha (s^T Q_alpha t) E_alpha/16.

These are the FLM twisted formulas restricted to the ground space: the normal-order trace correction is tr(A)/8, the norm-four exponential factor is z^-2/16 per antipodal representative (oscillator constant 1), and the adjoint formula is forced by the even metric. The unit I/4 acts as identity because 32/(4*8)=1. This is the same mathematical recipe as the rank-24 model, but the different twisted ground grade makes the odd representation fundamentally different.

### 5.2 Construct the axis from the frame Pauli subgroup

The 992 two-coordinate shell lines generate the image U of 4D_32 in Lambda/2Lambda. The quotient is of size 2^16 by the same parity/sum argument as SLS04; U is maximal totally singular. The frame norm-eight residue w=(8,0,...)/sqrt(8) is nonzero. The residue r of beta=(1,...,1)/sqrt(8) is singular and pairs 1 with w. Use hyperbolic coordinates (a,b) adapted so U is Z space, w=(0,1), r=(1,0), and let u=|0> be the common positive eigenvector for all Q in U.

In this adapted unsigned cocycle, exactly the 992 frame lines are in U (octad and odd shapes excluded by coordinate congruences), all Q on them fix u, and other Q have zero expectation. Let F=sum of these E lines. Then

    u^2 = (I+F)/16,
    f = u^2/8 = (I+F)/128,
    e± = f ± u/sqrt(8).

Use edge elements B_ij=E_(plus)+E_(minus) as in SLS04. B_ij^2=4(D_i+D_j); edges sharing exactly one endpoint multiply to twice the other edge. Therefore the diagonal coefficient of f² is (4+4(n-1))/128² and the edge coefficient is (8+4(n-2))/128²; both equal 1/128 for n=32. Thus f²=f. Also f u=(n+n(n-1))u/1024=u at n=32. The invariant form gives <f,f>=<f,1>=32/256=1/8. Consequently e±²=2e±, inner square 1/4, and e+e-=0. The **same square-and-split rule** as SLS04 works in another rank. By the standard real-positive VOA Ising criterion and Miyamoto theorem used in SLS04, e± are Ising vectors and the sign on their 1/16 module defines an automorphism.

## 6. Full exact spectrum and order-three mixing in rank 32

rank32.py computes HNF and the binary quadratic form of Lambda/2Lambda from the generated code (det integer HNF 2^48). It adapts a hyperbolic basis to U and w,r by linear binary elimination; no external Clifford or VOA group matrices. All 73440 shell labels distinct and singular. It constructs integer N=128 ad_e in the rescaled R_x=sqrt(2)|x> basis (R and E norms squared 2, off-diagonal A_ij weight 1). The axis 128e has coefficient 1 on I's diagonals and all F lines, coefficient 32 on R_0. N's character blocks are:

| type of character | count | E lines | N eigenvalue multiplicities (0,8,64,256) |
|---|---:|---:|---|
|zero (also 528 A)|1|992|(993,496,31,1)|
|odd w-pairing|32768|1|(1,1,0,0)|
|even octad|620|64|(36,28,1,0)|
|even code weight 12/20|13888|0|(0,1,0,0)|
|even code weight 16|18259|0|(1,0,0,0)|

Details establishing these block sizes and spectra:

- The binary character of a shell label on U is its shift x. The odd w-pairing occurs exactly on odd shell vectors. Two distinct antipodal odd ±1 vectors cannot differ by U modulo 2Lambda: coordinate differences mod4 would have to be all 0 or all 2, meaning equal or opposite. Thus exactly one E line for each of 32768 odd chars. For even chars, pairing on 4z (z∈D_n) with the octad shape depends only on support modulo all-one, so 64 signed lines for each of 620 distinct octad chars. More generally every even character arises from 2c, c∈C modulo all-one. Its frame sign sum is sum_(i≠j) (-1)^(c_i+c_j)=(n-2wt(c))²-n; the code verifies this by an exact Walsh transform on all 65536 characters. For odd chars each plus/minus pair cancels (difference w), so sign sum=0.

- In an odd char block, N has 4 in every entry of the 2x2 matrix on (E,R_x): diag E from I, diag R from trace 4 and frame sum zero; cross 4 from the single R_0 term in the axis. Its eigenvalues 0,8 give tau=-swap, where tau=I-2P_8 is the Miyamoto sign. In particular E_beta with adapted label (1,0) goes to -sqrt(2)|1>, a direct, exact outside-parity witness.

- In an octad char, the E block of N has diagonal 4 and off-diagonal 1 for sign patterns modulo antipodes differing at two places. The cocycle sign is + because the connecting frame root is supported at two positions of the octad and pairs evenly with it. The adjacency matrix is the folded even-sign cube on an octad, with spectrum 28,4,-4 of multiplicities 1,28,35 (character sum over pairs). Thus E block has eigenvalues 32,8,0. E-to-R entries 4, and R diagonal 32; coupling to the normalized uniform E sum has strength 32. The resulting uniform/R 2x2 block is [[32,32],[32,32]] with eigenvalues 0,64. The other 63 directions are untouched. Code computes all 620 65x65 blocks from actual shell labels and checks the polynomial, traces and projectors by exact integers.

- For even char without E, N diagonal on R is 4+frame sign sum/8=(n-2wt(c))²/8, giving 8 at wt12/20 and 0 at wt16.

- Zero char: pair plus/minus lines E_ij form differences E_diff and sums E_sum. On each (A_ij,E_diff) the N block is [[4,8],[2,4]] (A_ij=(Eij+Eji)/2) with eigenvalues 0,8; 496 such blocks. Remaining 32 diagonal A, 496 E_sum, R_0. Let M be the coordinate/edge incidence matrix of complete graph K32. M M^T=30I+J. The E_sum block is 2M^T M; coupling A→E_sum is 2 M^T and E_sum→A is 4 M. On ker M (464 dims) N=0; on each traceless A/vector M^T A pair, N=[[4,120],[2,60]] giving 0,64 (31 pairs). On uniform (I,sum E_sum,R0) the matrix is [[4,124,4],[4,124,4],[128,3968,128]], rank 1 with nonzero eigenvalue 256. This covers all 1521 zero-char directions exactly. Code checks these small rational/integer matrices.

Full spectrum of ad_e:

    0:     74340
    1/16:  64512
    1/2:     651
    2:         1
    total 139504

The polynomial N(N-8I)(N-64I)(N-256I)=0 holds in every block; tau=I-2 N(N-64I)(N-256I)/111104. Its trace is 10480. This is a rank-32 Ising spectrum, not a Monster 2A character.

### 6.1 Order three

As in SLS04, let z be + on A,E and - on R; q_w is the Pauli lift Z_1 acting by (-1)^(x&1) on the entire character block. tau swaps parity on odd chars and preserves it on even chars. Hence tau z tau=z q_w and tau commutes with q_w. Let r be the extraspecial lift X_1 of beta; it fixes A, acts on E_p by (-1)^(b_p&1), shifts R_x to R_(x xor 1), and satisfies r q_w r=z q_w. Thus sigma=tau r acts on the three nonidentity elements of <z,q_w> by a 3-cycle.

To establish exact order 3 on the full representation (rather than just the induced permutation), pair even character x with odd x xor 1. Their E_odd,R_odd,R_even lines are cyclically permuted (up to signs). The r sign on E_odd equals (-1)^(wt(c)/4), as its physical dot with beta is 4-wt(c)/4. The tau sign on R_even is negative exactly at wt12/20. The product of signs around the three-line cycle is +1 (two -swap factors cancel). All 32768 paired cycles checked. For the 620 octad E blocks, rank32.py forms the exact tau_E matrix, multiplies by the diagonal r signs, and verifies cube equal to identity after denominator reduction. On zero character, tau sends A_ij→-E_diff/2, E_diff→-2A_ij, and fixes E_sum. The line beta of all positive ±1 gives r E_sum=-E_diff, r E_diff=-E_sum, and r A_ij=A_ij. Thus sigma cycles A_ij,-E_diff/2,E_sum/2 (with indicated scales); cube is the identity. Diagonal A fixed. The code verifies this small matrix on each of 496 replicated triples. All remaining one-dimensional even-char directions were already handled in the cycles. In total **sigma³=I exactly** and sigma≠I because the action cycles the three involutions. This is the direct analogue of SLS04 mixing, without assuming a rank-32 character table or outside automorphism.

### 6.2 Status of the group

The extraspecial signed-shift action has order 2^(1+32) and acts compatibly on the algebra, by the same argument as SLS03. The rank-32 tau is an automorphism by the Ising/VOA theorem and lies outside its parity centralizer. We therefore have an actual explicit noncentral symmetry, not just a dimension or polynomial match. The group generated by the Klein four <z,q_w> and <r,tau> is V4:S3 ≅ S4 (r,tau both involutions, product exact order3, their action on V4 faithful). The larger group generated by the extraspecial and lifted lattice symmetries plus tau is not computed here. In particular we do not identify it with a known sporadic group, or claim that its full automorphism group is novel. Determining the rank-32 lattice isometry class and full automorphism group is a natural follow-up.

## 7. Scientific interpretation

Several observations sharpen the original emergence question:

1. Golay appears under two different short parity descriptors and symbol formats, verified by an explicit permutation; but delta masks also give many unexceptional or alternative outcomes. Merely finding a match is not an explanation.
2. A second branch reproduces a full rootless shell in rank 32, a smaller-dimensional grade-two algebra, and the **same** square-and-split symmetry rule. Thus these properties do not select the Monster uniquely. The rank selection differs at a fundamental oscillator level: n/16 + m/2 = 2, so n+8m=32. Rank 24 has m=1, rank 32 m=0; rank 40 cannot have any twisted ground contribution to grade two. For the one-oscillator formula of SLS04 extended formally to rank n, f²=(n+8)f/32 and f u=(n+8)²u/1024, while the ground formula here yields f²=n f/32, f u=n²u/1024. Idempotence selects the matching grade-two cases; this is a conditional structural explanation, not an independent rule forcing rank 24.
3. Equal weight enumerators and shell cardinalities conceal at least nine distinct geometric structures at rank 40. Isometry invariants, not target-like numbers, must be used as emergence tests.
4. The bottom-up comparison gives a counterexample to the idea that rank-24-style shell reproduction plus square-and-split automatically forces the Monster. A stronger selection principle should distinguish the 24 branch from 32 and from other rootless branches without inserting a known group into the definition.

Next priorities, guided by these results: classify the rank-32 code/lattice and symmetry groups from generated incidence and shell data; compare them with the p=31 cyclic codes; investigate which natural closure property distinguishes the rank-24 and rank-32 orbifold models; extend the descriptor grammar to collisions of arbitrary parity profiles and other small descriptive dynamical rules, with the exploration range and criteria fixed before enumeration. Continue retaining failures and non-Monster examples. The earlier 24-vector optimality and one-axis rigidity proofs remain intact in SLS05.

## 8. Reproduction and reference notes

From checkpoint06:
- g++ -std=c++20 -O3 delta_scan.cpp -o delta_scan; ./delta_scan (C++20).
- python delta.py (SymPy); proofs and independent scan checks.
- python golay_bridge.py (explicit coordinate isomorphism).
- python lattice_family.py (stdlib/SymPy via delta; prints all dependent invariants and verifies rank32 reproduction).
- python rank32.py (NumPy/SymPy; complete exact symmetry certificate).
- Raw logs and TSV are provided. No imported Golay masks, code tables, lattice matrices or group matrices in computations. Initial scan protocol is retained; results and proof/comparison steps developed afterward. Prior archives and reports preserved unchanged.

Research background (not computational input):
- Self-dual double circulant codes and Type-II dichotomy: *Algebraic Quasi Cyclic Codes*, https://link.springer.com/chapter/10.1007/978-3-319-51103-0_9 ; *Classification of extremal double-circulant self-dual codes of length up to 62*, https://www.sciencedirect.com/science/article/pii/S0012365X97002501 . Existing classifications must be checked before claiming novelty of any code.
- Unitary subgroups of group algebras in characteristic 2: https://umj.imath.kiev.ua/index.php/umj/article/view/1068 . This literature establishes the topic; exact cyclic count proof above is self-contained.
- H. Shimakura, *Automorphism groups of vertex operator algebras associated to binary codes and lattices*, https://www.mathsoc.jp/assets/file/sections/algebra/algsympo/algsymp08/shimakura.pdf , section 2.4/2.5 on even unimodular orbifolds.
- H. Shimakura, *The automorphism group of the Z2-orbifold of the Barnes-Wall lattice vertex operator algebra of central charge 32*, https://arxiv.org/abs/1310.6832 , especially section 1.4, lemma 1.7 (rank 24/32 twisted lowest grade 2 and generation of the VOA by grade two when lattice rootless and generated by norm 4). It establishes known rank-32 orbifold context but is NOT an identification of our generated lattice with Barnes-Wall.
- Previous SLS03/04 references for FLM twisted product and Miyamoto theorem; employed here for product preservation and VOA interpretation, not a table-based calculation or independent VOA construction.
