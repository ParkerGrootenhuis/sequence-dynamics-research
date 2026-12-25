# SLS14 — Signed description composition and the interaction space are forced

18 December 2026

## Summary in ordinary language

The largest remaining supplied component in SLS13 was the 196,884-dimensional environment in which the Monster acts. Previously we explicitly introduced a system of signed shifts with twelve binary directions, and attached 24 geometric directions to its 4096 states. We also supplied the compatible action of the lattice group on those states.

This checkpoint gives a conditional recognition of that environment from simpler rules. We still begin with the generated Leech lattice. Try to compose descriptions of its residues modulo twice the lattice, with an optional central sign. Require that descriptions of shortest vectors cancel on repetition. There are 300 independent potential binary coefficients describing how squares of these signed descriptions can behave. In both generated coordinate systems the shortest lines give rank 299: only two laws survive. One has entirely commuting descriptions; the other is precisely the noncommuting signed-shift law used in the Monster route. No Clifford matrices are used to find these laws.

Balance of descriptions, and independence of arbitrary choices of signs, rule out the commuting alternative. In that alternative at least 4096 independent states would be required in each relevant sign class; geometry supplies exactly 24. In the noncommuting system a single copy has precisely one state per sign class, so the same balance forces 24 copies. This explains the previously supplied 4096 x 24 = 98,304 dimension. The 300-dimensional sector is the minimal space of quadratic geometric descriptions of shortest lines; the 98,280-dimensional sector is one independent signed symbol per shortest antipodal line.

We then permit an unknown 24-dimensional representation of lattice symmetries on the multiplicity space. We do NOT assume in advance that reversal of all 24 coordinates is compensated by the spin sign. The geometry restricts the multiplicity action to either the natural geometric representation or 24 trivial directions. The latter is ruled out by the same fourth-order scalar reciprocity used in SLS13, provided line squares have nonzero geometric anisotropy. Thus the correct multiplicity representation, and the central reversal identification, also follow.

This is a substantial conditional reduction. It does not establish that ordinary look-and-say generates the state space. The signed associative extension, reversible shortest descriptions, sign-gauge covariance, quadratic geometric descriptions, independent line symbols, zero-order balance, compatible transport, commutative unital metric product with geometrically informative line squares, and fourth-order reciprocity remain supplied principles. We use established facts about Golay, Leech, Conway and the Griess identification as in previous checkpoints. No new claim about historical priority or independent proof of the Monster's order.

## 1. Try every possible signed composition law

Let Lambda be the generated lattice, and V = Lambda/2Lambda. The additive group V is binary dimension n=24. In raw coordinates the lattice is integer L scaled by 1/sqrt(8). Its index in Z^24 is 2^36; HNF gives an integral basis. Let P be the 98,280 distinct nonzero residues of shortest antipodal lines. Their injectivity follows from the minimum norm: if two shortest vectors are congruent and not equal/opposite, the two nonzero half-sum and half-difference lattice vectors have total squared norm 4, whereas each has norm at least 4.

Suppose we lift each additive description to two signed descriptions, with central sign z of order 2. Require associative group composition, so we have a central extension

    1 -> <z> -> Q -> V -> 1.

For any lift g of v, g^2 is 1 or z and independent of its sign. Write g^2=z^f(v). The commutator of lifts of v,w is central (since V abelian), of exponent 2, and defines an alternating bilinear form B_f on V. The identity for the square of a product gives

    f(v+w)=f(v)+f(w)+B_f(v,w).

All coefficients are modulo 2. Hence f is a Boolean quadratic form without constant term. In any basis of V, it has exactly n + binomial(n,2)=300 possible independent coefficients (linear terms count as squares in characteristic two). Conversely any such quadratic form is realized by a central extension: use ordered lifts of basis labels with prescribed squares and central commutators, or the explicit bilinear cocycle consisting of diagonal and one triangular part of the coefficient matrix. Extensions with the same f are equivalent fixing both V and z, since the squares and commutators determine a presentation and all ordered words have a unique label and sign. This construction does not supply the geometric commutator.

