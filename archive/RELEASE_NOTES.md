# Release notes

The notes of the three GitHub releases, copied on 24 December 2026, when the releases were removed. They describe the state at that time; only the heading levels and the links were changed. The archives that were attached to the first one are [in the git history](README.md).

---

## v0.2.1

Commit [`44c60b2`](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/tree/44c60b2f26094c4a71ad987ec7f08f8b818c8a6f), 2026-12-22. Title: v0.2.1: Increment-and-annihilate across bases

Closing update for **increment-and-annihilate**. Start with [ACROSS_BASES.md](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/blob/44c60b2f26094c4a71ad987ec7f08f8b818c8a6f/research/increment-annihilate/ACROSS_BASES.md).

- **Across bases:** every tested starting word settles in bases 2–7. In base 8, 56 of 737 long-running seeds lock into 56 different cycles within 10 billion steps. Every period is a multiple of 56.
- **Base 10 search:** extended to 13.6 trillion steps. No cycle of period below 5,010,065,408,000 has been entered by step 8,589,934,592,000. This replaces the limit given in v0.2.0.
- **Left front:** a proved period law, in firing-row coordinates, for the start of the word while no collision reaches it.
- **New programs:** a solver for bases 4–10 with exact cycle detection, and a resumable parallel search.
- **Still open:** boundedness in base 10. The same question already arises in base 8 for most starting words.

This research has not been peer reviewed. The other projects are unchanged since [v0.2.0](#v020), and the working archives stay attached to [v0.1.0-rg44-nc2](#v010-rg44-nc2).

---

## v0.2.0

Commit [`9cd645b`](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/tree/9cd645beeba9cc86ffd3b85f263842b5ee7f6a4b), 2026-12-22. Title: v0.2.0: New growth theorems, Kolakoski, and the increment-and-annihilate collision law

### New projects

- **NC Median:** exponential growth from seed 1, factor ≈ 1.204034 (proved)
- **NC Min:** every finite seed settles within six steps (proved)
- **Extended NC Max:** growth map for every finite window from seed 1 (proved)
- **NC4:** growth-constant degrees 8,031 and 10,895 (computer-assisted, one assumption open)
- **Kolakoski:** checkpoints 1–5 (density question open)

### Continued projects

- **Sporadic Look-and-Say:** checkpoints 21–28 (in progress)
- **Increment-and-annihilate:**
  - Early cycles across bases, and collision prediction
  - 40 collision times for the 2^m+2 family (computer-assisted)
  - A period law for the right end in base 10
  - Fast exact solver for base 10; no period below about 537 billion steps that has started by step 537 billion
  - Boundedness in base 10 remains open

This research has not been peer reviewed. The working archives stay attached to [v0.1.0-rg44-nc2](#v010-rg44-nc2).

---

## v0.1.0-rg44-nc2

Commit [`3730a2a`](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/tree/3730a2a14ddbff9df7ebe15e2d603ea16ba6c85d), 2026-12-19. Title: Sequence dynamics research handoff — RG44 and NC2

Original research archive containing the one-sided RG work through checkpoint 44, the NC2 reports and verification programs, and earlier sequence research.

After extracting the ZIP, start with `one_sided_rg/START_HERE.md` and `nc2/START_HERE.md`. The RG asymptotic estimate remains conjectural. The ZIP passed an integrity check. The mathematical verifiers were not rerun for this archive.

**Archive**  
`Total_Sequence_Research_Handoff_RG44_NC2_Compact.zip` (107,354,812 bytes)

**SHA-256**  
`8dc7aa5837dcca706ba8f2a516c63783cdda518bc3e953b89649f52cca0a797b`
