# Checkpoint 20 — All commuting contexts, closed join order, and linear completeness

18 December 2026

## Summary

The remaining question from checkpoint 19 was whether a compatible geometric context must be chosen by hand, and whether a different context could make K12 pass. This checkpoint gives three substantial results and a necessary correction to an overly strong interpretation of the earlier local test.

* Exhaustively enumerate all 151,470 maximal totally singular subspaces of the generated K12 binary norm geometry. With all shortest probes in each subspace, none separates its 378 shortest lines. There are 46,170 contexts admitting a positive reciprocal count plateau, but none separates the shell. The best separation overall is 357 signatures, and the best among plateau contexts is 348, attained by exactly the 1,701 previously found collision contexts. This also excludes every smaller mutually commuting set of shortest probes, since it is contained in a maximal context.
* Derive commutation from a closed join comparison: for two symmetric projectors P,Q, tr(P^2 Q^2)-tr(PQPQ)=||PQ-QP||_HS^2/2. Thus equality of the two orderings enforces commuting joint descriptions. All orders of words with at most three symmetric factors have the same trace. The first possible order-sensitive closed trace has four factors. Exact verification covers all 71,253 distinct K12 shortest pairs and all four sign choices, and ten sampled Leech contexts. This provides a shared mathematical form with the earlier recursive closed-contraction test, although the two different fourth-order calculations must not be conflated.
* A deliberate counterexample: K12 CAN recover complete finite-line separation within the same commuting context if allowed longer geometric probes. This survives even if all representatives of each ambiguous binary residue are pooled into a single invariant descriptor. Among the 46,170 positive plateau contexts, 27,540 then separate all shortest lines. Thus commuting compatibility and finite-line separation by unrestricted probes cannot by themselves select Leech.
* Strengthen the information-completeness test to require linear reconstruction of the previously measured quadratic descriptor space from a single scalar sign context. The entire scalar algebra of one maximal commuting context of a nondegenerate binary sign law in rank 12 has 64 independent channels. K12's quadratic geometry has rank 78. No injective linear encoding exists, independently of which shortest or longer probe representatives are selected. Leech has rank 300 and 4,096 scalar channels; all ten tested collision contexts already span its quadratic geometry via 552 shortest probes. The same rank comparison excludes the rank-eight and ternary Golay geometries if a nondegenerate scalar-sign context is required. The assumption that the whole quadratic descriptor space must be linearly observable in ONE scalar context remains supplied, and is stronger than finite-shell separation.

The fourth-order comparison makes commuting compatibility a consequence of a particular uniform closed-join equality. The new dimension obstruction addresses a real counterexample rather than hiding it with a shortest-probe restriction. We have not derived the need for the particular linear encoding requirement, nor a fully autonomous recurrence from a short string. The previous algebra recognition and Monster construction remain inherited.

## 1. Search all possible maximal commuting K12 contexts

Generate K12 as before, from the hexacode native Eisenstein lift. Its mod-two residue space V has rank 12. The independent reversible square-law computation of CP14/15, verified again, leaves a one-dimensional space of Boolean quadratic forms vanishing on all shortest lines. The nonzero form is q(v)=||v||^2/2 mod 2, with nondegenerate polar form B (the integral Gram form modulo two). The previous sign-balance test admits precisely this law in the K12 branch. It is split, because the earlier frame contexts have totally singular dimension six; the program independently computes six hyperbolic pairs.

A reversible sign probe has q(v)=0. Two such probes commute in the negative sign representation precisely when B(v,w)=0. Their linear span is totally singular by the polarization identity. The following exhaustive generator avoids choosing initial crosses, probes or physical coordinates.

### 1.1 Complete enumeration by projection and alternating graphs

Find hyperbolic coordinates V=X+Y with X,Y of rank h and q(x,y)=x dot y. For K12 h=6. Let F be a maximal totally singular subspace of rank h. Let W be its image under projection onto Y, dimension d. Its intersection U with X is contained in W's annihilator by the isotropy condition, and both have dimension h-d. Thus U=ann(W). The remaining part of F is a graph from W into X/U, naturally dual to W. Singularity of every vector requires this map be alternating (symmetric with zero diagonal in characteristic two). For each W there are exactly 2^(d(d-1)/2) choices of the matrix.

