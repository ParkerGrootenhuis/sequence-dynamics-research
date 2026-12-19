# Checkpoint 23 — Recover the algebra and its exchange by continuing descriptions

[Project and reproduction instructions](README.md) · [Source](code/checkpoint23/) · Run `bash code/reproduce.sh linear` from the project folder.

Section labels follow the [repository conventions](../../CONVENTIONS.md). **Theorem** applies to deductions under the stated hypotheses, **Finite** to exact computations, **Empirical** to sample checks and **Heuristic** to design choices or interpretations. Paths below refer to the prepared run directory.

18 December 2026. This checkpoint extends the compact conditional constructor of checkpoint 22. The goal is to replace externally prescribed operations with the same comparison-and-completion principle that began the sequence research.

## 1. Result in ordinary language — Theorem, Finite

The previous compact program gave the instructions for multiplying objects in the final algebra and gave a separate formula for the sixth group generator (the exchange between different kinds of descriptions). These are among the most specialized parts of the route. This checkpoint makes the program work out all five free normalized coefficients of the inherited algebra family, and then work out the entire exchange, by comparing descriptions and extending the consequences of agreed products.

The central operation is: **join two descriptions; compare the results of equivalent continuations; when a new description is determined, record it and repeat.**

For instance, if going from coordinate 0 to 1 and back gives the same result as staying put, an unknown interaction coefficient K must satisfy K²=1. If going from 0 to 1 to 2 agrees with going directly from 0 to 2, the same coefficient must satisfy K²=K. Together these conditions force K=1. The computer generated 529 such comparisons; it was not supplied a target value of K.

The program starts with the generated binary code and geometric space from CP22. It uses the previously established form of the possible interaction rules, with the numerical parameters left unknown. It determines the parameters, selects elementary corresponding descriptions by their diagonal signatures, recursively completes their products, and gives a runnable sixth transformation on the whole 196,884-dimensional space. The former direct frame-exchange implementation is absent from the portable version.

This is progress on the repeated-rule objective. It is still conditional. It does not derive binary arithmetic, geometric space, the normalized invariant algebra family, or the coarse exchange requirement from a single seed.

## 2. What was supplied and what was determined — Theorem, Finite

CP12–15 described a six-parameter family of centralizer-invariant commutative metric products in the existing geometry. The spin-factor contribution is separated off, and the nonzero shell anisotropy parameter s is normalized to 1 (CP10/11 explain why nonzero scaling does not change the orthogonal symmetry group). The remaining symbols are a,c,d,K,t:

* a: action of symmetric components on the signed-shift components;
* c,d: the two terms in mixed shell/signed-shift products;
* K: multiplier of the signed triangular shell products;
* t: matrix cubic coefficient in excess of the universal spin-factor product.

The support and tensor forms, unit, metric and normalized shell-square coefficient are inherited, as is the previously investigated coarse grading exchange. In gcd and integer arithmetic conventions, coefficients are computed for 64 times multiplication. In the propagated exchange, every image is stored as eight times the actual image; integrality is checked, and a final exact comparison confirms this choice is valid. This encoding is a convenience for the already selected branch, not a mathematical assumption used to rule out other product parameters.

The five unknowns are derived at runtime:

| Parameter | Derived value | Comparison |
|---|---:|---|
| a | 1 | Eigenvalue signatures under the fixed coordinate diagonals |
| t | 1 | Matching a symmetric off-diagonal signature to a frame-shell signature |
| c | 1/8 | Repeated squares and metric |
| d | -1/4 | Repeated squares and metric |
| K | 1 | Equivalent paths of length two and their shorter descriptions |

The result agrees with the previously obtained CP12–15 invariant family. CP15 already found the values by enumerating scalar cubic contractions through degree four. The new advance is an executable route that derives them by local continuation comparisons and uses them immediately to reconstruct the complete final exchange. The portable constructor does not load the CP15 certificates or use the tuple of correct coefficients as an input.

## 3. Why the coefficient comparisons work — Theorem

