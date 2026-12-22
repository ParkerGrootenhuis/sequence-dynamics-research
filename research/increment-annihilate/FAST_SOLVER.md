# Fast solver for base 10, and a search to 13.6 trillion steps

**Finite.** The search covers steps 0 to 13,600,000,000,000 from the seed 1. No repeat was found. The state at
step 8,589,934,592,000 does not recur in the rest of the run. So there is **no cycle of period below
5,010,065,408,000 that has been entered by step 8,589,934,592,000**. This does not decide boundedness.
Longer periods or later entry remain possible.

The first 1,073,750,000,000 steps ran on a 2.3 GHz Xeon. The rest continued from that checkpoint on the author's
Ryzen 9 7950X3D. All 126 checkpoints of the second part satisfy the exact balance between steps, registers
and wraps. At those checkpoints the length averages 382, ranges from 288 to 474 and shows no significant trend.
The largest number of registers seen anywhere in the run is 102.

Neither end of the word was erased. The last digit therefore advances by one each step modulo 10,
so equal states are a multiple of 10 steps apart. Comparing every tenth step misses nothing.

## Method

1. Cut the word at each ascent. Each piece is a 10-bit mask in a 16-bit lane, one register each.
2. With no wrap, ten steps are: c = bit 9 of the right neighbour, f = x^c, x = (f ^ (f<<1)) & 1023.
3. Two conservative tests flag neighbouring registers that might fuse in the next ten steps. Only a
   window of 6 or 12 registers there is redone step by step. Rare clusters use the literal rule on the word.
4. Brent's method: the reference is replaced at steps 1000·2^i, and compared with the state every ten steps.

## Speed (one core of the 2.3 GHz Xeon)

| Program | Seconds per billion steps | Needs |
|---|---:|---|
| fast10.cpp | 2.2 | AVX-512 (BW, VBMI2, CD) |
| portable10.cpp | 6 to 7 | any 64-bit CPU, GCC or Clang |

On the Ryzen 9 7950X3D, fast10.cpp took 1.37 to 1.45 seconds per billion steps.

## Checks

- Every state compared with the literal rule at each tenth step: 20 million steps (fast), 2 million (portable, which also matches the first 500 log checkpoints).
- fast10 matches all 2,000 checkpoints of the old 2-billion-step log: length, first 40 and last 40 digits.
- An earlier version, not kept here, with separate collision code matches length, registers and wrap count at every
  10 billion steps to 200 billion. It shares the ten-step formula and the full-word routine with fast10.
- Positive control: a planted future state was found at exactly the right step in three tests. With one
  digit changed there was no alarm.
- Memory and undefined-behaviour checkers report nothing on short runs.

## Use

From this project directory, with GNU C++17 on 64-bit Linux (WSL works on Windows):

```sh
sh code/fast_solver/check.sh
mkdir -p build
g++ -O3 -march=native -std=c++17 code/fast_solver/fast10.cpp -o build/fast10    # or portable10.cpp
cp data/fast_solver/checkpoint_1073750000000.txt build/checkpoint.txt           # once only
./build/fast10 run 10000000000000 10000000000 build/checkpoint.txt              # rerun to resume
```

Leave out the copy step to start from the seed. The checkpoint format is the same for both programs.
A real repeat prints a line starting with REPEAT. Its difference is a multiple of the least period.
In the output, `ends` counts erasures at either end of the word and `maxregs` restarts on each resume.

| File | Purpose |
|---|---|
| [fast10.cpp](code/fast_solver/fast10.cpp) | AVX-512 solver, with `run`, `check`, `log` and `control` modes |
| [portable10.cpp](code/fast_solver/portable10.cpp) | Portable solver, also used by the right-end checks of the [collision law](COLLISION_LAW.md) |
| [check.sh](code/fast_solver/check.sh) | Quick validation of both |
| [trillion_run.log](data/fast_solver/trillion_run.log) | The first part of the run, to 1.07 trillion steps |
| [run_to_13.6e12.log](data/fast_solver/run_to_13.6e12.log) | The second part, to 13.6 trillion steps |
| [crosscheck_run.log](data/fast_solver/crosscheck_run.log) | The earlier version, to 200 billion steps |
