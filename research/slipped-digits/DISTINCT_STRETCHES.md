# Listing the different stretches, up to slip 4

Very long words of [slipped look-and-say](README.md) repeat the same stretches again and again. So instead of making the words, one can keep a list of the *different* stretches of r runs and apply the rule to each of them once. This gives complete lists for slips 0 to 4. A complete list proves that the lengths from its start follow a linear recurrence. For slip 4 the list is complete except for a small chance of a mix-up, and it suggests a degree of about 8 million.

Everything here is on a circle, with digits 1 to 3 (which covers all bases from 4 up).

## The method

1. Grow a word from a start, and list its stretches of r runs.
2. Apply the rule to every stretch on the list. A new stretch begins with a run made by some old run, so it can be read off the old stretch that begins there, if that one is long enough. If it is not, the case is counted as *unclear*.
3. Repeat with the new stretches until nothing new appears.

If no case was unclear, the list contains every stretch of r runs of every later word from that start. This works because the slips S ≥ 0 only look to the right: a run and its S + 1 right neighbours determine what it becomes.

**What it shows.** If no case was unclear, each stretch determines all stretches that begin in the block made by its first run. Every position of the new word lies in exactly one such block. So the numbers of times the stretches occur in the next word are a fixed whole-number matrix times those in this word, and **the lengths from that start satisfy a linear recurrence**. (An earlier version of this page said that a complete list is no evidence for a finite degree. That is true only of a list with unclear cases. ChatGPT found the mistake, in issue 114.)