Enumerate every W once by its reduced row-echelon binary basis. Choose every alternating matrix by its upper triangle, build basis for F from ann(W) and the graph lifts. The data determine F uniquely, so there are no duplicates. This is independently checked via brute enumeration of all singular subspaces for hyperbolic ranks two, four and six, giving respectively 2, 6 and 30 maximal contexts. The projection-dimension counts for K12 are:

| Projection rank d | Number |
|---:|---:|
| 0 | 1 |
| 1 | 63 |
| 2 | 1,302 |
| 3 | 11,160 |
| 4 | 41,664 |
| 5 | 64,512 |
| 6 | 32,768 |
| Total | 151,470 |

Equivalently the total is 2 times the product of (1+2^i) for i=1,...,h-1. We check both formulas, and every generated basis spans 64 labels satisfying q=0. All 1,701 first-collision contexts of CP19 occur in this enumeration.

Every *smaller* totally singular subspace is contained in some context of the enumerated form. In the split coordinates, project it onto W in Y, and enlarge its intersection with X by the whole ann(W). The enlarged subspace stays singular, and its dimension is d+(h-d)=h. Thus searching maximal contexts suffices to exclude equality or separation by any subset of commuting shortest probes: additional probes can only refine signatures.

### 1.2 Evaluation, independent checks, and results

For each F, compute the character of every shortest line by its pairing against a basis of F. Since F is maximal isotropic with nondegenerate polar form, its annihilator is itself, so exactly the shortest lines in the zero-character fiber are the allowed commuting shortest probes. Use the full squared-overlap signatures against all of them, and apply the CP15/19 collision residual. Apply the CP17 positive plateau test to the same 64-entry character count table. No predefined w or first-collision class appears in either test.

The 12 measured strata are listed in all_contexts.log and the saved JSON with an explicit basis witness for each. The full table is:

| Shortest probes | Positive plateau (count, exception rank) | Distinct signatures | Unordered collisions | Number of contexts |
|---:|---|---:|---:|---:|
| 0 | (6,0) | 1 | 71,253 | 1,944 |
| 6 | none | 57 | 1,266 | 10,206 |
| 6 | (6,5) | 54 | 1,458 | 25,515 |
| 9 | none | 234 | 252 | 30,240 |
| 12 | none | 291 | 87 | 34,020 |
| 12 | (6,5) | 186 | 219 | 17,010 |
| 18 | none | 63 | 1,260 | 567 |
| 18 | none | 162 | 324 | 8,505 |
| 18 | none | 183 | 240 | 13,608 |
| 21 | none | 357 | 21 | 7,776 |
| 30 | (6,5) | 348 | 30 | 1,701 |
| 36 | none | 207 | 171 | 378 |

No context attains the target of distinguishing all 378 shortest lines. The number of positive plateau contexts is 46,170, all with count 6, and 105,300 contexts have no eligible plateau. The best line separation among positive plateau contexts is 348; exactly the old first-collision family attains it. Thus one could select those particular frames by maximizing that completeness measure among plateau contexts rather than choosing a geometric seed. Their incompleteness remains.

The exception rank 0 rows are special: the whole nonzero character quotient has rank six and already permits reciprocal triples, so the CP18 missing-triple repair trigger does not fire on those rows. Plateau presence alone is not identical to requiring an extension. Exception rank five is the codimension-one case that triggers it.

Verification: independently check the count of incidences of a shortest label in maximal contexts. Each singular point lies in 4,590 contexts (split orthogonal quotient of rank ten); each independent commuting pair lies in 270 (quotient of rank eight). Summing the recorded probe counts and unordered probe-pair counts gives respectively 1,735,020 and 11,073,510, matching independent character pair computations. Verify all 12 basis witnesses using their actual Gram entries and directly building full squared-overlap arrays. Small rank brute-force enumeration and projection-dimension combinatorics give separate checks on list completeness. The computation uses all 151,470, not a sample.

