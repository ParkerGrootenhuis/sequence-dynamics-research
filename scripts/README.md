# Repository scripts

Maintenance and verification tooling. Python standard library only, so these run
anywhere the research code runs.

| File | Purpose |
|---|---|
| [check_all.sh](check_all.sh) | Run the verification checks declared in `checks.tsv`. `scripts/check_all.sh --list` shows them all |
| [checks.tsv](checks.tsv) | The check manifest: tier, name, working directory, command. Add a row when you add a checker |
| [audit_links.py](audit_links.py) | Fail if any relative Markdown link does not resolve |
| [audit_refs.py](audit_refs.py) | Report filenames that reports name but the tree does not contain, against a baseline |
| [known_missing.txt](known_missing.txt) | The baseline for `audit_refs.py` |

## Tiers

- **fast** — standard library only, no compiler, minutes at most. Runs on every push.
- **slow** — needs a C/C++ compiler or longer runtime. Runs nightly.
- **manual** — needs pip installs, release downloads or hours of compute. Recorded but not automated.

## The missing-reference baseline

Many reports were written against an extracted handoff archive and name programs and
certificates that are not in this tree. `known_missing.txt` records those so that CI can
fail on a *new* broken reference without being blocked by the existing backlog.

The backlog is not permanent furniture. Every entry removed is one more claim a reader can
check from a clone alone, which is what [CONVENTIONS.md](../CONVENTIONS.md) asks of a
Theorem. After moving files out of an archive and into a project, run:

```sh
python3 scripts/audit_refs.py --list     # what is still missing, and from which document
python3 scripts/audit_refs.py --update   # shrink the baseline, then commit it
```

[Back to the repository overview](../README.md)
