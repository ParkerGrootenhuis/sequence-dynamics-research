# SLS15 — One repeated operation: compose descriptions, compare their closed evaluations

18 December 2026

## Summary in ordinary language

We have a concrete candidate for the operation the user was seeking:

> Form descriptions of combinations of existing descriptions. For each shared label, sum over every way the descriptions can be joined. Reject conflicting descriptions and repeat, seeking complete coverage.

Mathematically this is tensor contraction (summing over shared labels), together with comparison of descriptions declared equivalent and a completeness test. It supplies a common operation in the early code dynamics and the late algebra test. It is not yet an autonomous rule from a single elementary string: the alphabet, primitive relations, geometric lifting, permitted comparisons and non-scalar interaction requirement remain meaningful supplied inputs. In particular no claim is made that an arbitrary repetition of contraction automatically gives the Monster.

Three new exact results:

1. The collision-avoiding code dynamics can be written solely as a repeated join-and-count comparison. There is no need to explicitly enumerate the set of forbidden short XOR combinations used in earlier checkpoints. Four collision budgets through 32 columns (128 prefixes) match the original missing-XOR rule exactly.
2. The scalar contraction test can discover its own required depth. An exact polynomial recursion grows all diagrams, imposes all reciprocal label comparisons, and stops at the first single sign-gauge orbit. On the 11-dimensional patch in both coordinate systems, the first three levels leave an entire continuous family. The fourth leaves precisely the Griess solution up to sign. No target depth or preselected contractions were used to solve.
3. Reuse the signed-description consistency and balance test of SLS14 on every native companion lattice of SLS09, without first requiring rootlessness or unimodularity. Three branches fail, but the hexacode lattice passes this zero-order test and thus provides a genuine counterexample to an unrestricted claim of uniqueness. If we additionally require the descriptions of one perpendicular pair's sum to recover a complete geometric frame, the same signed comparison selects only the Leech branch among the five native candidates. This additional full-span condition is reported as a refinement after the experiment rather than silently built into it.

These are advances toward a unified description principle. The last section specifies exactly what remains unconsolidated.

## 1. Candidate repeated operation

A description is represented as a function or tensor whose indices are its exposed labels. Its value may be a count, a sign, or a real coefficient. Take two descriptions with a matching label x, and form a new description:

    (A join B)(u,v) = sum_x A(u,x) B(x,v).

The u and v symbols stand for all other exposed labels. If a space has a nontrivial metric, use its inverse metric in the contraction. Tensor products represent independent descriptions; internal matching closes a pair of labels in a composite tensor. Loops, disconnected descriptions, and contractions with a fixed unit are allowed.

One recursive procedure: start with elementary relation tensors; append one elementary relation and make every type-compatible join, allowing internal closures and disjoint pieces. Repeat by increasing the number of elementary relations used. When two closed descriptions are prescribed to represent the same proposition, require equality of their evaluated numbers. The allowed candidates are intersected with the resulting equality constraints at each depth. When seeking complete coverage, compare the composed description against the identity description of the available space; an exact residual of zero certifies coverage.

This is a concrete common operation, not a claim that the primitives of arithmetic, geometry and real tensors are identical. In particular arbitrary closed diagrams need not have equal values: the empty diagram evaluates to 1, whereas an identity loop evaluates to the dimension of its space. Demanding equality of ALL closed diagrams would force dimension 1. Conversely, demanding equality merely for identical diagrams adds no restriction. The allowed transformations of descriptions must be defined in a way that is independent of a desired exceptional target. Finding the natural minimal equivalences remains important.

Sections 2-4 show that this operation and its comparisons can be used at multiple stages of the existing pathway; section 5 gives the exact unification of current evidence and gaps.

## 2. Collision freedom as a join comparison (no forbidden-set construction)

Let H be the list of binary description columns so far, and t >= 1 the current radius. Let C_j(x) count the number of j-element subsets of distinct columns with XOR description x, for 0<=j<=t. Initially C_0(0)=1 and every other count is zero. For a new column h the update is precisely a sum over the two cases of omitting or including h:

    C_new,j(x) = C_j(x) + C_(j-1)(x XOR h).