### 1.3 Arbitrary Leech contexts as negative control

The same hyperbolic graph parameterization applies to rank 24. The number of maximal singular contexts is 351,678,650,799,042,888,750. Exhaustive enumeration here is impractical; we do not claim it.

Sample 24 contexts independently in each generated coordinate model using fixed random seeds. To make each draw uniform over the full set, choose projection dimension with weights equal to the Gaussian binomial count times the number of alternating matrices, choose a subspace W by a uniformly drawn ordered independent basis then reduce it, and choose the alternating matrix uniformly. Each W has the same number of ordered bases at fixed dimension, so the sample has the desired distribution. The estimated conclusion is limited to 48 draws. Every draw had incomplete shortest-line separation and none admitted a positive count plateau. The ten special collision contexts found earlier all pass. This stresses why context selection cannot be ignored: a generic maximal commuting context is usually not one of the successful ones, but the sample does not determine the frequency or classify all Leech contexts.

## 2. Commutation as a fourth-order closed join equality

The CP15 tensor comparison was based on order-independent closed descriptions. Here we implement an elementary version of exactly that comparison on sign projectors.

In the associative central sign model, a reversible label p is represented on the negative spin space by a real orthogonal involution T_p. It is symmetric. The two sharp alternatives have projectors

    P_p,s = (I+s T_p)/2,  s in {+1,-1}.

For any two real symmetric projectors P,Q, cyclicity of trace gives

    tr(P^2 Q^2) - tr(PQPQ) = (1/2) ||PQ-QP||_HS^2 >= 0.

Proof by expanding the squared Hilbert-Schmidt norm of the commutator, using (PQ)^T=QP and cyclic trace. Equality is exactly commutation. One need not explicitly demand that signs commute if one demands these two closed joins evaluate equally. The sharp joint sign table then exists: commuting projectors multiply to projectors onto the common eigenspaces. Their products for complete sign assignments are orthogonal and sum to identity. If two projectors fail to commute, there cannot be an exhaustive sharp joint table with the prescribed marginal projectors, since sums of orthogonal joint projectors commute. The underlying sharp-observable compatibility theorem is standard; see for example Paul Busch, *Qubit Uncertainty Tutorial*, https://www.cs.ox.ac.uk/qcs2019/tutorials/busch.pdf , discussion of projection-valued joint measurability. Our point is its role as a specific closed-order comparison in the proposed recurrence, not novelty of this general result.

For any real symmetric matrices, every permutation of at most three factors in a trace gives the same value: cyclicity deals with two factors and cyclicity plus transposition gives all six permutations of three. Thus an arbitrary permutation-invariance test of closed words cannot detect noncommutation below four factors. This statement concerns closed traces, not open products or comparisons of other descriptors.

For distinct reversible binary labels, T_p T_q = (-1)^B(p,q) T_q T_p. Normalize trace by the spin dimension. If B=0, the closed comparison residual is zero. For B=1, [P,Q]=st T_pT_q/2 with T_pT_q orthogonal, giving normalized residual 1/8, independent of s,t. More explicitly both P^2Q^2 and PQPQ have normalized trace 1/4 when the distinct labels commute and are independent. For an anticommuting pair the latter trace is 1/8. These statements are independent of the multiplicity copies because normalized trace cancels them.

This is a fourth-order comparison in projection factors. It is distinct from the degree-four comparison in CP15/17's Griess cubic coefficients; they use the same generic closed-order equality principle, not the same degrees or the same operators.

### 2.1 Exact trace computations

Compute in the signed monomial algebra T_(x,y)=X^x Z^y, with multiplication rule

    T_(x,y) T_(a,b) = (-1)^(y dot a) T_(x+a,y+b).

