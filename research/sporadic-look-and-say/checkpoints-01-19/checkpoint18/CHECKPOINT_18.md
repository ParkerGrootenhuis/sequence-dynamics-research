# Checkpoint 18 — Shared join and sign equations for three repairs

18 December 2026

## Plain-language summary

The aim is to remove the list of separate instructions that still separates the beginning of the research from the Monster. This checkpoint joins up the two previous approaches: join descriptions to detect a failure of coverage, and introduce a distinction only if the failure cannot otherwise be repaired. It also uses a single degree-increasing Boolean equation solver for three formerly separate sign choices.

1. The parity extension of a perfect binary code follows from wanting its decoding to work after deletion of any one coordinate. One added bit is sufficient, and equality of all punctured decoding tests uniquely determines that bit up to reversal. Even nonlinear bit assignments are covered by the proof. A single exchange of an old coordinate with the new one, together with preservation of the transitive old coordinate action, implies the all-puncture requirement.
2. In a linear code, the bit can be computed using exactly the XOR join operation previously used for the missing-column and sign-sector problems. The same degree-one sign equations, with different shortest-relation inputs, recover the parity character of the lattice repair without enumerating 8,390,655 neighboring residue classes. The degree-increasing solver also recovers the unique nonzero quadratic sign law on the repaired lattice.
3. The geometric exchange table of checkpoint 17 can tell us when to start and stop adding labels, provided we require a nonvacuous reciprocal relationship among distinct nonzero classes of the measured quotient. The pure count rule in CP17 grew forever. With this repair trigger it adds one bit to the measured Leech table and then stops at 196,884. The independent global central-kernel bound in CP17 remains a useful stronger consistency check.
4. These results are conditional on the admissible descriptions and comparison conditions. The code deletion criterion, lattice full-cross condition, binary geometry, associative sign model and nonzero reciprocal interaction remain inputs. The literal exchange of original and repaired lattice is impossible because the two lattices have different root counts. The evidence favors a shared join-and-repair operation with explicitly defined contexts, not an established universal autonomous rule.

Classical background: Tonchev's coding theory notes, https://pages.mtu.edu/~tonchev/Coding-Theory-Tohoku-June-09.pdf (definition of the extended binary code and the parity-extension distance/design result); Ben Lynn's notes on perfect codes, https://theory.stanford.edu/~blynn/pr/perfect.html (perfect coverage and sphere-volume condition). The basic parity construction, perfect codes, neighbor construction and Griess algebra are established mathematics. Our experiments test how their choices can be constrained and connected. No claim of historical priority.

## 1. One deletion-robust extension, even with arbitrary bit functions

Let C be a binary perfect t-error correcting code of length n with at least two words, t>=1. Assume its minimum distance is d=2t+1 as in the generated candidates. Write B_t(n) for the Hamming ball volume. For any one coordinate deleted from C, its cardinality is unchanged because distance d is at least three. The code cannot still decode perfectly with the same t, because

    |C| B_t(n) = 2^n,
    2 B_t(n-1) - B_t(n) = binomial(n-1,t) > 0.

Thus after deletion the spheres overlap. If the original words are to be preserved, some additional information is necessary to allow one-coordinate deletion without losing perfectness.

Allow an arbitrary appended bit function a:C -> F2, no requirement that it be linear or a parity check. Let E={(c,a(c)):c in C}. Deleting the new coordinate gives C by construction. The other punctures are of length n and cardinality |C|, since their minimum distance is at least d-1>=2.

**Claim.** All n+1 punctures are perfect with radius t if and only if E has minimum distance at least d+1.

If E has minimum distance at least d+1, puncturing leaves minimum distance at least d. The radius-t spheres are disjoint and have combined cardinality 2^n as required. Conversely a pair of E words of distance d must differ in at least one coordinate, and deleting such a coordinate gives distance d-1, so the resulting spheres overlap. No E words can have distance less than d.

The constraint on the bit function is therefore simply

    a(u)+a(v)=1 mod 2 whenever dist(u,v)=d.

In other words, color the minimum-distance graph of C with two colors, with different colors on every edge.

**Claim.** The minimum-distance graph of any such perfect binary code, linear or not, is connected.

Given distinct u,v in C, choose t+1 coordinates where they differ, and obtain a word w by changing u on them toward v. Perfection gives c in C at distance <=t from w. Since w is distance t+1 from u, c differs from u. The triangle inequality and minimum distance force dist(u,c)=d and dist(c,w)=t. The two portions of this shortest path change disjoint coordinates. In particular c has changed all t+1 selected coordinates of u toward v, and at most t additional coordinates away from v. Hence dist(c,v) <= dist(u,v)-1. Repeating produces a path to v.