The second term is the join with the elementary shift tensor [x = y XOR h]. This is the coefficient recursion for the product of factors (1 + z X_h) in the group algebra, with z tracking subset size.

Put A = sum_(j=0)^t C_j and B = sum_(j=0)^(t-1) C_j. If the old descriptions are collision-free (A(x) is 0 or 1), then the new ones are collision-free exactly when

    J(h) = sum_x A(x) B(x XOR h) = 0.

Indeed, old subsets and new subsets containing h are separately injective, and J counts their overlaps. This is a closed reciprocal comparison of two description tensors. Choose the smallest allowed h within the current binary span; if none exists, enlarge the span by one direction. J for all h is an XOR convolution and can be computed by two Walsh transforms, multiplication and an inverse transform. No forbidden-set listing enters the construction.

**Equivalence theorem.** J(h)>0 iff h is the XOR of at most 2t-1 distinct old columns. In one direction an overlap expresses h as the XOR of a subset of size <=t and one of size <=t-1; cancel their intersection. Conversely partition any subset of size at most 2t-1 into such two subsets; the corresponding old and shifted descriptions overlap. Thus choosing J(h)=0 under minimal rank growth is exactly the SLS08 missing-XOR rule (d=2t+1). This equivalence is algebraic, for all lengths and radii where the prefix is collision-free.

The comparisons at a prefix are:

    sum_x A(x)^2 = sum_x A(x)          (collision freedom)
    sum_x (A(x)-1)^2 = 0              (complete coverage)

The first is exact because the count tensors are nonnegative integers. The second means every syndrome has exactly one description. With the same elementary shift relation and join update, both values are obtained by contractions. In particular "look at descriptions of descriptions" has the precise meaning of comparing two independent realizations with the same label to the diagonal realizations.

collision_gluing.py uses these count tensors and an exact integer Walsh join. It does not use the previous forbidden set until the independent comparison after generating each trajectory. For budgets t=1,2,3,4, all first 32 columns agree exactly with SLS08, and 2987 additional direct overlap sums (683+931+710+663) verify the transformed calculation. The nontrivial perfect self-dual Type-II extension events are again at punctured n=7 and n=23. The other perfect events and trivial zero/repetition cases are reported in the log. The general equivalence theorem is stronger than this bounded computation. The earlier unbounded search over lengths and budgets still applies; this finite scan is a check, not a new all-budget completeness claim.

The perfect-code and reciprocal repair logic from SLS08/09 remains available. For q-ary columns the elementary relation is [x=y+lambda*h] with a sum over nonzero lambda, exactly the same join; the corresponding local gauge assumption limits field size to 2,3,4 (SLS09). The choice of binary XOR and projective field description framework are still supplied algebraic starting concepts.

## 3. Geometry selection by the same sign-and-balance comparison

### 3.1 General rule without preselecting the Leech lattice

Use the five native code-lattice lifts already obtained in SLS09: binary Hamming and Golay even-neighbor lattices, ternary tetracode and Golay ordinary real Construction A lattices, and the quaternary hexacode Eisenstein Construction A lattice. Rebuild the codes via field_greedy.py and one-coordinate Gram repair, or the already self-dual rank-zero tetracode. Do not require evenness, unimodularity, rootlessness or a rank of 24 to enter this test.

For any integral positive definite lattice let P be the shortest antipodal line residue set, m its squared minimum, and h=v+w with v,w perpendicular shortest vectors. All shortest decompositions p+q=h have p.q=0. Describe the sum by all decompositions, and take the differences p-q plus h. All returned norm-2m lines are congruent modulo 2Lambda, and any two different lines in that residue class are perpendicular (the nonzero half-sums and half-differences have norm at least m and total 2m). In fact if any other norm-2m vector x lies in the same residue, not antipodal to h, then (h+x)/2 and (h-x)/2 are shortest and form a decomposition. Thus every such class with at least two lines is recovered completely from the perpendicular-pair operation. This applies also for an odd lattice, without using the Leech transitivity theorem.

