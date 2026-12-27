# Research projects

[Return to the project guide](../README.md) · [Conventions](../CONVENTIONS.md) · [Polynomial table conventions](POLYNOMIALS.md) · [Original project index](PROJECT_INDEX.md)

Each project has its own folder with a README that lists every file. Reports are reading copies; paths and commands inside the original reports refer to their extracted project archives. The original working archives, including the complete 17 December 2026 handoff, are kept in the git history; the [archive instructions](../archive/README.md) say how to get them.

**Main threads**

| Folder | Project | Status |
|---|---|---|
| [slipped-digits/](slipped-digits/) | Slipped look-and-say: look-and-say with the digits said S runs late | Proved (computer-assisted): degrees 1,757 and 13,697 for S = 1 and 2; a finite grammar of 1.6 million states for S = 3, with degree 618,365 computed but not proved. Draft proof (computer-assisted): [every circle follows a recurrence](slipped-digits/NO_ENDLESS_WAIT.md) for S = 1 to 34 (circles of 1s, 2s and 3s without longer runs), and [all growing ones share one rate](slipped-digits/GROWTH_RATE.md) for S = 1 and for S = 2. Open: [the last step](slipped-digits/EVERY_SLIP.md) of a proof for every slip, why the degrees grow so fast, and [the growth of very large slips](slipped-digits/SLIP_LIMIT.md) |
| [nc-closure/](nc-closure/) | Solving rules by cutting: which rules the method solves, and self-consistent cuts | Exploratory. Open: rules that look two runs away |
| [sandpile-source/](sandpile-source/) | Sandpile with an endless source (OEIS A328506) | Proved: the pile reaches distance n after order n² ln n steps; an exact identity for the step count; small disturbances never grow. Draft proof, not yet reviewed: the limit is the classic sandpile, and a(n) ~ C n² ln n; on a line, an exact formula for every arrival time; the same limit in every dimension d ≥ 2. Open: the exact constant, about 1.22 to 1.24 |
| [algebraic-profile/](algebraic-profile/) | What kind of numbers the growth constants are | Proved (computer-assisted): for thirteen of them, Galois group S_n, and none is Pisot or Salem |

**Solved rules**

| Folder | Project | Status |
|---|---|---|
| [nc1-nc2/](nc1-nc2/) | NC1 and NC2, with the later NC2 reductions | Proved: growth polynomials of degree 752 and 1533. Open: minimal positive NC2 model |
| [nc4/](nc4/) | NC4, wider neighbour counts | Proved (computer-assisted, given the grammar): growth-constant degrees 8,031 and 10,895 |
| [nc-variants/](nc-variants/) | NC Range, Blind, Consensus, Rebellion | Proved (computer-assisted): rebellion degree 28, range 73 and consensus 127; blind max 476 and blind sum 7,506, given the grammar |
| [nc-median/](nc-median/) | NC Median | Proved for seed 1, degree-149 growth polynomial. Open for general seeds |
| [difference-and-say/](difference-and-say/) | Difference-and-Say | Proved: growth polynomial of degree 489 |
| [stuttering-look-and-say/](stuttering-look-and-say/) | Stuttering Look-and-Say | Reconstructed: Comes's result, degree-415 polynomial |
| [roman-look-and-say/](roman-look-and-say/) | Roman numeral Look-and-Say, 4 = IV | Proved (computer-assisted, draft proof) from I: growth polynomial of degree 17. Also proved for 197 circular starts. Open: a proof for every start |
| [neighbour-sum/](neighbour-sum/) | Neighbour-Sum | Proved: exponential growth, factor 2 |
| [nc-max/](nc-max/) | NC Max | Proved: cubic growth with periodic correction |
| [extended-nc-max/](extended-nc-max/) | Extended NC Max | Proved for all finite radii from seed 1. Open for general seeds |
| [nc-min/](nc-min/) | NC Min | Proved for all nonempty finite seeds of nonnegative integers. Sharp bound of six steps with zero padding |
| [triple-reduction/](triple-reduction/) | Triple-reduction Look-and-Say, with [variants](triple-reduction/variants/) | Proved: linear growth in order. Open: the limiting rates |

