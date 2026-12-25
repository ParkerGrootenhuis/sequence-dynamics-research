# SLS05 — One-axis recognition of the full multiplication

17 December 2026. Continues SLS04. The main theoretical result goes considerably beyond the previous four-coefficient deformation calculation: the entire commutative, Frobenius multiplication on the existing 196884-dimensional metric space is forced, up to an explicit global shell-sign gauge, by a relatively small prescribed symmetry group, the unit, and a single primitive lattice-axis condition with two fusion inclusions. No known Griess product coefficients are assumed. The construction still presupposes the Golay-derived lattice, metric, Pauli representation, compatible symmetry group and local axis axioms. It is a recognition/rigidity result, not an independent proof of Monster existence or derivation of the constraints from ordinary look-and-say.

## 1. Inputs and recognition statement

Use the real metric space from SLS03, **without** initially specifying its multiplication:

    W = Sym(H) ⊕ R[antipodal minimal lines] ⊕ (H ⊗ S),
    H = R^24, S = R^4096.
    <A,B> = 2tr(AB), <E_v,E_w> = 2 δ_vw,
    <h⊗s,k⊗t> = (h.k)(s.t).

Use the lattice Lambda, minimal shell labels p_v in Lambda/2Lambda and hyperbolic signed shifts Q_p from SLS01/02. The residue labels of antipodal minimal lines are distinct, nonzero and singular. Q_p Q_q = epsilon(p,q) Q_(p+q), with epsilon(p,q)=(-1)^(b_p.a_q), and Q_p symmetric when p is singular.

Prescribe the linear actions from SLS03 for the extraspecial Q group and the compatible lifts of the lattice monomial group (code sign changes and code-coordinate automorphisms) and the derived sextet involution. These linear isometries are well-defined independently of a multiplication: the Clifford lift construction acts by conjugation on Q, carries E_v to the same sign times E_gv, transforms A by gAg^T, and acts on H⊗S by g⊗U. We do not assume all lattice isometries or the Monster are already algebra automorphisms.

**Hypotheses for an unknown real product † on W:**

1. † is commutative bilinear, with the displayed positive definite metric invariant, i.e. <x†y,z>=<x,y†z>. Unit is I/4.
2. All prescribed linear symmetries above are product automorphisms.
3. For **one** fixed two-coordinate minimal line alpha, the element e = alpha alpha^T/16 + E_alpha/4 is a primitive 2-idempotent: e†e=2e, ad_e has spectrum contained in {0,1/16,1/2,2}, and its 2-eigenspace is exactly R e. It satisfies the two fusion inclusions

       W_0 † W_(1/2) ⊆ W_(1/2),
       W_(1/2) † W_(1/2) ⊆ W_0 ⊕ W_2.

   We do not prescribe its eigenspace dimensions, all other fusion rules, or any multiplication coefficients.

**Conclusion.** There are exactly two products satisfying these hypotheses, isomorphic by the global sign map E_v→-E_v (A and H⊗S fixed). One is the SLS03 multiplication; the other is its transport through this sign map. After normalizing the sign of just one mixed coefficient, all seven SLS03 formulas are recovered including the cocycle signs. Existence is inherited from the previously identified FLM/Griess algebra and its Ising axes (not a new independent existence claim), while uniqueness is by the following algebraic argument.

## 2. Symmetry reductions

### 2.1 Transitivity and sign change on lattice axes

The sign changes indexed by C preserve Lambda. The coordinate group is the automorphism group of the generated Witt design, hence M24; use the standard theorem of its 5-transitivity and octad transitivity. (This is the only coordinate permutation group theorem needed in the proof.) On a pair of coordinates the projection of C is surjective; on an octad it is the even binary subspace (dual minimum 8). Thus the monomial group acts transitively on each of the three shell shapes: two-coordinate, signed octads, odd vectors (the latter are v_i(c)). The exact sextet transitions from SLS02 connect those three shape orbits. Consequently the prescribed lattice group is transitive on shell lines. The nondegenerate polar form also lets an extraspecial element reverse the sign on any nonzero E_v while fixing all A. Thus the single axis hypothesis transfers to **every** alpha and both signs e_alpha^±=P_alpha/16±E_alpha/4, with P_alpha=alpha alpha^T.

### 2.2 Weight spaces and commutants

The central extraspecial element z has + space A/E and - space H⊗S, so even-even and odd-odd products are even, and mixed products odd. On the even space, Sym(H) is the trivial Q representation and every E_v is a distinct nontrivial one-dimensional character of Q/Z(Q). In particular

    A†B lies in Sym(H); A†E_v is a scalar multiple of E_v;
    E_v†E_v lies in Sym(H);
    E_v†E_w lies in R E_(v+w) if that residue is a shell label, otherwise is zero (v≠w).

