# Checkpoint 21 — Compositional collisions and all-length symmetry obstructions

[Project and reproduction instructions](README.md) · [Source](code/checkpoint21/) · Run `bash code/reproduce.sh history` from the project folder.

Section labels follow the [repository conventions](../../CONVENTIONS.md). **Theorem** applies to deductions under the stated hypotheses, **Finite** to exact computations, **Empirical** to sample checks and **Heuristic** to design choices or interpretations. Paths below refer to the prepared run directory.

18 December 2026

## Plain-language summary — Theorem, Finite

The research seeks a short repeated description rule whose consequences select the Monster, not a rule with the Monster inserted into it. This checkpoint substantially improves the main limitation disclosed at CP20.

A description can recognize every individual geometric object while losing information when objects are combined. The natural recursive requirement is that equal descriptions must remain equal under subsequent valid joins. In the additive quadratic model, we prove this is equivalent to full linear observability, *without specifying a target dimension*. This follows if descriptions are closed under finite multisets, combine their quadratic sums additively, and must support substitution in every original geometric join.

K12, the strongest competing lattice, has a particularly small failure: two different collections of three shortest lines each agree at every pooled probe in the original first-collision context. This persists even at all possible norms if the entire unordered list of squared evaluations within each binary label and norm is retained. A concrete shortest continuation distinguishes the two. We exhaustively checked 9,073,260 unordered triples (repetitions allowed).

We independently construct and verify lattice isometries, including nonmonomial complex-line reflections, to bound information obtainable from complete norm-and-residue classes. There is no limit on probe norm, no scalar-per-label channel cap and no assumption that only shortest probes are permitted. Among **all 151,470 maximal compatible contexts of K12, the all-length pooled linear rank is at most 63**, short of the required 78. Among the 46,170 positive-reciprocal-count contexts it is at most 58. This exact symmetry obstruction replaces CP20's imposed scalar capacity limit.

The concrete nonlinear triple witness is proved separately at all norms by a label-dependent isometry certificate. Transporting it by the verified context symmetry group excludes two whole positive-plateau context orbits, of sizes 1,701 and 17,010, even when within-class multisets of evaluations are retained. The other three positive-plateau orbits remain unresolved nonlinearly after a capped search, but their linear obstruction is exact.

The Leech lattice passes the compositionally complete criterion using its first frame alone: 552 shortest half-pair probes span all 300 quadratic directions (ten previously verified frames, and an analytic argument for any full frame).

The countermodels matter: K12 can reconstruct all 78 dimensions in a single context if longer representatives are individually marked, through physical squared norm 12. Three separately flagged original contexts also span 78 using only the two earliest norm levels. The rule still has to justify unmarked pooling, additive compositing, and why one simultaneous compatible context must replace the geometry instead of multiple flagged contexts. No autonomous Monster construction is claimed.

## 1. Substitutivity under repeated joins implies quadratic completeness — Theorem

Let the finite shortest shell be represented by vectors p_i, one for each unoriented line. Write S_i=p_i p_i^t in rational lattice coordinates and E=span_R{S_i}. Let G be the positive definite metric. Define the closed quadratic join

    <A,B>_G = tr(A G B G).

This form is positive definite on symmetric tensors: with X=G^(1/2) A G^(1/2), <A,A>_G=tr(X^2)>0 unless A=0. For elementary objects, <S_i,S_j>_G=(p_i^t G p_j)^2, the squared-overlap comparison from CP19/20.

Identify a finite multiset of shortest lines with the sum A of its elementary tensors. Consider an additive observation D(A), given by rational linear evaluations against finitely or infinitely many rational probes; finite-dimensional E bounds the rank. Include the total count as an observation, or equivalently the metric trace since all shortest p_i have equal length.

**Proposition.** If two composite descriptions having equal D must remain interchangeable under all original quadratic joins (including with every S_j), then D, with the count channel included, must be injective on E. Conversely, injectivity implies the substitution property.

Proof: Injectivity immediately gives equality of tensors and hence equality of all quadratic joins. If D has a nonzero kernel, a finite subset of its rational linear functionals spans its image in E*. Rationality yields a nonzero rational linear combination of S_i in that kernel. Clear denominators and split positive from negative integer coefficients, to obtain two actual finite equal-count multisets A and B with D(A)=D(B) and A != B. If every continuation S_j gave equal evaluation, A-B would be orthogonal to E, which contains A-B. Positive definiteness would force A=B, contradiction. Thus some original join detects the information loss.

