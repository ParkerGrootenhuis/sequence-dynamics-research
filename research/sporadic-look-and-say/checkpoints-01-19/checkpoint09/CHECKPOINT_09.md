# SLS09 — Projective reciprocity, forced alphabet family, and exceptional companion codes

17 December 2026. SLS08 removed target length and separation budget from a greedy missing-XOR discovery procedure, but retained binary arithmetic, parity extension, a balance monitor and rootlessness. This checkpoint explores which of those inputs are consequences of more general invariance principles, compares other fields, and finds a coherent exceptional family rather than simply presuming binary arithmetic is privileged.

Main outcomes:
1. A nonzero separately additive pairing invariant under simultaneous independent-coordinate scalar gauge changes forces a finite field to have order 2, 3 or 4. This elementary all-field argument is independent of perfect codes.
2. The last coordinate of the extended code can be obtained by rank-one cancellation of the restricted reciprocal Gram form, rather than supplied as a parity check. Binary parity follows from this cancellation; in the ternary case a sign choice appears; in the quaternary case the Hermitian involution arises naturally from gauge invariance. Balance is no longer necessary as an explicit stopping condition: classification of perfect codes plus one-coordinate repair implies balance for the four nontrivial nonzero-defect solutions. An already self-dual rank-zero tetracode is the extra boundary event.
3. The generalized projective minimum-rank rule recovers all four balanced perfect candidates. At q=3 and q=4 every normalized admissible choice through the relevant trajectory has a certified equivalent continuation, complementing the binary result of SLS08. No code tables, target generators or parity vectors are inputs.
4. Besides binary Hamming and binary Golay, the process produces ternary Golay and the hexacode. We compute their support symmetry and monomial symmetry orders and compare the natural associated lattices. The rank-12 quaternary lattice is rootless but not unimodular. Requiring an even unimodular real lattice in addition to rootlessness distinguishes the binary Golay neighbor in this family.

These are results of the research framework, NOT novelty claims for the classical codes, their automorphism groups, perfect-code classification, their lattice lifts, or elementary invariant-form results. In particular, separate additivity, scalar gauge invariance, perfect coverage, orthogonal repair, native-rank lattice lifts and rootlessness/even unimodularity are selected principles, not yet consequences of ordinary look-and-say. The use of established classification and rank-divisibility theorems is explicitly noted.

## 1. The projective generalization and its intrinsic reciprocity

Let F be a finite field of order q, and replace an integer's binary description by a vector over F. A coordinate description is a nonzero projective column: a nonzero vector up to multiplication by any nonzero scalar. This equivalence is natural because relabeling a column by a nonzero scalar just inversely rescales the corresponding coefficient when forming linear relations. Use one normalized representative with its last nonzero entry 1.

For fixed d=2t+1, maintain S_j(H), all linear combinations of at most j distinct old columns, with arbitrary nonzero field coefficients on their chosen support. Choose a projective column outside S_(d-2) in the existing span, if possible. If not, increase the span by one dimension and choose a new independent column. The canonical tie-break is smallest base-q label, but the actual rule is the invariant minimal-rank one. Update S_j in descending j by including a new column at every nonzero coefficient. By the same most-recent-column argument as SLS08, no relation of weight <d exists. Map word x to sum_i x_i h_i, and call its kernel C. Error descriptions of weight at most t are collision-free. They cover the whole span precisely when

    V_q(n,t) = sum_{i=0}^t binom(n,i) (q-1)^i = q^r,

where r=rank(H). This is exact perfect-code coverage. The code may continue growing; perfect events are measured, not imposed as individual updates. Ties and the new-coordinate choice are projective of necessity, because all S_j are stable under nonzero scalar multiplication.

### 1.1 A small alphabet theorem independent of code classification

If columns are projective, replacing h_i by lambda h_i replaces the coefficient in every relation by lambda^(-1) times that coefficient. A natural demand for a local reciprocal pairing with no stored gauge information is that it be additive in each argument and invariant under simultaneous equal rescaling of both arguments at a single coordinate. Let b:F x F -> A (A any additive abelian group) be nonzero, separately additive and satisfy b(lambda x,lambda y)=b(x,y) for all lambda !=0. We prove that q is 2, 3 or 4.

Set f(y)=b(1,y). For x nonzero, b(x,y)=f(y/x) by rescaling both entries by 1/x. A nonzero b implies f is nonzero. Write g(x)=1/x if x!=0, and g(0)=0. The additivity of b in its first input and f's additivity imply

    f((g(x+x')-g(x)-g(x')) y)=0  for every y in F.