**Earlier explorations**

| Folder | Project | Status |
|---|---|---|
| [kolakoski/](kolakoski/) | Kolakoski density and recursive symmetries | Open. Five checkpoints covering symmetry, smoothness and [cross-scale consistency](kolakoski/CHECKPOINT_05.md) |
| [increment-annihilate/](increment-annihilate/) | Increment-and-annihilate | Open for base 10. [First returns across bases](increment-annihilate/BASES.md) checked through base 129 · [Collision recursion](increment-annihilate/COLLISIONS.md) · [Collision law](increment-annihilate/COLLISION_LAW.md) |
| [rg/](rg/) | One-sided RG and RG-F | Open: one-sided RG square-root asymptotic; RG-F growth rate |
| [recursive-look-and-say/](recursive-look-and-say/) | Recursive Look-and-Say | **Exploratory**. Concat appears to double, alternate grows by about 1.89, expand grows linearly |
| [sporadic-look-and-say/](sporadic-look-and-say/) | Sporadic Look-and-Say | In progress: [checkpoint 28](sporadic-look-and-say/CHECKPOINT_28.md). Open: a single rule for the seed and stopping size |
| [minimal-rulebases/](minimal-rulebases/) | Minimal rulebases | Exploratory |

## Which results can be checked from a clone

The repository's standard for **Theorem** is a proof written out in the reports, or a
certificate together with the program that checks it ([conventions](../CONVENTIONS.md)).
That program is in the tree for almost every project.
This table says which, so a reader knows what a clone alone lets them verify. It is a
statement about packaging, not about whether a result is believed.

| Checks in the tree | Partly in the tree | Archive only |
|---|---|---|
| [algebraic-profile](algebraic-profile/) · [difference-and-say](difference-and-say/) · [extended-nc-max](extended-nc-max/) · [increment-annihilate](increment-annihilate/) · [kolakoski](kolakoski/) · [minimal-rulebases](minimal-rulebases/) · [nc-closure](nc-closure/) · [nc1-nc2](nc1-nc2/) · [nc4](nc4/) · [nc-max](nc-max/) · [nc-median](nc-median/) · [nc-min](nc-min/) · [neighbour-sum](neighbour-sum/) · [roman-look-and-say](roman-look-and-say/) · [sandpile-source](sandpile-source/) · [slipped-digits](slipped-digits/) · [sporadic-look-and-say](sporadic-look-and-say/) · [stuttering-look-and-say](stuttering-look-and-say/) · [triple-reduction](triple-reduction/) | [nc-variants](nc-variants/) (range, consensus, blind max and blind sum checked; Rebellion's exact check not yet registered) · [recursive-look-and-say](recursive-look-and-say/) (generator only; growth figures are Empirical) · [rg](rg/) (RG44 gap checks present; RG-F verifiers are only in the [original archives](../archive/README.md), by choice) | — |

"Checks in the tree" means what that project's README says is checked, not that every claim is: the checks of Neighbour-Sum and of the sandpile support proofs written by hand, Stuttering's degree-415 irreducibility is checked in [algebraic-profile](algebraic-profile/) rather than in its own project, and Difference-and-Say's verifiers check finite certificates that inductions written in its reports join together. Each README says which.

The checkers for NC1/NC2 (degrees 752 and 1533), NC Max, Neighbour-Sum, Stuttering (415) and the Difference-and-Say (489: both the core and the global upper bound), and the Minimal Rulebases screens, were moved out of the original archives in December 2026. No project is now archive-only. They run unmodified, in a temporary copy, and their regenerated outputs are compared byte for byte with the committed ones. Files that are too large to commit are rebuilt and checked against `SHA256SUMS` or `JSON_DIGESTS`. What each report still names but the tree does not hold is tracked by `scripts/known_missing.txt`; run `python3 scripts/audit_refs.py --list` to see it.

Shared documents: [POLYNOMIALS.md](POLYNOMIALS.md) explains the growth-polynomial CSV format and how growth polynomials differ from population recurrences. [PROJECT_INDEX.md](PROJECT_INDEX.md) is the original handoff index; its paths refer to the archive layout.