On S the matrices Q_p (p all binary vectors) are an orthogonal basis of End(S), each with its distinct conjugation character under Q. It follows that the general mixed actions have the form

    A†(h⊗s) = M(A)h ⊗ s,
    E_v†(h⊗s) = M_v h ⊗ Q_v s,

where M:Sym(H)→Sym(H) is linear and M_v is symmetric. The symmetry comes from Frobenius invariance and Q_v^T=Q_v. Their transformation under a compatible lift is M(gAg^T)=g M(A)g^T and M_(gv)=g M_v g^T: the shell signs cancel the Pauli signs. Likewise E_v†E_v transforms as g(E_v†E_v)g^T.

### 2.3 Stabilizer of a two-coordinate line

For alpha=(4,-4,0,...)/sqrt(8) on two coordinates i,j in the first sextet tetrad, consider the sign changes with equal signs on i,j. Their restrictions to every off-diagonal matrix coordinate except ij are nontrivial: if such a pair character were trivial on the kernel of the ij character, their quotient would be a nonzero word of weight 2 or 4 in C^perp=C, impossible. Thus a symmetric invariant matrix must be diagonal except at ij. Pointwise pair stabilizers and a permutation swapping i,j, furnished by 3-transitivity, make the other 22 diagonal entries equal and the two special diagonal entries equal. Consequently it is scalar on the orthogonal complement of span{h_i,h_j}, and has eigenvectors h_i-h_j and h_i+h_j.

The derived sextet involution preserves the line alpha and sends the orthogonal pair vector (4,4,0,...)/sqrt(8) into its perpendicular coordinate complement (other two positions of the first tetrad). This forces the remaining two eigenvalues equal. Hence every such symmetric invariant matrix is a linear combination of I and P_alpha. By shell transitivity this holds for E_v†E_v and M_v for every shell label, with constants independent of v.

The sign group also shows that the general equivariant M keeps the diagonal subspace and each individual off-diagonal coordinate line: distinct pair characters follow again from dual minimum 8. Coordinate permutations give its general form

    M(A) = a_0 diag(A) + b tr(A)I + a_1 offdiag(A).

The sextet mixes diagonal and off-diagonal components (a rank-one coordinate projector transforms to a four-coordinate supported projector with nonzero off-diagonals). Equivariance therefore forces a_0=a_1. Thus **without assuming the four-coefficient ansatz**, it follows necessarily that

    M(A)= a A + b tr(A)I,    M_v=c I+d P_v.

No classification of Conway representation tensor products is needed.

## 3. Recover all even matrix and shell products

### 3.1 Unit and axis equation determine E_v†E_v

By section 2, E_alpha†E_alpha = r I+s P_alpha. Invariance and the unit imply

    tr(E_alpha†E_alpha)/2 = <E_alpha,E_alpha> = 2,
    24r + 4s = 4.

The shell component of (P_alpha/16 ± E_alpha/4)^2=2(P_alpha/16 ± E_alpha/4) gives P_alpha†E_alpha=16E_alpha. Pairing with E_alpha yields tr(P_alpha(E_alpha†E_alpha))=16, hence 4r+16s=16. Unique solution r=0,s=1. Frobenius invariance now forces

    E_alpha†E_alpha=P_alpha,
    A†E_alpha=(alpha^T A alpha) E_alpha.

The other part of the axis equation consequently gives P_alpha†P_alpha=16P_alpha.

### 3.2 Symmetric matrix product from a six-dimensional invariant cubic

Compare the unknown matrix product with A∘B=2(AB+BA), which has the same unit, metric invariance, and P_alpha∘P_alpha=16P_alpha. Define the symmetric cubic difference

    F(A)=<A†A-A∘A,A>.

Write d_i=A_ii, o_ij=A_ij for i<j. Every monomial of degree 3 in these coordinates has a sign-parity pattern of weight at most 6. Invariance under code sign changes forces that pattern zero, because C^perp has minimum 8. Permutation 3-transitivity then restricts F to the span of exactly the following six orbit sums:

    C1 = sum_i d_i^3
    C2 = sum_(i≠j) d_i^2 d_j
    C3 = sum_(i<j<k) d_i d_j d_k
    C4 = sum_(i<j)(d_i+d_j)o_ij^2
    C5 = sum_(i<j; k not in {i,j}) d_k o_ij^2
    C6 = sum_(i<j<k) o_ij o_jk o_ki.