The collision can also be expressed as a positive closed defect

    <A-B,A-B>_G = <A,A>_G + <B,B>_G - 2<A,B>_G.

This uses the same primitive sum over matching inner labels (tensor contraction) as earlier comparisons. It is a requirement of preserving recursive substitution rather than an instruction to choose 78 or 300 dimensions.

This theorem is conditional on the additive composite tensor model and availability of original geometric continuations. Ordinary look-and-say has not been shown to entail them. A system permitted to forget original geometry and only use continuations internal to the quotient could consistently lose information. Retaining independently identified constituents before mixing is a different model.

## 2. A small concrete composite collision — Finite

Regenerate K12 from the CP15 hexacode construction: 378 antipodal shortest lines, physical squared norm 4. The raw native metric J has denominator 2. The first collision residue is 0x5 and its compatible basis is

    0x5, 0x1, 0x10, 0x1b, 0x3a0, 0x400.

The first two norm levels in this context have 30 individually identified shortest probes and 33 ambiguous longer residue classes, each containing six norm-eight lines (198 longer lines). CP20 established that even pooling within each class separates all 378 individual shortest lines.

The composite observation first sums the input tensors, then evaluates against the probes. For a longer class, either sum the evaluations or retain the entire unordered multiset of evaluations *of the composite tensor*. This is not retaining each constituent's separate signature.

explore.py checks all 71,631 unordered pairs of shortest lines including repetitions: distinct pooled signatures in this chosen context.

short_witness.py checks all C(380,3)=9,073,260 unordered triples, repetitions allowed. A deterministic homomorphic 64-bit hash proposes candidate equalities; any actual equal response must have an equal hash. All adjacent equal-hash entries in the sorted list are exactly compared; no false hash matches occur.

| Model | Adjacent equal signatures | Equal signatures with different tensors |
|---|---:|---:|
| Sum-pool the initial two norm levels by residue | 960 | 960 |
| Mark all individual representatives | 0 | 0 |

The pooled triple list has 9,072,300 distinct signatures. The 960 count is excess descriptions, not necessarily the number of unordered colliding pairs.

An exact collision, with zero-based indices in the deterministic shortest-line ordering, is

    A=S_246+S_254+S_260
    B=S_244+S_258+S_262.

All 30 shortest evaluations and all 33 complete sorted multisets of longer evaluations agree. Yet shortest probe p_41 separates the two tensors, with raw squared-evaluation difference -24 (physical difference -6). triple_pooled.json records the six native vectors, continuation and difference. verify.py independently checks direct matrix identities and every longer class.

Even marking all representatives in the first two norm levels gives only rank 63 rather than the pooled rank 43. compound.py constructs an integer kernel witness with 1,277 shortest-line occurrences on each side (24 and 30 distinct supporting lines), agreeing on every individually marked probe. A continuation differs by raw value 4,032. This is not claimed to be a minimum collision. Exact coefficients and vectors in compound_witness.json; independently verified.

### Longer and norm-tagged probes as an adverse test — Finite

Allow every generated pair sum or difference of shortest lines whose label lies in the compatible context. Pool by (norm,residue), independently for each distinct norm; this explicitly removes the scalar-per-label limit. In a further generation, sum and subtract compatible probes, deduplicate antipodal lines and retain norms through raw 64 (physical 32).

| Raw norm cutoff | Individually marked rank, first generation | Rank pooling by norm and residue | Rank pooling by residue alone |
|---:|---:|---:|---:|
| 8 | 21 | 21 | 21 |
| 16 | 63 | 43 | 43 |
| 24 | 78 | 58 | 43 |
| 32 | 78 | 58 | 43 |

The individually marked full-rank result at physical squared norm 12 is a genuine adverse control. If the rule permits distinct geometric markers for representatives of the same binary label and norm, one compatible K12 context can reconstruct its entire quadratic geometry.

The second generation contains 453,624 compatible lines through raw norm 64. In graded.py the norm-tag pooled rank never rises above 58 (43 if also pooling all lengths). The three-line witness agrees in EVERY grouped sum and sorted multiset in both generations. These finite tests alone do not prove an all-norm statement; sections 3 and 4 do so by different symmetry arguments.

## 3. All-length theorem for unmarked norm/residue pooling — Theorem, Finite