If the parenthesized coefficient is nonzero, its multiples run through F, contradicting nonzero f. Thus the inverse map extended by zero is additive. Take x'=1 with x not 0 or -1. Then

    1/(x+1) = 1/x + 1,

or x^2+x+1=0. There are q-2 such x and at most two roots of that polynomial. Therefore q<=4, and as F is a field q=2,3,4. All three are attainable. In GF(2) and GF(3), inverse on nonzero scalars is the identity. In GF(4), it is squaring, the nontrivial field involution. The invariant products can accordingly be taken as xy for q=2,3 and x^2 y (or its conjugate xy^2) for q=4. More generally b(x,y)=f(g(x)y) for any additive f. In particular we do not claim the invariant pairing's codomain or the function f must be unique. For nondegenerate finite-field-valued reciprocal geometry we use Euclidean pairing in 2,3 and Hermitian in 4. The theorem rules out all larger finite fields even for more general separately additive local pairings under this *specific* simultaneous-rescaling principle; allowing stored column gauges, nonlocal pairings, quadratic functions not separately additive, other alphabets/rings, etc., is outside the theorem.

This is a target-length-independent restriction: neither Golay parameter, lattice nor perfect-code assumption enters. Notice the contrast with an arbitrary insistence on an alphabet of size two. The rule admits exactly three field alphabet sizes under gauge-free local reciprocity, and automatically explains why a conjugation operation is natural at four elements.

## 2. One-coordinate repair and why balance need not be imposed

Given a basis B of the current kernel, form G_ij=<B_i,B_j>, with ordinary dot product for binary/ternary or Hermitian product <x,y>=sum x_i y_i^2 for GF(4). A single extra coordinate determined by a linear functional ell on C is enough to make the extended code self-orthogonal exactly if

    G + v v^* = 0,

where v_i=ell(B_i) and * is transpose or conjugate transpose. This is a simple local defect-cancellation condition, not a supplied parity rule. Since a single coordinate contributes rank at most one, a nonzero defect must have rank one. Factor it directly: choose i with G_ii nonzero, solve a a^*=-G_ii for a!=0, and set v_j=-G_ji/(a^*). Then verify all entries. If rank zero, the code is already self-orthogonal; distinguish this from a genuine rank-one repair (appending an all-zero coordinate is not a nonzero repair). If rank>1, no one-coordinate repair exists. The field implementation tests all scalar possibilities.

For binary rank-one repair the diagonal equation forces v_i = wt(B_i) mod 2, so ordinary even-parity extension is *derived*. Ternary Euclidean nullity implies weights divisible by three; in GF(4) each nonzero scalar has norm 1, so the Hermitian self-pairing counts weight parity. In the four candidates below, after repair the minimum weight of each resulting code is at least the next allowed weight above its odd punctured distance. Binary doubly-evenness is independently verified (not implied by Euclidean self-orthogonality alone).

The one-coordinate repair produces self-orthogonality, not automatically self-duality at arbitrary lengths. However, at any nonzero self-orthogonal extension of length n+1 and dimension k=n-r, the perfect ambient pairing gives k <= (n+1)/2, or n <= 2r+1. We now restrict to nontrivial perfect codes (t>=1, excluding repetition and zero codes). The established prime-power perfect-code classification (Tietavainen/van Lint, also Zinoviev/Leontiev) says the parameters are Hamming (t=1, n=(q^r-1)/(q-1)), binary Golay, or ternary Golay. Use this as a theorem, not an empirical extrapolation. For Hamming r>=2:
- r=2: n=q+1 <=5 gives q=2,3,4. The q=2 code is binary repetition, excluded. The q=3 code [4,2,3] is the tetracode: all nonzero words have weight 3, so by polarization it is Euclidean self-orthogonal and already self-dual. Its defect is 0, not 1. The q=4 code [5,3,3] has one-coordinate Hermitian repair, demonstrated below.
- r=3: n=q^2+q+1 <=7 forces q=2; this is the binary Hamming case.
- r>=4: n>=2^r-1>2r+1, impossible.
- The two exceptional Golay parameter sets have n=23,r=11 and n=11,r=5, respectively; both reach n=2r+1 and actual rank-one repair.

Consequently the four nontrivial perfect codes with genuine one-coordinate reciprocal repair in the chosen gauge-free model all have **balance as a consequence**: n=2r+1, and their repaired extensions are self-dual. We did not have to impose the equation k=(n+1)/2 as a stopping rule. The proof combines a lower-dimensional inequality from orthogonal repair with the established perfect-code parameter classification and actual realizability computations. The binary special case was already derivable without classification from the saturated design moment theorem in SLS07/08. Do not claim we independently proved the full perfect-code classification.