The recurrence has at most as many terms as there are independent counts: the new stretches per extra run plus the number of connected parts of the graph in which stretches of r runs are arrows between stretches of r − 1 runs. This says nothing about other starts, and it does not give the exact degree. The [full argument](CLOSED_WALKS.md#a-finite-certificate) is on its own page, with lists for S = 0 to 3 that compare whole stretches.
## The lists for slips 0 to 3 [Finite]

| S | Different stretches of 100 runs | New per extra run, from 90 to 100 | Degree | New per degree |
|---|---|---|---|---|
| 0 | 16,664 | 169.4 | 71 | 2.39 |
| 1 | 414,949 | 4,496.6 | 1,757 | 2.56 |
| 2 | 3,206,208 | 35,816.9 | 13,697 | 2.61 |
| 3 | 151,634,113 | 1,778,665.4 | 618,365 (computed, [not proved](README.md#the-proofs-for-s--1-2-and-3)) | 2.88 |

- No case was unclear, and the starts 132 and 1232 gave the same numbers at 100 runs.
- The length needed for that grows: 60 runs were enough for S = 1, 70 for S = 2 and 90 for S = 3 (of the lengths tried).
- Stretches are compared by 64-bit fingerprints. The chance that two different ones were taken for the same is about 1 in 1,600 for S = 3 and far smaller for the others.
- The start 102, used elsewhere in this folder, gives longer lists: its single 0 has stretches of its own.
- The last column rises with S. So the [straight formula](PREDICTIONS_2.md), which divides by 2.19, should give too large a degree for the larger slips when the count is complete. (There the count came from words of limited length, which misses the rare stretches.)

## Slip 4 in very long words [Empirical]

Here the words were made, in pieces that are thrown away, and 1 in 4,096 of the stretches was kept. After 5 trillion runs:

| Runs | New stretches per extra run, from 28 to 40 |
|---|---|
| 100 billion | 16.5 million |
| 300 billion | 18.5 million |
| 1 trillion | 20.1 million |
| 2 trillion | 20.7 million |
| 5 trillion | 21.5 million |

The number still rises, but more and more slowly. The same method on slip 3 gave 1.72 million after 300 billion runs, 4% below the complete lists.

**The prediction, written down before anyone has computed the degree: about 7.5 million, and between 6.5 and 9 million.** It assumes that the count ends near 22 to 23 million and that there are 2.9 to 3.1 new stretches per degree. Both are extrapolated by eye from the tables above, so this is a guess with a reason, not a bound. It also assumes that slip 4 has a degree at all, which is not proved.

## The complete list for slip 4

This was computed after the prediction above was written down, which is left as it was. With 5 bytes per stretch the list for 110 runs fits in 17 GB:

| Start | Different stretches of 110 runs | Unclear | Expected mix-ups |
|---|---|---|---|
| 132 | 2,222,636,258 | 0 | 0.01 |
| 1232 | 2,222,636,274 | 0 | 0.01 |

- **The lengths from both starts follow a linear recurrence, unless the program confused two stretches.** It compares fingerprints, not whole stretches, and the chance of a confusion is about 1 in 100 for each run. So this is strong evidence and not a proof.
- **It grows in a straight line:** about 24.2 million new stretches per extra run, for 40 to 60, 60 to 80, 80 to 100 and 100 to 110 runs alike. (The numbers at the shorter lengths are estimated from 1 in 4,096 stretches, so each rate can be off by about 1%.)
- That is more than the 22 to 23 million assumed above. With 2.9 to 3.1 new stretches per degree it gives **a degree of about 8 million**, inside the predicted range. The order of the recurrence would be at most about 24.2 million, if the graph has one connected part.
- **The two lists differ by 16 in size.** The likely reason is that a list also holds stretches that occur in the first words and never again, and those depend on the start. For S = 1 and 2 the same happens with short first words, and all starts tried agree exactly once the first word has 10,000 runs ([data/distinct/starts.txt](data/distinct/starts.txt)). For S = 4 this was not tested.

## Speed

The rule fits bits well: a digit and a length take two bits each, and one step is a few operations on 64 runs at once.

| Program, on slip 4 | Runs per second |
|---|---|
| Earlier program (not in the repository), RTX 4090 | 0.12 billion |
| `long_words`, Ryzen 9 7950X3D, 16 threads | 9.5 billion |

This includes the counting. For slip 2 and stretches of 60 runs, a word of 100 billion runs took 118 seconds and still missed about 1% of the stretches; the list was complete, except for 3 unclear cases, in 0.15 seconds.

The list for S = 3 and 100 runs took 33.5 seconds on one thread and 2.6 seconds with the table cut into sections and 32 threads. The version with 5 bytes per stretch takes about 5 seconds and 1.4 GB, and 84 seconds for S = 4 and 110 runs.

## Open

- A list for slip 4 that compares whole stretches. It would need more than 100 GB when stored simply.
- Why the number of new stretches per degree stays between 2.4 and 2.9, and whether it keeps rising.

## Reproducing

| Program | What it does | Time |
|---|---|---|
| [code/distinct/distinct.cpp](code/distinct/distinct.cpp) | The complete lists ([data/distinct/distinct.txt](data/distinct/distinct.txt)) | under 1 s for S = 0 to 2; about 1 min and 5 GB for S = 3 |
| [code/distinct/compact.cpp](code/distinct/compact.cpp) | The same lists in less memory ([data/distinct/slip4.txt](data/distinct/slip4.txt)): `./compact 4 110 1e6 132 16 2.4e9 1e6` | 84 s and 17 GB for S = 4 |
| [code/distinct/table.py](code/distinct/table.py) | The first table | 1 s |
| [code/distinct/long_words.cpp](code/distinct/long_words.cpp) | Stretches in very long words ([data/distinct/long_words.txt](data/distinct/long_words.txt)); needs AVX-512 | 7 min for S = 4 |

CI repeats the lists for S = 0, 1 and 2 at 100 runs and the table, as `slipped-digits-distinct-stretches`. It also compares the smaller program with them for S = 1 and 2 (`slipped-digits-distinct-compact`). The lists for S = 3 and 4 and the long words are not run by CI.

[Slipped look-and-say](README.md) · [Linear for every length](LINEAR_STRETCHES.md) · [Few stretches force a recurrence](CLOSED_WALKS.md) · [Different neighbourhoods](NEIGHBOURHOODS.md) · [Twelve predictions](PREDICTIONS_2.md) · [Research index](../README.md)