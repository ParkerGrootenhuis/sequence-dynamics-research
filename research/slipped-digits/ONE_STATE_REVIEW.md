# Review of "exactly one steady state"

[The proof](ONE_STATE.md) that the limit rule has exactly one steady state was reviewed by a separate Claude session (Opus 5.6), at commit `cdf8d87`. This page says what it did, what it found, and what was changed afterwards.

**Verdict: the claim survives.** No fatal error. Eight points needed a repair and four were cosmetic. None changes the result. All twelve are repaired.

**What this review is not.** Proof and review were both written by Claude. They may share a blind spot, so this does not replace a mathematician's reading.

## How it was done

- The reviewer wrote its first derivations and programs before opening any proof section, apart from the paragraph on existence in SLIP_LIMIT.md. For most later steps it read the statement, worked it out, and then read on.
- It opened the programs here only after its own version of the same part existed. The exceptions: for the rungs of the ladder it first had only a rougher version, and the programs for Lₙ and Sₖ it only read.
- After reading them it still fixed two slips in the last step of its own program, a wrong sign and a wrong word length.
- Its own chain of programs is kept in [code/one-state-independent](code/one-state-independent/).

## The eight points

| | Point | Repair |
|---|---|---|
| 1 | At lengths 4 to 6 one bound "value + slope·error" was meant for all columns, but the program skipped columns with a smaller value without looking at their slopes | Every column now keeps its own bound; tables 4 to 6 rebuilt |
| 2 | Four small entries were missing from the worst-word links and were read as "impossible": 15 and 16 counts from 8 and 9 counts, 15 and 16 digits from 7 and 8 counts | Links computed again with a higher limit; all closing programs now stop if an entry is missing, tested for each of the 249 entries |
| 3 | Part 4 did not list its inequalities. It did not say that chances under the unknown state differ from the known ones, nor that X₀ is not steady at 16 letters. One inequality, for whole outputs of 14 to 16 letters, was not justified | Inequalities written out; the unjustified one deleted, the proof does not need it |
| 4 | "Possible words" was never defined, and in the ordinary meaning the argument would be wrong | [Defined](PROVEN_DIGITS.md#possible-words), with an exact rule found in the review |
| 5 | Two printed norms were too small: 0.190 and 0.298 instead of 0.195 and 0.304 | Corrected |
| 6 | In LADDER.md a sentence gave the chance of at most one insertion as a bound. An output word can start twice, so the bound is twice the chance of none plus the chance of one | Corrected; the program had it right |
| 7 | An allowance of 2·10⁻⁹ for the distance between two stored states is too small for 14 to 16 letters, where they differ by up to 0.0018 | 0.002 there |
| 8 | The page said that all tables were computed twice, but only one of the two programs is kept here. The comparison ignored the slopes of point 1 | An independent chain is kept here now; whole bounds are compared; the page says what was compared with what |

The cosmetic points: three bounds printed rounded down, one number printed in two versions, and a missing explanation in a table of SLIP_LIMIT.md that no proof uses.

**While repairing point 1** it turned out that the bounds came from linear programs with several best solutions, all valid, whose slopes differ from computer to computer. The first repair therefore lost the 15% margin on one computer and kept it on another. Several bounds per column, taken at different errors, remove this dependence.

**A gap in the repair of point 2**, found by ChatGPT in the pull request: the first version of the safeguard did not notice when a link from a word of digits was removed. No such link was missing. The check now covers all links, for all three closing programs.

## A shorter ending

The review also noticed that uniqueness does not need [the proved digits](PROVEN_DIGITS.md): two arbitrary steady states can be compared directly. This is now the main ending of the proof.

## Key numbers, computed twice

The right column comes from the independent chain. Its choices differ, so its bounds differ too; what matters is that each set closes on its own.

| Quantity | Proof | Independent chain |
|---|---|---|
| Growth at the steady state | 1.26541030380713 | 1.265410303807135 |
| nn, lengths 4 to 9 (must be below 1) | 0.524, 0.601, 0.376, 0.378, 0.282, 0.369 | 0.301, 0.291, 0.205, 0.201, 0.202, 0.203 |
| Largest column, lengths 7 and 9 | 0.0085, 0.0025 | 0.0055, 0.0017 |
| Chance of no insertion in 9 and 13 gaps | 0.0551, 0.0150 | 0.0551, 0.0150 |
| Change of X₀ at length 16 (counts, digits) | 0.0097, 0.0008 | 0.0097, 0.0008 |
| Distance of any steady state on 8 and 14 counts | 7.2·10⁻⁵, 0.027 | 1.6·10⁻⁹, 0.0011 |
| Constant for all long words at once, two arbitrary states | 0.075 | 0.045 |
| Still closes with every number worse by | 8% | 10% |

In the independent chain every steady state has a growth within 6·10⁻¹⁰ of 1.2654103038. That is ordinary floating point and not claimed as proved.

## Attacks that failed

- *A hidden mirror symmetry.* Not used. That pairs of digits are symmetric is proved, and the reviewer's own search allowed lopsided states.
- *A far-away solution.* At the same growth a second set of single shares exists, with 20% instead of 12% threes, and there are two extreme ends where the growth tends to 1. All are excluded with wide margins.
- *Circular induction.* The bound for n counts looks at n + 1 counts, but each rung uses only shorter rungs, and the top uses the trivial bound 2.
- *Independence of far-apart stretches.* Not assumed. Only that a chance falls when a stretch gets longer.
- *A dropped term in part 2.* It is kept. On real solutions the identity holds to 10⁻¹⁴; without the term it is off by 10⁻⁵ at length 3.
- *The number θ in PROVEN_DIGITS.md.* The estimate covers all θ from 0 to 1.

## Not checked by the review

- Certified rounding in the independent chain.
- The gap-free covering of the trapped range by a program of its own. It tested a fine grid, and read and reran [limit_trap.py](code/limit_trap.py).
- The stored table for K = 9, which needs 12 GB. It has only its own table for that length. *Added on 25 December 2026, after the review:* the table was [rebuilt on another computer](ONE_STATE.md#reproducing) and agrees with the stored one. The program was the same, so this shows that the table can be reproduced. It is not an independent check.
- The norms of L₁₀ to L₁₃ and of the partial sums Sₖ. LADDER.md and PROVEN_DIGITS.md depend on them; uniqueness does not.
- The constants in the rounding formulas, and the libraries underneath.
- Whether real slips approach the constant, and whether every start tends to the steady state. Both are open.
- Earlier work.

[Exactly one steady state](ONE_STATE.md) · [The first digits, proved](PROVEN_DIGITS.md) · [The ladder](LADDER.md) · [The limit rule](SLIP_LIMIT.md) · [Slipped look-and-say](README.md)