We also enumerated arithmetic candidates (perfect sphere-size equality with balance) for all prime powers q<=16 and odd n<=63. Exactly (q,n,d)=(2,7,3),(2,23,7),(3,11,5),(4,5,3) appear. The classification explains the scope beyond the finite scan, including why the tetracode belongs to the distinct zero-defect branch and is not a balanced one-coordinate-extension event.

## 3. Computational realization and exact robustness

field_greedy.py implements the rule without code tables, with Euclidean/Hermitian Gram factors and full code audits. For each of the four arithmetic candidates, the minimal numeric label, maximal label, and 30 seeded randomized projective tie-break trajectories (32 total per candidate) all achieve the corresponding perfect prefix. The final rank, kernel, Gram matrix, explicit repair functional, and full extended weight enumerator are recorded in field_greedy.json/log.

| q | perfect prefix (n,k,d) | form | defect | equivalent repair choices | repaired [N,k,D] | nonzero weight distribution | min support design |
|---:|---|---|---:|---:|---|---|---|
| 2 | [7,4,3] | Euclidean | 1 | 1 | [8,4,4] | 4:14,8:1 | S(3,4,8) |
| 3 | [11,6,5] | Euclidean | 1 | 2 | [12,6,6] | 6:264,9:440,12:24 | S(5,6,12) |
| 4 | [5,3,3] | Hermitian | 1 | 3 | [6,3,4] | 4:45,6:18 | S(4,4,6) (all 4-subsets) |
| 2 | [23,12,7] | Euclidean | 1 | 1 | [24,12,8] | 8:759,12:2576,16:759,24:1 | S(5,8,24) |

All enumerators include the zero word with multiplicity one. Support designs count distinct supports, not scalar copies of a word. Ternary Golay has 132 hexads, each with two codewords. Hexacode has 15 tetra-supports, each with three codewords. Calling the latter S(4,4,6) just means all 4-subsets, not an exceptional Steiner property.

The 32 sample trajectories do not prove inevitability. We therefore extend the SLS08 exact witness scheme. For q=3 there are multiple normalized choices at steps 5 (8), 7 (30), 8 (8), 9 (3), 10 (2); at q=4 steps 3 (3), 4 (2). For each permissible new column g, find an invertible linear map of the span carrying the canonical child collection to the other collection of projective lines, permuting the old coordinates and fixing the latest coordinate. We use minimum-support incidence constraints to prune coordinate permutations, then verify explicitly that every column is mapped to its specified projective line by the actual invertible matrix. A choice outside the current span when enlargement is necessary is unique up to a linear map fixing the previous span. Thus the inductive proof of choice independence from SLS08 works over each field. The canonical prefix and candidates are recalculated by verify_projective_certificate.py, which checks all matrix images and the completeness of every list; no isomorphism search is needed to verify the witnesses. All 51 ternary and all 5 quaternary multi-choice witnesses pass, including canonical choices. An initial serialization bug (mutable prefix list in the certificate) was corrected and the independent checker rerun successfully.

The q=3 and q=4 monomial equivalences preserve the relevant reciprocal forms: all nonzero GF(3) scalars square to 1 and all nonzero GF(4) scalars have Hermitian norm 1. Thus repaired extensions are equivalent (repair choices differ by rescaling the final coordinate); this is not merely an equivalence of unweighted supports. Together with the binary proof of SLS08, the four successful branches are fully robust to allowed choices through their stated perfect events. For other budgets or arbitrary rank enlargement, no general tie-independence theorem is claimed.

## 4. Controls

reciprocity_controls.py samples ordinary Hamming-code trajectories (q=2,3,4,5,7 through 32,14,22,32,9 coordinates respectively), not only exceptional candidates. At nontrivial perfect Hamming events the observed Gram defect ranks:

| q | n | dimension k | Euclidean defect | Hermitian defect (q=4) |
|---:|---:|---:|---:|---:|
| 2 | 7 | 4 | 1 | — |
| 2 | 15 | 11 | 7 | — |
| 2 | 31 | 26 | 21 | — |
| 3 | 4 | 2 | 0 | — |
| 3 | 13 | 10 | 7 | — |
| 4 | 5 | 3 | 2 | 1 |
| 4 | 21 | 18 | 16 | 15 |
| 5 | 6 | 4 | 3 | — |
| 5 | 31 | 28 | 26 | — |
| 7 | 8 | 6 | 5 | — |

