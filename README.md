# Sequence dynamics research

How does a change in a local counting rule affect the growth of the entire sequence? **NC** stands for **neighbour-count**. For a run with left, current and right lengths $p,k,l$, NC2 emits their sum and keeps the run value. NC Max, NC Median and NC Min take the largest, middle and smallest lengths respectively. Starting from the single symbol 1 with zero at missing neighbours, NC2 and NC Median grow exponentially, NC Max grows cubically and NC Min reaches a fixed word in two steps.

## Projects

| Project | Question | Status | Start here |
|---|---|---|---|
| Difference-and-Say | Exact growth | **Proved**: degree-489 growth polynomial | [Global proof](research/difference-and-say/Difference_and_say_GLOBAL_POLYNOMIAL_PROOF.md) |
| NC1 and NC2 | Exact growth; smallest positive model | **Proved**: polynomials of degree 752 and 1533. **Open**: minimal positive NC2 model | [Certificates](research/nc1-nc2/NC1_NC2_START_HERE.md) · [NC2 reductions](research/nc1-nc2/nc2-reductions/NC2.md) |
| NC4 (wider neighbour counts) | Degree of the growth constant when runs see two neighbours each side | **Proved** (computer-assisted, given the grammar): degrees 8,031 and 10,895 | [Results](research/nc4/README.md) |
| NC Max | Exact growth | **Proved**: cubic growth with periodic correction | [Theorem](research/nc-max/NC_Max_START_HERE.md) |
| Extended NC Max | All left and right radii from seed 1 | **Proved** for every finite window. **Open** for general seeds | [Growth map](research/extended-nc-max/REPORT.md) · [Checks](research/extended-nc-max/) |
| NC Median | Growth from seed 1 | **Proved**: exponential, factor ≈ 1.204034. **Open**: general seed classification | [Proof](research/nc-median/REPORT.md) · [Checks](research/nc-median/) |
| NC variants (range, blind, consensus, rebellion) | Degrees of the growth constants for five more neighbour rules | **Proved**: rebellion degree 28; blind max degree 476 and blind sum degree 7,506 (computer-assisted, given the grammar). **Open**: range and consensus | [Results](research/nc-variants/README.md) |
| NC closure | Which neighbour-count rules close under the cut method, and why grammar sizes differ | **Exploratory**. Output direction decides grammar size; a new *self-consistent cut* closes the one-sided rule that failed (degree 1,757, proved). Saying the length of the run two ahead gives degree 13,697 (proved); three ahead closes with 1.6 million states; NC Range is still open | [Findings](research/nc-closure/README.md) |
| Algebraic profile | What kind of numbers are the growth constants? | **Proved** (computer-assisted): all eleven with known minimal polynomials have Galois group S_n, and none is a Pisot or Salem number | [Results](research/algebraic-profile/README.md) |
| NC Min | How soon does every finite seed settle? | **Proved**: at most six steps with zero padding, four with missing neighbours omitted | [Proof](research/nc-min/REPORT.md) · [Checks](research/nc-min/) |
| Neighbour-Sum | Exact growth | **Proved**: exponential, factor 2 | [Theorem](research/neighbour-sum/Neighbour_sum_START_HERE.md) |
| Stuttering Look-and-Say | Reconstruct Comes's result | **Reconstructed**: degree-415 polynomial | [Reconstruction](research/stuttering-look-and-say/Stuttering_look_and_say_START_HERE.md) |
| Triple-reduction Look-and-Say | Growth rates | **Proved**: linear growth in order. **Open**: limiting rates | [Overview](research/triple-reduction/README.md) · [Variants](research/triple-reduction/variants/README.md) |
| Recursive Look-and-Say | Describe run lengths and values separately | **Exploratory**. Concat appears to double, alternate grows by about 1.886, expand grows linearly | [Overview](research/recursive-look-and-say/README.md) |
| Increment-and-annihilate | Is the length bounded? | **Open**; reduced to a wrap-counting statement | [Summary](research/increment-annihilate/README.md) · [Across bases](research/increment-annihilate/ACROSS_BASES.md) · [Report](research/increment-annihilate/REPORT.md) · [Base comparison](research/increment-annihilate/BASES.md) · [Collision recursion](research/increment-annihilate/COLLISIONS.md) · [Collision law](research/increment-annihilate/COLLISION_LAW.md) · [Fast solver](research/increment-annihilate/FAST_SOLVER.md) |
| Kolakoski | Does the proportion of ones tend to 1/2? | **Open**. Adjacent levels checked through depth 21, longer windows at depth 12 | [Report](research/kolakoski/CHECKPOINT_05.md) · [Handoff](research/kolakoski/HANDOFF.md) · [Checks](research/kolakoski/) |
| One-sided RG | N(t) = 4√(t/3) + O(log t)? | **Open** | [Checkpoint 44](research/rg/CHECKPOINT_44.md) |
| RG-F | Growth rate | **Open**; precursor bounds | [Precursor report](research/rg/RG_F_PRECURSOR_REPORT.md) |
| Minimal rulebases | Survey of small rule sets | Exploratory | [Exploration](research/minimal-rulebases/Minimal_Rulebases_START_HERE.md) |
| Sporadic Look-and-Say | Can one rule generate the Monster? | **In progress** (checkpoint 28). **Open**: derive the seed and stopping rule | [Overview](research/sporadic-look-and-say/) · [Forward and reverse](research/sporadic-look-and-say/CHECKPOINT_28.md) |

