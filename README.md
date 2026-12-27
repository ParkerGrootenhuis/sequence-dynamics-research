# Sequence dynamics research

**How much complexity can come out of a very simple rule?**

Take a string of digits, read off its runs, write down what you see, and repeat. That is Conway's look-and-say sequence: 1, 11, 21, 1211, 111221, … Its rule fits in one sentence. Its long-run growth factor, 1.303577…, is a root of a polynomial of degree 71, and of nothing simpler.

This repository makes small changes to rules like that one and works out, as exactly as possible, what happens to the growth.

**New here?**

- *For the ideas,* read on: three experiments, no background needed.
- *For the main project,* see [slipped look-and-say](research/slipped-digits/README.md).
- *For mathematicians,* there is a [two-page summary of one open question](research/slipped-digits/SUMMARY.md).
- *For everything else,* see the [table of projects](#projects). To run the checks, see [reproducing results](#reproducing-results).

The proofs have [not been peer reviewed](#how-this-research-was-produced). Each result says how far it has been checked.

## Emergent complexity

Nothing in these rules mentions the numbers that come out of them. Three experiments show how much can come out of a small rule.

**Say the digits late.** For each run of equal symbols, look-and-say says its *count* (how many) and then its *digit* (which symbol): `11` is "two ones", 21. Now say each count right away, but its digit some runs late. At the end, say the digits that are left. With the digits one run late:

```
counts     2   1   3   4
digits         1   2   3   4        1123334444 becomes 2 11 32 43 4
```

| Runs late | Before each digit stands the count of | `1123334444` becomes | Growth factor | Degree of the growth factor |
|---|---|---|---|---|
| 0 | this run (look-and-say) | `21123344` | 1.3035772690 | 71 (Conway) |
| 1 | the next run | `21132434` | 1.2124522620 | 1,757 |
| 2 | the run after next | `21314234` | 1.2647670448 | 13,697 |
| 3 | the run three ahead | `21341234` | 1.2507171397 | 618,365 (computed, not proved) |

Every rule starts from the single digit 1. Saying the digits *early* gives the same rules in a mirror placed halfway between 0 and one run early. So look-and-say has a [reflection](research/slipped-digits/README.md#the-reflection-of-look-and-say) at one run early: the same words written backwards, which is what you get by saying "one, twice" instead of "two ones". For these four slips, starting from 1 on a circle, with the two ends of the word joined, gives the same growth factor as on a line. See [slipped digits](research/slipped-digits/README.md) for other starts and the open cases.

The slip can also be taken to infinity, and the order seems to matter. With an infinite slip the word ends up growing by exactly 6 symbols per step, so its growth factor is 1. The growth factors of larger and larger finite slips, however, seem to approach about 1.26541; that part is measured, not proved. The rule they seem to approach has [exactly one steady state](research/slipped-digits/ONE_STATE.md) (draft proof), so this number is well defined. See [very large slips](research/slipped-digits/LARGE_SLIPS.md).

**Combine the same three numbers differently.** In a neighbour-count (**NC**) rule, each run looks at its own length and the lengths of its two neighbours. It writes one number computed from the three, followed by the run's own symbol. A missing neighbour has length 0, and all runs are updated at once. For example, NC Min turns 1 into 01 and then into 0001. Starting from the single symbol 1:

| Each run writes the | Rule | What happens |
|---|---|---|
| smallest | NC Min | Stops changing after two steps |
| largest | NC Max | Grows like t³ |
| middle one | NC Median | Grows exponentially; growth factor of degree 149 |
| sum | NC2 | Grows exponentially; growth factor of degree 1,533 |

**Pour sand without stopping.** On a line of sites, site 0 sends a grain each way at every step. Any other site holding two or more grains also sends one each way. When does sand first reach site n?

    1, 3, 6, 10, 15, 22, 29, 38, 48, 59, …

On each side of site 0, two walkers moving along the line decide which sites fire. The wait for the next site is almost always odd. According to a draft proof, the exceptions, at sites 2, 4, 9, 21, 50, …, come from Pell's equation p² − 2k² = ±1. On a square grid, where a site needs four grains, the time to reach distance n is proved to be of order n² ln n. [Watch the walkers](https://parkergrootenhuis.github.io/sequence-dynamics-research/research/sandpile-source/media/two-walkers.html) · [Draft proof](research/sandpile-source/LINE_EXACT.md) · [All sandpile results](research/sandpile-source/README.md)

**What "degree" measures.** The growth factor is the number the length is multiplied by at each step, in the long run. Its degree is the degree of the simplest polynomial with whole-number coefficients that has it as a root. Degree 1 is an ordinary fraction and degree 2 involves a square root. A degree in the thousands means that no shorter exact description of that kind exists. It is one measure of complexity, not the only one.

**What seems to be true so far**

- **Simple to state does not mean simple to solve.** The highest proved degree here, 13,697, belongs to one of the shortest rules.
- **Using less information can make a rule harder.** Adding only the two neighbours' lengths gives degree 7,506. Including the run's own length as well gives 1,533.
- **Thirteen growth factors have full symmetry.** For each growth factor in the [algebraic profile](research/algebraic-profile/README.md), the minimal polynomial has the full symmetric Galois group Sₙ, where n is its degree. In plain words, any equation with rational coefficients that holds between its roots still holds after the roots are swapped around in any way. This is proved given each project's minimal polynomial, and it does not rule out other kinds of structure.
- **A complicated-looking sequence can have a fairly simple growth factor.** NC Range writes the largest of the three lengths minus the smallest. It resisted this project's first methods, but a single kind of cut turned out to solve it, and its growth factor has degree 73, close to look-and-say's 71.
- **Not every simple rule is complicated.** NC Min stops, and Neighbour-Sum exactly doubles in the long run.

Why some small changes matter so much, and others hardly at all, is open. There is no general theory here, only exact answers for particular rules.

## Projects

**Main threads.** Where most of the current work is.

| Project | Question | Status | Start here |
|---|---|---|---|
| Slipped look-and-say | What if look-and-say says its digits late? | **Proved** (computer-assisted): degrees 1,757 and 13,697 for one and two runs late; three late has a finite grammar of 1.6 million states, and 618,365 is computed but not proved; the same growth on a line and on a circle, from thousands of starts. **Draft proof** (computer-assisted): 1 to 34 runs late, the lengths of every circle of 1s, 2s and 3s without longer runs [follow a recurrence](research/slipped-digits/NO_ENDLESS_WAIT.md), and for one and for two runs late all that grow do so at [the same rate](research/slipped-digits/GROWTH_RATE.md). **Open**: [the last step](research/slipped-digits/EVERY_SLIP.md) of a proof for every slip, the degree for three late, and why degrees grow so fast | [Results](research/slipped-digits/README.md) · [Two-page summary](research/slipped-digits/SUMMARY.md) · [Very large slips](research/slipped-digits/LARGE_SLIPS.md) |
| Sandpile with an endless source | How fast does the pile spread? ([OEIS A328506](https://oeis.org/A328506)) | **Proved**: order n² ln n steps to reach distance n, with an exact identity for the step count. Small disturbances never grow. **Draft proofs, not yet reviewed**: the limiting shape is that of the classic sandpile, and a(n) ~ C n² ln n; on a line, an exact formula for every arrival time. **Open**: the exact constant, about 1.22 to 1.24 | [Results](research/sandpile-source/README.md) · [Limit proof](research/sandpile-source/LIMIT_PROOF.md) · [On a line](research/sandpile-source/LINE_EXACT.md) |
| Solving rules by cutting | Which rules can be solved by splitting the word into independent pieces, and why do the answers differ so much in size? | **Exploratory**. How far a count is written from the run it describes matters; *self-consistent cuts* solve rules with frozen regions, such as slipped digits. **Open**: several rules that look two runs away | [Findings](research/nc-closure/README.md) |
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
| Roman numeral Look-and-Say | How fast does look-and-say grow with Roman numerals? | **Proved** (computer-assisted, draft proof) from I: degree 17. Also proved for 197 circular starts. **Open**: a proof for every start | [Results](research/roman-look-and-say/README.md) |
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
| Recursive Look-and-Say | Describe run lengths and values separately | **Exploratory**. One version appears to double, one grows by about 1.89, one grows linearly | [Overview](research/recursive-look-and-say/README.md) |
| Sporadic Look-and-Say | Can one rule generate the Monster? | **In progress** (checkpoint 28). **Open**: derive the seed and stopping rule | [Overview](research/sporadic-look-and-say/) · [Forward and reverse](research/sporadic-look-and-say/CHECKPOINT_28.md) |
| Minimal rulebases | What do the smallest rule sets do? | **Exploratory** | [Exploration](research/minimal-rulebases/Minimal_Rulebases_START_HERE.md) |

Every project folder has a README listing its files. See the [research index](research/README.md).

## Repository layout

```
README.md            this guide
CONVENTIONS.md       status labels, folder template, how to add a project
HANDOFF.md           how we work, where things stand, what to try next
AGENTS.md            instructions for AI assistants
CONTRIBUTIONS.md     record of nine earlier contributions made with Codex
research/README.md   index of all projects, and what can be checked from a clone
research/<project>/  one folder per project: README, reports, code, data
research/POLYNOMIALS.md   growth-polynomial CSV conventions (shared)
scripts/             the checks, and tools for links and references
archive/             how to get the original working archives from the git history, and what is in them
```

## Reproducing results

Each project README says how to run its checks. Most use only the Python standard library or a C/C++ compiler.

To run every in-tree check at once:

```sh
python3 -m pip install -r scripts/requirements-checks.txt   # pinned numpy, scipy, sympy
scripts/check_all.sh          # fast tier: needs g++ for some checks, a few minutes on four processors
scripts/check_all.sh slow NAME   # one slow check by name; needs g++ and libgmp-dev
scripts/check_all.sh slow     # every slow check; expect an hour or more
scripts/check_all.sh --list   # every check and its tier
```

The checks are declared in [scripts/checks.tsv](scripts/checks.tsv); the fast tier runs on every push and pull request; the slow tier runs when started by hand from the Actions tab (Checks → Run workflow) ([workflow](.github/workflows/checks.yml)). What each project's checks cover is listed in the [research index](research/README.md#which-results-can-be-checked-from-a-clone). The original working archives, with all historical dependencies and the full NC2 working tree, are kept in the git history; see the [archive instructions](archive/README.md).

Conway's own look-and-say sequence appears as a classical reference only. The [polynomial guide](research/POLYNOMIALS.md) explains how growth polynomials differ from population recurrences.

## How this research was produced

This is independent, exploratory research. **It has not been peer reviewed.**

Much of the work was carried out with AI assistants, including ChatGPT and Claude, working from the author's questions; commits authored by Claude are marked as such in the history. Many results are computer-assisted. A "Theorem" here means a proof written out in the reports, or a certificate together with the program that checks it. It does not mean an independently verified result.

The [Codex contribution record](CONTRIBUTIONS.md) lists nine earlier commits prepared with Codex and links to their pull requests.

Each report labels its claims as Theorem, Finite, Empirical, Heuristic or Conjecture ([conventions](CONVENTIONS.md)). Before relying on a result, read its proof and rerun the included checks. Corrections and independent verifications are welcome: please open an issue.

## Licence and citation

Text and data are licensed under CC BY 4.0, and code under the MIT licence; see [LICENSE](LICENSE). To cite this repository, use [CITATION.cff](CITATION.cff).
