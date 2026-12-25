# Checkpoint 19 — First description collisions and complete compatible contexts

18 December 2026

## Summary

Checkpoint 18 was the last saved checkpoint. No unfinished checkpoint 19 source files were present when this work resumed. The target here is to remove a supplied geometric selection criterion using the same collision comparison that the earliest code generation uses.

The new result is a collision-based route to the geometric context. Search for the first nontrivial ambiguity between antipodal lattice lines having equal binary residue. It occurs, whenever there is a perpendicular pair of shortest vectors, at twice the squared minimum. The complete collision class is a perpendicular frame; its pairwise half-sums and half-differences are shortest vectors. Use them as probes, encoding a shortest line by its squared overlaps with the probes. Exactly the same collision residual as the early error-description count tests whether these probes distinguish the original shortest lines.

This is a weaker, measurable requirement than prescribing a full-span cross. It has meaningful experimental controls. In every one of 1,701 K12 contexts, 378 shortest lines give only 348 different signatures, exactly 30 collisions. Hamming and the sole full ternary Golay context pass line separation; they fail inherited sign/plateau tests. The Leech contexts pass both the new line-separation test and the previously recovered positive plateau requirement. We prove, using the classical root-shell isotropy theorem, that no root-bearing even unimodular rank-24 lattice can pass these two local tests at one first-collision class. Thus the earlier Leech neighbor selection can be derived without an explicit full-span criterion or a prescribed odd-on-w eligibility condition.

Allowing unrestricted repeated expansion of a context DOES rescue K12, and this is an important negative result. The 30 -> 186 -> 378 probe growth occurs from every one of its first collision classes. An exact set-cover computation finds a four-probe arbitrary repair of one class's 30 collisions. The inherited requirement that these sign descriptions be simultaneously commuting supplies a reason that the particular K12 repair is unavailable locally: each recovered binary subspace is already maximal totally isotropic, and the 30 existing probes comprise all shortest residues that commute with it. Any extra shortest probe violates that compatibility. The same saturation holds for the 552 probes of each tested Leech context.

These results unify a concrete integer residual across code and geometry and connect context selection to sign compatibility. The demands of using squared overlaps from a first collision class, comparing one commuting context, and using the inherited associative sign model remain assumptions. No autonomous rule or new Monster construction is claimed.

## 1. The first ambiguous binary description selects the collision frame

Let L be any positive definite integral lattice of squared minimum m. Describe an unoriented line {x,-x} by the binary residue x mod 2L. Suppose two different lines represented by x,y have the same residue and squared norms <= s. Both (x+y)/2 and (x-y)/2 are nonzero lattice vectors, with total squared norm

    (||x||^2 + ||y||^2)/2 <= s.

Each has squared norm at least m, so s >= 2m.

If there is a perpendicular shortest pair p,q, then x=p+q and y=p-q are distinct lines of squared norm 2m in the same residue. Thus the first collision threshold is exactly 2m. More generally any such collision at the threshold consists of two norm-2m lines whose two half-pair vectors have squared norm m; equality forces (x,y)=0. For every additional representative of norm at most 2m in this class the argument repeats. The entire minimal collision class is therefore a perpendicular cross, with every pair of half-sums and half-differences shortest. A nonzero representative of norm 2m cannot be in the zero residue because dividing by two would give squared norm m/2.

This deduction does not assume a dimension, target cardinality or rootlessness. If no perpendicular shortest pair exists then there may be no collision at 2m, and no such context is supplied by this test.

Recovery of the entire class given one representative h can be done by enumerating shortest decompositions h=p+q. For shortest p, equality ||h-p||^2=m iff (h,p)=||h||^2/2. Their differences p-q together with h are precisely all the norm-2m lines in the same residue. This is the CP13 geometric operation, now derived from the minimum collision rather than supplied perpendicularity.

Implementation geometry_collisions.py:

