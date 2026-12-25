# SLS12 — Local cubic reciprocity forces global Monster symmetry

17 December 2026. The key advance is a local-to-global theorem: the entire unknown commutative metric Frobenius product on the Leech-derived space is a six-parameter affine family before exchange is imposed. A fixed nine-dimensional local patch (two physical coordinates, no octads and no even spin labels) with three elementary paired descriptions requires only five independent scalar cubic comparisons to force the one-dimensional Griess/spin-factor family. No GLOBAL exchange or even existence of a parity-changing automorphism is now an input. A version with 18 local dimensions and unknown signs derives all signs up to harmless gauge: exactly four of 512 signed choices admit a nonscalar shell square. The resulting global exchange and Monster follow from previous reconstruction and established identification, not from a new order calculation. An independent theoretical weakening of SLS11 also removes explicit coordinate fixation, involutivity, and the specified parity destination, if one chooses to formulate the criterion using an unknown symmetry normalizing a 13-bit sign group instead.

Scope: the fixed Leech metric geometry, representation, compatible centralizer, unit, and the local description-pairing principle remain supplied. The local test is not yet shown to follow from the original missing-XOR algorithm. The finite equations are conditional exact recognition, not a proof of absolute minimality or an independently discovered Monster. The Conway pair-transitivity result and Griess/FLM identification remain imported. This checkpoint replaces a global existence hypothesis with finitely many scalar equalities that can be tested on an unknown product; it does not merely restrict a known global automorphism after assuming it exists.

## 1. Exact six-parameter centralizer-invariant family

Notation as in SLS10–11: A=Sym(R^24), E one token per antipodal minimal shell line p with integer representative v and P_v=vv^T/8, R=R^24 tensor the real signed-shift representation with basis R_i,x=sqrt(2)e_i tensor |x>. Metric on A is 2tr(AB), E and R norms squared 2, offdiagonal A_ij=(e_i e_j^T+e_j e_i^T)/2 norm squared 1. D_i=A_ii, unit u=I/4, norm squared 3. Write the Frobenius symmetric cubic C(X,Y,Z)=<m(X,Y),Z>.

Assume only commutative bilinear m, Frobenius metric, unit, compatible lattice/Clifford/extraspecial symmetries from SLS05. Let m0 be the universal metric spin-factor product with same unit. Its cubic, with alpha_X=<X,u>/3, is
  C0(X,Y,Z)=alpha_X<Y,Z>+alpha_Y<X,Z>+alpha_Z<X,Y>-6alpha_X alpha_Y alpha_Z.
Prior SLS05 representation lemmas and SLS11 pair-orbit argument give all components except the matrix-matrix cubic:
  E_v^2 = rI+sP_v, r=(1-s)/6,
  A E_v=(r tr(A)+s alpha_v^T A alpha_v) E_v, alpha_v=v/sqrt8,
  A R=(a A+b tr(A)I)R, b=(4-a)/24,
  E_v R=(cI+d P_v) tensor Q_v applied to R,
  E_p E_q=k epsilon(p,q) E_(p+q) for distinct lines at |alpha_p.alpha_q|=2, zero otherwise.
The coefficient k is global because all ordered neighbor pairs form one orbit of Co0 on lines, using the established rank-four Co1 action (ATLAS) and SLS03's matching geometric suborbit counts. The signed cocycle epsilon=(-1)^(b_p.a_q) has exactly the compatible lift covariance, independently of a multiplication. R R is determined by Frobenius. All triples with an odd number of R vanish by central parity. The remaining parameter is the A-A product.

### 1.1 New matrix cubic reduction

By code sign group invariance (dual minimum 8) and coordinate 3-transitivity, the matrix cubic is in the six-dimensional span of the SLS05 orbit sums:
  C1=sum d_i^3
  C2=sum_(i!=j) d_i^2 d_j
  C3=sum_(i<j<k) d_i d_j d_k
  C4=sum_(i<j)(d_i+d_j)o_ij^2
  C5=sum_(i<j;k not i,j)d_k o_ij^2
  C6=sum_(i<j<k)o_ij o_jk o_ki,