Reversibility rule: each shortest description, irrespective of its sign, cancels when composed with itself. Equivalently f(p)=0 for every p in P. This is a uniform constraint on the generated geometry rather than a chosen list of Pauli relations.

Known feasible nonzero solution: q(v)=||v||^2/2 mod 2, induced by the physical lattice norm. Evenness/integrality make it well-defined on V. Its polar form is the lattice inner product modulo 2, nondegenerate by unimodularity. All shortest vectors have norm 4, so q vanishes on P. The zero form also solves the equations.

### Exact rank theorem

For each shortest residue x, form the 300-bit row

    (x_i ; x_i x_j for i<j).

The dot product with the unknown coefficient vector is f(x). square_laws.py calculates these rows using raw HNF residue coordinates, BEFORE any hyperbolic normalization, solves their binary kernel, and only then compares it to the geometric norm form.

| Test set of shortest integer vector shapes | Evaluation rank | Nullity (out of 300) |
|---|---:|---:|
| Eight entries of absolute value 2 | 275 | 25 |
| One entry of absolute value 3, all others 1 | 276 | 24 |
| Two entries of absolute value 4 | 78 | 222 |
| Eight-entry and odd shapes combined | 299 | 1 |
| Eight-entry and two-entry shapes combined | 275 | 25 |
| Odd and two-entry shapes combined | 288 | 12 |
| All 98,280 shortest lines | 299 | 1 |

Both the original cyclic-discovery coordinates and SLS08 length-free greedy coordinates yield the table exactly. Linear rank is 24 and the computed unique nonzero kernel vector in each (different hex encodings) agrees with q. The polar rank is 24. Thus

    f=0 or f=q.

There is no other central signed composition law compatible with reversibility in this model. This is a finite, exact result for the Leech lattice, not a claim for arbitrary lattices. Since the rank computation states an invariant property and the two codes give isometric lattices, no extrapolation about untested isometry classes is needed.

A small reproducible proof certificate is included separately for each code. It contains the raw HNF basis and 299 actual shortest integer vectors whose evaluation rows are independent. verify_square_certificate.py checks each vector's norm and lattice congruences, each label, the basis congruences and determinant, and row rank using an independent elimination order. It does not enumerate the full shell or construct spin matrices. The known nonzero q annihilates every shortest label, so these 299 tests already prove rank exactly 299. All deletions of a row from the chosen witness basis lower its rank; 299 is the minimum number of individual homogeneous linear evaluation constraints that can give rank 299. This is NOT a count of the minimum number of rules needed to describe the Monster.

Controls: any of the three shortest shapes alone leaves many square laws, as do the mixed shape sets shown with rank below 299. No triality, cubic, or Monster table is an input. The 300 unknown coefficients in this section are binary square-map coefficients; their number happens to equal the symmetric-matrix dimension later, since both count degree-two pairs of 24 variables, but the two spaces are different.

## 2. The size of the signed state space from balance

Recover a cross from the SLS13 sum-description operation and its totally singular subspace F in V. It has dimension 12. Write w for the common nonzero norm-8 residue, which belongs to F. Both possible f vanish on F, so its preimage K in Q is elementary abelian rank 13, with distinguished central sign z. All these facts are available before selecting a signed-shift representation.

On the even side, use one independent real line symbol E_p per shortest antipodal label p, with geometric sign character on K given by the parity of the inner product B(p,v) for v in F (trivial on z). This describes relative parity of the geometric labels. In the nonzero square-law branch it will become precisely the conjugation character of a signed lift of p. We allow this geometric even action in the test of either square law rather than assume that the unknown extension already induces the geometric form by commutators.

Character labels of K form a binary space. Let chi be a z-positive character whose induced character of F is odd on w, that is chi(w)=-1. This statement is independent of the choice of lift of w since chi(z)=1. All 2048 such characters occur with exactly 24 even shell lines.

Proof in standard cross coordinates: w is the class of 8e_i. A shell line with inner product odd against w must have odd integer coordinates, hence shape (-3,1,...,1) with signs given by a codeword c. Modulo 4 every coordinate equals (-1)^(c_j), independently of which coordinate has magnitude 3. A frame line 4(e_i-e_j) tests c_i+c_j modulo 2. Thus a character is determined exactly by c modulo complement; these relative signs determine c up to all-one. With 4096 codewords and 24 distinguished positions there are 2048 characters, each with 24 lines, and all are odd on w. The frame lines span F, so no further character distinction is needed. The SLS13 transitivity/cross result supplies the same count for any recovered cross.