The program generates every orthogonal pair of antipodal shortest lines and both signs of the sum, groups the resulting norms by residue, and verifies each class is an orthogonal cross, with all half-sums shortest. For each such cross let F be the binary span of its half-sum shortest residues plus the common nonzero residue w. w is nonzero since h/2 would have norm m/2. We initially require neither that the cross spans the real lattice space nor that F has half rank.

Try every central sign extension square map f, determined as in SLS14 by a quadratic form over the residue space of rank n, and require all shortest labels reversible: f(p)=0. To use the same abelian character test let f|F=0, so the preimage K is elementary abelian. Compute geometric character multiplicities for shortest lines using the lattice inner product modulo 2 against F (trivial on the central sign). Call a character eligible for the reciprocal comparison if it is odd on w. Compare every eligible character with both possible z-negative partners; require identical dimensions and at least one nonvacuous frame. If a cross has no eligible shell lines the triple comparison is vacuous and is marked as such. A nonempty frame with some eligible characters zero and others positive fails: gauge covariance makes the negative dimensions uniform. Requiring a single global composition law and negative representation across frames is the natural universal version. We also report feasibility if the quadratic law is allowed to vary with the cross (much weaker). No demand that the Leech counts or dimensions appear.

### 3.2 General sign-gauge divisibility condition

Suppose the polar form of f has binary rank 2r (possibly degenerate). Let the rank of F be b, with f restricted to F zero. A real negative representation can be complexified. Its complex negative irreducibles have dimension 2^r and their number is 2^(n-2r). To see this, fix a central character on the preimage of the polar radical, with central sign -1. There are 2^(n-2r) choices, even when a radical lift has order four (over C one can select either square root of -1). On the nondegenerate quotient, normalize hyperbolic-pair lifts over C to square 1; their shift and phase matrices span a full matrix algebra of dimension 2^(2r), giving one irreducible. The sign gauges act transitively on radical characters, so covariance requires equal multiplicity l for every irreducible. The total complex dimension, equal to the original real dimension, is l*2^(n-r).

Every negative character of K has the same multiplicity because sign gauges restrict onto F*. There are 2^b of these characters. Hence required shell multiplicity M must be divisible by

    2^(n-r-b).

The exponent is nonnegative since F is isotropic. This is a necessary condition for a real representation; real/quaternionic type can impose stronger constraints. In the actual nondegenerate plus-type successes it is sufficient: the real signed shifts exist, all K-negative characters occur once in the irreducible for maximal singular F, and all gauges are inner. No claim of real sufficiency for arbitrary degenerate f is needed.

### 3.3 Exhaustive native companion tests

companion_balance.py calculates raw integral lattice bases, exact Gram matrices and shortest shape descriptions (proved complete in SLS06/09 and using the same norm minima for the binary Hamming neighbor). It verifies lattice membership, integer coordinates, norms, injective shortest residue labels, and determinants. For small lattices every perpendicular pair and recovered cross is used. The Leech branch reuses the verified SLS14 rank certificate, with the independent regenerated field-greedy code evaluation rank and the analytic count for all crosses established in SLS13/14. Its rank is not brute-forced for every pair (there are billions).

| Native branch | Real rank | Shortest lines | Reversibility rank / unknowns | Recovered cross types (number of lines : number of crosses) | Requirement per relevant shell character |
|---|---:|---:|---:|---|---|
| Binary Hamming / E8 | 8 | 120 | 36/36 | 8:135 | all 64 have 1 |
| Ternary tetracode | 4 | 4 | 4/10 | 2:6 | all 2 have 1 |
| Ternary Golay | 12 | 132 | 66/78 | 4:990; 12:1 | 4 have 16 and 4 have 0 on partial crosses, full cross all 0 |
| Hexacode / K12 | 12 | 378 | 77/78 | 6:1701 | all 32 have 6 |
| Binary Golay / Leech | 24 | 98,280 | 299/300 | 24: all | all 2048 have 24 |