The normalized trace is 1 on identity, zero on every nonidentity term. Multiplying the unnormalized projectors (I+sT_p) gives integer trace numerators with denominator 2^k at length k. No large dense spin matrix is needed. Verify all 71,253 unordered distinct K12 shortest pairs and the four sign choices. The counts are 41,013 commuting pairs and 30,240 noncommuting pairs, all exactly matching the zero/nonzero fourth-order residual. As an independent check, construct explicit 64x64 real shift/sign matrices for a commuting pair and an anticommuting pair, obtaining normalized traces 1/4,1/4 and 1/4,1/8, respectively. All six orderings of 1,000 randomly selected three-factor traces agree, as guaranteed by the proof.

### 2.2 The trace obstruction to adding a new shortest probe

Every actual shortest-probe set of the recovered K12 or Leech collision contexts spans its binary subspace. Consequently any shortest label outside it has a nonzero commutator with at least one existing shortest probe, witnessed by the fourth-order residual. The number of conflicting existing probes per candidate is measured, not assumed:

| Geometry | Number of conflicting existing probes | Number of candidates |
|---|---:|---:|
| K12 | 0 | 30 |
| K12 | 10 | 96 |
| K12 | 15 | 192 |
| K12 | 16 | 60 |
| Leech | 0 | 552 |
| Leech | 256 | 48,576 |
| Leech | 276 | 49,152 |

The K12 distribution holds in all 1,701 first-collision classes. The Leech distribution holds in all ten tested classes. Explicit trace witnesses for each positive conflict count in every context agree. Since the existing spans are maximal totally singular, no shorter probe outside the measured lists can be added while retaining all order-equality comparisons on a single context.

The comparison is meaningful only for descriptions we want to join into one simultaneous sharp table. Applying it indiscriminately to every pair of labels in the whole spin space would rule out both K12 and Leech. The choice to seek such a joint table and to preserve it while extending the context is a remaining modeling condition. A global system using contextual or non-sharp observables is not excluded by this proof.

## 3. A stronger falsification: use longer probes inside the same context

Checkpoint 19 and section 1 only used shortest probes. Yet the first-collision vectors themselves are also reversible labels: their squared norm is eight in K12, so q=4 mod2=0. If their residues lie in F, they commute with the same context. Why would the rule forbid them? We tested this directly rather than presume they are inadmissible.

Catalog all first collision norm-eight vector classes generated from shortest pairs. In every one of the 1,701 K12 collision contexts, there are 33 such classes inside the context, each with six lines. Adding all their 198 individual squared-overlap probes to the 30 shortest probes separates all 378 lines. The same sign context survives, as all the residues lie within it.

Objection: several distinct geometric representatives carry the same sign label, so individually exposing them may be an illegitimate new distinction. To remove that objection, pool each class without distinguishing representatives. Use either the sum of their squared overlaps or the entire sorted multiset of squared overlaps for each residue. Both are invariant under all independent permutations within each class. The pooled sum and multiset each still separate all 378 lines for all 1,701 original contexts.

Exhaustively test the multiset pooling across all 46,170 positive plateau contexts:

| Shortest probes | Longer residue classes | Distinct signatures after pooling | Number of contexts |
|---:|---:|---:|---:|
| 0 | 63 | 189 | 1,620 |
| 0 | 63 | 378 | 324 |
| 6 | 57 | 378 | 25,515 |
| 12 | 51 | 351 | 17,010 |
| 30 | 33 | 378 | 1,701 |

Thus 27,540 contexts pass finite-line separation and positive plateau after pooling. Of those, 27,216 have the codimension-one exception span and therefore the CP18 missing reciprocal trigger; the other 324 have exception span zero and already possess reciprocal joins under that test. K12 is a counterexample even to the stronger idea that using pooled compatible longer geometric probes and reciprocal descriptions suffices. This is the principal limitation of the unmodified collision rule.

Note also that all 2,079 nonzero singular K12 residues are already represented by either a shortest line (378) or a first-collision class (1,701). The sets are disjoint by CP19's collision-bound theorem or direct enumeration. Every maximal singular context has exactly 63 nonzero residues; all are available from the first two levels, and the sum-pooled or multiset-pooled tests are complete at these chosen levels. This observation suggests that the distinction problem is not missing binary labels within the context; it is the kind of information that these labels must carry.

