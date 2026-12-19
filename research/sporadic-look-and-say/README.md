# Sporadic Look-and-Say

**In progress · checkpoint 28.** Can a rule that compares descriptions generate the Monster group? Start with [Compare a list with its reversal](CHECKPOINT_28.md). The open question is whether the rule itself can select the two-layer starting shape and the final number of vertices. Both choices were made with the target in mind. The project makes no claim of global minimality or a derivation from ordinary look-and-say.

**Finite.** In the latest experiment, apply a list of moves and undo the reversed list. Repeat until every local response returns to its initial value. For one and two branches the state also resets. For three branches the responses return after five comparisons while the state has changed. The experiment then assigns one vertex to each of the twelve letters in a single comparison.

**Theorem under stated assumptions.** The resulting presentation specifies one Monster by the equivalence argument in checkpoint 28 and the established identification of the group on the 4,4,3 diagram. A presentation defines generators and relations. For actual linear actions, see checkpoints 22–23. The reports separate the external group identifications from the checks made here.

## Reports and programs

| Report | Question or result | Source |
|---|---|---|
| [20](CHECKPOINT_20.md) | Commuting contexts and linear completeness | [Working handoff on GitHub Releases](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/releases/download/v0.1.0-rg44-nc2/Sporadic_Look_and_Say_Working_Handoff_20.zip) |
| [21](CHECKPOINT_21.md) | What pooled observations lose in the K12 lattice | [Collisions and symmetry bounds](code/checkpoint21/) |
| [22](CHECKPOINT_22.md) | Six explicit rational linear actions | [Constructor and checks](code/checkpoint22/) |
| [23](CHECKPOINT_23.md) | Recover coefficients and the exchange from products | [Recursive constructor](code/checkpoint23/) |
| [24](CHECKPOINT_24.md) | Which equal tripods admit the specified completion? | [Graph generation and controls](code/checkpoint24/) |
| [25](CHECKPOINT_25.md) | Extract one Monster by comparing equal-length histories | [Ring certificates](code/checkpoint25/) |
| [26](CHECKPOINT_26.md) | Recover the spider relation by local counter arithmetic | [Reflection and lattice checks](code/checkpoint26/) |
| [27](CHECKPOINT_27.md) | Compare description lengths and prove a local 48-letter bound | [Recipes and benchmark](code/checkpoint27/) |
| [28](CHECKPOINT_28.md) | Compare forward and reverse passes | [Search, constructions and checks](code/checkpoint28/) |

## Quick check

Run from this project folder. Each construction program returns a rank, a list of signed words that equal the identity, and an optional subgroup selection. Negative labels stand for inverses. The [smallest program tested](code/checkpoint28/minimal.py) uses a supplied relation. The [feedback program](code/checkpoint28/feedback.py) generates a different presentation by testing branch counts.

```sh
python -c "import runpy; n, words, _ = runpy.run_path('code/checkpoint28/feedback.py')['result']; print(n, len(words), sum(map(len, words)))"
# Expected output is 11 67 321.
```

## Reproduce the research

Use Bash and Python 3.12 with assertions enabled. The [runner](code/reproduce.sh) prints the path of a fresh temporary directory and keeps the generated results there. It also stages shared inputs for scripts whose original working directories included generated files. Each mode is independent.

```sh
python -m pip install -r code/requirements.txt
bash code/reproduce.sh geometry
bash code/reproduce.sh linear
```

- **geometry** runs checkpoints 24–28. It generates the plane and diagram, verifies the extraction and counter results, then builds both direct presentations before checking the 720 orderings. Look for `checkpoint28/monster.json`, `scores.json` and `search.json` in the output directory under checkpoint 28.
- **linear** runs checkpoints 22 and 23. It also assembles the [portable implementation](code/checkpoint23/portable/README.md) under `checkpoint23/portable/` using the shared sources and [pinned requirements](code/requirements.txt).
- **history** runs checkpoint 21, the historical comparison from 22 and the independent cyclic-coordinate control from 23. These use older programs and data from the checkpoint 20 working handoff linked above. Download that ZIP outside the checkout, then supply its absolute path.

```sh
HANDOFF20="$HOME/Downloads/Sporadic_Look_and_Say_Working_Handoff_20.zip" bash code/reproduce.sh history
```

Historical source byte counts refer to the measured snapshots. Two constructor files (22 and portable 23) omit a final blank line from the original snapshots. The checkpoint 27 and 28 benchmarks measure their own construction programs. Rendering, packaging, verification and proof text are excluded. See [claim labels](../../CONVENTIONS.md) and the [research index](../README.md).
