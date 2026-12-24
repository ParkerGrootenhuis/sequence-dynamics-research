# Sequence dynamics research

**How much complexity can come out of a very simple rule?**

Take a string of digits, read off its runs, write down what you see, and repeat. That is Conway's look-and-say sequence: 1, 11, 21, 1211, 111221, … Its rule fits in one sentence. Its long-run growth factor, 1.303577…, is a root of a polynomial of degree 71, and of nothing simpler.

This repository makes small changes to rules like that one and works out, as exactly as possible, what happens to the growth.

## Emergent complexity

Nothing in these rules mentions the numbers that come out of them. Two experiments show how sharply the outcome can turn on a small change.

**Let the counts slip.** Look-and-say writes the length of each run, then its digit. Write the lengths in a row, the digits in a row below, and slide the digits to the right before reading down the columns:

```
lengths    2   1   3   4
digits         1   2   3   4        1123334444 becomes 2 11 32 43 4
```

| Slide by | Before each digit stands the length of | `1123334444` becomes | Growth factor | Degree of the growth factor |
|---|---|---|---|---|
| 0 | this run (look-and-say) | `21123344` | 1.3035772690 | 71 (Conway) |
| 1 | the next run | `21132434` | 1.2124522620 | 1,757 |
| 2 | the run after next | `21314234` | 1.2647670448 | 13,697 |
| 3 | the run three ahead | `21341234` | 1.2507171397 | about 618,400 (estimate, not proved) |

Every rule starts from the single digit 1. Sliding the digits to the *left* gives the same rules in a mirror, one step further along. Joining the ends of the word into a circle leaves the growth factors unchanged. See [slipped counts](research/nc-closure/SLIPPED_COUNTS.md).

**Combine the same three numbers differently.** In a neighbour-count (**NC**) rule, each run looks at its own length and the lengths of the runs beside it, and writes one number computed from the three. A missing neighbour counts as 0. Starting from the single symbol 1:

| Each run writes the | Rule | What happens |
|---|---|---|
| smallest | NC Min | Stops changing after two steps |
| largest | NC Max | Grows like t³ |
| middle one | NC Median | Grows exponentially; growth factor of degree 149 |
| sum | NC2 | Grows exponentially; growth factor of degree 1,533 |

**What "degree" measures.** The growth factor is the number the length is multiplied by at each step, in the long run. Its degree is the degree of the simplest polynomial with whole-number coefficients that has it as a root. Degree 1 is an ordinary fraction and degree 2 involves a square root. A degree in the thousands means that no shorter exact description of that kind exists. It is one measure of complexity, not the only one.

**What seems to be true so far**

- **Simple to state does not mean simple to solve.** The highest proved degree here, 13,697, belongs to one of the shortest rules.
- **Using less information can make a rule harder.** Adding only the two neighbours' lengths gives degree 7,506. Including the run's own length as well gives 1,533.
- **The growth factors show no hidden algebraic structure.** Thirteen have been [tested](research/algebraic-profile/README.md), and each has the largest Galois group its degree allows.
- **A complicated-looking sequence can have a fairly simple growth factor.** NC Range writes the largest of the three lengths minus the smallest. It resisted this project's first methods, but a single kind of cut turned out to solve it, and its growth factor has degree 73, close to look-and-say's 71.
- **Not every simple rule is complicated.** NC Min stops, and Neighbour-Sum exactly doubles in the long run.

Why some small changes matter so much, and others hardly at all, is open. There is no general theory here, only exact answers for particular rules.

## Projects

**Main threads.** Where most of the current work is.