where d_i are diagonal entries and o_ij physical offdiagonal entries. The sextet conjugation acts by 4x4 Hadamard-like blocks with entries +/-1/2. Let H=twice its matrix. Invariance at a single coordinate projector D0, a sum D0+D1 within a tetrad, and D0+D4 in different tetrads gives these exact rows from C(H A H^T)-64C(A):
  [-60,12,4,12,12,4]
  [-96,-32,32,32,32,0]
  [-120,-72,56,24,72,8]
of rank 3. The ordinary trace cubics (tr A)^3, tr A tr A^2, tr A^3 are orthogonally invariant and span a 3-dimensional subspace in the kernel; hence they exhaust it (no Conway tensor decomposition assumed). The directional derivative of a difference cubic in the unit direction must vanish. Its three coefficient conditions are 3c1+23c2=0, 4c2+22c3=0, 2c4+22c5=0. Joint rank is 5, leaving precisely one parameter. These rows and ranks are reproduced in cubic_rank.py in both original and generated coordinates.

Consequently A A is uniquely of the form m0_A+t(mJ_A-m0_A), where mJ_A(A,B)=2(AB+BA) is the usual normalized matrix Jordan product. This is derived by invariant cubic dimension, not assumed; these two products have the required unit and are distinct.

### 1.2 Completeness (not just necessary coefficient restrictions)

The parameters (s,a,c,d,k,t) are independent real variables. Each displayed component has compatible covariance under the centralizer. Define the whole cubic by them, symmetrize using Frobenius, and obtain a bilinear product by the nondegenerate metric. The matrix cubic by construction is invariant, the shell square/mixed forms are equivariant rank-one projectors, the cocycle triple is equivariant by Pauli multiplication, and the parity/character zero terms are equivariant. Unit on every sector follows from r,b constraints and unit matrix cubic. Thus every parameter vector gives a valid product under the GIVEN centralizer hypotheses. Conversely the representation lemmas exhaust the possible tensor types, so this is exactly an affine six-dimensional family, not a fit of six coefficients to known samples. The origin is m0; the familiar Griess point, to be recovered rather than inserted into the solve, is (1,1,1/8,-1/4,1,1).

## 2. The local nine-dimensional reciprocity condition

Pick just two physical coordinates i=0,j=1 and the common reference odd character x=1. The two odd shell lines p_i,p_j have integer representatives all +1 except -3 in the distinguished coordinate. Write F-=E_(frame minus on i,j), F+=E_(frame plus on i,j); write U_i=E_(p_i), V_i=R_(i,1) and similarly for j. Define
  X=A_ij, Y=(F- - F+)/2, B=(F-+F+)/2.
These three are orthogonal unit vectors. The two pairs (U_i,V_i), (U_j,V_j) have norm squared 2 each. The nine-dimensional patch consists of D_i,D_j,X,Y,B,U_i,V_i,U_j,V_j.

Define a local metric isometry L by just swapping the pairs X/Y and U_i/V_i and U_j/V_j, fixing D_i,D_j,B. In the F basis L(F-)=X+B and L(F+)=-X+B. No global map is defined and no assertion that this local subspace is a subalgebra is needed! Require the scalar cubic restricted to this local patch to be invariant under L, i.e. C(u,v,w)=C(Lu,Lv,Lw) for local arguments alone. Equivalently, the projection of the unknown multiplication onto the patch respects this reciprocal description. This is one simple local rule with no prescribed Monster eigenvalues, matrix coefficients, global symmetry or global mixing operator.

This choice of orientation and same-sign swaps is the simplest fixed convention; section 4 tests all orientations independently rather than concealing a fine-tuned convention. L is defined from elementary norm matching (X vs antisymmetric frame combination, odd vector vs spin coordinate). We do not yet establish that the original binary recursion implies that these particular pairings must be imposed.