Now consider an unknown finite real orthogonal representation R on which z acts negatively. Require covariance under every sign gauge

    g -> z^lambda(v) g,  lambda in V*, v the image of g in V.

These are all automorphisms of the extension fixing the quotient and z. Covariance means an orthogonal intertwiner exists for each, with no prescribed matrix. This is the assumption that an arbitrary choice of sign of each additive generator cannot change its description theory. Every gauge here reflects a linear change of lifts that preserves composition.

Zero-order reciprocity: for a compatible triple chi, psi, chi*psi of K characters, with chi as above and psi negative on z, require all three multiplicities equal. This is the order-zero version of the scalar comparison of SLS13: the scalar trace of the identity in each character space is just its dimension. Nothing about pairings of individual basis vectors is specified. It is important that chi is chosen using geometric oddness against w, not by presuming that its multiplicity already matches that of R. Since chi(z)=1, both remaining characters are z-negative. The required dimension is measured to be 24, not supplied.

### Eliminate the commuting branch

If f=0, the commutator is trivial and Q is an elementary abelian group of rank 25. Its real representations diagonalize into ±1 characters. The z-negative characters form an affine copy of V*, of size 2^24, and the sign gauges act transitively on them. Covariance forces every such character to have the same nonnegative integer multiplicity l. Each negative character of K extends to exactly 2^(24-12)=4096 such characters of Q. Its multiplicity in R is therefore 4096*l. Balance requires 4096*l=24, impossible. l=0 also fails.

Thus the nonzero square law is forced by reversibility, sign-gauge covariance and character balance. Noncommutativity need not be assumed separately. If covariance were omitted, one could arbitrarily select a character extension for each negative K character and take 24 copies, so balance alone would not eliminate this abelian branch. If balance were omitted, the full negative character sum of the commuting extension would be covariant. These are explicit obstructions to dropping the individual principles in this particular model.

### Construct and recognize the surviving representation

For f=q the polar form is nondegenerate, and the singular F has half the dimension, so q is hyperbolic. Choose a hyperbolic basis as in SLS02 (a computational choice, not part of the rule). Ordered lifts X_i,Z_i have square 1, commute within each type, and have X_i Z_j = z^[i=j] Z_j X_i. On functions of 12 binary labels, shifts X and signs Z give a representation S on which z=-I. Its dimension is 2^12=4096. These 2^24 signed shift monomials form an orthogonal basis of End(S) for the Hilbert-Schmidt metric by trace (a nonzero shift has diagonal zero, a nontrivial phase sums to zero). Hence the real group algebra sector with z=-1 is exactly Mat_4096(R), and every orthogonal negative module has the form S tensor M for a real multiplicity space M. Equivalently, choose simultaneous Z eigenvectors: X moves one joint character to every other, and the relations fix the action.

On K every negative character of S occurs once, by the same shifts argument (choose hyperbolic coordinates with F the Z-span). Therefore the dimension of M is forced by balance to be 24, giving

    dim R = 4096 * 24 = 98,304.

This is stronger than choosing 24 copies at the outset; it also excludes the commuting extension. The orthogonal signed-shift action is forced up to equivalence. Existence is supplied by the explicit shift/sign construction, and its gauges are inner because the nondegenerate polar form identifies V with V*. Thus covariance is automatically satisfied in this branch.

sector_forcing.py uses the raw lattice signs against F (no hyperbolic basis or signed-shift representation), and gets the same character counts for a standard and four randomly recovered crosses per coordinate model. Nontrivial characters trivial on w have shell multiplicities 64 (759), 0 (1288); the trivial character has 552. The odd-on-w classes all have 24. All ten tested crosses are recovered via shortest sum descriptions, with the expected 46 ordered decompositions and 24 norm-8 lines. The rank-12 F and w are computed. The script computes the impossible 4096 divisor for the abelian branch and the derived sizes (no input capacity 98,304 or 196,884 needed).

