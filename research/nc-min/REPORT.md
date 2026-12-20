# NC Min — Every finite seed settles in at most six steps

19 December 2026 · Computer-assisted proof · Not peer reviewed

## Rule

Use a nonempty finite word of nonnegative integers. Each integer is one symbol, so 12 as a run length emits one integer, not the digits 1 and 2. Split the word into maximal runs. If a run of value v has length k and neighboring runs have lengths p and l, emit the two symbols (min(p,k,l),v). Compute all pairs from the old word and concatenate in order. Only then merge runs for the next step.

The main convention uses zero for each absent neighbor, exactly as in [the repository's NC Max rule](../nc-max/NC_Max_START_HERE.md). A second convention takes the minimum only over lengths that exist. For a single run this second rule emits (k,v).

## Theorem

Let T be the least t ≥ 0 for which generation t+1 equals generation t, numbering the seed 0. These are sharp global maxima.

| Boundary convention | Seed alphabet | Maximum T | Attaining seed | Fixed word |
|---|---|---:|---|---|
| Missing lengths zero | Nonnegative integers | 6 | 2211001 | 0011121122211001 |
| Missing lengths zero | Positive integers | 5 | 12 | 001112111002 |
| Missing neighbors omitted | Nonnegative integers | 4 | 1 | 111211 |

In the examples each printed digit is a separate symbol. The positive restriction concerns only the input. The zero boundary still emits zeros.

**Finite.** For the original seed 1 with zero boundaries, the trajectory is 1 → 01 → 0001 → 0001. The fixed word has two runs, both touching an edge. They keep emitting 00 and 01. A single nonzero symbol gives the same pattern with that symbol in the final position.

With absent neighbors omitted the trajectory is 1 → 11 → 21 → 1211 → 111211 → 111211. The three run lengths at the fixed point are 3, 1 and 2. All three neighborhoods include the singleton.

**Theorem.** For any nonempty finite seed the population is eventually constant, so its exponential growth factor is 1 and its [minimal growth polynomial](data/NC_Min.csv) is $x-1$. There are no cycles of length greater than one. This differs from the cubic growth proved for NC Max on seed 1. The difference persists when zero is removed from the minimum at the edges.

## Theorem — proof of the settling bounds

### 1. Reduce an unlimited alphabet to seven symbols

Every output alternates counts and retained values. Adjacent retained values differ. Any four consecutive positions contain two adjacent retained values, so every run after step one has length at most three. All subsequent counts belong to {0,1,2,3}. In the omitted-neighbor convention a missing neighbor may now be represented by 3.

In the first output preserve 0, 1, 2 and 3 literally. Recode symbols above 3 with three spare colors 4, 5, 6. We only need to preserve equality and inequality between neighboring positions, and inequality between successive retained values. Contract each maximal constant run to one vertex. Add edges for adjacent runs and for consecutive retained values. Each run contains at most one retained value. In left-to-right order a run has at most two earlier neighbors, its immediate predecessor and possibly the previous retained run. Thus a greedy coloring with three spare colors suffices for the high-valued runs. Different occurrences of the same original large integer may receive different colors if separated.

Thereafter track the colored occurrences in parallel with the original. Each high-valued run survives once as a retained value. No new high symbol can appear. Across a boundary of two different high-valued runs the colors were distinct, and in the next generation retained values always have a low count between them. Consequently run boundaries are preserved at every step. If a colored word stops changing, so does its original. Indeed the ordered list of actual high-valued runs is preserved from the first output onward, and the colored fixed word fixes their positions and multiplicities. This proves that checking seven colors suffices, including for unbounded seed lengths and integers.

### 2. Recognize a superset of all first outputs

The routine first in code/verify.py builds a deterministic finite automaton (DFA) reading count/value pairs. It enforces different successive retained values and excludes retained zero for positive seeds. With zero padding the first and last counts must be zero, and interior counts must be positive. A single pair is allowed. When missing neighbors are omitted, counts are positive. If the first count is one and a second exists, the second must also be one. Its neighborhood includes both lengths seen by the first count.

No further consistency between the hypothetical seed lengths is required. Allowing additional words makes the upper bound stronger. The three lower bounds use actual seeds.

### 3. Evolve entire languages

Given a DFA accepting possible words at one time, image constructs a DFA for their outputs. From each state it reads a run of one, two or three equal symbols. The next run must differ, and stopping is possible only at an accepting state. This enforces maximality even though several possible run lengths are considered. The state also records the preceding length. Reading a following run supplies the final length needed to emit a pair. For the last run use the chosen boundary value.

For each output pair, collect all possible resulting states into one set. This is ordinary determinization. Splitting each pair into two edges permits the next application to read individual symbols. The routine reduce_dfa merges states only if acceptance and their transitions agree under repeated partition refinement. The reachable set construction processes each distinct state once, including loops representing words of unrestricted length.

### 4. Certify equality with the next generation

The independent streaming pass check_fixed reads each accepted word, accumulating its recomputed output. It remembers the preceding length, one pending run, and the current unfinished run. On a new run the completed lengths determine the next pair to emit. At end of input it emits all pending pairs with the proper right boundary.

For every reachable combination of DFA state and run memory that can reach acceptance, record the unmatched suffixes of input and output after removing their common prefix. Check that every transition has matching prefixes and produces the recorded suffixes at its destination. At every accepting state verify exact equality after the final pairs are emitted. By induction on input length the recorded suffixes hold on all paths. In particular any number of loop traversals is covered. This proves pointwise equality, which would not follow merely from invariance of the set of words.

## Finite verification

| Case | DFA states from generation one onward | Final streaming states |
|---|---|---:|
| Zero, nonnegative | 31, 258, 145, 43, 29, 23 | 83 |
| Zero, positive | 27, 234, 144, 39, 20 | 61 |
| Omit, nonnegative | 24, 239, 85, 11 | 50 |

The checker verifies all three fixed-language certificates and the three lower-bound examples. As a separate consistency check, it also evolves every seed of length 1 through 6 over {0,1,2,3,8}, totaling 19,530 seeds per convention. The finite seed census is supplementary. The proof for unrestricted length uses the preceding automata argument.

## Reproduction

Run `python code/verify.py` with Python 3.10 or later and assertions enabled. Only the standard library is required. No input files, network access or precomputed tables are needed. The result concerns linear words with the two specified boundary rules. Circular words and decimal expansion of counts are separate questions.