## 3. Five scalar conditions solve the global family exactly

The following residuals C(original)-C(L original) are computed from the general unknown cubic, not from mG. Use s,a,c,d,k,t as unknowns:

  Probe                                      Residual
  (D_i,U_j,U_j)                              (a-s)/12
  (X,U_i,U_i)                                -3s/4-2c-4d
  (X,V_i,V_j)                                a-k
  (F-,U_i,U_j)                               2k-a+4d
  (X,X,D_i)                                  11(t-s)/6

For clarity, the first compares nonincident diagonal profiles, the second signed offdiagonal squares, the third cross-description interactions, the fourth closed frame triangle, the fifth matrix/frame square.

Derivations:
1. C(D_i,U_j,U_j)=2(r+s/8), C(D_i,V_j,V_j)=2b.
2. C(X,U_i,U_i)=s v_iv_j/4=-3s/4, C(Y,V_i,V_i)=2(c+2d), since frame minus/plus phases at x=1 are opposite.
3. C(X,V_i,V_j)=a, C(Y,U_i,U_j)=k. The odd reference pair differs by the frame minus line; its label cocycle is positive there.
4. C(F-,U_i,U_j)=2k, C(X+B,V_i,V_j)=a-4d, since frame difference P_- - P_+=-8X and their spin phases are opposite.
5. C(X,X,D_i)=1/6+11t/6 (spin factor value 1/6, Jordan value 2); C(Y,Y,D_i)=r+2s=1/6+11s/6, by the two shell squares and F-F+ product zero (orthogonal shell lines, no third minimal label).

Their coefficient matrix has rank five. Solve sequentially:
  a=s, k=a=s, d=-s/4, c=s/8, t=s.
So the entire global product must equal
  m_s = s m_G + (1-s)m_0.
There is no assumption of an actual frame-exchanging global automorphism. Conversely every m_s satisfies the local condition, as the local isometry is the restriction of the previously constructed exchange multiplied by w if needed to use positive swap signs, and m0 is invariant under any unit-fixing isometry of the full space. We also verify directly all 165 symmetric cubic contractions in the nine-dimensional patch, and all 1140 in an 18-dimensional patch. The full local cubic has rank exactly five; these five equations are an independent basis for it.

For s!=0 the group of orthogonal algebra automorphisms is the Monster by SLS10's established identification: m0 is unit/metric-defined, so automorphisms of m_s preserve m_G and conversely. For s=0 the result is the continuous metric spin factor; a nonscalar shell square precisely excludes it. Griess exists by the earlier known realization, but the global frame exchange is CONCLUDED from the local rule: it can be reconstructed using the independently recovered coefficients and SLS11 reciprocity equations. This is a local-to-global emergence theorem conditional on the geometry and centralizer, not mere global exchange invariance restated. It reduces the rulebase in the sense of replacing a global automorphism existence assumption by a finite explicitly tractable local condition.

### 3.1 Negative controls and restricted minimality

One coordinate alone yields a 3-dimensional patch and only rank 1 (10 cubic contractions); two yield dimension 9, rank 5; three yield dimension 18, rank 5. Dropping any one of the selected five probes yields rank 4 and an extra deformation at s=1. Exact example vectors (s,a,c,d,k,t):
  omit 1: (1,9/8,3/16,-9/32,9/8,1)
  omit 2: (1,1,1/4,-1/4,1,1)
  omit 3: (1,1,1/4,-5/16,9/8,1)
  omit 4: (1,1,-1/8,-1/8,1,1)
  omit 5: (1,1,1/8,-1/4,1,9/8).