| Project | Question | Status | Start here |
|---|---|---|---|
| Slipped counts | What if look-and-say counts a run further ahead? | **Proved** (computer-assisted): degrees 1,757 and 13,697 for one and two runs ahead; three ahead has a finite grammar of 1.6 million states; the same growth on a line and on a circle, from thousands of starts. **Open**: the degree for three ahead, and why degrees grow so fast | [Results](research/nc-closure/SLIPPED_COUNTS.md) · [Very large slips](research/nc-closure/LARGE_SLIPS.md) |
| Sandpile with an endless source | How fast does the pile spread? ([OEIS A328506](https://oeis.org/A328506)) | **Proved**: order n² ln n steps to reach distance n, with an exact identity for the step count. Small disturbances never grow. **Draft proofs, not yet reviewed**: the limiting shape is that of the classic sandpile, and a(n) ~ C n² ln n; on a line, an exact formula for every arrival time. **Open**: the exact constant, about 1.22 to 1.24 | [Results](research/sandpile-source/README.md) · [Limit proof](research/sandpile-source/LIMIT_PROOF.md) · [On a line](research/sandpile-source/LINE_EXACT.md) |
| Solving rules by cutting | Which rules can be solved by splitting the word into independent pieces, and why do the answers differ so much in size? | **Exploratory**. How far a count is written from the run it describes matters; *self-consistent cuts* solve rules with frozen regions, such as slipped counts. **Open**: several rules that look two runs away | [Findings](research/nc-closure/README.md) |
| Algebraic profile | What kind of numbers are the growth factors? | **Proved** (computer-assisted) for thirteen of them: Galois group S_n, and none is a Pisot or Salem number | [Results](research/algebraic-profile/README.md) |

**Solved rules.** Other rules whose main question is answered.

| Project | Question | Status | Start here |
|---|---|---|---|
| NC1 and NC2 | Count this run plus the next, or plus both neighbours | **Proved**: degrees 752 and 1,533. **Open**: smallest positive NC2 model | [Certificates](research/nc1-nc2/NC1_NC2_START_HERE.md) · [NC2 reductions](research/nc1-nc2/nc2-reductions/NC2.md) |
| NC4 | What if runs see two neighbours on each side? | **Proved** (computer-assisted, given the grammar): degrees 8,031 and 10,895 | [Results](research/nc4/README.md) |
| NC variants | Five more neighbour rules: range, two blind rules, consensus, rebellion | **Proved** (computer-assisted): rebellion 28, range 73 and consensus 127; blind max 476 and blind sum 7,506, given the grammar | [Results](research/nc-variants/README.md) |
| NC Median | Growth from seed 1 | **Proved**: exponential, factor ≈ 1.204034, degree 149. **Open**: other seeds | [Proof](research/nc-median/REPORT.md) · [Checks](research/nc-median/) |
| Difference-and-Say | Exact growth | **Proved**: degree 489 | [Global proof](research/difference-and-say/Difference_and_say_GLOBAL_POLYNOMIAL_PROOF.md) |
| Stuttering Look-and-Say | Reconstruct Comes's result | **Reconstructed**: degree 415 | [Reconstruction](research/stuttering-look-and-say/Stuttering_look_and_say_START_HERE.md) |
| Neighbour-Sum | Exact growth | **Proved**: exponential, factor exactly 2 | [Theorem](research/neighbour-sum/Neighbour_sum_START_HERE.md) |
| NC Max | Exact growth | **Proved**: cubic, with a periodic correction | [Theorem](research/nc-max/NC_Max_START_HERE.md) |
| Extended NC Max | NC Max with any window, from seed 1 | **Proved** for every finite window. **Open**: other seeds | [Growth map](research/extended-nc-max/REPORT.md) · [Checks](research/extended-nc-max/) |
| NC Min | How soon does every finite seed settle? | **Proved**: at most six steps with zero padding, four with missing neighbours omitted | [Proof](research/nc-min/REPORT.md) · [Checks](research/nc-min/) |
| Triple-reduction Look-and-Say | Growth rates | **Proved**: linear growth in order. **Open**: limiting rates | [Overview](research/triple-reduction/README.md) · [Variants](research/triple-reduction/variants/README.md) |

**Earlier explorations.** Older projects with partial results. Their main questions are open.

| Project | Question | Status | Start here |
|---|---|---|---|
| Kolakoski | Does the proportion of ones tend to 1/2? | **Open**. Adjacent levels checked through depth 21, longer windows at depth 12 | [Report](research/kolakoski/CHECKPOINT_05.md) · [Handoff](research/kolakoski/HANDOFF.md) · [Checks](research/kolakoski/) |
| Increment-and-annihilate | Is the length bounded? | **Open**; reduced to a wrap-counting statement | [Summary](research/increment-annihilate/README.md) · [Across bases](research/increment-annihilate/ACROSS_BASES.md) · [Report](research/increment-annihilate/REPORT.md) |
| One-sided RG | N(t) = 4√(t/3) + O(log t)? | **Open** | [Checkpoint 44](research/rg/CHECKPOINT_44.md) |
| RG-F | Growth rate | **Open**; precursor bounds | [Precursor report](research/rg/RG_F_PRECURSOR_REPORT.md) |
| Recursive Look-and-Say | Describe run lengths and values separately | **Exploratory**. One version appears to double, one grows by about 1.887, one grows linearly | [Overview](research/recursive-look-and-say/README.md) |
| Sporadic Look-and-Say | Can one rule generate the Monster? | **In progress** (checkpoint 28). **Open**: derive the seed and stopping rule | [Overview](research/sporadic-look-and-say/) · [Forward and reverse](research/sporadic-look-and-say/CHECKPOINT_28.md) |
| Minimal rulebases | What do the smallest rule sets do? | **Exploratory** | [Exploration](research/minimal-rulebases/Minimal_Rulebases_START_HERE.md) |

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
scripts/check_all.sh          # fast tier: needs g++ for three checks, about a minute
scripts/check_all.sh slow NAME   # one slow check by name; needs g++ and libgmp-dev
scripts/check_all.sh slow     # every slow check; expect well over an hour
scripts/check_all.sh --list   # every check and its tier
```

The checks are declared in [scripts/checks.tsv](scripts/checks.tsv); the fast tier runs on every push and pull request; the slow tier runs when started by hand from the Actions tab (Checks → Run workflow) ([workflow](.github/workflows/checks.yml)). Which projects ship their checkers in the tree, and which keep them only in the release archive, is listed in the [research index](research/README.md#which-results-can-be-checked-from-a-clone). Working archives for each project, and the complete handoff with all historical dependencies and the full NC2 working tree, are attached to the [v0.1.0-rg44-nc2 release](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/releases/tag/v0.1.0-rg44-nc2); see the [archive instructions](archive/).

Conway's own look-and-say sequence appears as a classical reference only. The [polynomial guide](research/POLYNOMIALS.md) explains how growth polynomials differ from population recurrences.

## How this research was produced

This is independent, exploratory research. **It has not been peer reviewed.**

Much of the work was carried out with AI assistants, including ChatGPT and Claude, working from the author's questions; commits authored by Claude are marked as such in the history. Many results are computer-assisted. A "Theorem" here means a proof written out in the reports, or a certificate together with the program that checks it. It does not mean an independently verified result.

The [Codex contribution record](CONTRIBUTIONS.md) lists nine earlier commits prepared with Codex and links to their pull requests.

Each report labels its claims as Theorem, Finite, Empirical, Heuristic or Conjecture ([conventions](CONVENTIONS.md)). Before relying on a result, read its proof and rerun the included checks. Corrections and independent verifications are welcome: please open an issue.

## Licence and citation

Text and data are licensed under CC BY 4.0, and code under the MIT licence; see [LICENSE](LICENSE). To cite this repository, use [CITATION.cff](CITATION.cff).
