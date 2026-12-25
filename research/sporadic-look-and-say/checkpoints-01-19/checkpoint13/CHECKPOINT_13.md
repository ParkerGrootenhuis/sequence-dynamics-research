# SLS13 — Fourth-order scalar description reciprocity and intrinsic frame recovery

17 December 2026. Two principal advances beyond SLS12:
1. The frame is recoverable directly from a description of a sum of two orthogonal shortest vectors. List its decompositions into two shortest vectors and take their differences. This returns the 24 coordinate lines of a Leech cross and its maximal singular residue subspace; neither original coordinates nor frame shell labels are selected in the operation.
2. Replace all prescribed individual exchanges by one basis-independent rule: scalar contractions of up to four copies of the symmetric interaction tensor are indifferent to permutations of three compatible equal-size character spaces. On an 11-dimensional local test space this forces the six-parameter algebra family to the Griess line up to global E sign. Fourth order is provably necessary in this precise rule: the wrong triangle sign passes ALL contractions through degree 3. More importantly, the same fourth-order rule also works on entire character spaces (a closed 924-dimensional graded subalgebra), dispensing with even the need to select two physical coordinates or match individual vectors. The latter is a distinct stronger reduction in supplied structural choices, despite the greater size of the subalgebra.

Scope: we still supply the Leech lattice (obtained in earlier checkpoints from the descriptive code dynamics), mod-two/Clifford metric representation and compatible centralizer, unital commutative Frobenius product, non-scalar shell square, and the principle of scalar description reciprocity. This is a conditional recognition theorem and a genuine removal of a prescribed exchange map, not a demonstration that these scalar contractions follow from standard decimal look-and-say or the missing-XOR iteration. Existence and identification of the resulting Monster group use prior established Griess/FLM and compatible symmetry results. No new group order computation or claim of priority. Our proof of all-cross recovery uses the established Conway rank-four action on minimal lines (already used in SLS11/12). We use the actual greedy-generated and original-coordinate lattice in the exact experiments.

## 1. Frame from one sum-description step

Let Lambda be the positive even unimodular Leech lattice of minimum squared norm 4 and S its shortest vectors including antipodes. Choose ANY pair v,w in S with inner product zero. Their sum h=v+w has squared norm 8. Define the description of h by the set
  D(h)={(p,q) in S x S: p+q=h}.
Return {+/-h} union {p-q : (p,q) in D(h)}.
This uses only the intrinsic shell, perpendicularity, sum and difference. It does not refer to a coordinate array beyond representing vectors for arithmetic, or use a predefined frame.

For any (p,q) in D(h), p.q=0, so p-q has squared norm 8, perpendicular to h, and congruent to h modulo 2Lambda. Two norm-8 vectors x,y in that congruence class, not antipodal, are perpendicular: (x+y)/2 and (x-y)/2 lie in Lambda and have squared norms 4 +/- x.y/2; both nonzero and hence each norm at least 4. Therefore at most 24 antipodal lines of norm 8 in that class.

