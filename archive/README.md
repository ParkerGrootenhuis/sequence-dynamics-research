# The original working archives

Ten ZIP files hold the working material of the first projects, up to 17 December 2026. The largest, `Total_Sequence_Research_Handoff_RG44_NC2_Compact.zip` (107 MB), contains earlier versions of everything else and opens with `START_HERE.md`; its `restore_originals.py` rebuilds historical packages.

**You do not need them to read or check the results.** All reports, and the programs and data that the checks use, are in [research/](../research/). The one exception, by choice, is the RG-F verifiers.

## How to get them

They are part of the git history of `main`: commit [`3730a2a`](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/tree/3730a2a14ddbff9df7ebe15e2d603ea16ba6c85d) has them all. From a clone:

```sh
python3 archive/originals.py              # list them
python3 archive/originals.py NC_Max       # write one, checked against its digest
python3 archive/originals.py all originals   # write all ten (122 MB) into the folder "originals"
```

In a shallow clone the script fetches that commit first. Without git, open the link in a project's README, or take the path from [ORIGINALS.tsv](ORIGINALS.tsv) and open it on GitHub at that commit. There the 107 MB file is stored as five parts, `archive/handoff.zip.001` to `.005`; joined in this order they are the ZIP.

No tag or GitHub release is needed for them. **What must stay is the history of `main`**: rewriting or squashing it could lose these files.

## What is in them

[CONTENTS.tsv](CONTENTS.tsv) lists every different file in all ten archives, including archives inside archives: 1,306 files. It gives the size, the digest, and the place of the same file in the tree, if there is one.

| Status | Files | What they are |
|---|---|---|
| `same` | 640 | Identical in the tree |
| `only here` | 666 (342 MB) | Large intermediate data, exploration scripts and logs, earlier versions, and the RG-F working files; no check needs them |

[ORIGINALS.tsv](ORIGINALS.tsv) has the digests of the ZIPs. [RELEASE_NOTES.md](RELEASE_NOTES.md) keeps the notes of the GitHub releases.