Only the rank-one events admit nonzero one-coordinate cancellation. The smaller rank-zero ternary code is recorded, not suppressed. In the quaternary n=5 case the ordinary dot product is NOT appropriate. We also rescaled each column independently by all 3^5=243 coordinate gauges: Euclidean Gram rank 2 occurs 45 times and rank 3 occurs 198 times; no gauge gives one-coordinate Euclidean repair. Hermitian Gram rank is 1 in every case, and each has three equivalent repair vectors. Thus reciprocity here is not an artifact of how the projective columns were normalized.

## 5. Symmetry: Mathieu M12 and the hexacode companion

We used the SLS07 exact incidence automorphism algorithm on the distinct minimum support designs generated in this checkpoint, with full verification that each permutation carries the whole support set to itself. For the ternary S(5,6,12), the exact stabilizer-chain orbit factors are 12,11,10,9,8,1, yielding group order 95040. In particular it is sharply 5-transitive. By the known Witt design uniqueness theorem this is Mathieu M12. We check that every generating support permutation has a linear projective lift on the actual ternary code (not just on its support incidence), and that diagonal lifts of the identity consist of the two common scalars. Thus the full monomial linear code automorphism group has order 190080, the known double cover. The identity-fiber calculation uses a normalized first basis image and checks all choices of remaining basis scalars. This avoids equating the permutation group of a support design with the full code group.

For the hexacode, support permutations are S6 of order 720, since all 4-subsets are present. We check each of the 720 coordinate permutations for a projective lift, with and without field conjugation. Exactly 360 lift linearly, and 360 lift with Frobenius conjugation. There are three common scalars in the identity fiber. Actual linear monomial group order is 1080; semilinear order 2160. The code constraints are stronger than its trivial support design. These calculations independently recover expected known groups; identification is not claimed as new classification. Compare SLS07's binary M24 support/code group order 244823040.

The sequence rule now generates both small and large Witt designs, so the emergence is not peculiar to just one data set. The two Mathieu groups are themselves related to the sporadic-group landscape; this checkpoint does not imply containment of a specific code group in the Monster or construct M12 as a subgroup of the prior Griess algebra.

## 6. Geometry: rootlessness alone is insufficient

The scalar gauge principle admits binary, ternary, and quaternary arithmetic. Their natural code-to-lattice lifts emphasize a distinction not visible in the code balance condition. We compare native real ranks: one real coordinate for a prime field and two real coordinates for the Eisenstein (quaternary residue) lift. No dimension doubling or arbitrary subsequent lift is allowed in this comparison.

- Binary: use the same even unimodular neighbor construction from SLS06/07. The extended Hamming code, rank 8, has roots; binary Golay rank 24 gives the rootless Leech lattice. Both are even and unimodular. (Plain binary Construction A alone instead has roots in the rank-24 case.)
- Ternary: use ordinary real Construction A, L={z/sqrt(3): z in Z^N, z mod3 in C}. Self-duality gives integral inner products and unit determinant since the index is 3^(N/2). The tetracode gives rank4 and least norm1, from its 8 weight-3 words. For ternary Golay every nonzero residue has weight at least 6, so its minimum squared norm is 2, attained by each weight-6 word represented by signed unit entries. Nonzero zero-residue vectors have norm >=3. Root count is 264. The lattice is odd (3e_i/sqrt(3) has norm 3), unimodular, rank12, not rootless. We use only these directly proved invariants, not a claimed new lattice classification.
- Quaternary: use F4 = O/2O for Eisenstein integers O=Z[omega], with omega^2+omega+1=0; conjugation reduces to squaring. Define L={z/sqrt(2): z in O^6, z mod2 in C}, with real pairing 2 Re(sum x_i conjugate(y_i)). Hermitian orthogonality gives integral Hermitian products after dividing by 2, hence the real pairing is integral and even on the diagonal. O with this real pairing has Gram determinant 3; the preimage of the 4^3-word code has index 4^3 in O^6. Scaling by 1/sqrt(2) in real dimension12 cancels its index-squared factor in the determinant, leaving 3^6=729. Its least squared real norm is 4: nonzero code residues have at least four nonzero complex coordinates, each squared magnitude >=1; zero-residue nonzero vectors have at least one entry of squared magnitude >=4. Each of the 45 weight-four codewords has 2^4 norm-minimizing lifts (each nonzero residue admits two units); zero-residue shortest vectors give 6*6=36. Total 756 minimum vectors. This is the standard hexacode lift to the Coxeter–Todd lattice K12, a rootless even integral modular lattice. It is not unimodular.