Let V=L/2L be the 12-dimensional binary quotient of the K12 lattice, with the inherited verified nondegenerate reversible norm form q. For each singular residue w (q(w)=0), and squared norm s, allow the full pooled observation tensor

    P_(s,w)=sum_{v in L/±, v mod 2L=w, ||v||²=s} v v^t.

Each sphere in a coset is finite; zero contributes zero. All norms, including arbitrarily large ones, and all singular labels including 0 are allowed.

Let H be any subgroup of lattice isometries and H_w the stabilizer of w in H. Each T in H_w permutes the entire norm/residue class, so T P_(s,w) T^t = P_(s,w). Thus, for any maximal compatible context F (totally singular 6-space), the span of all linear class-pooled observations is contained in

    W_F = sum_{w in F} Fix_{Sym(12)}(H_w).

This is an upper bound and does not assume all fixed tensors occur as actual norm-shell sums. The count/mass observation is already included because G^(-1) is fixed by every isometry and belongs to the fixed space for w=0. Weighted linear sums when weights depend only on norm and common residue also obey the bound. Any generated subset invariant under H_w suffices; arbitrary context-specific selections need not be invariant and are NOT covered. The argument bounds linear pooled sums, not by itself nonlinear multisets.

### 3.1 Verified isometry generators and exact invariant spaces — Finite

From the native Eisenstein-coordinate construction we verify 22 monomial isometries (coordinate signs, phases, conjugation and coordinate permutations respecting the regenerated code). All preserve the metric and lattice. No full automorphism group or stored list is assumed.

stabilizer.py uses orbit transporters and Schreier stabilizer matrices to impose T X T^t=X in 78 independent symmetric coordinates. Independent modular rows bound the rank from below and exact rational nullspaces and direct constraint checks certify dimensions. The 22-generator subgroup gives six singular residue orbits, sizes 1,18,45,360,1080,576 with invariant dimensions 1,3,2,5,7,3. all_graded_contexts.py partitions all 151,470 contexts into 62 subgroup orbits and first finds bound 78 globally, 76 for positive-plateau contexts; original first-frame orbits have bounds 58,70,68. verify.py regenerates the partitions and checks certificates independently.

The next step dramatically strengthens this result. For each shortest vector v, form the complex line spanned over R by v and omega*v. With M containing those columns and raw metric J, the orthogonal projector is

    P=M (M^t J M)^(-1) M^t J.

The real orthogonal involution T=I-2P reverses this complex line. Test exact lattice preservation in the HNF lattice basis H0: H0^(-1) T H0 must be integer unimodular. All 378 input shortest lines yield such isometries, with 126 distinct reflections; 360 input lines give reflections nonintegral in native raw coordinates, hence outside the monomial model, but integral in lattice coordinates.

Six independently selected and verified nonmonomial reflections augment the 22 monomial generators. The selection is seeded and not claimed optimal. In the integral lattice basis, every one of the 28 generators is unimodular and preserves G. reflection_bound.py finds only three orbits of singular residues, with exact invariant spaces:

| Residue type | Orbit size | Symmetric fixed-space dimension |
|---|---:|---:|
| Zero | 1 | 1 |
| Shortest-line label | 378 | 3 |
| First-collision label | 1,701 | 2 |

This subgroup is transitive on both nonzero types, which exhaust the singular labels by CP20's complete catalog. No identification with K12's complete automorphism group is needed.

verify_reflections.py uses an alternate traversal and independent symmetric-coordinate transformation formula. For each base residue it verifies enough independent exact constraints (modular lower ranks 77,75,76 respectively), and checks the recorded fixed-space containment and transported bases. All stored coefficients are small integers (generator entries at most 2 in absolute value; fixed-space entries at most 12). The upper-bound proof only requires the verified subset of constraints, not an assertion of completeness of the automorphism group.

### 3.2 All 151,470 contexts — Finite

The CP20 RREF/alternating graph construction enumerates every maximal totally singular subspace of the reversible binary geometry. Every smaller reversible commuting set extends to one of these. Partition the contexts under the 28 verified generators. For every orbit representative compute W_F exactly; class pooling is equivariant under the group, so its bound transports over the whole orbit. The positive-plateau test is the prior CP17/18 intrinsic reciprocal-count condition, not a chosen hyperplane.

