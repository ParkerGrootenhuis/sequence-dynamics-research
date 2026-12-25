# SLS04 — Mixed Ising axes, explicit order-three mixing, restricted rigidity

**Continuation (17 December 2026).** This checkpoint resolves the concrete mixing-generator target of SLS02/03: from the generated lattice and the SLS03 product we construct a norm-quarter axis with nonzero twisted component, compute its exact Miyamoto involution across all 196884 dimensions, and construct a transformation of order three which cycles a distinguished Klein four group and mixes the two orbifold sectors. Together with the full compatible centralizer, this generates the Monster, using the established Griess/FLM identification and maximality theorem. No existing Monster matrices, axis database, or character table is used in the computation. There is also a restrictive coefficient-rigidity theorem and a 37-vector seed for the Leech shell.

**Scope:** this is a constructive reconstruction in the project's coordinates, not a new proof of Monster existence, a claimed novel group, an independent proof of moonshine, or a spontaneous emergence from conventional decimal look-and-say. The product remains the SLS03 deliberately chosen FLM product. The group-generation conclusion invokes existing theorems. The fresh work is the explicit axis construction, exact block verification, order-three transformation, restricted rigidity, and seed reduction in this handoff.

## 1. Frame subgroup from the derived shell

Keep the SLS03 notation: physical coordinates are integer coordinates divided by sqrt(8); A is a symmetric 24x24 matrix; E_alpha is a shell line with alpha and -alpha identified; the twisted part is H tensor S with real orthonormal ground-state basis |x>, x in F2^12. The signed shifts Q_(a,b)=X_a Z_b satisfy Q_v Q_w=epsilon(v,w)Q_(v+w), where epsilon(v,w)=(-1)^(b_v.a_w). The form on A is 2tr(AB), and on E_alpha is 2 (norm squared). The unit is I/4.

Take F to be the 552 antipodal shell lines of integer shape (±4,±4,0^22). Let U be their binary residue span in Lambda/2Lambda. U is totally singular: 4z, sum z_i even, has physical norm squared 2 sum z_i^2, so its half-norm is even. In fact these vectors span 4D24. The quotient of 4D24 by its intersection with 2Lambda is of order 2^12: 4z lies in 2Lambda iff 2z lies in Lambda, equivalently z mod2 lies in C and sum z = 0 mod4. The even binary parities have dimension 23 and C has dimension 12; the additional mod-4 condition contributes a factor of two. Thus U is a maximal totally singular 12-space.

Precisely F of the shell labels lie in U. Any lattice vector in a residue of U has all coordinates congruent mod4 (the vector differs from a multiple-of-four vector by twice a lattice vector). Odd shell vectors cannot so lie, and the octad shape has both 0 and 2 mod4. The two-coordinate lines do lie in U. (The odd case fails already by parity.) The binary residue w of (8,0,...,0) belongs to U, is nonzero, and is the same for all 24 such coordinate vectors, since 4(e_i-e_j) is in the lattice. Its polar pairing with a shell label detects whether its integer coordinates are odd.

From the generated SLS03 HNF and hyperbolic coordinates, the program finds U = {(a,0)} in the original coordinates. This was not assumed: frame_adapt computes the rank and graph, verifies singularity, exactly 552 shell labels, and constructs the general signed graph transform. In this instance the graph is zero, all signs on shell labels are positive, and the new coordinates simply swap a and b so U becomes {(0,b)}. The new spin basis is the Walsh basis

    |x>' = (1/64) sum_y (-1)^(x.y) |y>.

For more general graph U={(a,Ma)} with invertible projection onto the original a coordinates, the code constructs the quadratic phase f(a) for the product of the 12 commuting lifts: the new ground vector has coefficients (-1)^f(a)/64 and the adapted |x>' are its Z_x translates. The code checks the phase/generator relations and cocycle transformation. Unique common +1 ground vector s = |0>' follows from the same projector argument as SLS03 (trace one). This chooses a sign character of the commuting lift; others are ground-state translates.

