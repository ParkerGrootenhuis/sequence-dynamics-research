# RG: one-sided RG and RG-F

Two distinct rules that share the reference implementation `reference.py` (do not conflate them). **One-sided RG status: open**: the square-root asymptotic N(t) = 4√(t/3) + O(log t) is unproved. **RG-F status: open**: precursor bounds only; the growth rate is unknown.

| File | Contents |
|---|---|
| [CHECKPOINT_44.md](CHECKPOINT_44.md) | One-sided RG, checkpoint 44 (start here) |
| [CHECKPOINT_43.md](CHECKPOINT_43.md) | One-sided RG, checkpoint 43 |
| [RG_CHECKPOINTS.md](RG_CHECKPOINTS.md) | One-sided RG archive map and history |
| [proof_guides/one_sided_rg_history/](proof_guides/one_sided_rg_history/) | One-sided RG checkpoints 1–40, one convenience guide each, as cited in `RG_CHECKPOINTS.md`. Checkpoints 41 and 42 are below |
| [checkpoint-41/](checkpoint-41/CHECKPOINT_41.md) · [checkpoint-42/](checkpoint-42/CHECKPOINT_42.md) | One-sided RG, checkpoints 41 and 42, with their programs and logs, unchanged from the original archive; not run by CI |
| [proof_guides/One_Sided_RG_START_HERE.md](proof_guides/One_Sided_RG_START_HERE.md) | Historical one-sided RG entry page, current as of checkpoint 37; superseded by checkpoint 44 |
| [weighted_gap.py](weighted_gap.py) | RG44 local checks: run `python weighted_gap.py` in this folder |
| [weighted_gap.log](weighted_gap.log) | Archived log of the finite checks |
| [gap.py](gap.py) | Autonomous protected-gap certificate (used by weighted_gap.py) |
| [event_tail.py](event_tail.py) | Helper used by gap.py |
| [reference.py](reference.py) | Reference implementation of RG-F and its variants |
| [RG_F_START_HERE.md](RG_F_START_HERE.md) | RG-F overview |
| [RG_F_reference_rule.md](RG_F_reference_rule.md) | RG-F rule |
| [RG_F_PRECURSOR_REPORT.md](RG_F_PRECURSOR_REPORT.md) | RG-F precursor bounds |
| [RG_F_POLYNOMIAL_REPORT.md](RG_F_POLYNOMIAL_REPORT.md) | RG-F polynomial report |
| [RG_F_CUMULATIVE_REPORT.md](RG_F_CUMULATIVE_REPORT.md) | RG-F cumulative report |
| [Difference_red_population.csv](Difference_red_population.csv) | Exploratory: difference_red variant, population polynomial x − 1 |
| [Difference_red_mass.csv](Difference_red_mass.csv) | Exploratory: difference_red variant, mass polynomial x² − 2 (mass, not population) |
| [One_Sided_RG_Working_Handoff_RG44.zip](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/raw/3730a2a14ddbff9df7ebe15e2d603ea16ba6c85d/research/rg/One_Sided_RG_Working_Handoff_RG44.zip) | One-sided RG working archive (RG44) ([kept in the git history](../../archive/README.md)) |
| [RG_F_precursor_research_handoff.zip](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/raw/3730a2a14ddbff9df7ebe15e2d603ea16ba6c85d/research/rg/RG_F_precursor_research_handoff.zip) | RG-F working archive ([kept in the git history](../../archive/README.md)) |

Archives (`.zip`) are the original working packages, [kept in the git history](../../archive/README.md); paths inside the reports refer to their extracted contents. The proof guides come from `proof_guides/` in the original master archive (`legacy_all_projects/` in the complete handoff kept there too), copied unchanged. [Back to the research index](../README.md)