Each is a valid centralizer-invariant metric unital product, satisfies the other four checks, and violates the omitted one; none equals the Griess/spin-factor line or its global shell-sign gauge. Thus this set of scalar linear tests is irredundant, and five independent linear constraints are necessary within this exact six-parameter family for a one-dimensional solution. Not a global minimality proof over nonlinear tests, alternative models or arbitrary rules. These examples prove the geometry and centralizer alone do not force the desired product; a new principle really is needed.

## 4. Sign conventions can themselves emerge from a local triangle

Instead of prescribing the orientation signs, allow all signed involutive swaps: X<->sigma Y, U_i<->epsilon_i V_i, U_j<->epsilon_j V_j, B->beta B, with each sign + or -. Fix the two diagonal probes. Exhaust all 16 possibilities, calculate the full local cubic residual rank from the six-parameter family, and require s!=0.

Eight survive (beta=+), with solution directions
  a=t=s, c=sigma*s/8, d=-sigma*s/4, k=sigma*epsilon_i*epsilon_j*s.
Half of these have relative E/R signs differing and the wrong relation between k and c; the 9-dimensional test alone without an orientation convention permits those alternatives. Thus no honest claim that every unsigned two-coordinate reciprocity relation forces the Monster.

Now take any three coordinates; there are three independent epsilon_i signs and independent sigma_ij,beta_ij on each of three pairs. Total 2^9=512 choices. For the three local pair restrictions to describe one global product, sigma must agree across all pairs (since c,d are shared), beta=+ on every pair, and epsilon_i epsilon_j must agree across all three pairs (since k is shared). Their product around the triangle is +1, so each pairwise product is +1, all epsilon_i equal, and k=sigma*s. Exactly four choices remain: two choices of common sigma and two choices of common epsilon. All give m_s or its conjugate by global E sign. Common epsilon is a frame character gauge. All four satisfy the ENTIRE 18-dimensional restricted cubic, tested exactly on 1140 contractions. No other sign choice can pass its pair restrictions. Thus an 18-dimensional locally reciprocal patch forces the global exchange even without fixing its orientations; a nine-dimensional patch suffices with the equal-sign convention. This is stronger evidence that the coefficients are not numerical choices smuggled into the local rule.

local_reciprocity.py evaluates all cubic contractions in each patch via exact rational arithmetic using the general UNKNOWN product. It solves rank and nullspace, performs the five omission controls and all 16/512 sign possibilities (the 512 test first exhausts the three pair restrictions and then checks full cubic for the four survivors). The three pairs have identical equations in their own natural ordering because their physical reference templates, frame phases and signed cocycle are identical. Only at the end of the audit does it call the prior product to compare all 165 two-coordinate contractions. Both cyclic and raw greedy-coordinate runs pass. The original parameters are not entered as a target until the independent rank/nullspace solution is checked.

## 5. Alternative global weakening: even the parity destination emerges

The local theorem above is the main result and does not require this alternative. We also establish that if one wants an exchange-existence axiom, it need only require an orthogonal automorphism normalizing the 13-dimensional binary sign group K=<F,z> and moving z, not pointwise fixing F, not fixing any projector, not involutivity, and not specifying z w as destination.

Characters of K are labeled (x,s_z), x in F2^12, s_z=0 on A/E and 1 on R. The actual dimensions from geometry are:
  852: zero character
  64: 759 nonzero octad characters (even x, s_z=0)
  0: 1288 remaining nonzero even x, s_z=0
  24: 6144 other characters (three equal affine families).
The 759 multiplicity-64 characters span the 11-dimensional space U={(x,0):x even}, since octads span the code modulo complement. Thus any K-normalizing isometry preserves U, and permutes the three nonzero classes of K^*/U. They are E_odd, R_even, R_odd. The element z in K annihilates U; its kernel is the E_odd class among the three. Moving z requires moving that class. The Pauli shift X_1 fixes E_odd and exchanges the two R classes while normalizing K. By composing on left/right with X_1 we can arrange that an unknown J exchanges E_odd/R_odd and fixes R_even at quotient level. No involution requirement.

