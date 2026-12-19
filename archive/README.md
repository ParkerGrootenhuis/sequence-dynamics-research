# Complete research handoff

The 17 December 2026 RG44 and NC2 release archive, including the earlier sequence projects, is attached to the [v0.1.0-rg44-nc2 release](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/releases/tag/v0.1.0-rg44-nc2).

1. Download [Total_Sequence_Research_Handoff_RG44_NC2_Compact.zip](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/releases/download/v0.1.0-rg44-nc2/Total_Sequence_Research_Handoff_RG44_NC2_Compact.zip) (107,354,812 bytes).
2. Check its SHA-256 digest: `8dc7aa5837dcca706ba8f2a516c63783cdda518bc3e953b89649f52cca0a797b`.
3. Extract it and open `START_HERE.md`. The separate `restore_originals.py` inside the ZIP rebuilds historical packages.

The per-project working archives are attached to the same release; each project README links to its own.

## The five-part copy

Earlier revisions of this repository stored the same file as five parts, `handoff.zip.001` to `handoff.zip.005`. They were removed from the tree after the release was published, and they remain in the git history. If you have the parts, put them next to [restore.py](restore.py) and run `python3 restore.py` (Windows: `py restore.py`). The script joins them, checks the SHA-256 digest and the ZIP entry checksums, and writes the same file.

[Browse reports directly](../research/)
