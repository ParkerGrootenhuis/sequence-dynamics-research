# Conventions

## Status labels

Every claim in a report carries one of these labels.

| Label | Meaning |
|---|---|
| **Theorem** | Proved, either by hand or by a certificate whose checker is included. |
| **Finite** | Exhaustively or exactly computed for a stated finite range (for example "all rows up to 2×10⁹"). |
| **Empirical** | Observed in simulation or sampling; not exhaustive. |
| **Heuristic** | A plausibility argument, not a proof. |
| **Conjecture** | Stated without proof. |

A project's status in the [top-level table](README.md) is one of: **Proved**, **Reconstructed**, **Open**, **Exploratory** or **In progress**. Say what is open, not only what is proved.

## Folder template

```
research/<project-name>/     lowercase words joined by hyphens
  README.md                  rule, status, file table, how to run the checks
  REPORT.md or *_START_HERE.md   the main write-up
  code/                      programs (C, C++, Python); no compiled binaries
  data/                      small saved outputs and tables (keep files under about 1 MB)
```

Older projects keep their original file names; their README maps the names to contents.

## Adding a project

1. Create `research/<project-name>/` with a README following the template.
2. Add a row to the table in [README.md](README.md) and in [research/README.md](research/README.md).
3. Work on a branch and merge it with a pull request; delete the branch after merging.
4. Add each runnable check to [scripts/checks.tsv](scripts/checks.tsv) so it runs in CI. Use `fast` only for checks that need no compiler and finish in minutes.
5. Do not commit generated files that can be rebuilt (binaries, long dumps, large block tables). Say in the README how to regenerate them.

## Large files

Do not commit archives or files over about 10 MB. Attach them to a GitHub release and link to the download from the project README. The existing working archives are on the [v0.1.0-rg44-nc2 release](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/releases/tag/v0.1.0-rg44-nc2). The [Publish archives release](.github/workflows/publish-archives.yml) workflow attaches every `.zip` under `research/` to a release with one button; run it before removing a new archive from the tree.

## Growth polynomials

CSV files of growth polynomials follow [research/POLYNOMIALS.md](research/POLYNOMIALS.md): rows `(degree, coefficient)` in descending degree order, including zeros.
