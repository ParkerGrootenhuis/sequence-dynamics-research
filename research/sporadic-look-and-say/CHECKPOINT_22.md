# Checkpoint 22 — How small is the actual construction?

[Project and reproduction instructions](README.md) · [Source](code/checkpoint22/) · Run `bash code/reproduce.sh linear` from the project folder.

Section labels follow the [repository conventions](../../CONVENTIONS.md). **Theorem** applies to deductions under the stated hypotheses, **Finite** to exact computations, **Empirical** to sample checks and **Heuristic** to design choices or interpretations. Paths below refer to the prepared run directory.

18 December 2026. The purpose of this checkpoint is to distinguish the runnable mathematical construction from the research, recognition proofs, negative controls, certificates and experimental history that were accumulated during checkpoints 1–21. This is an implementation compression and a dependency audit, not a new proof that only one rule is necessary.

## 1. Main result — Finite

A standalone **459-line, 16,556-byte Python program** generates six executable sparse rational transformations of the 196,884-dimensional space, from the previously developed length-free missing-XOR search. It does not read any previous checkpoint, codeword list, lattice vector list, generator table, Monster matrices or saved descriptors. It can apply any of the six transformations to a basis vector or a sparse rational linear combination. Every operational descriptor field agrees exactly with checkpoint 10's independent historical run in the greedy coordinates.

An optional 76-line, 2,521-byte module defines the inherited Griess multiplication and invariant metric. Thus the generator system plus explicit algebra amounts to **535 lines and 19,077 bytes**. The algebra module is not imported by the generator-only path. Verification is a separate 133-line script, optionally consulting the previous checkpoint for equivalence.

| Source | Files | Physical lines | Nonblank, non-comment lines | Bytes | zlib level 9 bytes |
|---|---:|---:|---:|---:|---:|
| Historical handoff through CP21, Python only | 111 | 10,309 | 9,376 | 470,628 | 122,329 |
| Standalone generators | 1 | 459 | 407 | 16,556 | 5,786 |
| Optional algebra | 1 | 76 | 70 | 2,521 | 1,004 |
| Generators + algebra | 2 | 535 | 477 | 19,077 | 6,610 |
| New verification | 1 | 133 | 125 | 6,729 | 2,751 |

Raw source reduction relative to the cumulative historical Python code: 96.48% (28.43-fold) for generators; 95.95% (24.67-fold) including the product. These numbers compare a specialized executable recipe with a cumulative research archive that contains duplicates and alternative experiments; they are NOT a percentage of mathematical axioms removed, or a lower bound on minimal construction complexity. Source bytes include comments and blank lines. zlib uses concatenated source bytes in sorted relative path order for the old handoff and constructor-then-algebra order for the two-file system. The documented package dependencies, Python interpreter and underlying general-purpose mathematical libraries are not included in source measurements; neither are the verification script, generated outputs, README, historical documents or archives.

The default run was independently repeated in a newly created directory containing only the one source file, with Python isolated mode and OPENBLAS_NUM_THREADS=1. It produced identical descriptors in 3.867 seconds on this execution environment, peak resident memory about 200 MiB (204,316 KiB), using Python 3.12.16, NumPy 2.3.5, and SymPy 1.14.0. Timing is environment-specific. The generated descriptor JSON has 42,108 bytes as pretty-printed text (7,553 bytes in compact JSON, 1,478 bytes zlib9); it is output, not a seed input. The sixth generator is defined by an executable formula, not a dense matrix.

## 2. What is actually constructed? — Theorem, Finite

The first selection stage tests odd lengths and error radii without supplying 23, 24, or distance 7/8 as a stopping target. Pick the least absent XOR of up to an allowed number of previous column combinations, update all bounded sums, and repeat. The balanced perfect sphere-count criterion skips impossible candidates. Kernel and parity extension produce binary words. The rootlessness monitor accepts the first self-dual doubly even perfect extension without roots. The length-8 extension fails; length 24 passes. This still supplies binary arithmetic, balanced perfection, evenness, rootlessness and a least-missing tie breaker.