Ordinary parity changes on every edge because d is odd, so the graph is bipartite. Connectivity implies any two valid two-colorings differ by a global reversal. The only solutions are a(c)=wt(c) mod 2 and its complement. In the convention a(0)=0 when 0 belongs to C, the solution is unique. It follows even without assuming a linear extension. Zero added coordinates failed the deletion condition; one added bit meets it. This is a minimum repair within conservative binary-coordinate embeddings. It does not establish deletion resilience as an axiom of ordinary look-and-say.

### 1.1 Reduce all-deletion comparison to one exchange plus old covariance

Suppose the original C has a transitive coordinate permutation group G. Assume that the tagged extension retains a transitive set of the old actions fixing the new coordinate, and has one coordinate permutation preserving E that moves its new coordinate to an old one. Then the group generated by these actions is transitive on all n+1 coordinates. Every puncture is equivalent to the original one, hence perfect. The preceding theorem forces parity.

In the measured cases parity retains all original coordinate permutations because weight is invariant under coordinate relabeling. An actual automorphism moving the new coordinate is verified on all code generators, with transitive old-action witnesses also verified. This is the same general pattern as CP17: retain the prior covariance and require one exchange moving the marked new object.

Neither principle alone suffices. The tag a(c)=c_0 makes the added coordinate a duplicate of coordinate zero. Their transposition preserves the extended code, but the original transitive action does not lift with the new coordinate fixed. A constant tag retains the old permutation action but has no exchange with an old active coordinate. These are explicit negative controls, not a presumption that one exchange always implies perfectness.

### 1.2 Exact tests and nonlinear control

All codes are obtained by the earlier growth routine, using the three listed lengths as reproducible test cases. This experiment is not itself the length-free search.

| Punctured n | d | Number of words | Minimum edges in spanning tree | Old coordinate orbit witnesses | Perfect deletions after repair |
|---:|---:|---:|---:|---:|---:|
| 7 | 3 | 16 | 15 | 7 | 8 |
| 15 | 3 | 2,048 | 2,047 | 15 | 16 |
| 23 | 7 | 4,096 | 4,095 | 23 | 24 |

The script colors connected minimum graphs by traversal and independently checks all pairs, then checks every puncture via complete syndrome coverage. The isomorphism routine is inherited from CP07. The JSON witness contains the generators, the automatically derived tags on them, transitive old-coordinate permutations and the extension exchange. No code table or automorphism generators are used to prescribe the result.

To check that the argument does not merely rediscover linearity, switch a 128-word component of the length-15 perfect code. The component is obtained from the span of distance-three differences containing a fixed coordinate, then choose a coset not containing zero and flip that coordinate on it. Any pair of words originally at distance three differing on the chosen coordinate lies in the same component; flipping cannot reduce the distance of such a pair. Pairs at larger distance cannot drop below three. Cardinality remains the same, so perfection remains. The produced code is nonlinear: words represented by integers 43 and 642 have XOR outside the code. Color its minimum-distance graph afresh and enumerate all 32,768 received words for each of its 16 extended punctures. Every puncture is perfect. This example tests the general graph argument.

A separate duality control illustrates the remaining selection assumptions. The normalized binary Fourier transform sends the uniform unit vector supported on a linear code to the uniform unit vector on its orthogonal complement. This follows from character cancellation on a subspace. It fixes the vector exactly iff the code is self-dual. The appended codes at lengths 8 and 24 are fixed; the length-16 extended Hamming code is not (its intersection with its dual has 32 words). Fourier exchange is therefore an exact description of the earlier self-duality requirement. It is not a consequence of deletion resilience or coordinate exchange, and it is not an independent selection of Golay. The earlier perfect-and-balanced search and geometric rejection still matter.

## 2. One executable join for the parity bit and coverage failure

For a linear C, enumerate its words in independent generator order so the integer indices themselves are binary coordinates. Define D(x)=1 if the word with index x has minimum weight d, else zero. Let Z and O be the zero/one label sets represented as indicator arrays. Begin with Z={0}, O empty. Repeatedly compute

    Z' = Z union support(O * D),
    O' = O union support(Z * D),

where the star is the exact XOR join from checkpoint 15,

    (P * Q)(x) = sum_y P(y) Q(y XOR x).

