# For slips 1 to 34, every circle follows a recurrence

**Status: draft proof, computer-assisted.** Asked by Parker, 26 December 2026. By Claude and ChatGPT: the mirror lemma and the proof for the digit 2 are ChatGPT's, the search by cuts is Claude's. ChatGPT and another Claude session read an [earlier version](#the-earlier-search), for slips 1 to 32. The other session found that "frozen piece" was used in two meanings, and the [proof of the theorem](#proof-of-the-theorem) was written out again after that. It then read the whole page again, with the mirror, the search by cuts, the digit 2 and the new text of the proof, and found no gap. Slip 34 rests on [one program only](#the-checks). No person has read any of it. The page puts together [FROZEN_PIECES.md](FROZEN_PIECES.md), [MELTING.md](MELTING.md) and [EVERY_SLIP_FACTS.md](EVERY_SLIP_FACTS.md).

> **Theorem.** Let S be one of the slips 1 to 34. Take any circle of at least two runs, with digits 1, 2 and 3 and no run longer than 3. Its lengths satisfy a linear recurrence with integer coefficients and leading coefficient 1 from some generation on. One recurrence serves all circles of the same slip, and there are only finitely many growth rates.

Until now this was known for S = 1 to 5. For larger slips one thing is missing, the same for all of them: that the search below always ends without a find, if the digit at place 0 is 1 or 3.

## What was missing

Long frozen pieces melt if the right end cannot *wait* for ever. During a wait ([MELTING.md](MELTING.md#the-wait-at-the-start)) let place 0 be the first run that is not frozen. In every step a run is inserted behind it, and the lengths at the places 0 to S do not change. Suppose that for some slip S there are waits of any length. Then there is an endless one, in both directions of time: take longer and longer waits, look at them from their middle step, and take a limit. We show that this is impossible for S = 1 to 34, and for *every* S if the run at place 0 has the digit 2.

## The mirror

Let v_i(t) and λ_i(t) be the digit and the length at place i at time t. Put c_i(t) = λ_{S+i}(t). These are the counts that are written in front of the digits. Place 0 has the fixed digit v_0. As a run is inserted behind it, its group in the text ends with v_0, and the text goes on

> c_1 v_1 c_2 v_2 c_3 v_3 …

Its groups of equal symbols, number 1, 2, 3, …, are the runs at the places 1, 2, 3, … at time t + 1. In particular c_1 stands alone: it is the inserted run. It is neither v_0 nor v_1(t), which was inserted one step before. So c_1 alternates between the two digits other than v_0. Call the times *phase A* and *phase B* in turn. The *mirror* exchanges these two digits and leaves v_0 as it is.

The lengths of the groups 1 to S are λ_1 to λ_S, and do not change in time.

**What a group looks like.** Neighbouring digits v_i, v_{i+1} differ. So a group contains at most one of them. It is a count alone, a digit alone, a count and a digit in either order, or count, digit, count. So

> (∗) a group of length 3 starts at a count.

A count alone, c_i, is the third digit besides v_{i−1} and v_i. Any other group has the symbol of the digit in it.

> **Mirror lemma (ChatGPT).** At each of the places 1 to S the digit at time t + 1 is the mirror image of the digit at time t.

*Proof.* By induction on the place p. For p = 1 it is what was said about c_1. The group p begins and ends at the same slots of the text at all times. If it contains a digit v_j, then j < p, as the inserted run moves everything on by at least one place. If it is a lone count c_j, it is the third digit besides v_{j−1} and v_j, and j < p too. In both cases the mirror image goes in and the mirror image comes out. ∎

## Everything follows from the first cuts

*Choose v_0 and the lengths λ_1, …, λ_S. Then all the rest is forced, for as long as the following can go on.* The digits at the places 1 to S follow one after the other, and depend only on the phase. So do the counts c_i that lie in the groups 1 to S. But these are the lengths of the groups S + 1, S + 2, … in the text of the *other* phase. With them these groups can be cut off. That gives further counts, and the digits at the places S + 1, S + 2, …, and so on.

This can stop for two reasons only:

- *A contradiction with (∗):* a group has to have the length 3, but starts at a digit. Nothing else can go wrong. Any other length fits, and gives the count or the digit that is needed.
- *A crossing:* the length that is needed next is itself not known yet.

So an endless wait would be a choice of cuts that never meets a contradiction before a crossing. There are finitely many choices for each S.

**[Finite]** *For S = 1 to 34 every choice meets a contradiction, and there is no crossing.*

| S | 5 | 10 | 15 | 20 | 25 | 30 | 34 |
|---|---|---|---|---|---|---|---|
| Ways to cut, v_0 = 1 | 6 | 71 | 858 | 10,063 | 120,702 | 1,440,352 | 10,480,566 |
| Ways to cut, v_0 = 2 | 2 | 1 | 2 | 1 | 2 | 1 | 1 |
| Ways to cut, v_0 = 3 | 20 | 818 | 28,686 | 1,035,430 | 34,407,948 | 1,196,359,296 | 19,854,758,552 |

(Left out are the cuts whose counts in the groups 1 to S would break (∗) wherever the group S + 1 starts. With them there would be about (1 + √2)^S. Still counted are cuts that break (∗) because of the slot at which the group S + 1 really starts. They fail at once. Without them there are 36, 1 and 665 for S = 10, in place of 71, 1 and 818.)

So for these slips there is no endless wait, and for each of them a number W such that no wait is longer than W steps. The search does not give W. ∎

## The digit 2: a proof for every slip

> **Theorem (ChatGPT).** For no slip S is there an endless wait with v_0 = 2.

*Proof.* For S ≤ 7 this is in the search above. Let S ≥ 8. Now c_1 is 1 in phase A and 3 in phase B, and the mirror exchanges 1 and 3.

**All further counts are 2.** The groups S + 1 begin at the same slot in both texts, as the cuts before are the same. Their lengths are 3 in one and 1 in the other. By (∗) this slot is a count. Both lengths are odd, so in both texts the groups S + 2 begin at a digit. So neither has the length 3. Their lengths are mirror images of each other, and that leaves only 2 and 2. The next groups begin at digits again, and so on. So c_2, c_3, … are all 2, as far as they lie in the groups 1 to S.

**The cuts are forced.** We have v_1(t) = c_1(t − 1) and v_2(t) = v_1(t − 1) = c_1(t). So c_1, v_1, c_2 = 2 and v_2 are the first four groups, each alone. From then on every second digit is a 2, and takes the counts on both sides of it into its group. So the lengths are 1, 1, 1, 1, 3, 1, 3, 1, …, and each further pair c_i v_i makes one more group. The digits from place 1 on are 3, 1, 2, 3, 2, 1, 2, 3, 2, 1, … in phase A, and the mirror image in phase B. As the group S + 1 begins at a count, it begins at c_{S−1}. (For odd S the last of the groups 1 to S has the length 2 and not 3.)

**The contradiction.** From c_{S−1} on, the groups have the lengths 3, 2, 2, 2, … in the text of phase A and 1, 2, 2, 2, … in that of phase B. What stands there depends only on the digits at the places S − 2, S − 1 and S, which repeat when S grows by 4, and on the first few groups. So there are four cases. Written out, up to the point where no value of the next count is left in one of the phases:

| S mod 4 | Phase A, from c_{S−1} on | Phase B | No value left for |
|---|---|---|---|
| 0 | 2 2 2 3 | 1 2 2 1 | c_{S+1} |
| 1 | | | c_{S−1} |
| 2 | | | c_{S−1} |
| 3 | 1 1 1 2 2 1 1 3 3 2 2 1 | 1 3 3 2 2 1 1 2 2 1 1 3 | c_{S+5} |

For S = 11 and later all the groups that are used lie among those with the lengths above, and S = 8, 9 and 10 are done directly. ∎

ChatGPT also gives a bound: with v_0 = 2 no wait is longer than S + 6 steps. Claude has not checked that part line by line, and nothing here uses it.

**Why not 1 and 3?** There the first step gives less. For v_0 = 1 the pairs of mirrored counts are (2, 3), (3, 2) and (1, 1), and of any three in a row one must be (1, 1) (ChatGPT). For v_0 = 3 they are (1, 2), (2, 1) and (3, 3). That leaves many ways to cut, about 1.64^S and 2.05^S. They all fail in the end, but at very different places. For S = 20 about a third of those still alive fail at each further place, so it looks more like many coin tosses than like one reason.

## Proof of the theorem

It follows the plan of [FROZEN_PIECES.md](FROZEN_PIECES.md#slips-2-to-5), slips 2 to 5.

**Words.** *Frozen* always has the meaning of [MELTING.md](MELTING.md#words) here: a run is frozen if this one step leaves it as it is and inserts nothing behind it. A *stretch* is a row of neighbouring frozen runs that cannot be made longer, and its size is the number of its runs. FROZEN_PIECES.md uses a [stricter meaning](MELTING.md#two-meanings-of-frozen-piece). So steps 1 to 5 are written out again here, and no bound is taken from there. An earlier version of this page mixed the two; the third reader found this. The circle is not frozen, so all its stretches are finite.

**Facts 1 and 2 for finite stretches.** By [EVERY_SLIP_FACTS.md](EVERY_SLIP_FACTS.md) they hold for endless rows. So for each S there is a number A with these two properties:

- *Fact 1.* If a row of neighbouring runs makes no new run in five steps, then all of them but at most A at each end are frozen at the start.
- *Fact 2.* Take a stretch after a step, and leave out A runs at each end. Every other run in it comes from a run that was frozen before the step.

Suppose there is no such A for one of them. Then there are examples in which the run that breaks the fact is as far from both ends as we like. Put these runs at the same place and take a limit. That is an endless row with a run that is not frozen at that place. But it makes no new run in five steps, or all its runs are frozen after the step (no run disappears, so the known part grows without end on both sides there too). An endless row in which every run is frozen is a frozen row. So this contradicts the fact for endless rows.

**The parent.** Let J be a stretch after a step, of at least 2A + S + 2 runs. *Then there is a stretch P = a to b before the step, such that the runs a to b − S − 1 are still there and J is the stretch around them.*

- Leave out A runs at each end of J. The others, at least S + 2, come from frozen runs, by fact 2. A frozen run becomes just itself. So these runs were there before the step, next to each other and frozen. Let P = a to b be the stretch around them.
- In the step the runs a to b stay, and a to b − S − 1 are still frozen after it. Of the S + 2 runs or more that we started with, the first one is at most at b − S − 1. So it lies in J and among the runs a to b − S − 1.
- Two rows of neighbouring frozen runs that share a run are together one such row. J cannot be made longer, so it contains all the runs a to b − S − 1. ∎

So the ends of J come from the ends of P exactly as MELTING.md follows them.

**The ends.** Let n be the bound for neutral steps in a row. In T steps the left end gains at most ST + 1 runs. The right end waits for at most W steps and gains at most 1 run in that time, which the first loss makes up for. After the first loss it loses at least S runs in each step, and at least S + 1 in one of every n + 1 steps. So T − W − 1 steps after it lose at least S(T − W − 1) + ⌊(T − W − 1)/(n + 1)⌋ runs. For T = W + 1 + (n + 1)(S(W + 1) + 2) this is ST + 2, one more than the left end can gain.

**Long stretches get shorter.** Let m(t) be the size of the longest stretch at time t, and T as above. Let H be a size that is enough for the parent and for all statements of MELTING.md that are used. *If m(t + T) ≥ H + ST + 2, then m(t) > m(t + T).* Go back from a longest stretch at time t + T from parent to parent. Going back, a stretch is shorter by at most ST + 1 runs from the left end and 1 from the right. So all its ancestors have at least H runs, and all T parents exist. Over the T steps more is lost than gained, so the ancestor at time t was longer.

**The end.** Follow m(t), m(t + T), m(t + 2T), … . While a value is at least H + ST + 2, the one before it was larger, so there are finitely many such values, and after a smaller one there is none. So from some time on all stretches are smaller than a fixed number. By fact 1 there is then an M such that every M neighbouring runs make a new run within five steps. From here on frozen runs play no part any more, and steps 5 and 6 and the corollary of [FROZEN_PIECES.md](FROZEN_PIECES.md#slips-2-to-5) apply word for word. ∎

**[Empirical]** The parent was tried on random circles with a frozen part put in, for S = 1 to 5, with every step written out as text. All of the nearly 600,000 stretches of at least 4S + 8 runs had one. The longest without one had 5, 7, 9, 10 and 11 runs. (A quick test; its program is not kept here.)

## The checks

- [cuts.cpp](code/melting/cuts.cpp) makes the table. [cuts_second.py](code/melting/cuts_second.py) does the same for S = 1 to 12 without any shortcut: it tries all cuts, also those that fail at once, then writes both texts out and compares the groups. It finds no endless wait and no crossing either.
- [digit_two.py](code/melting/digit_two.py), by ChatGPT, does the four cases for the digit 2, for S = 8 to 99. cuts.cpp, run for the digit 2 alone up to S = 70, fails at the same places.
- The [earlier search](#the-earlier-search) shares neither the idea nor the code, and gives the same answer for S = 7 to 32. It does not cover S = 33 and 34.
- The other Claude session wrote its own program for the search by cuts (not kept here). It does not use the mirror, and found no endless wait and no crossing for S = 1 to 28 and S = 33. **So S = 33 has been confirmed by a second program. S = 34 has not:** it rests on cuts.cpp alone.
- That session also tried the claim that only a 3 at a digit can go wrong on all short rows: up to 7 digits, with all counts and all cuts, 208,848 cases. There was no exception.
- The exact search over all waits in MELTING.md, for S = 1 to 6, agrees too.

CI runs the fast checks `slipped-digits-cuts` (S = 1 to 24), `slipped-digits-cuts-second` and `slipped-digits-digit-two`. The slow check `slipped-digits-cuts-30` does S = 25 to 30, and the manual one `slipped-digits-cuts-34` does S = 31 to 34, in about 3 minutes on 16 cores. The output is in [data/no_endless_wait.txt](data/no_endless_wait.txt).

## The earlier search

This is Claude's first proof, for S = 7 to 32. It is kept as an independent check. It does not use the mirror, and tries values for the counts c_i instead of cuts. That takes far longer: 9 hours for S = 25 to 32, where the search by cuts takes under a minute.

Write the counts and digits in one line, as a *text*:

> c_0 v_0 c_1 v_1 c_2 v_2 …, with c_i = λ_{i+S}.

Its groups of equal symbols are the runs at time t + 1. (If c_0 is not v_0, it belongs to a run further left. As λ_S is constant, that is the same at all times.) The run at place i goes to a place further right, or stays if i = 0. For i ≥ 1 it moves by at least 1, because of the run inserted behind place 0. Any further insertion before it moves it by one more.

> **Lemma (two steps).** Let i ≥ 1, and let no run at the places 0 to i − 1 ever move by S places or more in a step. Then the lengths at all places up to S + i, and the digits at all places up to S + i − 1, are the same at time t and t + 2.

*Proof.* By induction on i.

*i = 1.* The lengths up to place S are constant. The length at S + 1 is the digit d_t inserted at time t. It is neither v_0, which is constant, nor the digit at place 1, which is d_{t−1}. So d_t is always the third one, and alternates between two values. The digits are treated below.

*The digits.* Let the lengths up to place L repeat every two steps. Then so do the ends of the first L groups in the text. Number the groups from 0, for the group of v_0. The lengths up to L fix where the groups 0 to L end. Take a place p ≤ L. If its group contains the digit of a run j, then j < p, or p = 0, and by induction on p that digit repeats. If not, then the group is a single inserted count c_j. For j = 1 this is d_t. For j > 1 it is the third digit besides v_{j−1} and v_j, and j < p.

*From i − 1 to i.* Let the lengths up to L = S + i − 1 repeat. We need c_i, the length at L + 1. The run i − 1 goes to a place of at most L − 1. So the ends of its group and of the next one are known, and repeat. The count c_i comes right after the digit v_{i−1}. If it is still in the same group, it is equal to v_{i−1}. If not, it begins the next group, and it is the digit of that place, which is at most L. In both cases it repeats. ∎

So an endless wait gives a pair of rows, one for even and one for odd times, each made from the other, as far as the lemma reaches: up to the first *crossing* (see below). Read both texts from left to right, i = 0, 1, 2, … . For each i try all values of c_i in both rows. The digits come out of the groups that have been read. Drop a case as soon as

- a run is longer than 3,
- a length at the places 0 to S is not the same in both rows, or
- a length at a place i + S is not the count c_i that was tried before.

At i = 1 the two values differ, and as the names "even" and "odd" can be exchanged, only one order is needed.

*The crossing.* The lemma allows this only as long as the run i − 1 moves by at most S − 1 places. If it moves further, the program looks at each text alone, at a single time, and tests whether any value of c_i is left at all. If not, the case is impossible without the lemma. For S = 7 to 32 this was needed once, for S = 11, and there was no value left.

*That one case,* found by ChatGPT and seen again by Claude: it is at i = 18. In one of the rows the run at place 28 has begun with a single 3, and its length has to be 3, as it was read as c_17. The next two symbols are the unknown count c_18 and then the digit 1. Even if the count is a 3, the run has only length 2 when the 1 ends it. This does not use that c_18 repeats.

**[Finite]** *For S = 7 to 32 every case ends.* The number of cases grows by a factor of about 2.41 for each slip.

| S | 7 | 10 | 13 | 16 | 19 | 22 | 24 | 28 | 32 |
|---|---|---|---|---|---|---|---|---|---|
| Cases | 2,543 | 36,453 | 519,059 | 7,358,664 | 103,942,063 | 1,466,231,618 | 8,554,276,394 | 290,923,792,577 | 9,888,220,161,042 |
| Read up to i = | 22 | 34 | 42 | 49 | 60 | 72 | 75 | 90 | 102 |

- [endless.cpp](code/melting/endless.cpp) makes this table. [endless_second.py](code/melting/endless_second.py) does the same search for small slips in a simpler way: it writes both texts out again for every case. For S = 3 to 12 it also finds that every case ends, at the same i. It drops some cases later, so it counts a few more. At a crossing it also tests each text alone.
- The third reader wrote another program for this search (not kept here). For S = 7 to 17 and S = 19 it found the same numbers of cases as endless.cpp.

CI runs endless.cpp and endless_second.py for small slips, as `slipped-digits-no-endless-wait` and `slipped-digits-no-endless-wait-second`. The slow check `slipped-digits-no-endless-wait-24` does S = 7 to 24. S = 25 to 32 took one night, about 9 hours with 28 threads on a 16-core PC, more than half of it for S = 32. The program has been run once for them; to repeat it there is the manual check `slipped-digits-no-endless-wait-32`. The output is in [data/no_endless_wait.txt](data/no_endless_wait.txt).

## What is missing for every slip

A reason why the search always ends when v_0 is 1 or 3. [WAIT_STRUCTURE.md](WAIT_STRUCTURE.md) settles small parts of both cases for every slip, and says more about what such a wait would look like. The cases that last longest end at about c_{2.8 S}. The question is now quite clean: *choose S lengths, let the rest be forced, and show that sooner or later a group of length 3 has to start at a digit.*

**Less may be enough.** By a later [draft proof](FAST_WAITS.md) the recurrence also holds if there are endless waits, as long as none of them is *slow*: on average at most S + 1 new runs in a step, from the start on.

[Back to slipped look-and-say](README.md)