To establish full recovery for every permitted seed, use the known rank-four Co1 action on the 98280 minimal lines. Its suborbit lengths are 1,4600,46575,47104; these match the geometric absolute-inner-product classes (norm counts in SLS03). In particular the 46575 orthogonal minimal lines form a single suborbit. Every pair of orthogonal minimal lines is conjugate to the lines of (4,4,0,...),(4,-4,0,...) in the integer coordinates scaled by sqrt8. Either possible choice of orientations of the pair gives, up to sign, (8,0,...), or (0,8,...) as sum; these are congruent norm-8 vectors in the usual cross. For such a sum the shortest decompositions are exactly the 46 vectors p having the distinguished coordinate 4 and one other coordinate +/-4. The complementary q=h-p is forced. Their differences give the other 23 antipodal norm-8 coordinate lines. Thus the operation always returns the entire 24-line cross. This is consistent with the classical description of norm-8 coordinate crosses as full congruence classes in the Leech lattice (Wilson's notes); the derivation here is a direct sum/difference selection from the generated shortest shell.

From the resulting norm-8 orthogonal lines choose representatives f_1,...,f_24, all congruent modulo 2Lambda. Each (f_i +/- f_j)/2 lies in Lambda, has minimum norm 4, and gives one of the 552 antipodal two-coordinate shell lines. Their residues span a 12-dimensional totally singular subspace Fbar of Lambda/2Lambda, as in the standard frame by the same pair transitivity. The common nonzero norm-8 residue w lies in Fbar (difference of the two half-sums for any pair of distinct coordinates). The residue is nonzero since h/2 has norm 2, impossible in Lambda. The Pauli lifts of Fbar together with the central sign z form the elementary abelian sign group K of rank 13, independently of any choice of individual signed lifts. Thus the entire sign-group framework for the moment rule becomes geometrically selectable. We have not eliminated the need for the mod-two Clifford representation itself.

Optional intrinsic characterization: among maximal totally singular subspaces U, maximize the number of shortest antipodal lines with residue in U. The preimage of U in Lambda divided by sqrt2 is an even integral unimodular rank-24 lattice (index 2^12, scale 1/sqrt2). Its roots correspond to those shortest vectors with residues in U. By the standard ADE root-system counts the maximum possible number of roots in rank 24 is 1104, attained only for D24: each simply laced irreducible rank-r root system has number of roots at most 46r, with equality only for D24. (For D_r the ratio is 2(r-1), for A_r it is r+1, and E6,E7,E8 ratios are 12,18,30.) The frame realizes that bound. For a maximizing U, its D24 roots in Lambda have the form sqrt2(e_i +/- e_j) for orthonormal e_i. Their pair sums give f_i=2sqrt2 e_i congruent modulo 2Lambda and generate the same cross, so the operation above returns its Fbar. This is a secondary theoretical characterization, not an enumeration of all maximal singular subspaces or a new lattice classification. It uses ADE classification and the earlier known Conway orbit theorem.

frame_from_description.py works BEFORE the frame adaptation, uses the original residue labels and the whole generated shell, and chooses seeded arbitrary perpendicular minimal lines with no type selection. For each of 12 seeds in each of the two coordinate systems it returns 46 ordered decompositions, 24 antipodal lines, 552 short frame lines, singular span rank 12, exactly those 552 shell labels in the singular span, and a common nonzero norm-8 residue for the frame. All 12 frame residues in each run are distinct. This also supplies an actual finite test of the new descriptive operation.

## 2. The uniform scalar description rule

Recall from SLS12 that the unknown unital commutative Frobenius product m, compatible with the already constructed lattice/Clifford centralizer, is an exact six-parameter affine family indexed by (s,a,c,d,k,t). Here r=(1-s)/6, b=(4-a)/24, and
  E_p^2 = rI+sP_p, P_p=v_p v_p^T/8
  A E_p = (r tr(A)+s alpha_p^T A alpha_p) E_p
  A R=(aA+b tr(A)I)R
  E_p R = (cI+d P_p) tensor Q_p applied to R
  E_p E_q = k epsilon(p,q) E_(p+q) on neighbor line pairs
  A A = m0_A+t(mJordan_A-m0_A).
Other triples follow from parity, grading and Frobenius. All six parameters are unconstrained a priori, and s!=0 selects anisotropy. The origin is the universal spin factor. Standard Griess is (1,1,1/8,-1/4,1,1). We derive this from the rule below without inserting it into the equations. The earlier references for the exact representation argument and pair transitivity remain part of the proof.

Let a graded space have zero sector Z and three mutually orthogonal, equally dimensioned sectors U,V,W whose labels sum to zero and form the three nonzero elements of a binary two-dimensional character space. Let H be the unit projected into Z (we may multiply by 4 for convenience). Write C(x,y,z)=<m(x,y),z>, a symmetric trilinear tensor restricted to Z+U+V+W. The metric and H are the only allowed extra tensors. Form scalar contractions of n copies of C by joining pairs of legs in the same sector via inverse metric and contracting remaining zero-sector legs with H. Loops and disconnected graphs are allowed. Terms violating character addition vanish. Require the scalar value of every such contraction for n<=4 to be unchanged under each permutation of U,V,W. We do not specify a basis, a matching of individual vectors, or even the existence of an isometry inducing the permutations. This is a finite uniform rule: describe interactions, then contract descriptions to compare them. Its degree is number of copies of the interaction tensor, not a step count in the look-and-say sequence. The rule can be implemented by enumerating colored contraction graphs of increasing degree.

We will show two versions:
- small 11-dimensional patch, showing an exact fourth-order lower bound.
- entire character spaces, eliminating the physical-coordinate selection. The full patch is larger (924 dimensions), while the local scalar rule is identical and no coordinate pairing is needed.

## 3. Eleven-dimensional proof (no swap map assumed)

Select two coordinate directions and a common reference odd character. Let Z span D0,D1,X=A01,Y=(Fminus-Fplus)/2,B=(Fminus+Fplus)/2. These last three are orthonormal, D0,D1 squared norm 2. U is the corresponding pair of odd shell lines, V the spin pair of reference character 1, W the spin pair of character 0 (each squared basis norm 2). H=D0+D1 is four times the projected global unit. This is the local graded cubic on these sectors, with products projected as appropriate. Define S_i=sum of squares of any orthogonal norm-squared-2 basis of channel i, projected to Z (twice the usual trace); Z_i=S_i-proj_H(S_i). Define L_i(z) as the projected multiplication operator on channel i. All these are basis-independent and natural scalar contraction expressions. We use letters Z_i for trace directions, not character group operators. Let h=c+2d for this section.

The exact generic calculations in moment_reciprocity.py give:
  S_U=(1/3+11s/12)H-3s X/2,
  S_V=(1/3+11a/12)H+4hY,
  S_W=(1/3+11a/12)H+4hB.
Requiring equality of <S_i,H> (degree 1) gives a=s. Equal squared centered trace norms (degree 2) gives h^2=9s^2/64, h=-3 eta s/8 with eta=+/-1.

Use J2=[[0,1],[1,0]], the offdiagonal matrix in the convenient displayed coordinate basis, only for calculation, no J2 in the rule. The off-channel transfer operators, for i != j, are
  L_U(Z_V)=L_U(Z_W)=2hk J2;
  L_V(Z_U)=L_W(Z_U)=-3sa J2/4;
  L_V(Z_W)=L_W(Z_V)=-8hd J2.
Equal squared operator norms tr(L_i(Z_j)^2) (degree 4) give k^2=s^2,d^2=s^2/16. Equal closed cross traces tr(L_i(Z_j)L_i(Z_l)) for distinct i,j,l (degree 4) then give
  8h^2 k^2=12s a h d, hence d=2h/3=-eta s/4 and c=-h/3=eta s/8.
So there are still two possibilities for k per eta. This demonstrates why magnitudes alone do not specify the multiplication.

Let F be the mixed cubic tensor on U x V x W, in orthonormal bases. Define
  D_ij = sum_(orthonormal z in Z) <F, (L_i(z) tensor L_j(z) tensor id_remaining) F>.
This contracts four copies of C. Its value is independent of the basis of each sector. On the remaining branches the tensor F is symmetric in its coordinate indices: raw norm-squared-2 basis entries are -5 eta s/16 when all indices agree, 3 eta s/16 otherwise. There is a nonzero signed interference term from the frame action. Exact contraction, computed using the generic cubic, gives (using the raw F, which scales the displayed contraction uniformly by 8) D_UV-D_VW=0 for k=eta*s and 3*s^4/256 for k=-eta*s. Thus the degree-four contraction forces k=eta s.

Finally compare C(Z_i,Z_i,H) (degree 3). For U it is 3s^2(11t+1)/4; for V/W it is 16h^2(11s+1)/3. With the previous trace norm relation this forces t=s.

All these are instances or linear combinations of the uniform graph contractions, since Z_i is a linear trace expression followed by the fixed projection off H (no tensor depending nonlinearly on unknown parameters is supplied). The resulting solution set for s!=0 is exactly
  (s,s,eta*s/8,-eta*s/4,eta*s,s).
The two eta choices are conjugate by global E sign. Every s!=0 gives the Monster orthogonal automorphism group using SLS10, since universal spin-factor subtraction leaves a nonzero scalar multiple of Griess. The desired product satisfies the uniform rule because the known triality and Pauli shift induce S3 permutations of these local sectors while preserving C and the metric/unit; alternatively the full degree<=4 finite test verifies it on the local patch. No existence of either isometry is required to solve the unknown parameters.

### 3.1 Exact enumeration: degree four is necessary here

contraction_search.py enumerates vertex types 000,011,022,033,123, the only nonzero grade types. It takes all multisets of n such cubic vertices, all pairings of stubs of the same color (including loops), and any remaining zero stubs joined to H. It deduplicates identical matchings among same-vertex stubs. It need not deduplicate every graph isomorphism; the counts are enumerated pairing patterns, not unlabeled topological diagrams. For each pattern it checks all six permutations. Integer denominators are cleared and metric factors are exact (2 divided by the basis squared norm, tracked as common powers of 2). The scale, integer bounds and exact vector contractions are verified in the script. All nonzero patterns in the rule are covered; any excluded vertex type is identically zero under all permutations. Unit-unit contractions add only constants.

Per coordinate convention:
  degree   pairing patterns   Griess failures   wrong triangle-sign failures
  1         5                    0                0
  2        41                    0                0
  3       345                    0                0
  4      3799                    0                9

The wrong sign parameter vector is (1,1,1/8,-1/4,-1,1). It is a valid nonscalar centralizer-invariant product, not on either Griess line. It survives all 391 lower-order patterns. The first degree-4 mismatch, for one connected colored contraction, has exact scalar values 361/8192 and 289/8192 under a permutation. Both runs give identical counts and witness values. This gives a rigorous restricted minimality statement: 4 is the least degree for this specific scalar contraction rule on the 11D patch. It is NOT a claim that no other degree-3 condition, inequality, or differently chosen subspace could succeed. No degree-minimality claim is made for the larger construction below.

## 4. Whole character spaces: no physical-coordinate patch selection

This is the more intrinsic formulation. K has characters in a binary rank-13 space. Its dimension multiplicities (SLS12/13) are 852 at zero, 64 at 759 octad characters, 0 at 1288 unused even shell characters, and 24 at 6144 others. Take the span of the largest-multiplicity nonzero classes (64), the 11-dimensional even shell subspace. Outside it lie exactly three nonzero affine families, all class dimension 24. Any triple of their characters summing to zero has one from each family (there are 2048^2=4,194,304 triples). This is an intrinsic selection from multiplicity, grade addition and the recovered frame, without identifying two physical coordinate axes or even fixing target character labels.

Every such triple is equivalent under compatible code sign changes and Pauli shifts: the former translate the odd shell character by the codeword modulo complement and cover all 2048 odd labels; the latter translate spin-character labels independently and leave odd shell labels unchanged. First take the shell character to the all-plus reference and then translate its first spin partner to the zero spin label. Consequently we can prove the rule using the convenient reference triple U=E_odd at x=1, V=R at x=1, W=R at x=0. The zero character space Z has dimension 852 (all A and 552 frame lines). These 4 spaces sum to a closed, unital 924-dimensional subalgebra under the unknown graded product. No hand-selected coordinate window is now needed. H=I=4u is intrinsic. We do NOT insert the explicit triality transformation in the hypotheses or the computations.

### 4.1 Trace and action comparisons

Let sum X denote sum of all 276 A_ij, sum Y and sum B the corresponding frame contrast and sum directions. Put ell=24c+4d. The square traces are
  S_U=4I+4s sum X
  S_V=4I+2ell sum Y
  S_W=4I+2ell sum B.
Their common I components follow from unit. The centered trace norm comparison (degree 2) yields ell=2 eta s, eta=+/-1. On the full 24-dimensional channels let J24-I mean the matrix with offdiagonal 1 and diagonal 0. Directly from the unknown product formulas the off-channel transfer operators (calculated in convenient coordinates) are
  L_U(Z_V)=L_U(Z_W)=ell*k (J24-I)
  L_V(Z_U)=L_W(Z_U)=2sa (J24-I)
  L_V(Z_W)=L_W(Z_V)=-4ell*d (J24-I).
The norm-square and closed cross-trace comparisons of degree 4 give k^2=a^2, d^2=a^2/16 and ell^2 k^2=-8s a ell d. For a!=0 this implies d=-eta a/4, c=eta(2s+a)/24.

Next compare the Hilbert-Schmidt norm of the entire W0 x channel x channel tensor (degree 2), with operators measured in orthonormal W0 coordinates. For U it is
  N_U=8+184s^2+276k^2.
Indeed the 24 shell squares contribute 8+184s^2 using tracefree part P_v-I/6 of norm squared 92/3; the 276 minus frame operators contribute k^2 each, and plus frame give zero. For V and W it is
  N_V=8+(299/2)a^2+552(12c^2+4cd+8d^2).
The first two terms come from the unit matrix and 299 traceless symmetric directions; the rest from the frame mixed operators. If a=0 the preceding equations give k=d=0, c=ell/24 and N_U-N_V=138s^2!=0. Otherwise substitute the first branch equations to obtain N_U-N_V=138(s^2-a^2). Thus a^2=s^2.

### 4.2 Another fourth-order scalar comparison selects a=s

For the triple-interaction tensor F with raw basis squared norm 2, write the reduced Gram matrix on one channel by contracting both other indices (common scaling ignored for comparisons). All three Gram matrices have identical traces, and identical diagonal entries by the uniform coordinate pattern. Offdiagonal entries are respectively
  g_U=4(24c^2+8cd+4d^2),
  g_V=g_W=8(2cd+4d^2).
This follows from tr(P_i P_j)=4 for distinct reference odd lines, P_i^2=4P_i, and sum P_i=2I+2 ones. Compare tr(G_i^2), the degree 4 purity of each reduced Gram matrix. Equality of traces and diagonals makes this exactly equality of g_U^2 and g_V^2. At a=-s the gap g_U^2-g_V^2=-22s^4/9, nonzero; at a=s it is zero. Thus a=s,c=eta*s/8,d=-eta*s/4 and k=+/-s as required. No assignment of coordinate projectors to individual descriptions was used.

### 4.3 Select triangle sign and matrix coefficient

Apply the same degree-4 cross contraction D_ij from section 3, but now sum over all Z orthonormal directions. Using s=1, eta=+ (the equation scales as s^4 and is covariant by the global E-sign gauge), the reference mixed tensor in norm-squared-2 basis is 1/16 times the integer tensor T: -5 if all indices agree, +3 if exactly two agree, -1 if all distinct. These entries follow directly from the recovered c,d and reference shell patterns. It is completely symmetric in coordinate indices. Hence the Gram arrays for pair contractions are identical after permuting axes. Summing the actual diagonal, offdiagonal and frame contributions gives exact values:
  k=+1: D_UV = D_VW = 831/16;
  k=-1: D_UV = -135/16, D_VW = 831/16, gap -483/8.
The sign of k affects only the E-channel minus frame matrices here; each contributes a nonzero interference (raw integer pair contraction of T with single frame pair S and 8*M equal to 3584). Therefore k=eta s. This calculation uses the now-derived mixed coefficients and the general k coefficient, not an imported Monster exchange.

Compare the degree-4 cubic of each centered trace, C(Z_i,Z_i,Z_i). The cube of sum X has cubic value 24*23*22*t (tracezero matrix Jordan). The cubes of sum Y and sum B both have value 24*23*22*k: every coordinate triangle has four frame-line triples with frame-sign product -1, all cocycle phases positive, and their Y signs multiply positively. No other frame triangles contribute. Hence equality gives (4s)^3 t=(2ell)^3 k and t=eta k=s.

This proves precisely the same two Griess sign branches from scalar permutations of whole character spaces, with the same degree bound. It is sufficient to check those explicitly displayed contractions; requiring all diagrams up to order four is a uniform way to state them without selecting probes or comparing any individual vectors. Conversely the established full exchange and compatible Pauli shift preserve the actual entire three reference character spaces and permute them, so the target products satisfy the rule (unit and all contractions preserved); all other admissible triples are conjugate under the centralizer as described. We do not enumerate ALL large 924-dimensional scalar diagrams, and we do not claim minimal degree on the large space. whole_characters.py performs symbolic branch solving, exact verification of reference vectors and all 8096 frame triangles in both actual coordinate systems, and exact integer full cross contractions. It derives the two solution directions independently of the 11D solve. Core argument uses only grouped contractions of the unknown cubic and inherited centralizer hypotheses.

## 5. Research significance and limitations

Checkpoint 12 needed a nine-dimensional patch with specified pairing directions, or an 18-dimensional one to derive signs. Checkpoint 13 has a simpler uniform condition on entire naturally compatible graded spaces, requiring no individual swaps, sign choices, coordinate matching or local orthogonal isometry to exist in advance. A concrete finite fourth-degree characterization is now mathematical evidence of the idea of describing descriptions. The two-coordinate version gives a rigorous lower-bound test of how much depth is needed within the uniform rule; the coordinate-free whole-space version shows the physical two-coordinate patch no longer has to be selected. Frame extraction demonstrates how a preparatory choice can itself be produced by sum/difference description rather than an external coordinate system.

These deductions use Leech lattice symmetry, metric/Clifford construction, centralizer invariance and an unknown Frobenius product with unit, nonzero s, and scalar permutation consistency. Earlier convention of choosing frame, characters, physical pair and signs has substantially reduced. Geometry and centralizer are not derived anew from this rule. The scalar reciprocity principle is still an added mathematical axiom: we have not established why collisions and missing-XOR should demand it, nor an autonomous recurrence that chooses it. The spin factor is an explicit counterexample to unconditional emergence. The two-coordinate wrong triangle sign is another counterexample when only three interaction tensors may be contracted. Thus no unsupported claim that any descriptive recursion automatically yields the Monster. The next meaningful step is to derive the centralizer-invariant cubic/Clifford state space from representation/composition of descriptions or find a uniform dynamical objective that yields scalar reciprocity. In addition, compare companion code lattices under the same criterion to see whether it selects only the Leech case. Do not equate four tensor factors with four terms of an ordinary look-and-say sequence, or quantify total minimality by dimension ratios.

## 6. Reproduce and sources

From handoff root run each of checkpoint13/frame_from_description.py, moment_reciprocity.py, contraction_search.py, whole_characters.py both with no argument and --greedy (fresh length-free code construction). Exact calculations use NumPy integer arithmetic, rational SymPy and previously generated lattice/representation modules. The slower initial unoptimized exhaustive search was interrupted after the degree-three checks, then replaced with precontraction of unit leaves and exact optimized integer tensor contractions; the archived complete logs contain the successful reruns. All eight finished runs are included. No existing Monster matrix or group character table used as numerical input.

Established mathematical facts used: ATLAS Co1 on 98280 points, rank-four action and stabilizer suborbits (https://brauer.maths.qmul.ac.uk/Atlas/v3/permrep/Co1G1-p98280B0 ; earlier checkpoints verified the rank and suborbits; direct link inaccessible to web retrieval in this session); Robert A. Wilson, The Finite Simple Groups lecture notes, section on Leech coordinate crosses (https://webspace.maths.qmul.ac.uk/r.a.wilson/FSG/notes5.pdf); standard Conway/FLM/Griess construction and the compatible centralizer/maximality arguments in prior checkpoints. Standard theory already contains coordinate crosses and triality. Our contributions are conditional scalar tests, finite contraction-order obstruction, and descriptive cross-selection in this experimental pathway; no novelty or priority claim about the literature as a whole.