Binary Hamming: only f=0 survives reversibility. Each cross has F-rank 7 and so sign gauge covariance forces even multiplicity (2^(8-7)=2) in the negative sign channels. Geometry requires 1. All 135 crosses fail, even individually. The earlier rootlessness filter is unnecessary to exclude this branch under the new comparison.

Ternary tetracode: for each individual cross, 12 full-polar-rank square maps can pass the necessary divisibility comparison. However imposing f|F=0 across all six crosses reduces the square-map kernel to zero. Then F-rank 2 and gauge covariance requires per-character multiplicity divisible by 4, incompatible with 1. Thus a single globally compatible reversible extension cannot pass. This is an actual counterexample to inferring global consistency from independently realizable local descriptions. (If one allows a deliberately selected single partial cross, it remains feasible.)

Ternary Golay: the 990 partial crosses give a mixture of absent and nonempty odd-on-w character spaces, violating uniformity under gauges for any f. Its sole full cross has no eligible shell classes at all. The universal comparison fails, and no single cross provides a nonvacuous complete comparison. This test does not rely on its odd unimodularity.

Hexacode: this is the important negative control. It has determinant 729, yet is even with nondegenerate residue polar form mod 2. Reversibility again leaves 0 or the nonzero norm/2 map (the script computes the unique nonzero law from raw labels; since norms are 4 and the form has nonzero polar rank, it is necessarily that norm form). All 1701 crosses have F-rank 6 and each of 32 odd-on-w characters has multiplicity 6. The commuting law fails (divisor 64), but the nondegenerate plus-type law has divisor 1. Its real spin representation has 64 dimensions. Six copies give 384 negative dimensions and satisfy balance on every recovered cross. This is a bona fide success of the SLS14 sign and zero-order reciprocity rules, not just a numerical resemblance. We have not analyzed all higher-order cubic conditions for K12 and do not identify any larger automorphism group from the comparison. Balance alone does NOT distinguish the Leech lattice from this companion.

Leech: as in SLS14, all crosses have F-rank 12, and 24 must be divisible by 4096 in the commuting branch (impossible) or 1 in the hyperbolic branch (possible). The nondegenerate norm/2 map and 24 x 4096-dimensional negative sector are forced. Equivalent sign-gauge orbit matches the previous result.

### 3.4 Separate, post-experiment completeness refinement

A particularly natural extra test is whether a single sum-description cross recovers every direction of the ambient real geometry. This was a property of the Leech cross in SLS13, used to recognize the quadratic description space in SLS14, but not imposed in the initial companion comparison above.

Let f_1,...,f_c be a recovered cross in n-dimensional real space with mutually perpendicular norm-2m representatives. Form the sum P of their normalized rank-one projectors. It is an orthogonal projector of rank c. Its missing-direction residual is

    tr((I-P)^2) = n-c.

Demand the same kind of zero coverage residual as in the code stage (no missing geometry), and require the cross provide a nonvacuous sign comparison. This is an explicit new completeness criterion local to a frame description, not a consequence of reversibility and zero-order balance alone. It uses no target rank and does not test determinant or minimum norm.

| Native branch | Maximum cross span / ambient rank | Full crosses support balanced, nonvacuous signed descriptions? |
|---|---:|---|
| Hamming | 8/8 | no (divisor obstruction) |
| Tetracode | 2/4 | no full cross |
| Ternary Golay | 12/12 | no nonvacuous comparisons on the only full cross |
| Hexacode | 6/12 | no full cross |
| Leech | 24/24 | yes |

Among the five previously derived native lattice companions, this pair of coverage/reciprocity tests selects the Leech lattice without using an explicit rootless or unimodular selection test. This is an alternative sufficient selection condition of restricted scope, not a global characterization of all lattices or proof that the simpler test suffices. If the user seeks emergence from one rule, the six invisible directions of K12 are a particularly useful example of what the notion of complete description must address. We should not assert that fourth-order reciprocity rejects K12 until actually testing it.

