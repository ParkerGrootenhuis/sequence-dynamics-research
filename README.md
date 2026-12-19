# Sequence dynamics research

How does a change in a local counting rule affect the growth of the entire sequence? For a run with left, current and right lengths $p,k,l$, the NC2 rule emits their sum and keeps the run value. NC Max takes the largest of the three lengths instead. Starting from the single symbol 1, the archived proofs give exponential growth for NC2 and cubic growth for NC Max.

[Browse the research](research/) · [Restore the complete RG44 and NC2 handoff](archive/) · [Sporadic Look-and-Say checkpoint 20](CHECKPOINT_20.md)

## Research guide

The reports below document the results and their assumptions. The archive includes computational certificates, historical logs and work in progress.

| Project | Where to start | Data or supporting material |
|---|---|---|
| Difference-and-Say | [Global growth proof](research/Difference_and_say_GLOBAL_POLYNOMIAL_PROOF.md) covering the XOR dynamics and periodic boundary signals | [Degree 489 polynomial](research/Difference_and_say.csv) |
| NC1 and NC2 | [Closed grammar](research/NC1_NC2_closed_grammar.md) and [irreducibility certificates](research/NC1_NC2_START_HERE.md) | [NC1, degree 752](research/NC1.csv) · [NC2, degree 1533](research/NC2.csv) |
| NC2 reductions | [Six reports](research/NC2.md) on smaller population models. The minimum positive size remains open. | [Trace obstruction](research/OBSERVABLE_REDUCTION.md) |
| NC Max | [Cubic growth and periodic correction](research/NC_Max_START_HERE.md) | [Growth polynomial](research/NC_Max.csv) |
| Neighbour-Sum | [Proof of exponential growth factor 2](research/Neighbour_sum_START_HERE.md) | [Growth polynomial](research/Neighbour_sum.csv) |
| Stuttering Look-and-Say | [Reconstruction of Comes’s result](research/Stuttering_look_and_say_START_HERE.md) | [Degree 415 polynomial](research/Stuttering_look_and_say.csv) |
| Triple-reduction Look-and-Say | [Rule and first terms](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/blob/9b9c8ab3376489b1aefb52ca4e2a001864e13aaf/research/triple-reduction/README.md). Digit and run counts grow linearly in order. The limiting rates remain open. | [Growth certificates](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/blob/9b9c8ab3376489b1aefb52ca4e2a001864e13aaf/research/triple-reduction/growth/proof.md) · [Digit counts](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/blob/9b9c8ab3376489b1aefb52ca4e2a001864e13aaf/research/triple-reduction/digits/ratios.csv) |
| Increment-and-annihilate | [Report](research/increment-annihilate/REPORT.md). Boundedness of the length remains open; an exact charge identity reduces it to a wrap-counting statement. | [Code and data](research/increment-annihilate/) |
| One-sided RG | [Checkpoint 44](research/CHECKPOINT_44.md). The square-root asymptotic remains open. | [Local verification code](research/weighted_gap.py) |
| RG-F | [Precursor bounds](research/RG_F_PRECURSOR_REPORT.md). The growth rate remains open. | [Rule](research/RG_F_reference_rule.md) |
| Minimal rulebases | [Exploratory results](research/Minimal_Rulebases_START_HERE.md) | [Run data](research/run_summary.csv) · [RG data](research/rg_summary.csv) |
| Sporadic Look-and-Say | [Checkpoint 20](CHECKPOINT_20.md) on commuting contexts and linear completeness | [Separate working archive](Sporadic_Look_and_Say_Working_Handoff_20.zip) |

## Reproducing results

For individual projects, open the [research folder](research/) and choose a proof guide or project ZIP. For all historical dependencies and the full NC2 working tree, download the repository using **Code → Download ZIP**, extract it and follow the [archive instructions](archive/). The original research handoff is dated 17 December 2026. Sporadic Look-and-Say is maintained separately at the repository root.

Ordinary Conway Look-and-Say appears as a classical reference only. The [polynomial guide](research/POLYNOMIALS.md) explains how growth polynomials differ from population recurrences.