## 2. Square-and-split rule: direct construction of a mixed axis

Choose one coordinate i, let h_i be its unit coordinate vector, D_i=h_i h_i^T, and u=h_i tensor s (unit norm). All Q_p with p in U fix s in the adapted coordinates; the expectation s^T Q_p s is zero outside U. In general coordinates absorb the character into the signs of E_p. In the adapted coordinates, define the edge element for pair j,k:

    B_jk = E_{4(e_j+e_k)/sqrt(8)} + E_{4(e_j-e_k)/sqrt(8)}.

Define P_i=sum_{j≠i} B_ij and Q_i=sum_{j<k, j,k≠i} B_jk. Here Q_i denotes a sum of edges, NOT a Pauli matrix. There are 23 pairs incident to i and 253 remaining pairs.

All of the following follow directly from SLS03 multiplication. B_jk^2 = 4(D_j+D_k); edges sharing exactly one endpoint multiply to twice the edge connecting the other endpoints; disjoint edges multiply to zero. D_j B_jk=2B_jk when incident, zero otherwise, and D_j^2=4D_j. The pair of opposite sign choices in B_jk cancels the off-diagonal terms in its action on u, so B_jk u = -3u/4 if incident to i, and u/4 otherwise. For u^2 the Frobenius-adjoint rule gives

    u^2 = (I + 8D_i - 3P_i + Q_i)/16.

In particular u^2 depends only on this tiny edge algebra. Put

    f = u^2/8 = (I + 8D_i - 3P_i + Q_i)/128,
    e_+ = f + u/sqrt(8),     e_- = f - u/sqrt(8).

These are constructed by squaring one twisted vector and applying a two-term rewrite. They have both untwisted and twisted parts. This does not presuppose a mixing automorphism.

### Exact verification in five dimensions

Let f = x D_i + y sum_{j≠i} D_j + p P_i + q Q_i. In this formula (x,y,p,q)=(9,1,-3,1)/128. Write n=23. The four coefficients of f^2 in the same ordered basis are

    4x^2 + 4n p^2,
    4y^2 + 4p^2 + 4(n-1)q^2,
    4(x+y)p + 4(n-1)pq,
    8yq + 4p^2 + 4(n-2)q^2.

Substitution gives exactly (x,y,p,q); hence f^2=f. Also

    f u = [x + (x+n y)/8 + (-3n p + n(n-1)q/2)/4] u = u.

Since u^2=8f, we have e_±^2=2e_± and e_+e_-=0. Invariance of the form yields
<f,f>=<f^2,1>=<f,1>=tr(f_matrix)/2=1/8. The even and odd parts are orthogonal, so <e_±,e_±>=1/4 and <e_+,e_->=0. All constants are exact; the factor sqrt(8) is why this axis is not rational in the original orthonormal spin basis. In the scaled odd basis R=sqrt(2)h_j tensor |x>', the coefficients of 128e_+ are 9 on D_i, 1 on the other 23 D_j, -3 on the 46 incident shell lines, 1 on the other 506 frame lines, and 32 on R_i,0.

One route to discovering the formula was to impose a norm-quarter idempotent in the five-dimensional subalgebra of D_i, sum of the other diagonals, P_i, Q_i, u. Set an odd coefficient t≠0 and use invariance to require x+23y=1/4. Solving the four square equations plus the odd condition gives the displayed coefficients and t^2=1/8. The short identity f=u^2/8 is the resulting simplified construction; its proof above, not a solver's output, establishes existence.

### Why it yields an automorphism

