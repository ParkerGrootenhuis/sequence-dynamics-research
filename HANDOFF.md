# Handoff

For whoever continues this work, person or AI. Written on 25 December 2026 at the end of a long working session, mostly on [slipped digits](research/slipped-digits/README.md), and updated on 26 December. It holds what the reports do not say: how the work is done here, what to try next, and which mistakes not to repeat. The reports are the authority on the mathematics. If this page disagrees with one, trust the report and correct this page.

## How we work

The repository belongs to Parker Grootenhuis, who asks the questions, runs the large computations, and merges.

- **Answer first, in plain words.** Short replies, often read on a phone. Explain a term the first time it is used.
- **Explore first, then ask before a pull request.** Not every idea needs to go in.
- **One topic per pull request,** each from a fresh branch off an up-to-date `main`, never stacked on another. The owner merges, deletes branches and closes issues.
- **Run the checks before opening one:** `bash scripts/check_all.sh fast`. The slow tier is worth running when research code or data changes.
- **Label every claim** as in [CONVENTIONS.md](CONVENTIONS.md). A proof nobody else has reviewed is a "Theorem, draft proof". Claim no priority.
- **Say truthfully who did what:** Parker, ChatGPT, or which Claude session. Commit trailers follow [AGENTS.md](AGENTS.md).
- **Print bounds rounded up,** and write numbers into pages from the program's output, not from memory.
- **Never rewrite the history of `main`.** It holds the original archives ([how to get them](archive/README.md)).
- Ask before downloading files or deleting anything.

## Settled names

- *Slipped look-and-say* is the family of rules, and the title of the project. *Slipped digits* is the short name and says how: each count right away, its digit S runs late. Until December 2026 it was called *slipped counts*. The folder and the checks now have the new name; one early program, `slipped_counts.py`, keeps the old one. GitHub does not forward old folder addresses, so a [page at the old one](research/slipped-counts/README.md) points here.
- *Reflection:* slip −1 − S is slip S in a mirror.
- *Limit rule:* what is left when S is very large. *Steady state:* a list of word shares that one step does not change.
- The [neighbourhood count](research/slipped-digits/NEIGHBOURHOODS.md) stays off the homepage until it has made predictions in advance.

## Where slipped look-and-say stands

| Question | Now |
|---|---|
| Degrees for S = 1 and 2: 1,757 and 13,697 | Proved |
| Degree for S = 3: 618,365 | Computed twice on circles, with two primes. Not proved |
| Is there one constant 1.26541… for the limit rule? | Yes, exactly one steady state (draft proof). It was reviewed independently; pull request 94 has the repairs |
| Do real slips approach it? | Open. [One step would be enough](research/slipped-digits/ONE_STEP.md) says exactly what is missing. The measurements show a damped wave, and [a small excess after it](research/slipped-digits/LARGE_SLIPS_TEST_2026-12-25.md) at slips 80 and 96, about as large as calculated |
| Is that constant algebraic? | [Open](research/slipped-digits/WHAT_KIND_OF_NUMBER.md) |
| Can the slip lie between whole numbers? | Yes, by mixing two slips. [Draft proofs](research/slipped-digits/HALF_SLIPS.md) of growth √2 at average −½, 3/2 and −5/2; open at 7/2 and beyond, and at fractions such as ½ and ⅓ |
| Can a circle of 1s, 2s and 3s settle down later? | No, for every slip. It is frozen from the start or makes a new run [at least once in every five steps](research/slipped-digits/EVERY_SLIP_FACTS.md), and four are not enough (draft proof) |
| Does every such circle follow a recurrence? | [Draft proof](research/slipped-digits/NO_ENDLESS_WAIT.md) for S = 1 to 34. For larger slips one thing is missing: item 5 below |
| Do circles always grow at the usual rate, or become loops? | [Draft proof](research/slipped-digits/GROWTH_RATE.md) for S = 1 and 2, for 1s, 2s and 3s without longer runs. Conjecture beyond that |

**Why circles matter.** On a circle nothing sticks out. For S ≥ 1 and in every case computed, the recurrence of the length is then exactly the degree, without the extra cyclotomic factors that the ends of a line cause, and no frozen cuts are needed. When something looks complicated on a line, try the circle first.

## What to try next

Roughly in order of promise. None of these is started unless it says so.