* On each small native lattice, enumerate every pair of distinct shortest antipodal lines and both sum/difference choices. Include the shortest lines themselves. Keep the lines up through squared norm 2m, group by (norm,residue), deduplicate by antipodal equality. The cutoff is the lower-bound theorem; it is not a target frame size. All collisions occur at 2m and agree exactly with the independent CP15 perpendicular-pair catalog. The theorem ensures completeness even if a vector of smaller norm had not been enumerated: no earlier collision can occur.
* On Leech, exhaustive comparison of all 98,280 squared pairs is unnecessary. For five seeded arbitrary shortest p per model, compare p+q and p-q against every other shortest q. They have equal residue, and their larger norm is 2m+2|p.q|. Choose the q minimizing that maximum norm. Every sample reaches the universal bound 2m (raw norm 64/8). Recover every line in each collision class by the shortest decomposition test. Save the ten frame/seed witnesses. This does not enumerate all collision classes. CP13's earlier geometric transitivity result supports the corresponding all-frame statement.

Small full catalog results, with squared norms in physical units:

| Native geometry | Shortest lines | First collision norm | First collision classes |
|---|---:|---:|---:|
| Hamming/E8 | 120 | 4 | 135 |
| Ternary tetracode | 4 | 2 | 6 |
| Ternary Golay | 132 | 4 | 991 |
| Hexacode/K12 | 378 | 8 | 1,701 |
| Leech | 98,280 | 8 | 5 sampled per coordinate model |

The larger K12 catalog also contains 2,016 norm-six residue classes with one line each. These earlier sums do not cause collisions. The test chooses neither the norm-eight shell nor a dimension based on knowing the answer.

## 2. Exactly the same collision residual tests context sufficiency

Let F={f_1,...,f_k} be one first collision class. Use all the shortest half-pair lines D=(f_i +/- f_j)/2 as geometric probes. They are measured outputs of section 1. An orientation-independent shortest-line description is the vector of squared inner products with all probes,

    s_D(x) = ((x,p)^2 : p in D).

Let c(a)=number of shortest lines giving signature a. Then define

    collision residual = sum_a c(a)^2 - sum_a c(a)
                       = twice the number of unordered distinct colliding pairs.

The residual is zero iff the probe descriptions distinguish every line. This is literally the same sum-of-squares-minus-sum test as checkpoint 15's syndrome description collision criterion. There is no dimension input in the test. We ask for sufficiency of the specified context, not that it span the ambient space. A frame can in principle separate a finite shell using a projection of lower dimension, so the condition is not just an algebraically disguised requirement of full span.

For k>=3, the half-pair projectors span all symmetric operators on the real span S of F: the difference of the plus and minus projectors gives the cross term, and their sum gives a diagonal pair. Three diagonal-pair sums isolate a single diagonal. Consequently equality of all squared overlaps is equivalent to equality of the orthogonal projections onto S up to overall sign. The program computes the equivalent compact integer tuples (x,f_i) canonicalized up to simultaneous reversal, avoiding a large dense matrix. For k=2 this equivalence need not hold, so the two actual squared probe values are used instead. Zero projection count is measured independently.

### 2.1 Exact line-separation results

| Branch and collision class size k | Number of classes tested | Shell lines | Signatures | Unordered colliding pairs | Largest ambiguous bucket |
|---|---:|---:|---:|---:|---:|
| Hamming/E8 (8) | 135 | 120 | 120 | 0 | 1 |
| Tetracode (2) | 6 | 4 | 3 | 1 | 2 |
| Ternary Golay (4) | 990 | 132 | 17 | 2,020 | 56 |
| Ternary Golay (12) | 1 | 132 | 132 | 0 | 1 |
| K12 (6) | 1,701 | 378 | 348 | 30 | 2 |
| Leech (24) | 10 | 98,280 | 98,280 | 0 | 1 |

The K12 collision histogram has 30 doubletons and 318 singleton signatures, with no zero-projection line. Its failure is subtler than simply not seeing orthogonal roots.