Assume an orthogonal involution J that fixes all A_ii, preserves the binary-character grading, and exchanges the shell and twisted components on the odd half. These are CP11's coarse conditions, after the character plateau is recovered from measured multiplicities as in CP17. Exchanging sectors is a supplied condition; the existence of an appropriate Monster operator follows here via comparison after construction, using the previous mathematical identification.

For a basis key k form its signature by multiplying it by each D_i=A_ii and recording the eigenvalues. Since J(D_i)=D_i, these signatures must be unchanged under J. A single twisted coordinate on the first odd character is tested against every available shell line. Solving the signature equalities with unknown a leaves exactly one pair and a=1. There is no target coefficient in the search. Within an odd character block the shell signatures are then distinct and match the twisted signatures one-to-one.

For t: the square of any matched odd shell vector has nonzero symmetric off-diagonal part. The image of that square is the corresponding twisted square, whose components lie in the fixed diagonal and zero-character frame-shell space. Orthogonality and fixation of the diagonals imply the nonzero off-diagonal part has to map into the frame-shell space. Diagonal multiplication acts by scalar signatures on the off-diagonal basis and on the frame-shell lines. Thus at least one off-diagonal signature must occur among the frame signatures. Permutation of coordinate indices gives the same equations for any off-diagonal pair. Enumerate all 276 distinct frame signatures for a representative pair and solve them. The only real candidate is t=1 (a singular constant-signature case at t=0 cannot match any frame signature). This reasoning does not assume a formula for J(A_ij).

Next, for each of the 24 possible matched odd shell/twisted pairs, take its square and split the source and target by the joint diagonal signatures. On the source side each surviving signature is a singleton symmetric key. Normalize its coefficient; the target fixes a symbolic image. Every such comparison of squares must give the same image of a key. These images must also have the correct metric norm. The implementation makes 13,248 coefficient comparisons and 7,200 metric comparisons, including repeated and zero equations. There are four distinct nonzero polynomial equations. The resulting ideal is

    c + d/2 = 0
    d² - 1/16 = 0.

The two real roots are (c,d)=(-1/8,1/4) and (1/8,-1/4). They are related by reversing all shell signs together with K. The program chooses c>0, an orientation convention. This fixes no extra invariant mathematical information.

Finally use one seed matched pair on the first odd block and the just-recovered images of all A_ij. Multiplication by A_ij takes a twisted coordinate to another. The images are shell combinations whose triangle products have support and signs fixed by the inherited geometric/cocycle family but an unknown scale K. Compare paths j→i→k with the direct path j→k (or empty path if k=j). All choices of i≠j, k≠i are tested, 23²=529 paths. The first backtrack comparison gives a residual 1024(K²−1). The first triangle gives 32768(K²−K). Their ideal is K−1. In particular K=−1 passes backtracking but fails the triangle with residual 65536. This uses the same comparison of equivalent products and does not consult the known Griess coefficient.

The proof is conditional on the six-parameter model and the coarse exchange. The result is not a stronger unconditional uniqueness theorem than CP15, which imposed only local scalar contraction symmetry within its supplied model. Here the stronger coarse hypothesis permits a simpler and constructive continuation test.

## 4. Recovering the full exchange by the same continuation — Theorem

The actual rule is based on the identity

    J(u*v) = J(u)*J(v).

Start with all 24 diagonal keys fixed. Counts of the old shell and symmetric descriptions by binary character recover the unique positive plateau with width 24 and normal mask 1. The 12-bit character space and number of labels are measured from the generated space.

Pick the least uncovered character on the plateau, choose one coordinate channel, and match its complete diagonal signature against the available shell descriptions. Choose the common sign + as a convention. No exchange entries, octad Walsh matrix, Ising axis, odd sign assignment, or other explicit frame formula are used for construction.

Square and split the first pair by fixed diagonal signatures. This recovers all 300 symmetric images, including the diagonals. Multiply its twisted coordinate by these known symmetric directions to propagate the other 23 coordinate matches. Involutivity supplies the reverse directions. Each new independent odd character is treated exactly the same way.