1. **Staying close for ever.** Any fixed number of steps of a large slip tends to the limit rule, if no two ancestors meet ([new proof](research/slipped-digits/FIXED_STEPS.md), read by two other Claude sessions but not by a person; it covers the fourth step, where we were stuck). The growth needs endlessly many steps at one slip. Show that a slip that has come close to the limit rule's steady state stays close. This is where the main conjecture is stuck now.
2. **Predict, then compute, for another kind of rule.** Count the neighbourhoods of a rule that is not solved yet, write the predicted degree down in the repository, and only then compute it. This [worked for six stuttering rules](research/slipped-digits/PREDICTIONS.md), all within a factor of 1.9, and for [twelve rules with other numerals](research/slipped-digits/PREDICTIONS_2.md) with a simpler formula, all within 1.5. A rule that is not slipped look-and-say would be a harder test. Why the formula works is [partly explained](research/slipped-digits/SURVIVING_LOOPS.md): new stretches make loops, and the rule wipes out about half of them. Why half is open.
3. **Degree 618,365 for slip 3.** Two computations agree, but the polynomial could still factor. The method for S = 1 and 2 would need gigabytes of coefficients. A proof needs a way to show that it cannot split without writing it down. A possible way: find how the polynomial factors modulo several primes on a graphics card, and see whether the patterns leave room for a proper factor. That worked for S = 2 on a processor, but this one is 45 times as large.
4. **More proved digits of 1.26541030380713.** It is proved to lie within 0.0000006 of 1.2654103. The independent chain in pull request 94 suggests about three more are within reach.
5. **A recurrence for every slip: no endless wait.** This is the work in progress. [One theory for every slip](research/slipped-digits/EVERY_SLIP.md) has the whole chain, its history and the plan for writing it as one proof. The proof for S = 1 to 34 works for every slip, except that a finite search must show that the right end of a frozen piece [cannot wait for ever](research/slipped-digits/NO_ENDLESS_WAIT.md) before it melts. For the digit 2 there is a proof for all slips. For 1 and 3 there are [partial ones](research/slipped-digits/WAIT_STRUCTURE.md). **Try this first:** by a new [draft proof](research/slipped-digits/FAST_WAITS.md) only *slow* endless waits have to be excluded, those with at most S + 1 new runs in a step on average. They end in an endless frozen tail. If there is one, there is also [one that repeats exactly](research/slipped-digits/REPEATING_WAITS.md), and some of its new runs land beyond place S. So it is enough to exclude such a row. It is also enough to show that [no circle grows linearly](research/slipped-digits/LINEAR_CIRCLE.md). By a later draft proof such a row [repeats every two steps](research/slipped-digits/TWO_PHASES.md), so only two rows that make each other have to be excluded. For every slip such a pair needs [more than a few insertions](research/slipped-digits/FEW_INSERTIONS.md) (draft); the missing step is a bound that grows with the slip. [Six quiet windows](research/slipped-digits/SIX_WINDOWS.md) make a run frozen, in every round (draft); there the missing step is to follow a run across an insertion. A [hunt for an endless wait](research/slipped-digits/WAIT_STRUCTURE.md#exactly-one-insertion-digit-3-a-complete-search-up-to-slip-62) in the most promising family found none up to slip 62, and no common reason why. So it is also worth asking whether slow endless waits are harmless. The largest open case for the digit 3 has a single insertion, and there the counts can be any string of 1s and 2s. For both digits the rules fail when the number of insertions is a multiple of 3. More slips one by one would add little.
6. **One growth rate for every slip.** There is a draft proof for [S = 1 and 2](research/slipped-digits/GROWTH_RATE.md). The method should work for S = 3 but needs too much memory as it is. What an argument for all slips should show is on [the page about pulses](research/slipped-digits/PULSES.md): only frozen pieces and a few small cycles can last.
7. **A large-slip constant for [slipped stuttering](research/slipped-digits/STUTTER.md).** Does it have one, and is it a different number? Not tested.
8. **Slip 4.** Its degree is [predicted](research/slipped-digits/DISTINCT_STRETCHES.md) to be about 7.5 million, so a grammar is probably far larger than the 1.6 million states of slip 3. The complete list of its stretches of 110 runs exists, compared by fingerprints, and suggests about 8 million. A list that compares whole stretches would prove a recurrence.
9. **A paper.** The best topic seems to be the rule itself and its first exact results: definition, S = 1 and 2, circles, and why the degree is so much larger than Conway's 71. The limit rule could be a second paper. Both need a mathematician's reading first.

## Where the sandpile stands

Paused on 26 December 2026 at a natural stop. Simulation is no longer the obstacle: [rings.cpp](research/sandpile-source/code/rings.cpp) reaches ring 2,000 in 3 minutes. What is left, from [issue 123](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/issues/123):

- **What sets the second beat, 0.7280?** It is strongest along [two funnels beside the axis](research/sandpile-source/RING_2000.md). The funnel's upper corner does not have this number.
- **Is there a definition of the gateway that follows an exact floor rule?** The present one cannot.
- **A second term for a(n)**: [what it needs](research/sandpile-source/MASS_LAW.md#what-it-says-about-the-distance).
- **The solid patch behind the flat side**: prove that it is always there. Its least depth stays near 10 up to ring 2,000.
- Not started: rigorous bounds for the constant C, and other rules in one dimension that might follow Pell's equation.
- The [limit proof](research/sandpile-source/LIMIT_PROOF.md) needs a reader more than new results.

## Mistakes worth not repeating
- **A missing entry was read as "impossible".** That makes a proof look better than it is. It happened twice in the same place. Check that every entry that can exist does, and test the check by removing each one.
- **A bound that depended on the computer.** Linear programs can have several best solutions. All were valid, but the margin changed. Compare what is unique, not what the solver happens to return.
- **Rounding down.** Several printed bounds were a digit too small.
- **Adding runs where a result looks interesting.** Fix the number of runs in advance.
- **Judging too early.** Circles were set aside as uninteresting at first. They turned out to be the clearest view of the whole problem.
- **One word with two meanings.** "Frozen piece" meant two things on two pages, and a proof mixed them. Define a word once, and say so where another page differs.
- **Independent reviews paid off every time.** Another Claude session and ChatGPT each found something real. But two Claude sessions can share a blind spot, and no mathematician has read these proofs yet.

## Tools

- The heavy graphics-card runs were made on an RTX 4090 with PyTorch: [pack_graph.py](research/slipped-digits/code/pack_graph.py), then [circle_recurrence_gpu.py](research/slipped-digits/code/circle_recurrence_gpu.py).
- C++ programs need g++; several use OpenMP. On Windows, WSL is the simplest way to have both.
- Python packages for the checks are pinned in [scripts/requirements-checks.txt](scripts/requirements-checks.txt).

[Overview](README.md) · [Slipped look-and-say](research/slipped-digits/README.md) · [Conventions](CONVENTIONS.md)