On that branch, the constructor produces:

* 4,096 codewords, including 759 weight-eight words (the binary extended Golay code).
* 196,560 shortest lattice vectors, identifying opposite vectors into 98,280 shortest lines.
* The mod-two lattice quadratic space, computed by an exact integer lattice basis, followed by a hyperbolic decomposition. This has 24 binary coordinates arranged in 12 pairs.
* A 196,884 dimensional space: 300 symmetric coordinate components, 98,280 shell-line components, and 24 x 4,096 = 98,304 signed-shift components.
* Six actions: two automatically discovered code-coordinate permutations; an octad sign change; a sextet reflection; a single Pauli signed shift; and a frame-exchange involution. The last mixes the different types of basis components. Each action can be applied to sparse vectors, using exact rational arithmetic and no full matrix.
* If desired, the exact inherited algebra product in the same basis (returned scaled by 64).

There are no encoded lists of Golay words, Leech vectors, Monster elements, or generator matrices. The externally supplied algorithms are ordinary integer Hermite normal form, array arithmetic and permutation-group order computation. The order of the coordinate permutation group is inferred by a stabilizer-chain orbit search, then used to select the two permutations. The numerical Monster group order is not a stopping condition or an output of an exhaustive group calculation.

## 3. Source anatomy — Finite

The 459 physical lines, grouped by source headers:

| Component | Lines | Nature |
|---|---:|---|
| Imports, conventions and setup | 20 | Generic infrastructure and supplied packed-label convention |
| Binary missing-XOR discovery | 52 | Kernel, span, parity, search, selection |
| Lattice and quadratic residue space | 97 | Shell rule, exact lattice basis, split into conjugate binary coordinates and basis labels |
| Code permutation search | 113 | Incidence refinement, exact code membership, stabilizer orbits, selecting a pair |
| Lattice transformations and Clifford lifting | 82 | Sextet, signed shifts, ground column and four descriptors |
| Frame exchange, sparse actions, command-line entry | 95 | Direct frame-exchange formula and operational action evaluation |

