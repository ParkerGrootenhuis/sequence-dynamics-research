# Checkpoint 16 — Minimal conservative completion generates descriptor types

**Date:** 18 December 2026  
**Goal:** A genuinely repeated, short, generative rule with the Monster as an emergent output, not a list of instructions naming its known intermediate objects.

## Executive result

The candidate rule is now:

> Join descriptions over shared labels; compare the resulting descriptions in every required context. If coverage or consistency fails, make the smallest conservative extension that can repair the failure, and close under the same joins. Repeat.

Checkpoint 15 had one common *operation*, tensor contraction/counting over shared labels. It did not choose all of the types of labels being contracted. This checkpoint tests whether the operation can generate new descriptor types from an observed obstruction. It gives three conditional results:

1. Starting with ordinary binary Construction A, scan ALL possible one-bit lattice repairs (even unimodular index-two neighbors), with no prescribed parity vector. The 8-dimensional candidate fails the inherited sign balance test in all 135 neighbors, all 18,225 checked crosses. For the 24-dimensional candidate there are 8,390,655 nonzero singular residue classes. A general full-cross/nonvacuity obstruction excludes 8,386,559; the 4,096 survivors are one isometry orbit. The canonical representative is computed, and its integer lattice basis equals the previously generated Leech lattice exactly, in both coordinate models. Thus the special parity repair can be replaced by a minimal-change search under the existing cross criterion.
2. Before adding the sign sector, measure the geometric character multiplicities on the actual cross in the Leech lattice. Exactly 2,048 eligible characters each carry 24 old shell-line symbols. NONE has a reciprocal triple of distinct nonzero old labels of that same size. If old multiplicities must be preserved, and any new label must admit the same reciprocal interactions with **every** eligible old label, then the minimum extra binary rank is one. Closure from a single fresh label produces 1 -> 2,049 -> 4,096 new labels, each of dimension 24; 98,304 new states emerge. The extra binary sign distinction and the size of its negative sector need no longer be named as input to this conditional completion.
3. Two old descriptor families admit contextual descriptions: orientation-independent overlap moments first become nonconstant at degree two and have rank 300, while the sign evaluations of shortest-line residues are 98,280 distinct orthogonal character functions. Both ranks were checked in both generated code models. Recombining with the forced 98,304 gives 196,884.

These are not a proof that the Monster emerges from a featureless initial string. The constraints and families of admissible extensions remain inputs. The tests do not establish that a single universally specified rule creates those constraints. In particular, universal compatibility, not merely existential completion, is essential (an explicit sparse counterexample has only 96 new labels). The lattice neighbor method and the Golay-to-Leech route are classical; the contribution here is the exact conditional selection and integration into the preceding experimental recursion, not a claim of new classical constructions or of priority.

## 1. Replacing the special lattice parity instruction with an exhaustive minimum repair

We start with the binary codes selected in checkpoint 08's length-free perfect-collision scan. Its two nontrivial Type-II binary candidates, in increasing length, are the extended Hamming and Golay codes. The code is taken as an output of the earlier process, not a stored matrix.

Let C be binary self-dual and doubly even, length n, and set

    N = { y/sqrt(2) : y in Z^n, y mod 2 in C }.

This is even integral because dot products mod 2 vanish on C and squared norms of y are 0 mod 4; it is unimodular because the unscaled integer lifts have index 2^(n/2) in Z^n. Ordinary Construction A always contains the coordinate norm-two roots sqrt(2)e_i. Instead of prescribing a parity correction, first test N unmodified, then all distinct even unimodular lattices sharing an index-two sublattice with N. This is the smallest nontrivial change in the sense of the common sublattice index (not a universal complexity metric).

This is the classical Kneser neighbor framework. See John Voight, *Kneser's method of neighbors*, https://jvoight.github.io/articles/kneser-033024.pdf ; Lieven Le Bruyn, *The Leech lattice neighbour*, https://lievenlebruyn.github.io/neverendingbooks/the-leech-lattice-neighbour/ .

### 1.1 All possible one-bit repairs, not a list of guessed vectors

For nonzero a in N/2N define the character chi_a(x)=(a,x) mod 2. Every index-two sublattice M of N is the kernel of a unique such nonzero character, by unimodularity. Its dual is N + Z(a/2). A distinct even unimodular neighbor of N containing M must add a/2+u for some u in N. For this to generate an order-two coset of M requires a in M; equivalently norm(a) is even, automatic here. For the enlarged lattice to be integral and even, norm(a)/2 must vanish mod 2. Conversely, if this singularity condition holds, norm(a/2) is integral and

    norm(a/2+u) = norm(a)/4 + (a,u) + norm(u).

