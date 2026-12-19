# NC2 complete research handoff — 2026-12-17

## Start here
NC2 maps a maximal run of value v and length k to the pair (p+k+l,v), with p,l the adjacent run lengths (see original grammar for boundary conventions). Seed 1 is generation zero. Growth constant 1.4863439643631055840489708...; irreducible rational polynomial degree 1533. This package covers NC2 only, including the inherited original NC1/NC2 proof material for provenance.

The six chronological reports are listed below. All original checkpoint ZIPs are preserved byte-for-byte under checkpoints/. Working directories are provided at the root so relative-path scripts can be run without unpacking nested checkpoints. Historical logs are preserved, not newly rerun. See MANIFEST.sha256 for integrity.

## Best representations (not interchangeable)
- Ordered grammar: 3363 states, seed-reachable, not necessarily recurrent only; reconstructs words.
- Finest permanent splitting: 2800 distinct words, 4190 context states, max length 72; finest relative to original grammar, not globally smallest state count.
- Timed ordered grammar: 1889 entry types (internal phases required).
- Timed population grammar: 1824 entry types (internal phases required).
- Full positive population realization: 1942 states, nc2_next/positive_full_population.json.
- Best positive tail: 1869 states from generation 74, nc2_observable/positive_tail_population.json. Excludes initial transient by design. 35042 nonzero transitions; max coefficient 59. Does not reconstruct words.
- Signed quotient: 1863 states from generation 72, 1448 negative entries; not a positive realization.
- Feedback representation: 113 variables, polynomial interactions; not an ordinary 113-state matrix.
- Scalar recurrence: full degree 1553, tail degree 1537. Growth polynomial degree 1533.
- Positive tail lower bound: 1538, conditional on exact scalar minimality (archived certificate). No construction at this bound is known.

## Chronology
1. [REDUCTION_REPORT.md](REDUCTION_REPORT.md) — checkpoint `NC2_Maximal_Permanent_Boundary_Reduction.zip`.
2. [SIMPLIFICATION_REPORT.md](SIMPLIFICATION_REPORT.md) — checkpoint `NC2_Selective_Catalogue_Simplification.zip`.
3. [FURTHER_SIMPLIFICATION.md](FURTHER_SIMPLIFICATION.md) — checkpoint `NC2_Further_Exact_Simplification.zip`.
4. [FEEDBACK_AND_POSITIVE_REALIZATION.md](FEEDBACK_AND_POSITIVE_REALIZATION.md) — checkpoint `NC2_Positive_Realization_Continuation.zip`.
5. [CONTINUATION.md](CONTINUATION.md) — checkpoint `NC2_Shift_Free_Realization_Continuation.zip`.
6. [OBSERVABLE_REDUCTION.md](OBSERVABLE_REDUCTION.md) — checkpoint `NC2_Observable_Reduction_Continuation.zip`.

## Resume the research
Read nc2_observable/OBSERVABLE_REDUCTION.md first, then CONTINUE_RESEARCH.md. Do not confuse positive population coordinates with physical atoms. The preferred objective is the permanent positive tail, not the full transient-inclusive model. All state indices in the latest report are zero-based.

## Verification
Run `python verify_package.py` from the extracted root to verify file hashes and checkpoint ZIP CRCs. The latest mathematical verifier is `python nc2_observable/verify.py` (requires SymPy). For exact vector annihilators, compile nc2_observable/annihilate.cpp with GMP as described in its report. Earlier scripts may have additional dependencies or historical absolute paths. No fresh mathematical verification is claimed by the packaging operation.