We take simultaneous updates. An overlap of Z and O is a contradiction; the fixed point covers every codeword by the connectedness proof. Finally require the same-color overlap (Z*Z+O*O) to vanish on D. This is a graph coloring written with exactly the same elementary join used for the growing syndrome rule and the late geometric reciprocal test. No tag formula appears in these updates.

The code measures all old punctures before and after repair. The counts in the table are numbers of syndromes having the specified number of short-error descriptions, per deletion.

| Punctured code n | Old deletion: one description | Old deletion: two descriptions | Repaired deletion: one description |
|---:|---:|---:|---:|
| 7 | 1 | 3 | 8 |
| 15 | 1 | 7 | 16 |
| 23 | 254 | 770 | 2,048 |

All old deletions have excess descriptions, all repaired deletions have exactly one at every syndrome. The 770 collisions at length 23 are measured and also equal binomial(22,3)/2. For a linear perfect code, quotient its syndrome space by the line of the deleted coordinate. Each quotient has two old syndromes. If an old short error contains that coordinate, removing it yields another old short error in the same pair. Thus each quotient has at least one error remaining after deletion, and either one or two. Their total excess count is B_t(n-1)-B_t(n)/2. This explains the observed exact multiplicities.

For the Golay case the joint coloring sizes (Z,O), with no prescribed number of iterations, are

    (1,0), (1,253), (1795,253), (1795,2047), (2048,2047), (2048,2048).

The next iteration changes nothing. The 2,048+2,048 split in this table concerns the punctured codeword tags, and must not be identified with the two geometric character classes merely because their sizes agree. They are different objects linked by earlier constructions.

## 3. One sign-equation solver for three problems

The helper common_sign_solver.solve enumerates Boolean monomials of increasing degree on binary labels, with constant term zero. It carries out exact binary elimination of the equations g(x)=b(x). It stops at the first allowed degree with a solution, optionally requiring a nonzero solution. For a character the upper degree is one; for the associative central square law degree two is the mathematically permitted bound (the experiment only reaches degree two). The right-hand-side constraints are supplied by the failure to repair: all minimum edges must flip for a coloring, while the square of a reversible shortest lift must be trivial.

### 3.1 Code parity tag

When C is linear the minimum-word edge constraint reads g(p)=1 for every minimum word p. Connectivity means these words span C, so the measured equations have full rank and the unique linear solution is the tag. At n=7,15,23 the ranks are respectively 4,11,12 out of the same number of degree-one unknowns. The degree-one sign solution agrees on every codeword with the join-coloring solution. This is the same equation type as in the next stage.

### 3.2 Lattice parity kernel

Generate the two Type-II candidates via CP08's length-free scan and form an ordinary Construction A lattice as in CP16. Recall the earlier obstruction: in an integral even lattice of rank >=9 with squared minimum two, a full cross of perpendicular pair sums forces every shortest vector's pairing with the common cross residue w to be even. There can be no nonvacuous odd-on-w class. Thus in rank >=9 a root-bearing candidate cannot meet the inherited full-cross/nonvacuity rule. In rank eight the separate global sign balance obstruction was checked exhaustively in CP16. We investigate the root-excluding character criterion also in rank eight as a control; root exclusion alone is not asserted as a necessary consequence of the rank-eight cross lemma.

In the original Construction A lattice N, an index-two neighbor first removes a character's odd coset. To remove every existing squared-norm-two root r, require

    g(r mod 2N)=1.

This is literally the same linear sign equation as the code minimum-word equation. Enumerate all roots: in raw scale 1/sqrt(2) they are the coordinate vectors of magnitude two, plus sign choices on weight-four codewords. Convert them to residues in an integral basis and apply the shared solver in degree one.

| Candidate | Shortest unoriented lines | Result |
|---|---:|---|
| Hamming / E8 Construction A | 120 | Inconsistent sign equations |
| Golay Construction A | 24 | Rank 12 of 24, 4,096 solutions |

The E8 elimination stops as soon as it encounters an inconsistent equation, so the partial rank 5 in the log is not the rank of its full row system. A contradiction is enough to exclude a root-excluding linear character. For Golay every solution is recovered by Gaussian elimination. Convert the 4,096 characters back to vectors a using the inverse integral Gram matrix. Every class is singular and every raw vector has odd coordinates. As in CP16, coordinate sign changes make each one congruent to the all-one raw vector modulo 4, hence they are one orbit modulo 2N. Choose the canonical representative only after solving. The even neighbor's HNF again equals the previous generated Leech lattice exactly, with scale-1/sqrt(8) basis determinant 68,719,476,736 and 196,560 shortest vectors.