For each class also run CP17's unmarked positive-plateau criterion: for some positive count m0, the span of the exceptions to that count in the geometric character table must be proper. This is the intrinsic trigger for CP18's reciprocal completion. No special odd-on-w subset is selected. The measured possible positive counts are 1 in Hamming, 1 in tetracode, none in either ternary Golay class type, 6 in K12, and 24 in Leech. Adding the symmetric quadratic family at the zero label, when applicable, does not change the exception span because zero contributes nothing to a span.

Thus Hamming passes the new separation and plateau filters but still fails the CP14/15 global sign test. Ternary Golay's single full class passes separation but has no plateau, K12 passes local sign balance and plateau but fails separation, and tetracode fails separation as well. The Leech branch passes all these inherited and new tests among the native companion candidates. The three latter conditions should not be collapsed into a single purported theorem of universal group generation.

## 3. General exclusion of root-bearing rank-24 repairs without full-span input

The previous CP16 neighbor filter used a condition that the cross span the physical ambient space and have nonempty odd-on-w geometric labels. The new finite-shell test and intrinsic plateau suffice for every root-bearing candidate in rank 24.

We use the standard fact that the roots of a positive definite even unimodular lattice of rank 24, if nonempty, are isotropic and span the ambient space. Specifically the root shell satisfies the identity

    sum_r (r,y)^2 = |R|*2*||y||^2/24.

Here roots r have squared norm two. This is Venkov's shell second-moment theorem, stated and proved via weighted theta series in R. E. Borcherds, Leech lattice paper, Lemma 2.2 and 2.3, https://math.berkeley.edu/~reb/papers/leech/leech.pdf . It applies to unoriented lines by dividing both sides by two. We use the classical result as an external mathematical input, not something derived from the look-and-say rule. Because the frame basis vectors are in the ambient real space, the identity extends to them by the equality of the quadratic forms.

Let there be P shortest lines (P>=24 by the spanning conclusion) and a first collision class of k lines, k>=2. Its representatives f_i have norm squared four. Write e_i=f_i/2; these are orthonormal vectors spanning a k-dimensional subspace S. All e_i +/- e_j are roots. For any root r the coordinates x_i=(r,e_i) satisfy x_i +/- x_j in Z for all pairs. Thus the coordinates are either all integers or all strict half-integers. In particular every nonzero projection onto S has squared length at least

    a(k) = min(1,k/4).

The average squared projection of a uniformly chosen unoriented root is 2k/24 by isotropy.

Case k<=8. The fraction of roots with nonzero projection is at most (2k/24)/a(k), which is at most 2/3. At least P/3>=8 root lines project to zero, all having identical squared-overlap signatures against every half-pair probe. The new collision residual is positive.

Case k>=9. The half-integer case is impossible, since its squared projection is at least k/4>2. Therefore every root pairs with every f_i=2e_i by an even integer. Write w for their nonzero common residue. For the binary span of w and the half-pair residues, every odd-on-w character has zero root count. Every affine half-space of the character space (of the form l(x)=1 for nonzero linear l) intersects the odd-on-w half-space. Hence there cannot be any positive count constant on such a half-space. In particular the exception-span test has no positive eligible plateau, even when we do not select w as the normal of a hyperplane.

If no first collision class exists at the threshold the lattice is ineligible for the chosen context rule. If one exists, either case above excludes it. This is a dimension-24 theorem that removes a requirement on the dimension of the cross itself. It is valid for all root-bearing even unimodular rank-24 lattices, including the original Construction A lattice and all 8,386,559 root-bearing candidates eliminated in CP16. No need to prescribe rootlessness for the test; rootlessness follows as a necessary condition from the two comparisons. The surviving Leech neighbor is still verified by the preceding CP16/18 classification and HNF equality, and inherited sign and interaction tests are still required.

### 3.1 Exact sample neighbor audit

root_neighbors.py constructs one singular residue representative for each of the retained raw codeword weights 0, 8, 12, 16 in the earlier Golay neighbor scan, and also the unmodified parent. It enumerates every squared-norm-two vector of each selected neighbor using raw coordinate norm 16 at scale 1/sqrt(8), tests membership in the even and shifted cosets, and checks root-shell isotropy directly. It enumerates all first collision classes. The results do not replace the general theorem; they provide finite controls with the same generated code.