Justification of completeness: a sign-invariant monomial with zero off-diagonals is one of three diagonal multiplicity patterns. With two off-diagonal factors they must be the same edge, and the remaining diagonal token is incident or not. With three off-diagonals the parity-zero pattern is a triangle; one off-diagonal is impossible. Thus these six are independent and exhaustive.

Write F=sum c_i C_i. Since the difference product has zero product with I, dF(A)[I]=0 for every A. Equating its quadratic coefficients gives three constraints

    3c1+23c2=0,    4c2+22c3=0,    2c4+22c5=0.

Also the derivative of F at any P_alpha vanishes (P_alpha†P_alpha=P_alpha∘P_alpha). At a two-coordinate plus P_alpha, d_i=d_j=o_ij=2. Differentiation in o_ij yields 16c4=0. Differentiation in d_i yields 12c1+12c2+4c4=0. The unit equations give c1=c2=c3=c4=c5=0. At an all-positive octad P, o_ij=1/2 on the octad; differentiation in an internal o_ij gives (3/2)c6=0. Hence F=0. Polarization of the symmetric trilinear difference and nondegeneracy of the metric imply

    A†B = 2(AB+BA).

This derivation neither assumes orthogonal-group equivariance nor assumes matrix multiplication; the six-variable cubic restriction and two shell shapes force it.

### 3.3 Distinct shell products: magnitude

A shell label p_v+p_w is present for distinct v,w exactly when |alpha.beta|=2. The forward implication's proof is short: if gamma is a minimal representative of the sum residue, the four vectors (alpha±beta±gamma)/2 all belong to Lambda. Their squared norms sum to 12. If none were zero, minimum 4 would force sum at least 16. Thus gamma is a signed sum/difference of alpha,beta, and its minimum norm forces |alpha.beta|=2. The reverse implication is direct.

For dot ±2 write gamma for the third line. Frobenius invariance says E_alpha†E_beta=k E_gamma, E_alpha†E_gamma=k E_beta, E_beta†E_gamma=k E_alpha for a real k common to the triple. The lattice-axis operator on span{E_beta,E_gamma} has diagonal 1/4 and off-diagonal k/4. The two eigenvalues must belong to {0,1/16,1/2,2} and sum to 1/2, so they are 0 and 1/2. Therefore k=±1. For other pairs product is zero. The sign remains to be fixed below.

## 4. Mixed products forced without multiplicity assumptions

For fixed alpha, let lambda=±1 be the Q_alpha eigenvalue. In the odd sector the ad_e eigenvalues on directions perpendicular and parallel to alpha are

    x_lambda=(b+lambda c)/4,
    y_lambda=(a+b+lambda(c+4d))/4,

respectively. By primitive-axis hypothesis they lie in {0,1/16,1/2}; 2 is excluded because e is even. The unit yields a+24b=4. Summing the paired eigenvalues gives

    x_+ + x_- = b/2,
    y_+ + y_- = (a+b)/2 = 2 - 23(x_+ + x_-).

Since the latter belongs to [0,1], the former lies in [1/23,2/23]. The only sum of two members of {0,1/16,1/2} in that interval is 1/16. Thus the transverse eigenvalues are {0,1/16} and parallel eigenvalues {1/16,1/2}, forcing

    a=1, b=1/8, c=±1/8, c+4d=±7/8.

There are four candidates. Let lambda_* be the Pauli sign for which the parallel eigenvalue is 1/2, i.e. lambda_*(c+4d)=7/8. Choose a symmetric cross matrix A between alpha and a nonzero perpendicular direction, trace zero. It has even-axis eigenvalue 1/2 by the just-derived matrix product. For s in the lambda_* ground sector, A†(alpha⊗s)=(A alpha)⊗s is nonzero, perpendicular to alpha. Its eigenvalue must be 0 or 2 by the 1/2*1/2 fusion inclusion; primitivity excludes 2, hence (b+lambda_* c)/4=0. This forces lambda_*=-sign(c), and d=-2c. Setting eta=sign(c), the two candidates are

    A†(h⊗s) = (A+tr(A)I/8)h ⊗ s,
    E_alpha†(h⊗s) = eta (I-2 P_alpha)h ⊗ Q_alpha s /8,
    eta=±1.

## 5. Cocycle signs and adjoint rule

For alpha.beta=2 take gamma=alpha-beta. For the unknown coefficient k=±1 in the corresponding shell product, v=E_beta-k E_gamma has axis eigenvalue 0. In the lambda_*=-eta sector, alpha⊗s has eigenvalue 1/2. Since the Q_alpha and Q_beta commute and Q_gamma=epsilon(alpha,beta) Q_alpha Q_beta, the product v†(alpha⊗s) has H component

    c(1-L)alpha + 2d(beta-L gamma),   L=k epsilon(alpha,beta) lambda_*,