This avoids the CP16 scan of all 8,390,655 possible singular nonzero residue classes by solving for the necessary property directly. The old lemma, even-neighbor requirements and proof of existence for the surviving orbit still apply. The first two sign problems have the same form g(shortest)=1 but their label sets are different.

A limiting comparison: unlike a code's new coordinate, an even lattice neighbor cannot always be exchanged with the original lattice by an isometry. In rank 24 the original N has 48 roots and the repaired Leech lattice has zero. Their squared-norm-two counts disagree. Consequently a universal requirement of isometric interchangeability of each successive object would fail on the desired path. Any proposed unified rule must state what relationships are compared, rather than demand indiscriminate sameness.

### 3.3 Reversible sign law on the repaired lattice

For an associative central binary lift of the mod-two Leech residue space, reversibility of shortest labels gives g(p)=0 on the shortest residues, and the previous sign-balance argument requires g to be nonzero. Associativity limits the square law to a quadratic Boolean function. Feed the CP14 certificate's 299 independent shortest-residue tests into the same degree-increasing solver. Both coordinate versions give degree one rank 24 of 24 (only zero), then degree two rank 299 of 300 (one-dimensional kernel). The unique nonzero solution agrees exactly with the previous quadratic norm form. Independently rerun the full stored certificate checks, verifying lattice membership, shortest length and independence. The norm form annihilates all shortest residues because their physical squared norm is four; the subset tests give the rank lower bound. Thus no full shell enumeration is needed to identify this law.

Here the shared solver does not choose the sign requirement: g(shortest)=0 is dictated by the inherited reversible-lift model, unlike the earlier g(shortest)=1. Nor does the code's unique bit tag logically entail that one should introduce a central group extension. This is an algebraic compression of three tasks.

## 4. Trigger a new description type only at a missing reciprocal join

Checkpoint 16 required missing triples in an odd-on-w class and universal compatibility. Checkpoint 17 recovered the class from the count table but unconditional extensions could continue indefinitely. Combine these ideas and express the repair trigger as a measurable count on an intrinsic quotient.

Let H be the binary label space, d its nonnegative count function. For a positive count m define U_m to be the linear span of all exceptions {x:d(x)!=m}. Seek an m with U_m proper. This is the CP17 exchange criterion. There is at most one such m (the complements of two hyperplanes intersect). If there is none the table is ineligible for this repair, not a successful completed table.

Write U=U_m. Every label outside U has the same count m. Require that every x outside U have a representation x=y+z with y,z outside U. Since x is nonzero, y and z are distinct. Equivalently the nonzero class of x in H/U must be a sum of two distinct nonzero quotient classes. This is an explicit chosen reciprocity condition referring to the classes detected by the exception span; the previous gauge covariance is retained.

Define A=indicator(H outside U), and form J=A*A by exactly the same XOR join as in the coding problem. For each x outside U,

    J(x) = |H| - 2|U|.

Proof: the forbidden y's lie either in U or x+U, disjoint cosets because x is outside U. All other y's work. Let q=dim(H/U). The value is (2^q-2)|U|. It vanishes precisely when q=1 and is positive for q>=2. This is also precisely the distinction between having a unique nonzero quotient direction and having a group of count-preserving linear changes that can move every nonzero quotient direction to another one. Choose a complement of U and apply GL(q,2) on it while fixing U pointwise; all outside counts equal m. The quotient rank-one case admits no such exchange between distinct directions.

If J vanishes, extend binary rank by one while preserving old counts. Sign-gauge covariance and one count-preserving exchange force the new labels to have count m as proved in CP17. The exception set and its span stay unchanged; quotient rank increases from one to two and all reciprocal joins become possible. The rule of repairing a missing relationship now says to stop. When a table starts with q>=2, no repair is called for. This is different from continuing the exchange operation unconditionally. The earlier CP17 global central-kernel bound also forbids further independent compatible bits, under stronger assumptions.

### 4.1 Leech result

On five independently recovered frames in each of the two generated coordinate models, the implementation first calculates m and U from the actual count table, not from a supplied w or rank. The old results are identical to the new results in every run:

| Count property | Before | After one extension |
|---|---:|---:|
| Count m | 24 | 24 |
| Size of exception span U | 2,048 | 2,048 |
| Eligible labels | 2,048 | 6,144 |
| Ordered partner pairs per eligible label | 0 | 4,096 |
| Total states | 98,580 | 196,884 |