| Parent / sample weight | Root lines | First collision classes | Cross k | Zero-projection lines | Positive plateau counts present |
|---|---:|---:|---:|---:|---:|
| Parent | 24 | 276 | 2 | 22 | No |
| 0 | 24 | 276 | 2 | 22 | No |
| 8 | 24 | 276 | 2 | 22 | No |
| 12 | 36 | 594 | 2 | 30 | Yes, one |
| 16 | 24 | 276 | 2 | 22 | No |

These were selected to be representative inputs by residue weight only, not claimed representatives of every isometry orbit. All reject because of projection collisions. The general proof covers k>=9 and other root systems without enumerating shells of millions of neighbors.

## 4. Falsification: a larger context can repair K12

An obvious objection to the single collision class condition is that the user's original goal is to *repeat* a common rule. Why not repeatedly add more probes until there are no collisions?

We implemented just such a closure. Starting with the half-pair probes of a collision class, activate any other first collision class if two perpendicular shortest probes in the set have sum in its residue. Add all its shortest half-pair probes and repeat with simultaneous updates. For each class we precompute its generating pairs of half-sum/half-difference lines, so activation and union are exact finite bitset operations. The program processes every first collision class of the small native lattices, with no iteration limit, and rechecks the squared signature count against the resulting probes.

| Native geometry | Initial -> closure probe counts | Final line signatures |
|---|---|---:|
| Hamming | 56 -> 120 | 120 |
| Tetracode | 2 -> 2 | 3 |
| Ternary Golay partial | 12 -> 132 | 132 |
| Ternary Golay full | 132 -> 132 | 132 |
| K12 | 30 -> 186 -> 378 | 378 |

The K12 result holds in all 1,701 cases. Therefore a freely expanding context is insufficient to discriminate K12 from Leech; it defeats the preceding local line-separation test if the single-context requirement is omitted. We do not claim that the above unconditional closure should choose the Monster.

An additional exact small repair control: for one K12 class, form a 30-bit mask for every possible extra shortest probe, marking which collisions it resolves. The counts of probes distinguishing respectively 0,10,15,17 pairs are 30,96,192,60. Exhaustive union search through sizes one, two, three finds no full cover. Size four succeeds; the four raw vector witnesses are recorded in recursive_context.log. This is the minimum number of arbitrary extra shortest-line probes for that particular class, not a lower bound on all possible nonlinear contexts.

## 5. Why this repair is incompatible with a single commuting context

Here is a link from the geometric context criterion to an earlier sign-model requirement. The previous associative square-law model over V=L/2L uses a central sign and a binary quadratic square map f. Its polar form B_f is the commutator. A single character count table uses a commuting set of lifted labels, which means the subspace spanned by them is isotropic for B_f; it is also required to have f zero on it. Distinct commuting contexts need not share the same characters or reciprocity comparison.

For each K12 lattice generated by the native lift, the earlier shortest-reversibility evaluation has 1-dimensional kernel, whose unique nonzero square map is confirmed to be the quadratic norm/2 mod 2. The new computation checks this by constructing the norm coefficients directly from the integral Gram matrix and comparing the kernel. The polar form is the lattice inner product modulo two. Its rank is 12, so it is nondegenerate. The analogous rank-24 statement is already known for Leech (CP14).

For every K12 first collision class, the half-pair residues together with w span a totally isotropic subspace of rank six, half the binary residue-space dimension. Hence it is maximal isotropic; its orthogonal complement for the commutator equals the subspace itself. The program measures three independent numbers:
* the number of shortest probes recovered from a collision class,
* the number of shortest residues in the generated subspace,
* the number of shortest residues commuting with the whole subspace (paired evenly with every basis label).

They are all 30 in all 1,701 K12 classes. Every recovered probe commutes. There is no other shortest-line probe available to repair the failed separation **within the same sign context**. Any of the four-probe repairs in section 4, or the unconstrained recursive closure, must leave it. This is a theorem within the nonzero reversible sign law, rather than a numerical coincidence.