## 3. The even description space

In the minimal real metric realization of quadratic descriptions of shortest lines, give two lines alpha,beta the Gram value 2(alpha.beta)^2. Choose no coordinates in the definition. The matrix description P_alpha=alpha alpha^T has precisely this Gram value under the metric 2tr(AB). Its span is all symmetric operators on the real Euclidean lattice space H: choose a recovered orthogonal cross, and use the two shortest half-sums of each pair of cross representatives. The difference of their projectors gives every off-diagonal symmetric matrix direction, and their sum gives each pair of diagonal directions. Three distinct directions suffice to recover an individual diagonal from pair sums. Thus the Gram rank is n(n+1)/2=300, and any minimal realization with that Gram is equivalent to Sym(H). A realization with additional invisible dimensions is not minimal for this descriptor Gram; choosing quadratic descriptions and their Gram is still an explicit principle, not derived from the earlier collision algorithm.

The other even sector has one independent signed line symbol per shortest antipodal residue, 98,280. After section 2 it can be canonically realized inside the signed group algebra (z=-1 quotient) as the span of those signed lifts whose labels are in P, with inner product set so each chosen lift has squared norm 2. The conjugation action on E_p is (-1)^B(v,p); a change of chosen sign for E_p is merely a basis gauge. The even quadratic sector is acted on by ordinary lattice isometries and trivially by Q. The unit direction is the isotropic sum of quadratic descriptions. In reference integer coordinates both runs verify sum_(shortest lines) v v^T = 131040 I, or physically 16380 I. This isotropy also follows from code signs and coordinate transitivity. Use u=I/4 as in the previous normalization.

The dimension of the assembled space is now computed from the selected descriptions:

    W = Sym(H) + E + R.
    dim W = 300 + 98,280 + 98,304 = 196,884.

The last two sections derived the odd dimension from the symmetry rule. We have not proved that no other choice of what constitutes an even description is possible. Metric scales and unit normalization are conventions inherited from the cited Griess identification.

## 4. The unknown multiplicity representation

We next remove the specific action of the lattice group on M as a supplied matrix representation, and even postpone the simultaneous reversal quotient. Let G=Aut(Lambda)=Co0 and let N be the orthogonal normalizer of Q on S. Every g in G acts on V preserving q. Each such action has a lift T in N: it preserves the square and commutator presentation in section 1, and the unique negative irreducible representation is equivalent to its transport by the resulting automorphism. The intertwiner can be orthogonal. The kernel of the induced map N -> O(V,q) is exactly Q, since a label-fixing transport is a gauge (inner by nondegenerate B), and the remaining endomorphism commuting with all of Mat_4096(R) is a scalar sign.

Use the full transport group

    Ghat = {(g,T): g in G, T in N with the same action on V}.

We let it act on A via g A g^T and on E via conjugation of signed lifts by T. Require the unknown R representation to extend its Q action to Ghat. The map to G is onto with kernel (I,Q). In R = S tensor M, compare the transport operator of (g,T) with T on S. After division by T the result commutes with Q. Its commutant is I tensor End(M); hence the action is T tensor rho(g) for an orthogonal representation rho of G on M, since the multiplicity operator is trivial on the kernel and respects multiplication. Here dim M=24 by section 2. We have not required rho(-I)=-I and have not divided Ghat by the simultaneous reversal (-I,-I).

### 4.1 The only two possible actions

Let D_C be the sign-code subgroup, and P_C=M24 the coordinate permutations, so their semidirect product is the standard monomial subgroup. A character of D_C is a coset of the Golay code in binary coordinate space, by self-duality. It is negative on the all-coordinate flip (-I) exactly when the coset is odd. All odd cosets have unique singleton or triple representatives: the 24+2024=2048 such supports are pairwise inequivalent since differences have weight at most six, and exactly half of the 4096 characters are odd. The even characters have classes represented by the empty, pair and tetrad supports. The 276 pairs are distinct and inequivalent to tetrads. The remaining 1771 classes are all represented by tetrads, as every even word has distance at most four from the extended code (punctured perfection and parity repair). These character sets are single M24 orbits by 4-transitivity, with distinct sizes 1,276,1771 and 24,2024. Exact signatures of all these supports were verified in both codes.