## 4. From finite distinction to linear completeness

We propose a stronger criterion that uses an already present object, the quadratic description space (CP14/16). The first nonconstant orientation-independent geometric moments are degree two. Let E be the linear space spanned by the projectors p p^T of all shortest lines. The rank is measured from the generated shell. If a context serves as a complete linear description of the geometry, then an injective linear map from E to the scalar observations in that context must exist.

This is stronger than separating the finite set of shortest projectors. A lower-dimensional linear projection can distinguish many isolated points while having a nontrivial kernel on their full span. The pooled K12 counterexample above illustrates exactly this difference.

### 4.1 Dimension bound from the order-independent sign algebra

Let the binary nondegenerate sign law have rank 2h. A maximal commuting reversible subspace has rank h. Its commuting sharp projectors have exactly 2^h joint sign characters in the irreducible negative spin module. This follows from the CP14 shift-and-phase representation, or from transitive translations of the joint character space by complementing labels. Tensoring by the multiplicity space repeats each eigencharacter but does not create new scalar sign values.

Every scalar function of those commuting sign observables lies in an algebra of dimension 2^h, consisting of diagonal scalar operators on the simultaneous eigenspaces. Equivalently one has one scalar coefficient per binary label in F (Walsh-dual to the character coordinates). No sequence of sums, products and closed scalar comparisons inside this algebra creates more independent scalar channels. Thus linear completeness for the entire E requires

    rank(E) <= 2^h.

For a particular geometric encoding, one can assign a pooled quadratic projector to each nonzero binary label, evaluate each quadratic description against these probes, and test the rank of that linear map. Up to the first collision threshold the label sets of distinct norm levels are disjoint. Hence there are at most 2^h-1 pooled nonzero-label probes in one context, even when both levels are included. Adding an identity channel increases the bound to 2^h. Additional compound *scalar functions in the same commuting sign algebra* cannot increase it.

This is a statement about a scalar linear encoding of geometric descriptions, not an assertion that the quadratic sector of the known Griess algebra embeds as a Q-equivariant module in the Pauli diagonal algebra. The requirement of such an encoding is a chosen test. Allowing extra independent geometric observables per sign label, several contexts, nonlinear reconstructions of continuous data, or matrix-valued channels acting within the multiplicity spaces can evade the scalar dimension bound. In particular the full commutant of a maximal sign system is much larger when multiplicity exceeds one. We explicitly do not assume that all of those are impossible by the existing rule.

### 4.2 Measured results

Compute raw outer-product rows v_i v_j for i<=j for each generated shortest vector. Their rank equals the rank of the metric projectors since the native metric is invertible. Exact modular elimination over prime 101 certifies maximal rank whenever attained; a rational DomainMatrix rank is used when necessary. The companion results and the scalar channel capacity *if a nondegenerate sign law is imposed* are:

| Geometry | Quadratic rank | Capacity |
|---|---:|---:|
| Hamming/E8 | 36 | 16 |
| Tetracode | 4 | 4 |
| Ternary Golay | 78 | 64 |
| K12 | 78 | 64 |
| Leech | 300 | 4,096 |

The Hamming sign law is actually zero rather than nondegenerate and fails the old global balance condition; ternary branches have their own prior obstructions. The K12 nondegenerate law is verified, so its 78-dimensional quadratic geometry cannot inject into a 64-dimensional scalar sign algebra. This obstruction applies to every choice of single commuting context, independently of the probe's length, provided it only uses these scalar channels.

For each representative of the 12 detected K12 strata, compute the exact rank of the actual context matrix after pooling longer quadratic projectors (sum outer products of every representative) by residue. Ranks varying from 18 to 49 are observed. The first-collision stratum witness has rank 43, so it separates all shortest projectors as a finite set but has 35 invisible quadratic directions. No pooled single-label map from any context can have rank greater than 63 before adding the zero-label channel, giving the general bound regardless of those sampled ranks. The witness ranks were verified exactly, not inferred from the number of observed distinct signatures.