tensored with Q_beta s (still in the lambda_* sector). For L=+1 this is a nonzero **perpendicular** vector 2d(beta-gamma), of axis eigenvalue 0; here the eigenvalue refers to the odd transverse sector at lambda_* by the preceding fusion constraint. That contradicts the other required fusion rule 0*1/2 in 1/2. Thus L=-1 and

    k=eta epsilon(alpha,beta).

The dot negative case is reduced to the positive case by changing representative sign, which does not change residues/cocycle. This fixes every distinct shell coefficient without assuming transitivity of pairs of Leech vectors, their number of neighbors, or a character table.

Finally z-parity makes odd†odd even. Frobenius invariance uniquely determines this product by adjointness to the already derived mixed action. The recovered formulas are precisely SLS03, with eta=+1, or the transport by E_v→-E_v with eta=-1. The sign map preserves the metric, unit and prescribed linear symmetry and exchanges e_alpha^±. Thus it is a true gauge, not a new deformation family. One sign normalization removes it. This completes the recognition proof.

**Consequences.** No prior assumption of the seven multiplication formulas, a four-parameter deformation family, dimension multiplicities, or complete fusion table was made. The earlier four-parameter ansatz has become a theorem of the prescribed symmetry. The sole local spectral/fusion demand propagates across the lattice shell by symmetry. The rigidity proof makes the remaining independently motivated dynamics problem sharper: explain why the specific metric/linear representation and just these primitive-axis conditions arise naturally, rather than tune a multiplication to them.

## 6. Exact checks

rigidity.py regenerates Golay and the shell, verifies all 276 distinct coordinate-pair characters and stabilizer off-diagonal conditions, constructs the sextet's reference-line stabilizing action and diagonal/off-diagonal mixing, checks the sextet shape transitions on all 196560 shell vectors, solves the line-square system, verifies rank six of the cubic constraint matrix, and enumerates the four primitive spectral candidates reduced by fusion to the two sign gauges. This is a small exact calculation supporting the general algebraic proof above; it is not a numerical search for candidate Griess structure constants or a replacement for the representation argument.

## References for imported facts (not code inputs)

- P. J. Cameron, *The large Mathieu groups*, Theorem 9.5, https://webspace.maths.qmul.ac.uk/p.j.cameron/pps/pps9.pdf : 5-transitivity and octad transitivity of the Golay/Witt automorphism group.
- See SLS03/04 for established FLM/Griess and Miyamoto identification, existence, fusion and automorphism arguments. The present recognition proof concerns uniqueness conditional on the stated axioms; it does not require a known Monster character table, its exact group order, or the multiplication table as numerical inputs.

## 7. Exact minimum norm-selected difference seed: 24

This resolves SLS04's other open problem. Let

    F_(n+1)= F_n ∪ {u-v : u,v∈F_n, ||u-v||_integer^2=32}.

The generated shell has full real rank 24. Every difference remains in the real span of the starting vectors. Thus at least 24 starting vectors are necessary. SLS05 constructs **exactly 24 minimal lattice vectors** whose difference closure contains the entire 196560-vector shell. Hence the minimum is **exactly 24**, not merely a conjectured upper bound.

### 7.1 Explicit seed

Use v_i(c) from the earlier checkpoints: one -3 entry at zero-based distinguished index i, other entries 1, then sign-flip by c. The twelve independent octads are selected by greedy binary independence from the sorted 23 cyclic octad generators; all code and lattice data still come from SLS01's parity enumeration. The following lists specify the seed completely:

    v_i(0), i = [19,5,13,11,23,7,21,0,16,6,4,9]

    b                         distinguished i for v_i(b)
    0x805e09                  20
    0x80bc12                   6
    0x817824                  17
    0x82402f                   1
    0x82f048                  20
    0x84805e                   9
    0x85e090                   5
    0x8900bc                   7
    0x8bc120                  21
    0x900bc1                   9
    0xa01782                  20
    0xc02f04                   0

All 24 are of the odd minimal shape. In particular the seed contains no entire 24-coordinate family, no even shell vectors, and no separately seeded plus root. The integer row determinant is exactly 68719476736=2^36, also the lattice index in Z^24 from SLS02, so this minimal seed is an actual integral lattice basis (not just real-linearly independent).