By the SLS03 identification with the positive real form of the Moonshine VOA, a real weight-two e with e_(1)e=2e and <e,e>=1/4 is a Virasoro vector of central charge 1/2 (V_1=0). The positive invariant form restricts to the Virasoro sub-VOA; it is the simple unitary L(1/2,0) representation (equivalently, a proper graded ideal in the generated vacuum algebra is orthogonal to the vacuum and hence, by invariance, to the algebra generated from it). Thus it is an Ising vector. The discrete-series fusion rules and Miyamoto theorem give an automorphism tau, negative on the 1/16 Virasoro module and positive on the other two module types. Restricted to W, the sign is precisely negative on the 1/16 eigenspace of ad_e, positive on the 0, 1/2, and 2 eigenspaces. The grade-two assertion is also directly checked spectrally below. This uses the established VOA theorem for product preservation; a polynomial spectrum alone would not prove fusion or automorphism preservation in an arbitrary commutative algebra.

## 3. Explicit operator and full exact certificate

Work in the adapted basis A_ij=(E_ij+E_ji)/2, E_p, R_j,x=sqrt(2)h_j tensor |x>'. Their diagonal metric weights are 2 for A_ii, E_p, R_j,x and 1 for A_ij with i≠j. Both-odd product coefficients from SLS03 are multiplied by 2; all one-odd products have unchanged coefficients in this rescaled basis. Let N=128 ad_e. Define

    P = N (N - 64 I) (N - 256 I)
    d = 8 (8-64) (8-256) = 111104
    tau = I - 2 P/d.

Since e is fixed by every positive commuting Z_b from U, the operator splits by characters x in F2^12. Character x contains all E_p whose adapted X component is x, and the 24 R_j,x. Character zero additionally contains all 300 A_ij. Thus the largest block is 876, not 196884. The matrix entries are computed by the exact product formulas, including an integer Walsh transform of the frame coefficients for the R-to-R subblocks. All N entries are integers for this chosen axis; no floating point spectral approximation is used.

mixing.py regenerates the code, lattice, HNF, hyperbolic coordinates, and adapted basis. It verifies the square equation and norm, weighted symmetry of N, and for every block:

    N(N-8I)(N-64I)(N-256I) = 0.

The polynomial has four distinct roots; trace P/d computes the rank at 8; traces of N and N^2 recover the ranks at 64 and 256. The code computes connected components as a further speedup and bounds integer overflow for all polynomial calculations. Independent comparison of optimized blocks to 340 seeded raw-column product computations catches discrepancies between the implementations. Full observed dimensions:

| Character block size | Count |
|---:|---:|
|24|1288|
|48|2048|
|88|759|
|876|1|

| Eigenvalue of ad_e | Multiplicity |
|---:|---:|
|0|96256|
|1/16|96256|
|1/2|4371|
|2|1|
|Total|196884|

The exact spectrum agrees with the previous lattice axis (and the known 2A spectrum). tau has trace 4372, or 4371 on trace-zero W. The common denominators of its block matrices after reduction are 1 on 3336 blocks, 2 on one block, 8 on 759 blocks. The polynomial formula is an explicit action algorithm, not just an existence theorem.

**Direct outside-centralizer witness:** in adapted binary coordinates, take E_(a=1,b=0), with integer representative (3,-1,...,-1). The exact operator sends it to -R_(i=0,x=1). No other coordinate occurs; this is checked by the sparse application API (also follows from orthogonality and the coefficient -1 between basis vectors of equal norm). This proves tau does not preserve the untwisted sector. If z acts as +1 on A,E and -1 on R, then tau and z do not commute.

## 4. Order three, and generation of the full Monster under known theorems

Let w be the norm-eight frame residue from section 1, adapted (a=0,b=1), and let q_w be its positive lift Z_1, acting on W through the SLS03 compatible extraspecial representation. It acts on the whole character-x block as (-1)^(x&1). Computation verifies for every block that tau preserves even/odd parity when x&1=0 and swaps the two parity subspaces when x&1=1. There are 2048 blocks of each kind; the swapping blocks all have 24 even and 24 odd dimensions. Therefore, as an exact operator identity,

    tau z tau = z q_w,     tau q_w tau = q_w.

In particular tau permutes two nonidentity elements of <z,q_w>. Let r be the positive adapted X_1 (a=1,b=0) in the already constructed extraspecial group. It acts on E_p by (-1)^(b_p&1), fixes A, and sends R_j,x to R_j,x xor 1. Its square is I and it conjugates q_w to z q_w, while fixing z. Define

    sigma = tau r        (rightmost map acts first).