All frames, ranks, and necessary feasibility flags are logged. Exact feasibility for the positive, nondegenerate plus-type branches follows from the representation construction above. The proof of frame exhaustiveness uses the half-sum geometry, not an assumed tabulation of automorphism orbits.

## 4. Repeated diagram gluing actually discovers fourth order

### 4.1 No distinguished moment or target depth

SLS13 supplied the general scalar reciprocity rule but solved it by choosing a handful of useful contractions. It also tested two fixed cubics exhaustively on a small local patch. We now treat the full unknown six-parameter cubic of SLS12 on that same 11-dimensional local patch and solve from all contractions by uniform recursion, without selecting the special moments or giving the maximum degree.

For normalized s=1 (nonzero shell anisotropy), the unknowns are (a,c,d,k,t). The normalization is inessential to the symmetry problem. Precisely, C_s = C0 + s*(C_norm-C0), where C0 is the universal spin-factor cubic and s!=0. C0 is built entirely from the unit and the metric, including on the projected patch (with fixed globally normalized unit length). Replacing any C vertex by C0 expands a contraction into linear combinations of diagrams with fewer free C vertices, with metrics and unit legs only. Thus invariance of all diagrams through degree n is unchanged by this rescaling and adding/subtracting the spin factor. Fix s=1 for solving, then restore all nonzero s. This retains the inherited condition that shell squares preserve some geometric information.

The program starts at degree 1, enumerates all vertex-type multisets, all pairings of type-compatible legs (including loops), glues them, and allows any remaining zero legs to meet the projected unit, exactly as SLS13. At each level it imposes equality under all six permutations of the three channels. It adds an equation only if its symbolic residual does not vanish modulo the current polynomial ideal. The recursion proceeds by increasing degree, with no degree bound. It stops at the end of a level if there are exactly the two solutions identified by the known sign gauge (or a single sign-invariant solution). A finite set of ambiguous solutions would not stop it. The solution must then be checked to persist at all depths; merely reaching one orbit does not logically ensure it survives later tests. In our case the eventual solution is independently recognized as the known algebra whose exchange is an actual symmetry, so it does persist.

The program uses no preselected special comparisons from SLS13 and no target Griess coefficients when choosing equations or deciding to stop. The final comparison to the known normalized coefficients is a separate assertion AFTER the stopping decision. It does use the already-proved centralizer-invariant six-parameter family and the two-coordinate local patch. It therefore does not supersede the larger whole-character and state-space recognition results; the latter provide the global conclusion without assuming physical pairing. The new achievement is automatic discovery of the sufficient contraction depth in the smaller exact model.

### 4.2 Exact polynomial evaluation and certificate

With at most j copies of an affine cubic, every scalar moment is a polynomial of total degree <=j in the five unknowns. The code evaluates diagrams exactly on the integer simplex grid x_i>=0, sum_i x_i<=j; the grid has binomial(j+5,5) points. All tensor values are integers after one common denominator is cleared. The inverse diagonal metric is accounted for by common factors; comparisons at fixed graph have identical scaling. An explicit bound on intermediate integer contraction values is checked. Python integer multivariate finite differences reconstruct the polynomial:
    P(x)=sum_(|alpha|<=j) (Delta^alpha P)(0) product_i binomial(x_i,alpha_i).
This is exact on the whole polynomial space of the stated degree. We verify each ideal-changing reconstructed equation at every grid point. Nonzero residual vectors are normalized by integer gcd solely for duplicate detection; a nonzero scalar factor does not change the ideal. Rational Groebner reduction makes the equation system exact, including nonreal alternative roots. The final ideal is checked independently from the seven stored equations in each coordinate system. All 5,41,345,3799 patterns and their comparisons are processed; the counts are pairing patterns as in SLS13, not isomorphism classes of diagrams.

Result (identical in original and length-free greedy coordinates):