These boundaries describe implementation, not independent axioms. Some routines are shared helpers and several selection tests must remain inside the constructor: without them it would choose candidates incorrectly. In particular the code permutation search and projector onto common eigenspace are constructive searches, not detachable verification. The specialized implementation uses a zero phase graph (as computed in CP10's greedy branch) to avoid the general frame-adaptation machinery. It explicitly rejects an incompatible coordinate-frame image. The rank-24 check is a downstream domain condition for the specialized algebra and frame formulas, not a stopping condition in the unbounded binary discovery. This is a smaller *specialized* constructor, not a general solver for every possible branch.

## 4. Verification results (not included in the constructor size) — Finite

New verify.py checks the complete code weight distribution, all 42,504 pentads (each covered once by an octad), all 196,560 shortest lattice vectors and all 98,280 labeled shortest lines. It confirms the coordinate subgroup's order 244,823,040, an orbit of all 759 octads spanning rank 12, the sextet condition, all four lifts' Pauli relations and spin normalizations, and each of their 98,280 geometric shell-line images (393,120 line-image checks).

The selected single Pauli residue generates an orbit spanning all 24 residue directions under the other lifts; a nonzero pairing supplies the central commutator. The frame exchange is checked block by block for exact involutivity and metric preservation across all 196,884 basis columns. Its negative eigenspace has dimension 96,256.

**Empirical.** The six transformations preserve the invariant metric and product on 120 exact rational sample pairs per generator, 720 in total (363 nonzero products). This is a sample test, not an all-products proof. The optional historical equivalence test reconstructs the old greedy code and lattice independently; it proves equality of the complete labeled shell and all basis keys and compares every operational descriptor field. It also compares all 196,884 direct frame-exchange columns, 1,800 action columns from the six generators and 500 sampled multiplication outputs to the original CP10/CP04 implementation. All tests completed successfully. The source counts refer to the original checkpoint snapshot.

## 5. What is being identified as the Monster? — Theorem

Computationally the output is a set of six explicit rational linear transformations with an executable word action. The identification of the generated group with the Monster is **conditional on the same established mathematical theorems and compatibility identifications as in checkpoint 10**. There is no new independently computed full group order, no standalone proof of the classification or Griess/FLM construction, and no exhaustive algebra-automorphism proof.

Prior CP10 supplies the full identification argument: the four lattice transformations and one Pauli seed generate the compatible centralizer of the Monster's 2B involution, using the Conway generation theorem, the extraspecial representation and the spanning certificate. The sixth transformation is the direct frame formula proven equal there to the established Ising/Miyamoto operator and lies outside the centralizer. The latter is maximal in the Monster; hence together they generate the Monster in the identified representation. (The six descriptors are not claimed to be the smallest number of abstract generators; the Monster has known two-generator descriptions.)

References: ATLAS of Finite Group Representations, Monster maximal subgroups, https://brauer.maths.qmul.ac.uk/Atlas/spor/M/ ; Thomas Breuer, GAP character table data for the 2B centralizer, https://www.math.rwth-aachen.de/homes/Thomas.Breuer/ctbllib/ctbltoc/data/2%5E1%2B24.Co1.html ; Martin Seysen, A computer-friendly construction of the monster, https://arxiv.org/abs/2002.10921 . These provide context for the imported classical construction and identification; they are not sources of generator matrices in the runnable constructor. Checkpoints 3, 4 and 10 preserve the project's comparison and recognition arguments.

## 6. Why this does not finish the repeated-rule project — Heuristic

The compact constructor deliberately specializes to the positive path. The experiments from CP11–21 are not necessary to operate that recipe, but they are **not disposable as mathematical evidence**: they seek to justify why the specific choices should arise from repeated compositional description repair. Removing them from execution does not derive the choices.

Remaining supplied principles:

1. The binary XOR description language, smallest-missing preference, balanced perfect stopping criterion, parity and rootlessness monitor.
2. The particular geometric conversion of codewords into lattice vectors (the three shortest-vector shapes).
3. The quadratic residue, hyperbolic/Pauli realization, preferred coordinate frame and three-part space.
4. The specific octad, sextet, sign, projector, and frame-exchange rules; in particular the sixth action is prescribed by the inherited formula, not deduced by applying the initial greedy rule.
5. If the full algebra is required, the supplied multiplication constants. CP15 and later recurrence/consistency results constrain these but are not used by this specialized executor to derive every coefficient.
6. External group-identification theorems. CP21's one-context, unmarked pooled additive substitution conditions are still model choices and are not encoded as a universal autonomous transition system.

Thus the largest practical improvement is a clear target: it is no longer necessary to shrink a 111-file research program. The challenge is to replace the small set of distinct mathematical operations in a 459-line constructor with a single operation. Most lines after the first 52 are geometry, general-purpose symmetry finding, sign realization and action evaluation, not additional look-and-say recursions.

Next suggested checkpoints: (a) replace the supplied frame-exchange rule with an operator recovered from uniform recursive comparison and prove uniqueness robustly against countermodels; (b) derive the geometric and signed-shift sectors with the same rule rather than explicitly naming three sectors; (c) if source-level minimality matters, replace generic library routines with small explicit exact implementations and measure the self-contained code separately. Do not delete CP21's contextual flag countermodels.

## 7. Reproduce

From checkpoint22 in the linear run directory:

    python -m pip install -r ../requirements.txt
    OPENBLAS_NUM_THREADS=1 python constructor.py --output generated.json
    OPENBLAS_NUM_THREADS=1 python verify.py

From the cumulative handoff root, the optional full historical comparison is:

    OPENBLAS_NUM_THREADS=1 python checkpoint22/verify.py --historical .

Use assertions enabled. The main constructor has no imports from prior checkpoints and does not read generated.json. Its one isolated run was also executed with python -I.