On the three nonidentity elements of <z,q_w>, sigma acts as a 3-cycle. This gives divisibility of its order by three, but not yet order exactly three.

**Exact cube check:** pair each character x with x xor 1, taking x even. On the even (untwisted) subspace of the even character, sigma acts as tau_even^E times the diagonal sign matrix for r. The program verifies its cube is the identity. The remaining spaces (the even part of the odd character, the odd part of the odd character, the odd part of the even character) are all 24-dimensional and cyclically mapped by sigma. The product of their three transformation matrices is exactly the identity. All maps in that cycle are invertible, so the cube holds on each of the three. This uses reduced integer matrix numerators and exact denominators. All 2048 pairs pass; hence sigma has order **exactly three** on the entire 196884-dimensional space. It mixes the sectors. The proof needs neither Monster element-order tables nor numerical eigenvectors.

For practical use the source supplies sparse rational apply_tau, apply_r and apply_sigma, in the adapted A,E,R basis. No full dense matrix is stored. The raw basis transformation back to SLS03 has been specified in section 1. The code also tests sparse action on the direct witness.

By SLS03, the compatible lifted lattice-symmetry group C is the full centralizer C_M(z) of the orbifold 2B element (structure 2_+^(1+24).Co1), conditional on the standard identification and 2B-centralizer theorem. The known maximality of this centralizer in the Monster now implies

    < C, tau > = < C, sigma > = M.

Here tau is an actual automorphism by Miyamoto's theorem and tau is not in C by the independent explicit witness. Since r is in C and sigma=tau r, either element suffices. Thus the previous "full product but only centralizer implemented" gap is bridged. We have not established that the two earlier concrete lattice lifts alone generate C: C denotes the full fiber-product construction for all isometries of the generated shell, not just the cyclic shift and sextet reflection. This is a constructive generating family specified by compact operations, not a claim of a minimal or practical finite generator list, or enumeration of the group/order independent of existing theory. One can in principle enumerate shell isometries by taking 24 independent shell vectors, matching their Gram matrix with 24 candidate shell images, solving for the unique linear map, and checking the whole shell; applying SLS03 lifts yields C without importing group matrices. That brute-force algorithm is not executed here.

## 5. An algebraic look-and-say-style reproduction theorem

The square-and-split rule applies not just to one u. Take the 24 coordinate directions h_i and 4096 common eigenvectors s_x for U (the adapted Walsh basis), and each unit twisted direction u_i,x=h_i tensor s_x. Conjugation by the compatible X_x lifts sends s_0 to s_x, and coordinate i was arbitrary in the proof, so all

    e_i,x^± = (u_i,x^2)/8 ± u_i,x/sqrt(8)

are Ising vectors. There are exactly 24*4096*2 = 196608 distinct such axes (distinct signed odd projections), not all Monster axes. The pair differences give every twisted basis vector. Their generated linear algebra is the *whole* W: the span of products of two twisted elements is the entire even part. Indeed, if an even element is orthogonal to all those products, Frobenius invariance says its action on the odd part is zero. This action is faithful: the A coefficient multiplies the identity Pauli and the E_p coefficients multiply distinct nonzero Q_p, which along with identity are linearly independent (orthogonal in the matrix trace form). The operator A+tr(A)I/8 is zero only if A=0, and every I-2alpha alpha^T is nonzero. Thus the orthogonal complement of the span of odd products vanishes.

This gives a uniform two-term reproduction rule followed by linear/product closure, starting with only the twisted orthonormal grid and its square descriptions. It is more structurally constrained than selecting arbitrary idempotents. It still takes the SLS03 bilinear law and frame as inputs and does not demonstrate that a conventional look-and-say rule derives those inputs independently.

## 6. Restricted rigidity of the four mixed coefficients