| Degree | Patterns | Distinct nonzero polynomial comparison residuals | New ideal-changing equations | Exact solution-set status |
|---:|---:|---:|---:|---|
| 1 | 5 | 1 | 1 | a=1 |
| 2 | 41 | 6 | 2 | two new quadratic relations |
| 3 | 345 | 28 | 1 | t=1, still continuous ambiguity |
| 4 | 3799 | 121 | 3 | exactly one sign-gauge orbit, algorithm stops |

The count of nonzero polynomial residuals refers to the generic unknown cubic, not to failures of the final solution.

The exact cumulative ideals, in equivalent simpler generators:
    degree 1: a-1.
    degree 2: a-1, (c+2d)^2-9/64, k^2-8d^2-1/2.
    degree 3: previous plus t-1.
    degree 4: a-1, t-1, k^2-1, c-k/8, d+k/4.

Through three levels there is an entire real one-parameter family (with several sign branches): choose any real d, choose c=-2d +/-3/8, choose k=+/-sqrt(8d^2+1/2), and a=t=1. This strengthens the earlier negative control of one incorrect sign to a full solution-set obstruction. In particular the recursion cannot stop at three unless other extra assumptions are introduced.

At level four it finds precisely:
    (a,c,d,k,t)=(1, 1/8,-1/4, 1,1)
    (a,c,d,k,t)=(1,-1/8, 1/4,-1,1).
These are related by the global E-sign gauge. They are exactly the inherited normalized Griess coefficients, as verified post hoc. s scaling gives the SLS13 line once restored. Since the known Griess product satisfies all moment comparisons via an actual symmetry, no later degree invalidates this solution, so this first stopping level is sufficient in the model.

The degree is a tensor-vertex count, NOT four iterations of the original decimal look-and-say sequence. The algorithm still needs the primitive cubic family, its metric, and the permissible three-channel permutations. It eliminates the supplied degree/probe choices, not the primitive interaction type.

### 4.3 Why an all-depth rule can detect actual symmetries

The relation between tensor-network contractions and invariant theory gives general mathematical support to the proposed iteration. By the first fundamental theorem for orthogonal invariant tensors (Weyl), the polynomial invariants of a collection of tensors under independent orthogonal changes of basis in each real label space are generated by pairwise contractions of matching labels. In our setting take the cubic with its sector labels and the unit vector as the collection. Because terms forbidden by the grading are identically zero, omitting such graphs omits only zero polynomials. Unit-unit and empty loops contribute fixed constants. All remaining contractions are produced by the join rule, when enumerated to arbitrary depth.

Such polynomial invariants separate the orbits of a compact real orthogonal group: if two orbits are distinct, they are disjoint compact sets. A continuous function of distances to the orbits separates them; approximate by a polynomial on their union and average over the group to obtain an invariant separating polynomial. Consequently if two equal-dimensional recolorings agree on ALL closed contractions, they belong to the same orthogonal orbit. A genuine isometry realizes the recoloring of the cubic while fixing the unit. This assertion concerns the space on which the cubic is being tested; a local isometry need not extend to a larger algebra automatically. In the Monster route we still use the compatible global symmetry and six-parameter recognition results. We have not proved an equivalent general bound of four for arbitrary cubics; the finite result above is special to the inherited model.

References for the underlying standard invariant theory: A. Schrijver, Tensor subalgebras and First Fundamental Theorems in invariant theory, https://arxiv.org/abs/math/0604240 ; Draisma, Gijswijt, Lovasz, Regts, Schrijver, Characterizing partition functions of the vertex model, J. Algebra (2012), DOI 10.1016/j.jalgebra.2011.10.030, https://homepages.cwi.nl/~lex/files/vm2.pdf ; Schrijver, On traces of tensor representations of diagrams, https://arxiv.org/abs/1501.04945 . Related known results are about graph evaluations, contraction-closed tensor spaces and orbit invariants. The compact orbit-separation argument here is stated for finite real positive metric spaces. No claim of priority.

## 5. What does the proposed one rule explain, and where is it still incomplete?

