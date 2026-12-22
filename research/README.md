# Research projects

[Return to the project guide](../README.md) · [Conventions](../CONVENTIONS.md) · [Polynomial table conventions](POLYNOMIALS.md) · [Original project index](PROJECT_INDEX.md)

Each project has its own folder with a README that lists every file. Reports are reading copies; paths and commands inside the original reports refer to their extracted project archives. Working archives are attached to the [v0.1.0-rg44-nc2 release](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/releases/tag/v0.1.0-rg44-nc2); for the complete 17 December 2026 handoff, see the [archive instructions](../archive/).

| Folder | Project | Status |
|---|---|---|
| [difference-and-say/](difference-and-say/) | Difference-and-Say | Proved: growth polynomial of degree 489 |
| [nc1-nc2/](nc1-nc2/) | NC1 and NC2, with the later NC2 reductions | Proved: growth polynomials of degree 752 and 1533. Open: minimal positive NC2 model |
| [nc4/](nc4/) | NC4, wider neighbour counts | Computer-assisted: growth-constant degrees 8,031 and 10,895 (one assumption open) |
| [nc-max/](nc-max/) | NC Max | Proved: cubic growth with periodic correction |
| [extended-nc-max/](extended-nc-max/) | Extended NC Max | Proved for all finite radii from seed 1. Open for general seeds |
| [nc-median/](nc-median/) | NC Median | Proved for seed 1, degree-149 growth polynomial. Open for general seeds |
| [nc-variants/](nc-variants/) | NC Range, Blind, Consensus, Rebellion | Proved: rebellion degree 28. Conditional: blind max 476, blind sum 7,506 (one assumption open). Open: range, consensus |
| [nc-min/](nc-min/) | NC Min | Proved for all nonempty finite seeds of nonnegative integers. Sharp bound of six steps with zero padding |
| [neighbour-sum/](neighbour-sum/) | Neighbour-Sum | Proved: exponential growth, factor 2 |
| [stuttering-look-and-say/](stuttering-look-and-say/) | Stuttering Look-and-Say | Reconstructed: Comes's result, degree-415 polynomial |
| [triple-reduction/](triple-reduction/) | Triple-reduction Look-and-Say, with [variants](triple-reduction/variants/) | Proved: linear growth in order. Open: the limiting rates |
| [recursive-look-and-say/](recursive-look-and-say/) | Recursive Look-and-Say | **Exploratory**. Concat appears to double, alternate grows by about 1.886, expand grows linearly |
| [increment-annihilate/](increment-annihilate/) | Increment-and-annihilate | Open for base 10. [First returns across bases](increment-annihilate/BASES.md) checked through base 129 · [Collision recursion](increment-annihilate/COLLISIONS.md) · [Collision law](increment-annihilate/COLLISION_LAW.md) |
| [kolakoski/](kolakoski/) | Kolakoski density and recursive symmetries | Open. Five checkpoints covering symmetry, smoothness and [cross-scale consistency](kolakoski/CHECKPOINT_05.md) |
| [rg/](rg/) | One-sided RG and RG-F | Open: one-sided RG square-root asymptotic; RG-F growth rate |
| [minimal-rulebases/](minimal-rulebases/) | Minimal rulebases | Exploratory |
| [sporadic-look-and-say/](sporadic-look-and-say/) | Sporadic Look-and-Say | In progress: [checkpoint 28](sporadic-look-and-say/CHECKPOINT_28.md). Open: a single rule for the seed and stopping size |

Shared documents: [POLYNOMIALS.md](POLYNOMIALS.md) explains the growth-polynomial CSV format and how growth polynomials differ from population recurrences. [PROJECT_INDEX.md](PROJECT_INDEX.md) is the original handoff index; its paths refer to the archive layout.