The following modest deformation theorem explains why seemingly adjustable constants in the previous checkpoint are forced by axis constraints. Fix the even multiplication, Euclidean metric and Pauli model of SLS03. Consider the four-real-parameter family

    A*(h tensor s) = (a A + b tr(A) I)h tensor s,
    E_alpha*(h tensor s) = (c I + d alpha alpha^T)h tensor Q_alpha s.

Define odd/odd products from Frobenius invariance as before. No other modifications are allowed in this ansatz; the claim is not general deformation rigidity of the Griess algebra.

Require (i) I/4 remains the unit, (ii) the ordinary lattice axis e=alpha alpha^T/16+E_alpha/4 has the exact spectrum of SLS03, including multiplicities, and (iii) its axis fusion has 0*1/2 in 1/2 and 1/2*1/2 in 0+2. Then the four parameters are uniquely

    (a,b,c,d)=(1,1/8,1/8,-1/4).

Proof. The unit gives a+24b=4. For Q_alpha eigenvalue lambda = ±1, the action on h perpendicular to alpha has eigenvalue (b+lambda c)/4 (multiplicity 23*2048 for each sign). The alpha direction has eigenvalue (a+b+lambda(c+4d))/4 (multiplicity 2048 for each sign). The even spectrum is unchanged; the required odd multiplicities of 0,1/16,1/2 are 47104,49152,2048, respectively. Hence the perpendicular eigenvalues are 0 and 1/16, and the parallel eigenvalues 1/16 and 1/2. Thus b=1/8, c=±1/8, a=1, c+4d=±7/8. Only four candidates survive the unit and spectral constraints.

To fix the latter sign, choose minimal beta with alpha.beta=2 and gamma=alpha-beta. (For example integer alpha=(4,4,0,...), beta=(4,0,4,0,...).) The even element v=E_beta-epsilon(alpha,beta)E_gamma is a 0-eigenvector of the lattice axis. Q_beta commutes with Q_alpha, and epsilon(alpha,beta) Q_gamma = Q_alpha Q_beta. Let s have the Q_alpha sign lambda for which alpha tensor s is in the 1/2-eigenspace; then lambda(c+4d)=7/8. Acting by v gives the H-vector

    c(1-lambda) alpha + 2d (beta-lambda gamma),

tensored with Q_beta s. If lambda=+1, this is the nonzero perpendicular vector 2d(beta-gamma). Its ad_e eigenvalue is 0 or 1/16, contradicting 0*1/2 in 1/2. Thus lambda=-1 and c+4d=-7/8.

To fix c, take any symmetric cross matrix A between alpha and one perpendicular direction with A alpha nonzero. This A is an even 1/2-eigenvector, trace zero. Its product with the odd 1/2-vector alpha tensor s (lambda=-1) is the nonzero perpendicular vector A alpha tensor s, since a=1. It cannot have eigenvalue 2; fusion 1/2*1/2 in 0+2 forces its perpendicular eigenvalue (b-c)/4 to vanish. Hence c=1/8, d=-1/4. The SLS03 law realizes all imposed conditions by the established Ising fusion theorem. QED.

Conditional dimension selection: if instead the rank n is left unspecified but the same unit formula and prescribed transverse/longitudinal Ising sign pattern (perp + gives 1/16, perp - gives 0; parallel + gives 1/16, parallel - gives 1/2) are demanded, then b=c=1/8, a=1, d=-1/4, and a+n b=4 forces n=24. This is only an ansatz-based explanation for why that normalization selects 24, not an independent reason why a descriptive dynamics should obey these constraints or why the Golay lattice should occur.

## 7. A 37-vector rather than 48-vector seed

The same proof from SLS03 works using a binary basis of 12 octads chosen greedily from the 23 cyclic generators. Keep all 24 v_i(0), the 12 v_{i(b)}(b) with i(b) outside each of the independent octads, and one v_j(b0) with j inside a chosen basis octad. Size = 24+12+1=37. The two-coordinate generation, sign-flip octad construction, and Cayley reproduction argument in SLS03 apply verbatim, as the selected octads still span C. The Cayley graph is now a 12-cube (distance histogram binomial coefficients), so fewer seeds need not imply faster reproduction.