There is now one exact computational operation shared between the two previously quite different ends of the project: join descriptions over shared labels and compare the resulting numbers. In particular we need no manually listed forbidden combinations in the binary dynamics and no manually chosen moment equations or terminal degree in the tested cubic recursion.

| Earlier ingredient | Form in the common scheme | Remaining input or gap |
|---|---|---|
| Add collision-free columns | join old and shifted subsets; require zero overlap | initial alphabet/group and minimal rank growth |
| Perfect event | zero squared missing-description residual | radius search and reciprocal code repair |
| Leech geometry | compare shortest-pair sum decompositions; require full recovered coverage and signed balance | native lift and added full-span completeness |
| Sign extension | compare the repeated shortest label to the identity | central two-sign extension and shortest reversibility |
| Signed state sizes | compare trace of identity across interchangeable sign classes | gauge covariance and selection of eligible character labels |
| Interaction algebra | repeatedly join cubics and compare all channel recolorings | primitive cubic, metric, transport and non-scalar condition |
| Monster | known identification of the surviving symmetry algebra | established mathematical theorem |

The proposed common principle is not a complete end-to-end autonomous rule. It supplies neither the list of primitive relation types nor a target-independent procedure that creates new label sorts, explains why a code is lifted to an integral geometric neighbor, or identifies the permissible recolorings and reversibility identities from the earlier descriptions alone. If we regard all of these comparisons as instructions, their total description length remains relevant. Writing a single generic loop that executes separately chosen comparisons is not equivalent to deriving those comparisons. The geometry experiment is a useful warning: simple signed balance still admits K12, and the extra demand of full cross coverage must be acknowledged.

What is now independent of target input in our modular pipeline:
- no target circumference/budget in the earlier dovetail;
- no forbidden sum set needed in the binary collision update;
- no preselected target rank in the additional full-frame completeness test among the native candidates;
- no Clifford law, spin dimension or multiplicity inserted in SLS14;
- no prescribed exchange, selected scalar moment or stopping degree in the current local cubic solve;
- no supplied Griess coefficients in that solve.

What is not yet independent: choice of finite field structure, code-lattice lift, what counts as a reversible signed description, allowed equivalences and comparison of labels, geometric metric and quadratic/line description sorts, existence of the transport-invariant interaction cubic and informative (non-scalar) line squares. In particular the spin-factor solution remains an obstruction when the interaction forgets geometry; subtracting it and normalizing here does not create a reason for anisotropy.

The next serious target is to find a single local syntax of composable descriptions that forces *its own equivalence relation and new descriptor types*: quotient descriptions only when every available context agrees, and refine their distinguishability when a newly joined context separates them, with a principled way to grow the possible contexts. Such a candidate resembles the invariant-theoretic connection between all closed networks and hidden symmetries, but it is not yet a theorem that this syntax selects the Monster or even selects the lattice lift. A promising control is K12: apply the identical self-generated higher-order tests there without requiring a full cross and see exactly which alternative interaction survives. Another is to derive the neighbor lift itself by a minimal reciprocal completion of code descriptions, so that the geometry, sign and algebra are truly instances of one completion dynamics.

## 6. Reproduction

All five script runs completed (recursive cubic run twice). From handoff root:
    python checkpoint15/collision_gluing.py
    python checkpoint15/companion_balance.py
    python checkpoint15/recursive_cubic.py
    python checkpoint15/recursive_cubic.py --greedy
    python checkpoint15/verify_recursive_equations.py

Use NumPy and SymPy, Python 3.10+. The solver runs entirely exact and writes its seven ideal-changing graph witnesses to JSON. The verifier confirms the four cumulative ideals separately, with no interpolation needed for checking the seven stored polynomial equations; the generator verifies the actual diagram evaluations. The companion script enumerates native lattices from generated field codes and includes the explicitly post-experiment full-span refinement in its output. Leech frame count uses prior proved all-cross result, not an exhaustive billions-of-pairs enumeration. Original predictions are preserved in PROTOCOL.md. All prior files remain unchanged. No priority claim; the common construction is our experimental synthesis of known mathematical operations, with explicit conditional checks and negative controls.