| Number of shortest probes | Positive plateau | Contexts in orbit | Rank upper bound for all-length norm/residue pooling |
|---:|:---:|---:|---:|
| 0 | Yes | 1,620 | 22 |
| 0 | Yes | 324 | 43 |
| 6 | No | 10,206 | 32 |
| 6 | Yes | 25,515 | 43 |
| 9 | No | 30,240 | 51 |
| 12 | No | 34,020 | 45 |
| 12 | Yes | 17,010 | 40 |
| 18 | No | 567 | 18 |
| 18 | No | 8,505 | 36 |
| 18 | No | 13,608 | 48 |
| 21 | No | 7,776 | 63 |
| 30 | Yes | 1,701 | 58 |
| 36 | No | 378 | 42 |
| Total | | 151,470 | max 63 |

The independent verifier checks all 13 disjoint orbits and complete context coverage. Positive plateau contexts total 46,170, max rank upper bound 58. All 1,701 original first frames have bound 58. The first two-vector-sum generation from section 2 reaches rank 58 for the chosen frame using invariant norm-tag subsets; no enumeration of all complete norm shells is required.

The K12 shortest quadratic shell spans rank 78 (CP20 exact modular full-rank certificate, also ambient upper bound). Because 63<78, NO simultaneously compatible context supports compositionally complete linear geometry through arbitrary-length fully class-pooled probes. The result holds even without the reciprocal-count test; with it there are at least 20 missing quadratic directions. Unlike the earlier scalar capacity obstruction, arbitrarily many independent norm tags per label are permitted. This is a geometric symmetry theorem, not a restriction on the number of tags.

## 4. A stronger nonlinear all-norm certificate — Theorem, Finite

The explicit triple collision remains even if one knows the whole multiset rather than just its sum. Prove this separately for two complete context orbits.

In lattice coordinates let A and B be the witness tensors from section 2. Find, for each label w in the context, some integer lattice isometry T_w with

    T_w A T_w^t=B
    T_w w=w mod 2L.

Since T_w permutes every norm shell of the coset w and preserves metric G,

    v^t G B G v = (T_w^(-1) v)^t G A G (T_w^(-1) v).

Consequently the entire unordered multiset of observations in EVERY norm/residue class is identical for the two different composites. Retaining any number of symmetric polynomial moments of evaluations does not help. This uses independent pooling within each class; marked inter-class correlations are not covered.

multiset_symmetry.py finds a coordinate sign reversal T0 mapping A to B. Sign changes alone certify 32/64 context labels. Verified monomial tensor isomorphisms raise this to 48/64. Add 54 complex-line reflections fixing A to the stabilizer of A, together with monomial isomorphisms composed with T0. For each w, search the resulting stabilizer orbit for a transporter taking w to T0^(-1)w; compose with T0 to fix w and carry A to B. All 64 labels are then certified. multiset_reflection.json stores the explicit integer matrices, independently checked in verify_reflections.py for unimodularity, metric preservation, the label condition and mapping of tensors.

For the same tensor pair, the constructed stabilizer has certificates for 1,360 of 2,080 singular labels. Exhaustively test contexts wholly contained in that label set: 1,620 contexts admit the specific pair (a lower bound for this pair using this subgroup), including 81 of the original positive-plateau 30-probe contexts and 81 of the positive-plateau 12-probe contexts. By the context-orbit transitivity proved in section 3, transport the pair to every context in those two entire orbits. Thus 1,701+17,010=18,711 positive-plateau contexts have rigorously certified all-norm multiset collisions, even though the pair need not be identical in different contexts.

For the three other positive-plateau orbits (25,515 six-probe contexts, and the 1,620 and 324 zero-probe contexts), nonlinear_search.py tests one-, two- and three-line candidates in their all-length linear upper-space kernels. It looks for reflection-related tensors and per-label stabilizer certificates, capped at 1,500 geometrically differing candidates per depth/representative. No further nonlinear certificates found within the cap. This does NOT prove nonlinear completeness or impossibility. The linear all-length obstruction for these contexts remains rigorous.

## 5. Leech positive control and genuine countermodels — Theorem, Finite

For the Leech lattice, a full perpendicular frame has 24 equal-norm vectors f_i. The shortest lines (f_i+f_j)/2 and (f_i-f_j)/2 for i<j yield 552 probes. Difference of their outer products supplies the ij cross term, sum the diagonal pair; three such pair sums isolate each individual diagonal. Therefore the span equals Sym(24), rank 24*25/2=300. All ten previously generated frames passed CP20's exact modular full-rank test. Unique shortest residue labels mean that pooling does not lose these probes. The compositional substitution criterion thus passes in one Leech frame, with no longer probes or target dimension supplied as a threshold.