Decompose M into the plus and minus eigenspaces of rho(-I), which are invariant as -I is central. On a nonzero minus space the dimension is at least 24 because weights in the odd character orbits have equal multiplicities. Therefore if the minus space is nonzero, it is all of M, and contains the 24 coordinate characters once each. Choose a unit vector in the first coordinate character line and transport by coordinate permutations. Its point stabilizer is the simple M23, which has no nontrivial real sign character, so this gives a well-defined basis. Thus rho is the ordinary signed coordinate action on the entire monomial subgroup.

If the minus space is zero, dimension 24 forbids every nontrivial even character orbit, so D_C acts trivially. Its normal closure in G is all of G: it contains the center and has nontrivial image in the simple quotient Co1. Consequently rho is the trivial action on all 24 dimensions.

For the minus case we still must show the monomial action extends uniquely to the whole group. Use the known Conway generation theorem that the monomial subgroup and a sextet involution generate G. Let J be this involution, with each block J_4/2-I_4, one block negated (J_4 here all-ones). Let D_even be code sign changes of even parity on the first tetrad; every tetrad has the same parity since the union of any two tetrads is an octad in the self-dual code. On every block a diagonal sign matrix from D_even is either scalar or has two signs of each kind, and conjugation by the Hadamard-like J block gives a monomial matrix. The conjugate is a lattice isometry and therefore in the monomial subgroup. The 24 coordinate characters restricted to D_even are all distinct: if two were equal, e_i+e_j would belong to the annihilator C+span(tetrad mask). This is impossible by the minimum weight 8, since the sum of the pair and the tetrad has weight at most six and is nonzero. The code projection onto a tetrad is surjective, so D_even has index two.

Because rho is already known on D_even and its J conjugates, J^(-1)rho(J) commutes with D_even, hence is a diagonal matrix of signs. Since rho(J) and J are involutions, that diagonal matrix commutes with J. All entries of the J blocks are nonzero, so the signs are constant on each tetrad. For any coordinate permutation p in the sextet stabilizer, pJp^(-1)=dJ with d the sign change on the union of its old and new distinguished tetrads, or identity. Such d belongs to D_C. Applying rho shows the diagonal sign matrix must commute with the sextet stabilizer. It is transitive on the six tetrads (unique sextet of each tetrad plus 4-transitivity), so the sign is constant globally. Thus rho(J)=+J or -J. Since the monomial group and J generate, rho(g)=chi(g)g for all g, with chi a sign character. The character is trivial on the center and so factors through simple Co1; it must be trivial. Consequently rho is orthogonally equivalent to the natural action on H. This avoids use of an imported character table or a uniqueness claim based only on degree lists.

The 2048 conjugates of all even-tetrad sign changes were checked exactly for the actual sextet in both generated codes, including that their sign masks lie in C and that their permutations preserve C (verified on a code basis). The restricted 24 characters are distinct. Thus at this point the entire ambiguity is natural 24D action versus 24 trivial directions, not an arbitrary unknown representation.

### 4.2 Fourth-order reciprocity excludes the trivial action

We use the same unknown unital commutative Frobenius product, compatible transport symmetry, and non-scalar E_v^2 requirement as SLS12-13. Choose one of their whole-character triples, with U the 24-dimensional z-positive odd shell character and V,W the two negative spin characters, each of dimension 24. Common zero sector Z has dimension 852. Balance alone has not distinguished the two possible actions. We show the trivial action on M fails SLS13's cubic-contraction rule.

The even representation arguments of SLS05, SLS11 and SLS12 do not involve the multiplicity representation. Thus the even shell square and triangle formulas still hold:
    E_p^2=(1-s)I/6+sP_p,   s!=0,
    E_p E_q=k epsilon(p,q) E_(p+q) on neighbor pairs.
