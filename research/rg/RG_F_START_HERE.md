# RG-F precursor-budget checkpoint

Read `rgf_precursors/PRECURSOR_REPORT.md` first. Original RG-F and single R1 seed unchanged (`rgf_work/reference.py`, `rgf_work/START_HERE.md`). Previous materials retained; the preceding top-level START_HERE is `START_HERE_previous_precursors.md`.

New theorem: D_hi(t+1)<=C(s_t)<=B(s_t). B is a fixed-width weighted near-equality precursor count; C is a tighter oriented count after the first fusion pass. Both remain valid with recursive fusion. The cumulative low-destruction theorem now has a precursor-budget formulation. Exact parametric example disproves uniform value-loss bounds based only on event counts. Short R1 replay and 23,408 normalized tests completed. No proof of unbounded population, positive lower exponent or exact global characteristic polynomial yet.

Reproduce from archive root: `python3 rgf_precursors/verify_precursors.py`. See CSV and log. No long simulation or fitting. All computations complete.