Choose chi_a(u) to cancel its parity. Exactly one of the two cosets of N/M does this, so there is exactly one even neighbor per nonzero singular residue. In particular one can find a' congruent to a mod 2N with norm(a') divisible by 8, and take M + Z(a'/2). No particular a is supplied.

Raw integer lifts of a have the form c+2b, with c a binary codeword and b a representative of F_2^n/C. These enumerate N/2N bijectively. The quadratic singularity check in raw coordinates is

    q(a) = wt(c)/4 + parity(b AND complement(c)) mod 2.

If c is not all-ones, the linear form on b is nonzero on the quotient, since 1+c belongs to C and is nonzero. Exactly half the quotient satisfies the equation. The all-ones c gives all b when n is divisible by eight. The zero residue is excluded. Both explicit parity computations and these formulas give:

| n | weight of c | number of singular nonzero residues |
|---|---:|---:|
| 8 | 0 | 7 |
| 8 | 4 | 112 |
| 8 | 8 | 16 |
| 24 | 0 | 2,047 |
| 24 | 8 | 1,554,432 |
| 24 | 12 | 5,275,648 |
| 24 | 16 | 1,554,432 |
| 24 | 24 | 4,096 |

Totals 135 and 8,390,655, respectively. This is an exhaustive residue-class calculation, not 8 million independent full lattice or automorphism computations.

### 1.2 Why roots obstruct the earlier describing rule in rank >=9

In checkpoint 15, the Leech branch was selected using a full-span cross and nonvacuous eligible character classes as well as sign/gauge balance. A cross is found from shortest perpendicular pair sums/differences, with one common residue w mod 2L. The required half-sums and half-differences of all cross pairs must themselves be shortest vectors.

**Lemma.** In an even positive-definite integral lattice of rank n>=9 with shortest squared norm two, a full-span cross with the above properties has no shortest vector whose inner product with w is odd.

Proof. Let the n perpendicular cross lines have representatives f_i, with squared norm four, and write e_i=f_i/2, an orthonormal basis. Because the half-sums and differences are roots, e_i+e_j and e_i-e_j lie in L. For any root r, integrality of (r,e_i±e_j) implies that every coordinate of r in this basis is integral or every coordinate is half-integral: x_i±x_j integers for every pair. The half-integral case has squared norm at least n/4>2 and is impossible. Thus every shortest root is ±e_i±e_j and has an even inner product with every f_k=2e_k. Since f_k is a representative of w, all odd-on-w shortest-line classes are empty. If there is no qualifying full cross in the first place, the condition also fails. QED.

This is a consequence of the already supplied cross/nonvacuity requirement, not an input requiring rootlessness. Without that requirement, ordinary Construction A and numerous neighbors remain allowed.

In rank 24, any raw c with at least one zero coordinate retains the corresponding norm-two coordinate root: its inner product with a is even, so the root lies in M. Therefore all such neighbors fail by the lemma, including 8,386,559 of the singular classes. N itself also fails by the lemma. The only unexcluded parity c is all-ones. Its 4,096 b choices form one orbit under coordinate sign flips (each odd integer 1 or 3 can be changed to 1 modulo 4; 4Z^n is in the raw 2N). This fact is checked for every representative. Hence only one isometry class remains.

Only NOW choose canonical raw a=(1,...,1). The kernel equation is sum(y_i)=0 mod 4. The computed norm-corrected raw a' is (-3,1,...,1). At scale 1/sqrt(8), the repaired lattice is generated by 2M in raw coordinates and a'. The HNF has determinant 2^36 = 68,719,476,736 and is EXACTLY equal to the HNF of the previous independently generated Leech lattice in both coordinate models. Its even unimodular Gram determinant is one. Its shortest shell is the earlier verified 196,560 vectors. Previous Leech tests verify its qualifying full, nonvacuous balanced crosses.

No predetermined a or all-ones parity check is used in enumerating the candidates. The explicit generated code is of course an input to this stage. Comparison with the old special construction is a verification at the end, not a search restriction.

### 1.3 Rank-eight branch, exact negative control

The rank bound in the lemma does not exclude rank eight. Enumerate all 135 singular nonzero classes, construct each even neighbor by integer HNF, enumerate all its raw length-16 vectors in the 1/sqrt(8) scale, and find all perpendicular-sum residue classes.

All 135 neighbors have 120 shortest lines, 135 full eight-line cross classes, and full rank 36 for the quadratic square-law evaluation matrix. All 18,225 recorded crosses have F of binary rank seven and each odd-on-w class has precisely one shortest line. Full rank 36 forces the zero square map, and previous gauge covariance requires the multiplicity to be divisible by 2^(8-7)=2. One fails. The unmodified rank-eight Construction A is isometric to the previously tested E8 case (uniqueness of the rank-eight even unimodular lattice); the code checks every distinct neighbor directly, not the unmodified parent. This rank-eight rejection inherits the checkpoint 14/15 choice of gauge/representation criterion; it is not a consequence of the lattice neighbor operation alone.

Result: relative to the already generated two Type-II codes and the full nonvacuous balanced cross test, the Leech parity repair is uniquely selected up to isometry by minimum nontrivial index. This is not a classification of all conceivable lattices or all larger-index repairs.

## 2. A missing triple that forces a new descriptor type

### 2.1 Measure first, add later

Checkpoint 14 recovered a full cross from shortest perpendicular pairs. Its half-pair residue space F is binary rank 12, contains w, and is totally isotropic with respect to the lattice mod-two form. For each shortest lattice line p evaluate the character on F,

    x_p(f) = (p,f) mod 2.

The old label space is H = F*, dimension 12. Measure old character multiplicities m(x) by counting shell lines. The orientation-invariant quadratic family lies at label zero; its dimension is not relevant to the eligible class.

In each of five recovered crosses per coordinate model, the character labels odd on w form the affine hyperplane A=(x(w)=1). All 2,048 have m(x)=24. The nonzero even characters have 64 or zero old shell channels, never 24; the zero character has 552 old shell-line channels and 300 quadratic channels if included. Thus among nonzero old labels the set of multiplicity-24 labels is precisely A.

We seek reciprocal balanced triples x+y+z=0, with all three labels distinct, nonzero and carrying equal numbers of channels. This condition comes from the type of channel matching in the preceding interaction stage, not from ordinary sequence description by itself. Before an extra sign label is supplied, the count of partners is the XOR convolution of the indicator of the 24-channel class with itself, at each eligible x. It gives zero at every x in A. Direct proof: a sum of two A labels is even on w, and three labels of A cannot sum to zero. This proof establishes failure for the given multiplicity table independent of coordinate choice.

### 2.2 Minimal conservative binary completion

Treat H as a subspace of a possible larger binary label space H'. Require:

- Keep every old label's multiplicity unchanged (conservative extension).
- Require a reciprocal triple involving a new label for each eligible old label x in A.
- Upon introducing a new label y of the same multiplicity, require it to interact on equal terms with *every* x in A. Thus y+x must be another new label, with the same multiplicity, and repeat the same rule for generated labels.

Zero extra binary dimensions cannot repair, because all the old multiplicities are fixed. One dimension is sufficient: pick any y not in H and assign m=24. Because y+x is still outside H, no old count changes. Starting from y the first join round adds y+A (2,048 labels). Since A+A equals the entire even hyperplane and A spans H, the second join round fills y+H. This is the exact forced closure:

    1 -> 2,049 -> 4,096 (fixed point)

Every new label has the inherited multiplicity 24, so the number of new states is

    4,096 * 24 = 98,304.

Neither 24, the new rank, nor 98,304 is a search target in the implementation. 24 is measured from H; the minimum additional rank is proved, and the closure is counted. It is checked on five crosses in each generated model. Earlier all-cross geometric results explain why no special choice of cross is used here beyond the assumption of the qualifying full crosses.

The restriction H' -> F* can be dualized: the new label space is the character space of an elementary abelian extension K of F of kernel order two, with old characters trivial on that kernel and new characters nontrivial. This is the distinction that previously had to be supplied as an extra sign z. If required to extend globally to an associative group above V=L/2L of that same minimal kernel order, the kernel is central (the only automorphism of C2 is trivial). The new calculation does not by itself select a global multiplication law. With the previous shortest-vector reversibility, cross restrictions and gauge covariance assumptions, the square-law calculation of checkpoint 14 excludes the zero law and forces the nondegenerate Clifford sign law; the new sector then has the previous spin dimensions. The new argument gives a reason to add a label type; it is not a derivation of all those earlier representation axioms.

### 2.3 Deliberate counterexample to a weaker rule

The requirement that each eligible old x merely has *some* reciprocal triple would NOT force 4,096 fresh labels. Decompose the even hyperplane U=ker(w) of rank 11 as U_5 + U_6 (direct sum). Choose x0 in A and one extra y. Use just

    T = (y + U_5) union (y + x0 + U_6).

There are 32+64=96 new labels, each with 24 channels. Every x in A is a sum of one member of each half of T, so existential triple coverage holds with 2,304 new states. But not every y' in T can be paired with every x in A, and T is not translation closed. The complete 98,304-state result therefore demands uniform *all-context* completion, not just enough labels to patch missing relations. The script verifies this explicit counterexample. It matters for the claim of minimality: 98,304 is the unique full translation closure under the stated assumptions, not the minimum over all possible nonlinear description systems.

### 2.4 Native companion controls

All small native companion crosses from checkpoint 15 were also examined. The label diagnostic itself (before application of global balance and full-span restrictions) is not specific to the Leech lattice.

| native branch | cross size / real rank | F rank | odd m | missing triples | full new closure size (states) |
|---|---|---|---|---|---|
| Hamming/E8 | 8/8 | 7 | 1 | 64 | 128 |
| ternary tetracode | 2/4 | 2 | 1 | 2 | 4 |
| ternary Golay | 4/12 or 12/12 | 4 or 11 | 0 or 16, or all zero | ineligible | not defined |
| hexacode/K12 | 6/12 | 6 | 6 | 32 | 384 |
| Leech | 24/24 | 12 | 24 | 2,048 | 98,304 |

Hamming: all 135 crosses agree; tetracode: all six agree; ternary Golay: 990 partial crosses are nonuniform and one full cross has empty eligible classes; K12: all 1,701 crosses agree. Thus K12 also produces a fresh sign-label class by this rule; that is consistent with the earlier K12 positive local balance result. To select Leech amongst these candidates we still need the earlier full-span/nonvacuity and global compatibility criteria. The missing triple operation alone is not a Monster-specific selector.

## 3. Allow the previous descriptor spaces to be observed, rather than declared

The old quadratic and shell sectors can be motivated using two context families. These are still distinct supplied primitive families.

### 3.1 Orientation-independent geometric overlaps

Shortest lines are unordered ±p. Moment observations p·u for some shortest line context u must be averaged over the two orientations. At degree zero the rank is one (constant); at degree one the average vanishes. At degree two, contexts give (p·u)^2 = tr(pp^T uu^T). The first nonconstant polynomial degree is therefore two. Since the measured cross contains the shortest half sums/differences of every coordinate pair, their projectors span the entire space of real symmetric n-by-n matrices: from e_i+e_j and e_i-e_j obtain e_i e_j^T+e_j e_i^T by subtraction and e_i e_i^T+e_j e_j^T by addition; combine three coordinate pairs to isolate each diagonal. Hence the context matrix has rank n(n+1)/2. Equal squared-overlap signatures imply pp^T=qq^T, so they distinguish all shortest lines.

In each coordinate model, 552 shortest unoriented half-sum/difference probes with max absolute raw coordinate four were selected as a convenient complete subset. Modular elimination (prime 101) selected 300 independent projector rows from all 552; the nonzero minor mod 101 proves full rank over the reals, with the symmetric-matrix dimension as upper bound. 300 is obtained without imposing the desired rank as a stopping target. The witnesses are saved in JSON. This does not uniquely privilege polynomial moments among every possible observable family.

### 3.2 Contextual sign functions

The nontrivial real multiplicative sign function of an integer additive scalar is the parity character t -> (-1)^t. Evaluate it for p against each lattice residue x:

    chi_p(x) = (-1)^((p,x) mod 2).

Orientation reversal is invisible. The lattice Gram form mod 2 is nondegenerate, and all 98,280 shortest lines have distinct nonzero residues, so their sign characters are distinct. Progressively admit the n lattice basis contexts (one at a time); in both generated coordinate models, the measured number of distinguishable signatures reaches 98,280 only once all 24 such basis contexts have been admitted in the chosen order. At 23 basis contexts the count is 98,004 in both runs. The intermediate counts differ by basis choice and are saved in logs.

For the full finite residue group V, character orthogonality is exact:

    average_{x in V} chi_p(x) chi_q(x) = 1 if p=q as residues, 0 otherwise.

For p != q, a basis residue with odd pairing against p+q gives a sign-changing translation pairing all terms. Thus these context functions are independent and orthogonal without postulating 98,280 independent shell symbols directly. No large dense Fourier matrix is needed.

### 3.3 Resulting dimension

Within the already assumed sign-character covariance structure, the quadratic space is at the trivial full character, the old shell symbols have their distinct geometric sign characters, and the fresh sector is nontrivial on the newly added central sign. They are distinct sectors; with the invariant form they sum directly. This yields

    300 + 98,280 + 98,304 = 196,884.

Merely taking two families of observable functions and measuring their ranks does NOT establish this direct sum in the abstract: the inherited group action (including the assignment of the geometric quadratic space to the trivial character) is needed. The exact prior degree-four contraction/recognition stage then uses this recovered type/rank data to approach the Griess multiplication. Checkpoint 15's recognition conclusions are inherited, not recomputed here from a totally untyped state. No new generators of the Monster or minimal universal-program proof are claimed.

## 4. What changed in the path

| Previously supplied instruction | Now recoverable, conditionally | What remains supplied |
|---|---|---|
| Explicit collision-free forbidden sets | Join/count zero residual (checkpoint 15) | arithmetic labels, admissible structures |
| Prescribed odd parity adjustment of code lattice | Minimum index neighbor selected by cross/nonvacuity; 8,390,655 exact alternatives | Construction A, even unimodularity, index metric, full-cross/gauge test |
| Declare a 300-dimensional geometric sector | First nonconstant orientation-even moment family, measured rank | polynomial context family, geometric orientations |
| Declare 98,280 shell line symbols | Distinct sign contexts, exact character independence | parity characters and lattice contexts |
| Supply an additional binary sign type | Missing reciprocal triples plus smallest conservative completion and all-context closure | binary label extension model, reciprocal and universal compatibility |
| Supply 98,304-dimensional sector | 4,096 new character labels of size 24 | the same universal closure, inherited channel balance |
| Supply order four terminal check | Automatically enumerated comparison equations, ambiguity at degree 3, first single sign-gauge orbit at degree 4 (checkpoint 15) | interaction ansatz, prescribed equivariance, admissibility/invariants |

We are closer to a common *schema*, not yet at a single program. In particular the same phrase "smallest possible extension" currently has different meanings (extra binary rank, lattice intersection index, moment degree). A genuine unification should nominate one grammar, one size ordering, one consistency relation, and a fixed initial seed. It should produce its own model of what a context is, rather than selecting one based on knowing the desired next stage.

The most valuable next test is to formalize universal-context completion as an operation on finite typed relation tables, then ask if even the allowed context operations can be generated from it. A decisive falsification attempt: compare a finite recurrence using only addition/join, equality, and a new-name operation against alternatives (especially E8 and K12); quantify whether degree, index and label rank can be expressed as the same increase in description budget. It must reject additions that are gratuitous, and terminate for a stated reason. Do not silently introduce a Monster-dependent typing rule. A further mathematical question is whether the universal triple closure can itself be derived from the earlier global covariance rather than independently supplied, and whether the two contextual observable families can emerge from one invariant pairing functor. Continue to distinguish local sign repair from the actual global Griess algebra.

## 5. Reproduction

Run from the top-level handoff directory with Python, NumPy, SymPy, and the preceding scripts. No large external dataset or remote solver required.

    OPENBLAS_NUM_THREADS=1 python checkpoint16/neighbor_completion.py
    OPENBLAS_NUM_THREADS=1 python checkpoint16/neighbor_completion.py --cyclic
    OPENBLAS_NUM_THREADS=1 python checkpoint16/missing_triples.py
    OPENBLAS_NUM_THREADS=1 python checkpoint16/missing_triples.py --greedy
    OPENBLAS_NUM_THREADS=1 python checkpoint16/missing_triples.py --companions
    OPENBLAS_NUM_THREADS=1 python checkpoint16/context_layers.py
    OPENBLAS_NUM_THREADS=1 python checkpoint16/context_layers.py --greedy

The first neighbor test checks both length-free Type-II candidates without prefiltering for rootlessness; the cyclic test is an independent generated Golay coordinate model. The missing-triple and context scripts use the previous generated Leech construction to measure the exact character data; the independent HNF equality connects it to the new neighbor search. The prior greedy builder uses its inherited rootless filter; this is a control reconstruction, not evidence that the new search used that filter. All seven executions completed. See the corresponding logs, protocol, and rank witnesses. All previous checkpoint payloads have been preserved.