If M is trivial, A acting on R must be trace(A)/6 times identity: Q invariance reduces it to End(M), G invariance makes the matrix input functional proportional to trace (the symmetric tracefree part has no invariant vector; sign-code and coordinate permutation invariance suffice), and the unit fixes the coefficient. Similarly E_p acting on R is D tensor Q_p for a single real symmetric matrix D in End(M). Q covariance forces the indicated Pauli factor, and lattice line transitivity makes its coefficient matrix constant because M is trivial; Frobenius makes it symmetric. Write ell=tr(D).

In the same reference triple as SLS13, use raw spin and shell basis norm squared 2. The centered sum of squares Z_U is 4s times the sum X of all symmetric off-diagonals; Z_V is 2ell times the sum Y of frame contrasts; Z_W is 2ell times the sum B of frame sums. Centering means subtracting the component along I; the unit gives 4I in each uncentered trace. These facts use only the even formulas and traces of E_p acting on the spin character, whose signs on frame pairs were verified in SLS13. Their squared norms must match (degree 2), so
    4416s^2 = 1104ell^2,  ell^2=4s^2.
In particular ell!=0. Let L_i(z) act on channel i by multiplication by the zero-channel vector z. Since Z_U is a traceless matrix, L_V(Z_U)=0. On U, however, L_U(Z_V)=ell*k*(J_24-I_24) by the shell triangles as in SLS13, with J_24 the all-ones matrix. Comparing the squared norms of these two operators is a fourth-order scalar contraction of the cubic. It forces k=0.

Consider the mixed cubic on U x V x W. For every shell basis vector in U, the action between the two spin characters is the SAME D, up to a sign from the lift. Thus the tensor is separable along U: in orthonormal bases it is proportional to v tensor D with all 24 entries of v nonzero. Its reduced Gram on U has rank 1, since D is nonzero. The three reduced Grams are positive semidefinite with common trace (the total squared tensor norm). The fourth-order purity comparison tr(Gram_i^2) forces each to have rank 1: for a positive semidefinite matrix with positive trace, equality of trace squared and sum of squared eigenvalues holds exactly at rank 1. The Gram on V is proportional to D D^T. Hence D has rank 1. Since D is real symmetric,
    tr(D^2)=ell^2=4s^2.

Finally compare the squared Hilbert-Schmidt norms of the entire Z x channel x channel cubic (degree 2). As in SLS13, for U this is 8+184s^2+276k^2=8+184s^2. The first term is scalar matrix action; the 184 term comes from 24 centered line squares, each of squared norm (92/3)/4, in the metric 2tr and orthonormal channel coordinates. With k=0 the frame contributions vanish. For V the scalar matrix contributes 8 (the unit direction) and the 552 frame line directions contribute (1/2)tr(D^2) each, since their squared norm is 2 and their action on V is +/-D. Thus its norm is
    8+276tr(D^2)=8+1104s^2.
They differ by -920s^2, impossible for s!=0. This uses only a few instances of the same scalar graphs already imposed in SLS13. No exchange map or individual pairing, and no claim that spin purity alone would suffice. trivial_branch.py verifies the numerical coefficients symbolically, and verifies the Gram-purity formula on examples of rank 1, 2, 3 and 24; the general rank implication is the positive-eigenvalue proof above.

The trivial action is excluded even though it has the correct dimension. The only remaining action is the natural geometric rho, as in section 4.1. Thus (g,T)=(-I,-I) acts trivially on all W; the other central sign (I,-I) acts negatively on R. The quotient by simultaneous reversal used previously is now the derived kernel: on the R=H tensor S sector, an orthogonal tensor product is identity only when both factors are scalar with the same sign, so the kernel consists exactly of (I,I),(-I,-I). The full compatible centralizer is then the inherited group 2_+^(1+24).Co1.

Remark on scope: invariance under this full transport group is required throughout; we construct its intrinsic meaning but do not derive invariance under all these transports from the missing-XOR rule. Likewise, the scalar permutation condition is still an independently chosen consistency postulate.

## 5. Join to Checkpoint 13: the current route

All representation and metric hypotheses of the SLS12 six-parameter family and SLS13 whole-character moment proof have now been recovered in the model above (unit normalization still fixed, the nonscalar condition still required). Applying that established proof gives the product family

    (s,a,c,d,k,t)=(s,s,eta*s/8,-eta*s/4,eta*s,s), eta=+1 or -1,
    s != 0.