For any already accounted-for character x and newly selected odd character u, join the known seed shell line of u to all coordinate channels of x. Their products give a linear map M into the coordinate channels of x+u. Their mapped products give the corresponding target columns Y. To recover the next images, solve ZM=Y. No inverse formula is given. Start with I and repeat multiplication by M until their powers have a linear relation; the constant term gives the inverse automatically. Across 4,095 comparisons, the first nontrivial relation always occurs at degree two:

* M² + 48M − 448I=0 in 2,063 cases;
* M² − 48M − 448I=0 in 2,032 cases.

Every solve is exact and checked by ZM=Y. The original Griess formulas historically use a rank-one matrix inverse, but the recovery algorithm discovers its identity solely from repeated matrix compositions.

Repeat until no uncovered character remains. The number of completed labels doubles after each independent choice, without a supplied terminal seed count:

| Independent odd seed pairs | Labels covered | Explicit images |
|---:|---:|---:|
| 1 | 2 | 372 |
| 2 | 4 | 444 |
| 3 | 8 | 588 |
| 4 | 16 | 876 |
| 5 | 32 | 1,452 |
| 6 | 64 | 2,604 |
| 7 | 128 | 4,908 |
| 8 | 256 | 9,516 |
| 9 | 512 | 18,732 |
| 10 | 1,024 | 37,164 |
| 11 | 2,048 | 74,028 |
| 12 | 4,096 | 147,756 |

These explicit images account for the 300 symmetric components, 98,304 twisted components and 49,152 odd shell lines. Recover every remaining 49,128 even shell line by finding two already mapped odd lines whose product is that line, and comparing the mapped product. The search makes 1,888,847 candidate checks (longest search 924); all remaining descriptions obtain witnesses. Their images are kept as executable product witnesses, so there is no need to store the three million resulting coefficients. Total covered: 196,884. A separate verifier computes an additional distinct product witness for every one of the 49,128 remaining lines.

All steps use products, equality of descriptions, linear span and successive completion. This is an explicit algorithmic form of the CP11 covariance argument, with no supplied direct block reconstruction formulas. The 12 seed labels are selected by missing coverage. They constitute an independent binary basis of the discovered character space. The initial seed maps are fixed by the coarse swap and signatures up to a sign. Their independent choices are the known frame character gauge: 2^12 possibilities in CP11. No non-gauge matrix entries need be specified. Changing one *dependent* sign breaks product consistency.

## 5. Verification and controls — Finite

The numerical construction was executed in isolation with only the four construction source files, no historical imports and no precomputed tables. It generated all five normalized parameters and six explicit actions in 13.515 seconds, about 198 MiB peak RSS on this machine (Python 3.12, NumPy 2.3.5, SymPy 1.14.0). All six acted on a test vector and the recovered sixth was involutive there. The full audit separately generated the same output.

* Exactly 196,884 columns agree with CP22's direct exchange up to the known frame-character gauge 0x1. This means 3,258,552 nonzero entries agree individually.
* The complete blockwise involution and metric checks passed. Negative eigenspace dimension 96,256.
* A second fresh run with nonconstant signs on the independent starting pairs agrees on all 196,884 columns up to gauge 0x997.
* 49,152 odd coordinate descriptions have unique partners. Of the 24×24 comparisons in each of the 2,048 odd blocks, all 1,130,496 incorrect candidate pairs are rejected by the diagonal signatures.
* A second distinct product witness for each of 49,128 final lines gives exactly the same image.
* **Empirical.** 360 exact product tests (172 nonzero) agree between the derived and historical multiplication and are preserved by the recovered exchange. These are sampled tests, not exhaustive all-products verification.
* Reversing the dependent sign at character 7 produces a nonzero residual across all 24 relevant output channels.
* Setting K=-1 fails the explicit two-path comparison with residual 65536, even though the shorter backtracking comparison passes.