Candidate discovery was deterministic conditional on a fixed RNG seed: trial 20 of random distinguished positions, with a floating-point determinant used **only** as search proposal filter and exact SymPy determinant confirmation. The initial trial 0 had determinant four times the lattice index; despite generating thousands of shell points, it could not reach the entire shell because its integer span was too small. This shows why large partial growth alone is not a valid certificate.

### 7.2 Short witness, not exhaustive all-pairs closure

The archived seed24_certificate.json gives a compact constructive proof. It lists the 24 initial vectors, 355 successive **ordered difference operations** (pairs of earlier indices), and 37 target indices. Every difference has integer norm squared 32. The target is exactly a known sufficient SLS04 seed: all 24 v_i(0), one v_j(b) for each of the 12 independent octads with j outside b, and one v_k(b0) with k inside b0. The target is derived by depth 20 or earlier using these witnesses. The SLS04 proof then generates the entire shell by at most 22 additional rounds, giving a certified upper bound of 42 rounds for this compact certificate.

The stand-alone verifier verify_seed24_certificate.py uses only Python's standard library and the selected cyclic seed enumeration; it checks the 24 distinct seed vectors against the lattice congruences, computes the integral determinant independently via fraction-free Bareiss elimination, checks every ordered difference, checks membership and norm, checks actual target indices and the spanning octad conditions, and computes the exact depth bound of these witness paths. The JSON and its successful verification log are included. No high-cost discovery run is needed to verify the theorem.

Two discovery variants both succeeded:
- seed24.py used incremental new-versus-old dot products and direct targeted pair retrieval (non-exhaustive wave expansion). Its successful run certified 101542 distinct shell points; the pruned witness had 447 operations and target depth 11 (full-shell bound 33). The discovery log is retained; that longer, shallower certificate is reproducible with the script, but not the default saved certificate.
- seed24_targeted.py added a two-step reverse search t=(u-w)-v to construct missing targets from already certified points, checked intermediate shell membership and actual parent differences, reached 71758 distinct shell points, and pruned to the retained 355-operation certificate (depth 20; full-shell bound 42). The algorithms never take linear combinations other than permitted ordered differences. Parent pruning removes irrelevant derivations without changing any valid step.

The reported "round" progress counters of the search programs count partial expansion waves, NOT exact simultaneous rewrite generations. Only recursive parent path depths supply certified upper bounds. We have neither found nor claimed the least possible generation depth, nor that the 24 seed is unique or selected by a purely unstructured descriptive dynamics.

### 7.3 Why this matters

The original 98304 odd-vector starting population from SLS02 has descended to 48, then 37, now exactly the rank lower bound of 24. The existence proof is stronger than showing that a minimal-vector lattice basis spans the lattice: a lattice basis may fail the norm-selected reproduction rule, whereas the 355-operation witness explicitly enters a fully certified reproducing family. The resulting closure enhances the seed's visible structure into the full Leech shell.

## 8. What remains

The next independent-dynamics problem is now quite focused. The shell reproduction can use a rank-optimal seed, and the entire product follows from a small local recognition condition once the metric and symmetry representation are fixed. Neither result yet supplies an unstructured or ordinary run-length look-and-say rule yielding that metric or representation.

Possible next steps:
1. Replace the chosen cyclic parity seed and determinant-filtered 24-seed search by a more natural iteration, or characterize all 24-element Leech reproduction bases (up to symmetry). Investigate minimal closure depth.
2. Derive the axis spectrum/fusion conditions from a more general descriptive consistency principle, rather than impose the target Ising eigenvalues explicitly. Classify other allowable spectra and resulting algebras; varying the rank, Pauli grid size and local fusion constraints is now a controlled research direction.
3. Establish finite practical generators for the prescribed lattice group and full Monster action, rather than only the centralizer-plus-mixing generating family of SLS04. An independent coordinate group proof could certify enough permutations to remove the appeal to the standard M24 5-transitivity theorem in section 2.
4. Verify full product preservation of the SLS04 mixing operator solely via the arithmetic presentation and symmetry reductions, without relying on Miyamoto/FLM. The recognition theorem may assist, but it does not already establish this stronger result.

## 9. Reproduction

Read this document, then run from checkpoint05:

    python verify_seed24_certificate.py   # stdlib only; short independent witness
    python rigidity.py                   # numpy-free, SymPy and stdlib
    python seed24_targeted.py            # optional slower discovery rerun; NumPy/SymPy

seed24_targeted.py regenerates seed24_certificate.json. seed24.py is an alternative slower search (write to a different filename to preserve the smaller witness). Earlier checkpoint scripts are copied as required; previous archives and checkpoint files are preserved byte-for-byte in the cumulative handoff. Logs document successful calculations. No other sequence project was modified.