| branch | native real rank | determinant | least squared norm | even unimodular and rootless? |
|---|---:|---:|---:|---|
| ternary tetracode | 4 | 1 | 1 | no |
| quaternary hexacode | 12 | 729 | 4 | no (not unimodular) |
| binary Hamming | 8 | 1 | 2 | no |
| ternary Golay | 12 | 1 | 2 | no |
| binary Golay | 24 | 1 | 4 | YES |

The standard even positive definite unimodular rank-divisibility theorem additionally rules out any even unimodular lattice in the native real ranks 4 and 12, not merely the specific lifts listed. Among the native-rank solutions, rootlessness by itself would admit both rank12 and rank24, but *even unimodularity plus rootlessness* separates the Leech route. This remains conditional on insisting on those geometric properties, coordinate realizations, and the binary neighbor rather than Construction A alone. We do not claim that no other lifting operations, embeddings, or dimension changes can reach rank24 from the companions.

## 7. Implications for the minimal rulebase

The refined conceptual chain is:
- Iterative collision-free reuse of projective descriptions (finite fields, minimum-rank rule).
- Require a nonzero additive reciprocal pairing with no scalar-gauge bookkeeping: this forces the three field sizes 2,3,4, and explains conjugation.
- Measure perfect description coverage and the possibility of nonzero one-coordinate reciprocal repair (plus track already self-dual zero-defect boundaries). The repair determines the extension, and the dimension balance follows for the four nontrivial true-repair candidates rather than being imposed.
- Compare native-rank self-dual code geometries. Only the binary Golay *neighbor* is both even unimodular and rootless among the resulting branches.
- Use prior SLS03–05 algebra and axis-rigidity framework to get Monster symmetry subject to explicit axioms and known identification theorems.

This further compresses the supplied information: no fixed alphabet size (in this model), no target length, no target separation budget, no supplied parity vector, no separately imposed dimension balance, no reference codewords, no fortunate tie-break. It also reveals a unifying explanation for the emergence of other objects in the same exceptional family. These are mathematical reductions, not a global minimality proof, and the researcher-supplied requirements are still substantial.

Next priority: eliminate or derive geometric evenness/unimodularity/neighbor choice as much as possible *from the same reciprocity principle*; compare code lattice gluing and allowable even unimodular extensions, especially whether the rank12 companion admits a naturally determined pair/glue into dimension24 (K12 is known to embed in the Leech lattice). In the higher-level algebra, continue exploring whether locality and reciprocal composition of description operators force the SLS05 axis/fusion axioms. Avoid just adding constraints that contain the target implicitly. Negative controls and all alternate branches should remain part of the archive.

## Reproduction

From handoff/checkpoint09:
- python field_greedy.py
- python projective_certificate.py
- python verify_projective_certificate.py
- python reciprocity_controls.py
- python exceptional_symmetry.py

All scripts except exceptional_symmetry.py use only the standard library and sibling field modules; symmetry reuses SLS07 and SymPy. Checks include all normalized candidate choices in the finite trajectory proof, all codewords at the four events, scalar gauge controls and exact support permutation groups. The arithmetic scan contains q=8,9,16 as parameter tests, but the executable projective field implementation supports prime q=2,3,5,7,11,13 and q=4; no other field arithmetic was claimed. The all-field pairing theorem and perfect-code classification supply the global scope; computation does not replace them.

## Sources

- R. A. Hill, *A First Course in Coding Theory*, chapter 9, perfect-code classification: https://sites.math.rutgers.edu/~zeilberg/akherim/RHcoding.pdf . See also Y. Bazlov, lecture 10: https://personalpages.manchester.ac.uk/staff/yuri.bazlov/code/notes/lecnotes.pdf ; established prime-power theorem of Tietavainen/van Lint. Parameter restriction is not claimed novel.
- T. Beth, D. Jungnickel, H. Lenz, *Design Theory*, chapter IV, Witt designs and Mathieu groups: https://www.cambridge.org/core/books/abs/design-theory/witt-designs-and-mathieu-groups/8EAB506738374381189264D23764C8F1 . Known uniqueness and identification of the two Witt designs. *Atlas of Finite Groups* for known M12 order/ternary monomial double cover.
- Coxeter–Todd hexacode construction context: https://errorcorrectionzoo.org/c/coxeter_todd . Ternary Golay can also lead to Coxeter–Todd via a mod-9 lift (a different recipe), https://doi.org/10.1109/18.485733 .
- J. Lurie, lecture notes on even unimodular lattices and rank divisibility: https://people.math.harvard.edu/~lurie/282ynotes/LectureI-Weil.pdf . Standard rank-divisibility result.
- SLS07/08 for moment theorem, binary trajectory witness set, and exact comparison method; SLS06 for uniform binary neighbor; SLS03–05 for the Griess/FLM framework.