The K12 countermodels must be kept:

* Marking individual compatible representatives through physical squared norm 12 repairs full quadratic rank in one frame. Thus unmarked pooling is essential to the theorem.
* multicontext.py constructs three original first-collision frames, central residues 0x5, 0x52, 0x6, giving cumulative exact rank 43 -> 74 -> 78 for pools from the initial two norm levels. The scan of all 1,700 choices relative to the first frame found max modular two-context rank 74; this is not a proof of a minimal number of contexts. The explicit three-frame certificate suffices.
* The three chosen context pairs have 1,920, 1,920, 2,016 ordered noncommuting cross-label pairs respectively, with explicit CP20 normalized trace order defect 1/8. Thus they cannot be merged into one unflagged simultaneous sharp sign assignment. A contextual flag can evade this test: put each context's commuting projections on a distinct direct-sum block, so products across blocks vanish. The +/- projection sum is then the block identity rather than a common global identity. No claim is made that this satisfies the inherited reciprocal extension or Griess interaction conditions.
* Keeping individual input signatures before aggregation, or retaining correlated observations between distinct classes, is not the independent pooling of the composite tensor required here. Likewise we do not yet exclude all positive plateau orbits nonlinearly at all norms.

Standard projection compatibility background: Paul Busch, Qubit Uncertainty Tutorial, p.29, https://www.cs.ox.ac.uk/qcs2019/tutorials/busch.pdf . The linear informational completeness interpretation has a classical measurement-theory analogue: https://www.nature.com/articles/s41534-025-01066-1 (Methods). The lattice and symmetry computations here are generated and verified directly; no claim of historical priority over classical geometry or representation theory is made.

## 6. Towards the repeated rule — Heuristic

The common candidate is now:

    Join descriptions by matching components.
    Treat descriptions as equal only if no valid continuation can distinguish them.
    Introduce a minimal permitted new distinction exactly when this test fails.
    Repeat.

Early syndrome coverage, parity propagation, closed join rearrangement in the sign representation and now additive composite geometry all use closed comparisons of joined descriptions. CP20's fourth-order projector defect detects the failure of commutation. CP21's positive quadratic defect detects hidden composition-level information loss. Full rank is no longer a prescribed number if additive closure and substitution under original joins are accepted.

This is still a *conditional* pathway. We have not generated a unique admissible transition system from a minimal seed, nor a new Monster generator. The central open choices are:

1. Why finite additive quadratic tensors, rather than lists of individually marked constituents?
2. Why complete unmarked norm-and-residue pooling rather than refined representative or cross-class data?
3. Why should one simultaneously compatible context replace the full geometry instead of a flagged contextual family?
4. Why the inherited binary sign and geometric framework and subsequent lift to the Griess algebra?

The next checkpoint should attack justification of global context replacement: whether cross-context reciprocity or comparison of closed joins forces a common sharp identity, or whether flagged context models produce alternative structures. Seek a derivation of unmarked pooling from covariance and substitution, rather than deliberately forbidding a K12 repair. Search the remaining three nonlinear positive-plateau orbits using larger composite tensors or richer stabilizer constructions. No autonomous construction or minimality claim is justified yet.

## 7. Reproduction

From the cumulative handoff directory with Python 3, NumPy and SymPy (assertions enabled, OPENBLAS_NUM_THREADS=1 recommended), run in order:

    python checkpoint21/explore.py
    python checkpoint21/compound.py
    python checkpoint21/short_witness.py
    python checkpoint21/graded.py
    python checkpoint21/stabilizer.py
    python checkpoint21/all_graded_contexts.py
    python checkpoint21/multicontext.py
    python checkpoint21/verify.py
    python checkpoint21/reflection_explore.py
    python checkpoint21/reflection_bound.py
    python checkpoint21/multiset_symmetry.py
    python checkpoint21/verify_reflections.py
    python checkpoint21/nonlinear_search.py

The history run regenerates the JSON witnesses. Hash iteration may alter chosen context orbit representatives without changing verified sizes and ranks. All final runs completed; nonlinear_search is capped as stated.
