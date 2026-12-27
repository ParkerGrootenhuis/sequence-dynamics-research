# Repository scripts

Maintenance and verification tooling. The scripts themselves need only the Python standard
library and bash; some checks they run need the pinned packages in `requirements-checks.txt`,
a C/C++ compiler or GMP, as each check's tier says.

| File | Purpose |
|---|---|
| [check_all.sh](check_all.sh) | Run the verification checks declared in `checks.tsv`. `scripts/check_all.sh --list` shows them all |
| [checks.tsv](checks.tsv) | The check manifest: tier, name, working directory, command. Add a row when you add a checker |
| [checks/](checks/) | Multi-step checks for projects whose proof has several links (`nc1-nc2.sh`, `difference-and-say.sh`); run either with no argument for its list |
| [scratch_run.sh](scratch_run.sh) | Run an archived checker unmodified in a temporary copy, then compare its stdout and regenerated files with the committed copies |
| [expect.sh](expect.sh) | Require (or forbid) a pattern in a check's output, for checkers that print a verdict but exit 0 either way |
| [json_digest.py](json_digest.py) | Fingerprint the exact content of JSON files, optionally ignoring floating-point estimates |
| [requirements-checks.txt](requirements-checks.txt) | Pinned third-party packages some checks need |
| [audit_links.py](audit_links.py) | Fail if any relative Markdown link does not resolve |
| [audit_refs.py](audit_refs.py) | Report filenames that reports name but their project does not contain, against a baseline |
| [known_missing.txt](known_missing.txt) | The baseline for `audit_refs.py` |

## Tiers

- **fast** — a few minutes in total on four processors. Standard library, plus g++ and the pinned packages where a row needs them. Runs on every push, one check per processor and at most 8 at a time; `JOBS=1 scripts/check_all.sh` runs them one by one.
- **slow** — needs g++ (and libgmp-dev for the exact recurrence checks) or a longer runtime. Expect an hour or more for all of them. Run by hand: locally with `scripts/check_all.sh slow`, or on GitHub from the Actions tab (Checks → Run workflow). Worth running before merging a change to research code or data.
- **manual** — needs downloads or hours of compute. Recorded but not automated.

## How archived checkers are run

Most checkers came from the original archives, where each sat beside its inputs and wrote
its outputs next to itself. They are committed byte-identical to the archive, for
provenance, and run through `scratch_run.sh`: the listed files are copied into a temporary
directory, the command runs there, and each regenerated output must equal its committed copy
byte for byte. The checkout is never written to. Files too large to commit are rebuilt by
the check and compared with a `SHA256SUMS` (exact bytes) or `JSON_DIGESTS` (exact content,
from `json_digest.py`) file in the project's `data/` folder.

## The missing-reference baseline

Many reports were written against an extracted handoff archive and name programs and
certificates that are not in this tree. `known_missing.txt` records those so that CI can
fail on a *new* broken reference without being blocked by the existing backlog. A mention
counts as present only if the document's own project holds a file of that name, lists it in
a `SHA256SUMS` or `JSON_DIGESTS` (a compressed `X.xz` counts as `X`), or the mention is written as a path that resolves. Historical documents kept verbatim for provenance (listed in `HISTORICAL` in the script: the old project index, the RG proof guides, and the earlier Difference-and-Say reports) are not counted, since they name working files nobody needs to restore; `--all` counts them too.

The backlog is not permanent furniture. Every entry removed is one more claim a reader can
check from a clone alone, which is what [CONVENTIONS.md](../CONVENTIONS.md) asks of a
Theorem. After moving files out of an archive and into a project, run:

```sh
python3 scripts/audit_refs.py --list     # what is still missing, and from which document
python3 scripts/audit_refs.py --update   # shrink the baseline, then commit it
```

[Back to the repository overview](../README.md)