### 5.1 Fourier of trace sums intrinsically reconstructs pair incidence

Normalize s=1 by subtracting universal m0 and rescaling, possible for nonscalar shell square. For odd x, the sum of 24 orthogonal norm-squared-2 shell basis squares is
  S_E(x)=sum_i P_(p_i(x)) = 2I+2 ss^T = 4I+4 sum_(i<j) sigma_ij(x) A_ij,
where s_i=(-1)^(c(x+1)_i), sigma_ij=s_i s_j. We temporarily use s_i as sign, distinct from product scalar. The trace sum of the 24 spin squares is
  S_R(x)=4I+ell sum_(i<j) sigma_ij(x)(F^-_ij-F^+_ij),
where ell=24c+4d, by unit and general mixed forms. These sums are basis-independent within each fixed-norm orthogonal basis class. J maps S_E(x) to S_R(pi(x)) where pi denotes the induced affine bijection of the odd coset with linear part L0 on U. ell cannot be zero because otherwise invertibility of J would contradict varying S_E. Fourier on the even-character translation group shows that L0 must preserve the set of 276 pair characters: they are all distinct nonzero, and each coefficient is nonzero, so the two supports match. Their pairwise-addition incidence reconstructs the coordinate graph, since the sum of two distinct pair characters is itself a pair character iff the coordinate pairs intersect (dual minimum 8). Maximal pairwise-intersecting edge families of size 23 are exactly the stars (a pairwise-intersecting family without a common vertex contains at most a triangle). Therefore L0 induces a permutation of the 24 coordinates. Preservation of all pair-character values says exactly that it preserves the Golay code modulo complement, hence the code itself. Compatible coordinate permutations realize these same actions on U and normalize K, as their residue isometries preserve the frame singular subspace. Use one to cancel L0; reset the quotient action with X_1 if needed.

The remaining induced action has L0=1 and two translations of coset representatives e=(1,0), r=(0,1) by elements of U in addition to the swap e<->e+r. All code sign changes are in the compatible centralizer and normalize K. They act trivially on U, on E_odd translate by their codeword modulo complement, attaining every U translation. Pauli X_a acts on E characters identically and translates R characters by a; by adjusting a it cancels any translation and quotient switch of the R representative accompanying the sign change. Thus centralizer actions realize independent translations of e and r by any U elements. Compose them on the right to cancel the remaining translations. We are left with J:(x,s_z)->(x,s_z+(x&1)). This is precisely pointwise centralization of F and J z J^-1=z w, with w forced (no need to name it in the hypothesis). We have NOT assumed J^2=1 or that it fixes D_i.

### 5.2 Force coordinate projectors and involution-free recognition

For the normalized J now preserving each x, the Fourier coefficient formula gives immediately
  J A_ij=(ell/4)(F^-_ij-F^+_ij).
Norm gives ell=2 eta, eta=+/-1. Since J^-1 also has the same coarse properties, the same formula holds for J^-1; hence J exchanges these two equal-norm directions, despite no involution assumed.

Compare the multiplication spectrum of A_ij on E_x for odd x with J A_ij on R_x, x odd. On E_x eigenvalues sigma/8 (22 times) and -3sigma/8 (two distinguished coordinates i,j). On R_x, the latter operator is eta sigma (c I+2d(D_i+D_j)). Equality forces c=eta/8,d=-eta/4. No three Gram equations or fixed projector required. Joint eigenvalues for all pairs separate every distinguished coordinate, so J U_i(x)=+/- R_i,x individually. The same applies to J^-1.

Averaging the individual square equality over odd x gives
  J(D_i+I/8)=a D_i+bI.