It equals a nonzero Griess component plus the canonical spin-factor component, up to an overall sign gauge on E. Its orthogonal automorphism group is the Monster by the inherited Griess/FLM identification and SLS10 theorem. The s=0 spin factor remains a genuine obstruction: it has far more continuous symmetries, so a requirement that a shortest description's square retain geometric information is essential in this formulation. It has not been derived from counting alone.

Here is the consolidated logical route:

    collision-avoiding descriptions -> perfect repairable codes
    -> choose the rootless even unimodular neighbor -> Leech lattice
    -> shortest-line residue and cross descriptions
    -> reversible signed extension (two possible laws)
    -> gauge covariance + zero-order balance (one law; 24 copies)
    -> quadratic and signed-line descriptors (300+98280+98304)
    -> unknown multiplicity action (two possibilities)
    -> fourth-order scalar reciprocity (natural action, non-scalar product forced)
    -> Griess product family -> Monster.

The actual six-generator executable construction from SLS10 remains available. This checkpoint is a recognition result that makes the state-space input less specific. The 24 and 4096 factors, the nonzero Clifford square law, the geometric multiplicity action, and the compatible reversal quotient no longer have to be independently chosen. The cross/character balance principle and the signed-extension and descriptor assumptions take their place. This is progress in explanatory compression; input counts cannot be converted into a percentage of total rulebase size. The experiment makes no prediction of the full Monster from an arbitrary simple starting string.

## 6. Next research directions

- Reduce the two-stage rule further: can the collision-avoidance process intrinsically create an associative signed composition and the metric on its quadratic descriptions? In particular, obtain the square-reversibility condition as a consequence of recursive description equivalence.
- Investigate a unified principle of consistency that produces both dimension balance (order zero) and higher-order contractions, rather than choosing their depth after knowing the answer. The wrong-sign example in SLS13 is a useful calibrated obstruction through order 3.
- Explore whether geometrically informative line squares and transport covariance are forced by the same description principle. A universal spin factor remains allowed if geometry is forgotten, so any claimed fully automatic construction must address it explicitly.
- Test alternate lattices/description types against precisely the same signed and balance rules, using the failure branches from earlier checkpoints as controls. We have a successful conditional Leech result, not a general uniqueness theorem for all possible initial grammars.

## 7. Reproduction and source facts

From handoff root run each of these with Python 3.10+ (NumPy and SymPy), with no flag and with --greedy:
- checkpoint14/square_laws.py (raw residue rank, writes certificate)
- checkpoint14/verify_square_certificate.py (299-witness verification without full shell enumeration)
- checkpoint14/sector_forcing.py (cross characters, moments, monomial/sextet checks)

Also run checkpoint14/trivial_branch.py (symbolic obstruction, no lattice regeneration necessary). All seven completed runs pass. Scripts use earlier code generation and geometry, but never read existing Monster matrices, tables, or precomputed character multiplicities. Reports, logs and certificates included. One initial assertion in trivial_branch.py compared factored symbolic expressions structurally; this was changed to an expanded zero check, successful rerun archived. No mathematical coefficient changed.

Standard facts used as inputs (as in earlier checkpoints): uniqueness of the Leech lattice; M24 coordinate group, M23 point stabilizer simplicity, ordinary transitivity, Co1 simplicity; full Conway monomial/sextet generation and rank-four orbit theorem for crosses; the existing Griess/FLM identification and Monster automorphism result. See Robert A. Wilson, The Finite Simple Groups, chapter 5 lecture notes, https://webspace.maths.qmul.ac.uk/r.a.wilson/FSG/notes5.pdf ; ATLAS of Finite Group Representations M23, https://brauer.maths.qmul.ac.uk/Atlas/v3/spor/M23/ ; the precise algebra identification and prior sources in checkpoints 03/04/10/12/13. Central extension, real matrix algebra and multiplicity arguments were proved directly above, as was the special 24-dimensional uniqueness argument using the inherited group facts, without relying on a character table. The literature may contain related standard representation-theoretic descriptions. This checkpoint does not assert priority for the rigidity formula or construction, and should be independently reviewed before any publication.
