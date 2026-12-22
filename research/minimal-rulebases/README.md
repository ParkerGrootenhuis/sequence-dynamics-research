# Minimal rulebases

Exploratory survey of small rule sets. **Status: exploratory** (finite computations), with two short proofs.

| File | Contents |
|---|---|
| [Minimal_Rulebases_START_HERE.md](Minimal_Rulebases_START_HERE.md) | Exploration (start here) |
| [run_summary.csv](run_summary.csv) | Screen of the sixteen run-based rules |
| [rg_summary.csv](rg_summary.csv) | Screen of RG-F and seven one-change variants |
| [code/screen.py](code/screen.py) | The sixteen run-based rules and their screen |
| [code/rg_screen.py](code/rg_screen.py) | RG-F and its variants, checked against the archived RG-F reference for 70 steps |
| [code/rgf_reference.py](code/rgf_reference.py) | The archived RG-F reference implementation |
| [code/extend.py](code/extend.py) | Extended trajectories and the exact finite witnesses the two proofs use |
| [data/run_history.csv](data/run_history.csv), [data/rg_history.csv](data/rg_history.csv) | Full per-generation histories of both screens |
| [data/one_neighbor_extended.csv](data/one_neighbor_extended.csv) | One-sided feeding through n = 10000, tracking green identity 319 |
| [data/parity_extended.csv](data/parity_extended.csv) | Parity rule length history through n = 3000 |
| [Minimal_Rulebase_Exploration_Handoff.zip](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/releases/download/v0.1.0-rg44-nc2/Minimal_Rulebase_Exploration_Handoff.zip) | Original working files (archive) (download from the [release](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/releases/tag/v0.1.0-rg44-nc2)) |

## What is proved and what is observed

Two results are proved in the report: **mixed difference** (f = 1 + |k − w|) grows with factor exactly 2, and **difference-red reproduction** has population 1 and mass 2^⌈n/2⌉. Each proof is a short induction from a finite seed witness, and `extend.py` checks both witnesses exactly: the block (2,3,1)³ at generation 7, and the closed form for 201 steps.

Everything else is a finite observation, as the report says: the parity rule's increments of 0 or 2 through generation 3000, and green 319 surviving from n = 261 to n = 10000 under one-sided feeding. These are exact simulations, not proofs of linear growth or immortality.

## Checking

Standard library only, about 14 seconds. The programs are byte-identical to the archive and write their CSVs beside themselves, so each check runs them in a temporary copy and requires every regenerated CSV to equal the committed one byte for byte. Both run in CI as `minimal-rulebases-screens` and `minimal-rulebases-witnesses` ([checks](../../scripts/checks.tsv)); the full commands are there.

Archives (`.zip`) are the original working packages, attached to the [v0.1.0-rg44-nc2 release](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/releases/tag/v0.1.0-rg44-nc2). [Back to the research index](../README.md)