seed37.py chooses a deterministic sorted independent subset, performs 198128 ordered-difference derivations and checks that the final set equals the independently enumerated 196560-vector shell. All two-coordinate vectors generated by depth 3, entire shell by depth 22 or earlier (witness bound, not exact minimum round). This beats the previous size 48 but not its depth 16 upper bound. Since the shell spans real dimension 24, any norm-filtered difference seed that generates it must have at least 24 elements (differences remain in the linear span of the seed). Thus 24 <= minimum <= 37; exact minimum and whether a 24-element lattice basis of minimal vectors generates the difference closure remain open.

## 8. Next research priorities

1. **Independent dynamics:** try to derive the parity/shape/axis constraints from one independently motivated description law rather than impose Golay/Leech/Ising target constants. The new rigidity theorem reduces four coefficients to axis axioms but does not eliminate these axioms. Study deformation beyond the selected ansatz: different cocycles, altered matrix or shell products, and altered spectra/fusion.
2. **Practical finite generators:** derive generators of M24 directly from the generated Witt code, derive the monomial lattice group and a controlled set of nonmonomial transforms giving Co0, and lift them; then append sigma. The full compatible centralizer is already specified abstractly, but a small explicit executable word-generator list is still useful.
3. **Smaller reproduction:** search for exact norm-32 difference closure from 24–36 seeds, using lattice rank/HNF as necessary conditions and efficient neighbor indexing rather than all-pairs rounds. Is there a cyclic orbit seed with no prescribed Golay basis?
4. **Compare alternatives:** iterate the cyclic parity selection at other lengths (especially p=31), examine candidate lattice or algebra analogues, and determine what genuinely survives without rank-24-specific assumptions.
5. **Independent verification:** the order-three and spectral certificates here are exact. For a proof not relying on FLM/Miyamoto, derive the entire product-preservation identity of the polynomial tau directly from the local multiplication and shell/Pauli relations. Matching eigenvalues or tau^2 alone does not establish preservation.

## Reproduction and references

Python 3.10+, NumPy and SymPy. Run from checkpoint04: python mixing.py and python seed37.py. The original SLS03 algebra/lattice/seed building scripts are preserved unmodified (seed37.py is a new derivative of small_seed.py). Full successful logs are included. No other sequence project modified. The archived earlier checkpoints are retained byte-for-byte.

- SLS01–03 documents and scripts: all input data, normalization, and compatible lift proof. See especially CHECKPOINT_03.md for FLM specialization and external references.
- M. Miyamoto, “The Moonshine vertex operator algebra,” Annals of Mathematics 159 (2004), pp. 535–596: introduction equation (1.1) and sections 8–9, https://annals.math.princeton.edu/wp-content/uploads/annals-v159-n2-p02.pdf . Ising sign automorphism and real positive-form framework.
- H. Yamauchi, “F23 and the moonshine VOA,” Dubrovnik 2019, pp. 6–7, https://web.math.pmf.unizg.hr/~congress/Dubrovnik19/slides-VOA/Yamauchi-Dubrovnik-19.pdf . OZ-type Griess algebra/central-charge lemma and Ising terminology.
- J. McInroy, “Axial algebras,” 2020 updated notes, https://people.maths.bris.ac.uk/~jm13603/docs/Axial_algebras.pdf . Background on the Monster axial spectrum and fusion framework.
- ATLAS of Finite Group Representations, Monster maximal-subgroup listing, https://brauer.maths.qmul.ac.uk/Atlas/spor/M/ . See additionally GAP Character Table Library, https://www.math.rwth-aachen.de/homes/sam/ctbllib/ctbltoc/data/2%5E1%2B24.Co1.html , for identification as maximal subgroup and 2B centralizer. These sources are used for maximality, not matrices or computational inputs.