In contrast, a full Leech collision context's 552 shortest probes span all Sym(24). We rerun the exact rank test in ten recovered contexts, all giving rank 300 modulo 101 with the real symmetric dimension as an equal upper bound. Thus in this model the entire quadratic geometry is linearly observable in one scalar context without using any longer probes.

This proposed linear completeness test gives a measurable and algebraic explanation that survives the specific longer-probe counterexample. It replaces a condition on shortest probe lengths with the requirement of describing the full linear space at the first nonconstant polynomial degree, through the same scalar sign algebra. It still does not derive why the encoding should be linear and scalar, nor why a single context must be sufficient. Those are the current assumptions to attack in a future checkpoint.

## 5. Connection to the unified rulebase, and limits

The shared operation remains sum over matching labels (tensor contraction), plus comparisons of closed descriptions. There are now three exact mathematical manifestations:

* Early descriptions: the sum of squared syndrome counts minus the number of descriptions vanishes iff no descriptions collide.
* Compatible sign descriptions: the squared norm of the commutator is twice the difference of two fourth-order closed contractions. Vanishing selects commuting contexts without explicitly requiring commutators.
* Linear geometry: full reconstruction by linear joins is equivalent to preserving the rank of the elementary quadratic description space. A compatible scalar context's algebra gives an intrinsic channel budget.

The new negative control is essential. Compatible sign context, nonlinear finite separation and positive reciprocity suffice for 27,540 K12 contexts if longer pooled probes are allowed. A formulation that merely says to keep adding distinctions until finite objects are separated would fail to select Leech. Requiring the complete linear quadratic theory in one scalar sign context eliminates K12 by the dimension argument, not by arbitrary denial of longer probes. This is promising but is still a conditional requirement. There may be alternative, richer contexts where matrix channels repair the rank defect. The immediate mathematical question is whether comparison of higher-order closed joins and the demanded reciprocal triples forces scalar-linear completeness, or instead naturally admits multi-context or matrix-valued extensions. If the latter occurs, one should test their interaction algebra and not simply impose extra Monster-specific filters.

The target Monster remains an existing classical group; previous Griess identification and degree-four coefficient recognition are inherited. No new group generators were constructed here, no claim that ordinary decimal look-and-say directly reaches the Monster, and no claim of priority over standard finite quadratic geometry, projection theory or representation theory is made.

## 6. Reproduction

Run from cumulative handoff directory with Python, NumPy and SymPy, assertions enabled:

    OPENBLAS_NUM_THREADS=1 python checkpoint20/all_contexts.py
    OPENBLAS_NUM_THREADS=1 python checkpoint20/verify_contexts.py
    OPENBLAS_NUM_THREADS=1 python checkpoint20/join_order.py
    OPENBLAS_NUM_THREADS=1 python checkpoint20/join_order.py --leech
    OPENBLAS_NUM_THREADS=1 python checkpoint20/join_order.py --leech --greedy
    OPENBLAS_NUM_THREADS=1 python checkpoint20/sample_leech_contexts.py
    OPENBLAS_NUM_THREADS=1 python checkpoint20/sample_leech_contexts.py --greedy
    OPENBLAS_NUM_THREADS=1 python checkpoint20/longer_probes.py
    OPENBLAS_NUM_THREADS=1 python checkpoint20/pooled_probes.py
    OPENBLAS_NUM_THREADS=1 python checkpoint20/linear_context.py
    OPENBLAS_NUM_THREADS=1 python checkpoint20/linear_context.py --leech
    OPENBLAS_NUM_THREADS=1 python checkpoint20/linear_context.py --leech --greedy

All twelve final runs completed. The long-probe and pooled tests are retained as explicit counterexamples, not discarded in favor of the strengthened criterion. Rank and stratum witnesses saved in JSON. Prior checkpoint payloads preserved.