An independent historical cyclic-code coordinate system also recovered the same five coefficients and reproduced all 196,884 frame-exchange columns (3,258,552 nonzero entries) up to gauge 0x1. Its witness search made 1,892,764 tests, longest 918. This is a coordinate-convention control of the same mathematical branch, not an independent derivation of the branch.

Finiteness and equality of the generated group with the Monster use the previously established Griess/FLM compatibility and CP10 identification. The six actions of this checkpoint differ from the prior six only by multiplying the sixth by a known frame sign in the centralizer, so they generate the same group. A fresh group order or an independent existence proof is not claimed. The comparison to the historical transformation provides the link to this established identification; the local equations alone are a necessary conditional reconstruction test.

## 6. Construction size and interpretation — Finite, Heuristic

The CP23 portable implementation has four Python source files, 841 physical lines and 32,813 raw source bytes. The CP22 generator plus algebra required 535 lines and 19,077 bytes. This is an increase in source length because the new program solves equations and constructs the global action instead of having their results written into formulas. Source size is not a measure of the number of mathematical assumptions eliminated. NumPy and SymPy are again general-purpose dependencies and not included in the byte totals. No mathematical or algorithmic minimality claim is justified.

The more important comparison is:

| Earlier executor | Current executor |
|---|---|
| Prescribed normalized algebra coefficients | Computes all five free coefficients by local comparisons |
| Prescribed direct exchange formula | Recursively reconstructs all 196,884 images |
| Explicit octad Walsh and odd sign laws | Products and equivalent continuations |
| Specific inverse formula could be supplied | Inverse from first closed equality of composed maps |
| Predetermined sign formulas | Chooses independent signs; all dependent signs forced |

Still supplied: binary language, least-missing choice, balanced/perfect/rootless selection, geometric realization, quadratic residue and metric, compact signed-shift construction, graded state space, invariant six-parameter family with nonzero shell anisotropy, fixed diagonals and coarse odd-sector exchange, the remaining lattice-generator construction and external Monster-identification theorems. The CP19–21 countermodels are unresolved by this checkpoint; specifically, why a single simultaneous scalar context and unmarked pooling are necessary remains open. The direct exchange recipe has been removed from the *new* portable path, not from the historical archive. The five non-exchange group generators are unchanged.

This suggests the next target: use closed-continuation comparisons to derive the *allowed form* of the invariant product family and the coarse exchange, reducing the remaining structural assumptions. The CP14/18 derivations of the sign law and sector size are available as evidence for this step. Separately, test whether the same algorithm for completing equivalent descriptions can produce the lattice generator actions and a single-context replacement criterion. A quantitative rulebase claim must count the admissible descriptions and allowed equivalences as well as the execution code.

## 7. Reproduction

Run with assertions enabled and OPENBLAS_NUM_THREADS=1.

From the cumulative handoff:
    python checkpoint23/closure_exchange.py
    python checkpoint23/verify_closure.py
    python checkpoint23/cyclic_control.py

The linear run assembles the portable folder with constructor.py, closure_exchange.py, griess_family.py, recover_coefficients.py, requirements.txt and README.md. It needs no historical sources. After installing the listed dependencies, import Six from constructor (or execute constructor.py), construct Six(), use S.image(g,k) or S.apply(g,v) for the six exact rational generator actions and griess_family.product(S.B,u,v) for multiplication scaled by 64. The complete research audit lives in the cumulative handoff and is not needed at execution.

References for established context: Martin Seysen, *A computer-friendly construction of the monster*, https://arxiv.org/abs/2002.10921 ; Jonathan I. Hall, *Axial algebras and their Miyamoto groups*, https://cimpa2015algebraicreptheory.weebly.com/uploads/1/2/8/4/12846738/jonhallcimpa2015.pdf . See CP10–15 for detailed identification arguments. No priority claim is made for the classical geometry, group construction, Griess algebra or general theory of algebraic continuation. The numerical comparison-and-completion implementation is the incremental result of this checkpoint.