On the ten Leech frames the same counts are all 552, with binary subspace rank 12 of the nondegenerate rank-24 polar space, and complete separation. Again all compatible shortest probes have already been obtained.

The commuting test uses B_f, equal to geometric parity in these two verified nonzero norm-square branches. For other branches the logged column called commuting shell probes means geometric even pairing, and is not asserted to be the actual commutator for every possible nonzero law. In E8 the norm form is not a reversible law at all. The Hamming zero-law divisibility rejection and tetracode/ternary Golay global incompatibilities remain as documented previously.

Thus a possible principle is that the same context must both allow the required simultaneous sign description and separate the underlying geometric objects. Within K12 and Leech, allowing *all shortest probes compatible with the given sign context* produces the observed 30 versus 552; we do not arbitrarily forbid a missing compatible probe. This still supplies the condition of one context and restricts the elementary probes to shortest squared overlaps. An alternative system might combine several commuting contexts or use higher-level objects; this checkpoint has not excluded such systems. The rank-24 root exclusion theorem in section 3 pertains to the probes of a single first collision class, not to arbitrary additional probes in an enlarged context.

## 6. Where this moves the unified rulebase

Earlier code growth uses collisions of descriptions of errors; perfect coverage and uniqueness are its tests. Here geometry's first collision generates the probes, and its next comparison uses the identical collision residual to check whether the probe data describe every shortest line uniquely. The reciprocal completion of CP18 uses the same join of counts, but seeks positive rather than zero residual at a different kind of label. The CP15/17 multiplication recognition uses the general tensor join with a fixed exchange comparison.

The current unified candidate can be stated as follows.

    Find the first ambiguity in a description.
    Use every allowed resolution as a new context.
    Within a compatible context, count matching descriptions.
    Repair missing distinctions or missing reciprocal joins.
    Stop extension when the relevant deficiencies vanish.

This has real mathematical content through exact residuals and the first-collision threshold proof. It still does not give a fixed context grammar starting from one string. In particular first collision with equal residues, use of squared geometric overlaps, requiring one simultaneous commuting context, sign association and the choice of higher interaction comparisons are structured inputs. The K12 multi-context closure is direct evidence that simply growing all available contexts won't supply the desired filter.

A promising next step is to formalize the requirement that a context can encode all shortest descriptions *and* remain compatible with one underlying symmetry change, as a single criterion on join tables rather than separately on lattice and sign objects. Compare its behavior on the multi-context K12 repair: if combined contexts are permitted, one needs a new invariant that detects why they cannot support the same reciprocal descriptions. The root-shell rejection and commuting saturation computations supply concrete checkpoints for such a test.

## 7. Reproduction

Run from cumulative handoff directory with Python, NumPy and SymPy, assertions enabled. All three geometry collision runs, one recursive-context run, three commuting-context runs, and the parent/four-neighbor sample run completed.

    OPENBLAS_NUM_THREADS=1 python checkpoint19/geometry_collisions.py --companions
    OPENBLAS_NUM_THREADS=1 python checkpoint19/geometry_collisions.py
    OPENBLAS_NUM_THREADS=1 python checkpoint19/geometry_collisions.py --greedy
    OPENBLAS_NUM_THREADS=1 python checkpoint19/recursive_context.py
    OPENBLAS_NUM_THREADS=1 python checkpoint19/commuting_context.py --companions
    OPENBLAS_NUM_THREADS=1 python checkpoint19/commuting_context.py
    OPENBLAS_NUM_THREADS=1 python checkpoint19/commuting_context.py --greedy
    OPENBLAS_NUM_THREADS=1 python checkpoint19/root_neighbors.py

The first two Leech runs save frames.json and frames_greedy.json. The commuting checks read those same frames and rebuild the respective code and shortest shell to verify all measurements. The exact K12 arbitrary-probe search may take longer than the other small checks. Previous handoff payloads are preserved. The mathematical identification of the later algebra and Monster remains inherited rather than independently repeated here. No claim of priority over the standard geometry or coding literature is made.