The frame terms average to zero, and unit is fixed. Orthogonality implies a=+/-1 on traceless diagonals, b=(4-a)/24. Negative a is impossible: in the residual span of B_ij=F^-+F^+ in the zero-positive character space, D_i acts with eigenvalues 0 or 2. J preserves this span (it already preserves the diagonal span and swaps offdiagonal/frame difference). If a=-1 then J D_i=-D_i+I/12, whose multiplication eigenvalues there would be 1/3 or -5/3, disjoint from 0 or 2. Thus a=1,b=1/8 and J fixes each D_j automatically.

Take eta=+ by global E-sign convention. The common eigenspaces of D_i on the residual B's identify each coordinate pair, so J B_ij=+/- B_ij. Comparing the difference of the F squares exactly as in SLS11 section 4 forces the sign +. The triangle closure at common x=1, as in SLS11 section 5, applies to J's forward signed swaps without involutivity: k epsilon_j=epsilon_i, so k=1 from three coordinates. All mixed/shell coefficients now equal Griess. J agrees with the SLS10 exchange on the matrix and frame subspace. Therefore the local matrix square comparison (section 3 probe 5) holds and forces t=1. This proves product rigidity under the much weaker normalizer criterion. No classification of whole normalizer or external Monster 2-local theorem used. Indeed, the converse comes from SLS10 exchange: for nonzero s the known Monster algebra has such a normalizing symmetry. J itself need not be involutory (z times the standard involution squares to w). Consequently this criterion and the sign-free local 18-dimensional reciprocity condition are equivalent as recognition tests within the given anisotropic family, not a proof that either condition automatically holds from the geometry.

character_traces.py checks all 8192 K-character multiplicities, span rank 11 of octad labels, all 37,950 coordinate-pair incidences, every odd trace-square identity (2048 in each coordinate convention), and the 2048 code-mask translations. The normalizer reduction is a mathematical argument from those identities, not an implementation searching all linear automorphisms of K. The local proof of sections 1–4 is separate and does not assume ANY normalizer element.

## 6. What remains and next research

For years of conventional mathematics, the Griess algebra can be described by explicit formulas. Our focused question is whether the known enormous structure follows from local *description* principles. The new result demonstrates we can specify a normalized local relationship of just two coordinates, or three if orientations are not given, instead of a global triality map. Still to derive: why such local pairs (matrix contrast, two frame line descriptions, odd-shell and spin description) must be generated by the same recursive description engine, and why their reciprocal interactions are enforced. The unknown product now has a fully explicit six-parameter family, furnishing controlled non-Monster alternatives. This makes further attempts to derive a natural criterion testable rather than rhetorical. A promising next direction is to derive the very nine-dimensional patch and local reciprocity from formal description composition/orthogonal decomposition rules, rather than assign a pairing. Also compare companion geometries where the same local rule fails, which would be genuine evidence of selectivity of the principle. We have not reduced the overall rank, state-space construction, or centralizer choices to ordinary look-and-say.

## Reproduction and sources

From handoff root:
  python checkpoint12/cubic_rank.py
  python checkpoint12/cubic_rank.py --greedy
  python checkpoint12/local_reciprocity.py
  python checkpoint12/local_reciprocity.py --greedy
  python checkpoint12/character_traces.py
  python checkpoint12/character_traces.py --greedy
All arithmetic is exact (integer arrays, rational fractions and symbolic rank). Both coordinate conventions including the earlier length-free greedy generator are checked. No new external group matrices or character tables. For the imported line pair transitivity, ATLAS Co1 on 98280 points https://brauer.maths.qmul.ac.uk/Atlas/v3/permrep/Co1G1-p98280B0 (rank 4, geometric suborbit sizes matched in earlier checkpoint). For context on known Monster triality in standard construction, J. Müller workshop notes https://www.icts.res.in/sites/default/files/1285058565MuellerWshopGAC.pdf ; this is not being presented as a first discovery of Monster triality. SLS05 and SLS10/11 contain established compatible-lift, Griess/FLM and Monster identification references. The finite local rigidity and control experiments are this project's contribution, with no claim of priority in the literature.