Every project folder has a README listing its files. See the [research index](research/README.md).

## Repository layout

```
README.md            this guide
CONVENTIONS.md       status labels, folder template, how to add a project
research/<project>/  one folder per project: README, reports, code, data
research/POLYNOMIALS.md   growth-polynomial CSV conventions (shared)
archive/             how to get the complete 17 December 2026 handoff (attached to a release)
```

## Reproducing results

Each project README says how to run its checks. Most use only the Python standard library or a C/C++ compiler.

To run every in-tree check at once:

```sh
python3 -m pip install -r scripts/requirements-checks.txt   # pinned numpy, scipy, sympy
scripts/check_all.sh          # fast tier: no compiler, about a minute
scripts/check_all.sh slow     # needs g++ and libgmp-dev, about seven minutes
scripts/check_all.sh --list   # every check and its tier
```

The checks are declared in [scripts/checks.tsv](scripts/checks.tsv); the fast tier runs on every push and pull request; the slow tier runs when started by hand from the Actions tab (Checks → Run workflow) ([workflow](.github/workflows/checks.yml)). Which projects ship their checkers in the tree, and which keep them only in the release archive, is listed in the [research index](research/README.md#which-results-can-be-checked-from-a-clone). Working archives for each project, and the complete handoff with all historical dependencies and the full NC2 working tree, are attached to the [v0.1.0-rg44-nc2 release](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/releases/tag/v0.1.0-rg44-nc2); see the [archive instructions](archive/).

Ordinary Conway Look-and-Say appears as a classical reference only. The [polynomial guide](research/POLYNOMIALS.md) explains how growth polynomials differ from population recurrences.

## How this research was produced

This is independent, exploratory research. **It has not been peer reviewed.**

Much of the work was carried out with AI assistants, including ChatGPT and Claude, working from the author's questions; commits authored by Claude are marked as such in the history. Many results are computer-assisted. A "Theorem" here means a proof written out in the reports, or a certificate together with the program that checks it. It does not mean an independently verified result.

The [Codex contribution record](CONTRIBUTIONS.md) lists nine earlier commits prepared with Codex and links to their pull requests.

Each report labels its claims as Theorem, Finite, Empirical, Heuristic or Conjecture ([conventions](CONVENTIONS.md)). Before relying on a result, read its proof and rerun the included checks. Corrections and independent verifications are welcome: please open an issue.

## Licence and citation

Text and data are licensed under CC BY 4.0, and code under the MIT licence; see [LICENSE](LICENSE). To cite this repository, use [CITATION.cff](CITATION.cff).
