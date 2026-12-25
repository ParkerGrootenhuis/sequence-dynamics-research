# An independent chain for "exactly one steady state"

These programs were written by a Claude session that [reviewed the proof](../../ONE_STATE_REVIEW.md), from the definition of the limit rule and the published starting distances alone (part 1 of [ONE_STATE.md](../../ONE_STATE.md)). They use no code or data from the rest of the repository. They are ordinary floating point: evidence with a safety margin, not a certified proof. The proof on the page does not rest on them.

    ./run_chain.sh FOLDER [MARGIN]

needs Python 3 with numpy, scipy and numba, and g++ with OpenMP; about 50 minutes on two cores, 5 GB of memory and 5 GB of disk. MARGIN 1.1 makes every table and link number 10% worse. The last line should be `CLOSED: any two steady states are equal`. It closes for 1.0, 1.05 and 1.1, not for 1.15.

| Program | What it does |
|---|---|
| steady.cpp, steady2.cpp | The steady state on words of up to 15 letters |
| tab.cpp, tabcheck.py | The linear step, and the outputs of every pair of words |
| links.cpp | Worst words and chances for lengths 3 to 15 |
| part3.py, system.py, stage1.py | Lengths 4 to 7: least-squares split, averages by linear programming |
| fast.py, fast2.py, k9.py | Lengths 4 to 9: a cheaper split, with the self-consistency condition |
| closing.py | The box for every steady state, then two steady states against each other |
| insertions.cpp | Chances of insertions and worst words, used for constants in closing.py |

Tests, to be run in FOLDER afterwards:

| Program | What it does |
|---|---|
| sofic.py | The [exact rule for possible words](../../PROVEN_DIGITS.md#possible-words) against the computed state, up to 15 letters |
| sanity.py | The link inequalities on random states where everything can be computed |
| rungs.py | The ladder's rung constants, computed again |

The review also had a grid search in the trapped range and scratch copies of the programs here for testing single points. These are not kept.
