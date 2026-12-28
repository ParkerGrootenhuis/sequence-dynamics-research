# Side results: single kinds of tails

**These pages are off the main path.** They are kept because the results may be useful, and so that nobody has to try the same again. For the open question read [the proof for every slip](../PROOF.md) or the [two-page summary](../SUMMARY.md).

| Page | What it shows |
|---|---|
| [Tails that repeat every five runs](FIVE_RUN_TAILS.md) | An exact limit for one kind of tail, by ChatGPT |
| [Tails that repeat within 20 runs](SHORT_TAILS.md) | No wait with such a tail, but perhaps for one kind |
| [A row that reads only frozen runs](READING_FROZEN_RUNS.md) | A conjecture for every tail, and ChatGPT's proofs for two endless kinds |
| [Tails whose lengths repeat within 20 runs](FREE_DIGITS.md) | No wait with such a tail, whatever its digits, but for three open cases |

All are draft proofs, most with a large computer part.

## Why this is not the way to a proof for every slip

At slip S a frozen tail may take up to 2S runs to repeat. These pages settle the tails one repeat length at a time. So they never come to an end, however far one goes.

## What was tried as a general argument, and failed

Quick tests by Claude, 28 December 2026. Their programs are not kept here.

1. **A limit for all walks of the form S + constant.** Tails of 6 runs seem to have none: [some walks grow like 2S, others like 4S/3](FREE_DIGITS.md#4-what-is-special-about-6).
2. **Few new runs up to depth S.** For tails of 6 runs their number grows with S.
3. **A finite list of short pieces that the rule never leaves.** For tails of 6 runs the list grows with S. It stays the same only if the number of new runs beyond S is fixed.
4. **Counting the 2s.** In a wait the digits at the places 1 to S in the two rows are [mirror images](../NO_ENDLESS_WAIT.md). If both rows had more 2s there than 1s and than 3s, that would be a contradiction. But in 72 of the 154 patterns of lengths that repeat within 18 runs the tail itself has no such surplus, as in 1 2 1 3.

[Slipped look-and-say](../README.md)