All 6,144 eligible labels in the final table have partners. 4,096 ordered partner pairs per label means 2,048 unordered pairs. Each distinct quotient triple has one representative in each of its three nonzero classes; there are 4,194,304 such triples. This is the number already recovered by the exchange geometry of CP17. No further state extension is requested by this join condition. Neither dimension nor m nor the number of iterations is given as a stop target. The argument uses the positive-plateau selection and the demand for a reciprocal join, both chosen as part of the model.

### 4.2 Controls

The smaller native cases still exhibit the same local form whenever the plateau exists. They cannot be dropped silently.

| Branch | Cross count | Before: eligible labels, partners | After: eligible labels, partners |
|---|---:|---|---|
| Hamming/E8 | 135 | 64, 0 | 192, 128 |
| Ternary tetracode | 6 | 2, 0 | 6, 4 |
| Ternary Golay | 991 | Ineligible | No repair by this model |
| Hexacode/K12 | 1,701 | 32, 0 | 96, 64 |

The companion tests here count shell channels only, without adding the quadratic dimension at zero; the Leech calculation includes it as in CP16/17. Their local reciprocity test is not the global sign-balance test. Hamming still fails the global square/gauge test, K12 still lacks the necessary full-span cross, and the tetracode fails the previous global conditions. Additionally twenty synthetic cases with binary ranks two through six and varied exception ranks verify that extension is triggered exactly when the quotient rank is one. They stop after the one repair if required, or immediately if already complete.

The scalar degree-four Griess recognition of CP15/17 is inherited, not rerun in CP18. The local trigger cannot by itself force interaction coefficients, actual automorphisms or the Monster.

## 5. What the shared rulebase currently contains

There is now a genuinely shared executable operation: XOR join/count in code growth, parity-color propagation and reciprocal coverage, plus binary sign-equation solving over shortest relations in three distinct steps. Earlier CP15 uses more general tensor contraction for the interaction test; CP17 reduces it to comparison under a single exchange. The shared rule schema is

    form descriptions of joined relations;
    check coverage or equality after the relevant context change;
    if deficient, solve for the least compatible extra distinction;
    repeat while a relevant deficiency remains.

A careful count of what remains supplied matters more than a progress percentage. The following stages still have different eligibility conditions.

| Stage | Repair trigger | Admissible distinction | What stops it |
|---|---|---|---|
| Greedy descriptions | Colliding short error descriptions / imperfect coverage | New column / binary rank | Perfect coverage, balance and other checks |
| Code extension | Failure of all-deletion perfectness | One extra bit function | All deletions have unique decoding |
| Lattice neighbor | Root obstruction to full nonvacuous cross | Index-two even unimodular neighbor | No bad shortest roots plus inherited cross test |
| Central sign sector | Eligible quotient class lacks reciprocal partners | Conservative binary label extension | All eligible classes have partners |
| Reversible lift | Zero square law conflicts with global balance | Nonzero Boolean quadratic form | Unique compatible law |
| Product | Unequal closed contractions under exchange | Coefficients in prior equivariant family | Single sign-gauge orbit at degree four |

The new proof ties code parity to coordinate exchange and removes an independently prescribed parity formula. The shared root exclusion equations tie that repair to the lattice parity choice. The new quotient join trigger ties the first extension to an observable failure and avoids arbitrary repeated doubling. But the allowed operations, shortestness selection, and comparison conditions remain structured inputs. The immediate research challenge is to generate the applicable contexts and requirements via a uniform relation grammar. In particular do not call every failed comparison a license to add arbitrary labels: the same context must be retained and repaired, and the admissible extension family must be defined in advance. The Hamming and K12 positive controls show why purely local success cannot be the final selector.

## 6. Reproduction

From the cumulative handoff folder, using Python with NumPy and SymPy, assertions enabled:

    python checkpoint18/puncture_exchange.py
    python checkpoint18/common_joins.py
    python checkpoint18/common_sign_solver.py
    python checkpoint18/root_character.py
    python checkpoint18/root_character.py --cyclic
    python checkpoint18/reciprocal_trigger.py
    python checkpoint18/reciprocal_trigger.py --greedy
    python checkpoint18/reciprocal_trigger.py --companions
    python checkpoint18/reciprocal_trigger.py --controls
    python checkpoint14/verify_square_certificate.py
    python checkpoint14/verify_square_certificate.py --greedy

Logs and the permutation/tag witness accompany the scripts. The previous cumulative archive payloads are preserved. The computational tests include use of inherited code/lattice builders, exact certificates and the XOR join implementation, so they are consistency checks within this extended model and not fully independent discovery runs.
