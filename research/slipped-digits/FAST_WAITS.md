# Fast endless waits do no harm

**Status: draft proof, by hand.** Asked by Parker, 26 December 2026. Written by Claude. ChatGPT read a draft, without computing anything. It found no fatal gap and asked for three passages to be made clearer: in Lemma 5, before the last lemma and in Theorem B. That has been done, with Lemma 8 as a separate step. ChatGPT then tried to break Lemmas 8 and 9 and found no counterexample. Its two last clarifications, on new walls in Lemma 9 and on which stop comes first, are in. It did not read the pages this rests on again. Another Claude session then read the final text and found no gap. It asked for one more case after Lemma 7, which is in. No person has read any of it. It builds on [MELTING.md](MELTING.md), [EVERY_SLIP_FACTS.md](EVERY_SLIP_FACTS.md) and [NO_ENDLESS_WAIT.md](NO_ENDLESS_WAIT.md). A first version contained an error, described [at the end](#history).

## What is claimed

For slips S = 1 to 34 every circle of 1s, 2s and 3s without a run longer than 3 follows a linear recurrence. For larger S one thing is missing: a proof that the right end of a frozen stretch cannot *wait* for ever. The claim here is that most endless waits need not be excluded.

> **Theorem A.** Let S ≥ 1 be a slip without a *slow* endless wait (defined below). Take any circle of at least two runs, with digits 1, 2 and 3 and no run longer than 3. Then its lengths satisfy a linear recurrence with integer coefficients and leading coefficient 1 from some generation on. One recurrence serves all circles of the same slip.

The proof gives more than a recurrence. Taking five steps as one, the rule becomes a substitution on finitely many labels.

> **Theorem B.** For no slip S is there a slow endless wait with all its action near the start: every insertion lands at one of the places 1 to S, and everything is final from a place f ≤ S − 1 on.

**What is not claimed.** That slow endless waits do not exist. So this does not prove the recurrence for all slips. Nobody has found an endless wait of any kind.

## 1. Words

**The rule.** Run i has the digit v_i and the length k_i. In one step it becomes a run with the digit v_i and the length

> 1 + [k_{i+S} = v_i] + [k_{i+S+1} = v_i].

Behind it a run (d, 1) with d = k_{i+S+1} is *inserted* if d is neither v_i nor v_{i+1}. No run disappears. So we can follow a run through time. A circle is read as a row that repeats for ever both ways.

**Frozen.** A run is frozen if this one step leaves it as it is and inserts nothing behind it. A *stretch* is a row of neighbouring frozen runs that cannot be made longer. The circle is not frozen, so its stretches are finite. (A frozen circle follows the recurrence of a constant.)

**Wait step.** Call a run *place 0* and number the runs behind it 1, 2, 3, … . The step is a *wait step* for this run if

1. a run is inserted behind it, and
2. the lengths at the places 0 to S are the same after the step as before.

After the step the places are numbered again, from the same run. A run that makes only wait steps from now on is an *anchor*. A stretch is *permanent* if the run right behind it is an anchor.

**Endless waits.** Let K be the set of all histories of rows (places 0, 1, 2, … at all times …, −1, 0, 1, …) in which every step is a wait step for place 0. This is an endless wait in both directions of time.

**Slow.** An endless wait is *slow* if for every n ≥ 1 its first n steps from time 0 insert at most n(S + 1) runs in all, counted over the whole endless row.

## 2. Why a permanent stretch is a wall

> **Lemma 1.** Let p be an anchor. Then its digit and the lengths at p to p + S never change. If the runs i to p − 1 are frozen, they stay frozen for ever.

*Proof.* The first part is the definition. A run j ≤ p − 1 sees only the digits of j and j + 1 ≤ p, and the lengths at j + S and j + S + 1 ≤ p + S. If all runs i to p − 1 are frozen, they become themselves with nothing between them. So all they see is the same after the step, and they are frozen again. ∎

So nothing behind p + S can ever reach a run to the left of p. In the same way, S + 2 neighbouring runs of a permanent stretch are a wall by themselves.

> **Lemma 2.** In one step a permanent stretch gains at most S + 1 runs at its left end, also if it is short or empty.

*Proof.* This is the proof for the left end in MELTING.md. That proof asks for S + 2 frozen runs only to know that the lengths up to S places behind the first run a of the stretch do not change. Here a ≤ p, so by Lemma 1 they do not. ∎

## 3. Slips without a slow endless wait

> **Lemma 3.** If S has no slow endless wait, there is a T ≥ 1 such that every endless wait inserts at least T(S + 1) runs in the T steps from time 0.

*Proof.* K is compact: there are nine kinds of runs, and all conditions are about finitely many places. For x in K let f_n(x) be the number of runs inserted in the first n steps, minus n(S + 1). It may be infinite.

*Suppose for each N there is an x in K with f_n(x) ≤ 0 for all n ≤ N.* The set of these x is closed, since "at most so many insertions" holds in a limit if it holds in the rows before it. The sets shrink as N grows. So by compactness some x has f_n(x) ≤ 0 for all n. That is a slow endless wait, a contradiction.

So there is an N such that every x in K has f_n(x) ≥ 1 for some n ≤ N. Start again from the row after these n steps, which is also in K, and so on. In T steps this happens at least T/N − 1 times, and the fewer than N steps that are left over cost at most N(S + 1). So f_T(x) ≥ T/N − 1 − N(S + 1). For large T this is at least 0 for all x. ∎

> **Lemma 4 (agreement).** Let two rows agree at the places 0 to n, digits and lengths, with n ≥ S + 1. Let I be the number of runs inserted behind the places 0 to n − S − 1. After one step they agree at the places 0 to n − S − 1 + I.

*Proof.* What becomes of a run i ≤ n − S − 1 depends on the places i to i + S + 1 ≤ n only. These n − S runs become n − S + I runs. ∎

> **Lemma 5.** If S has no slow endless wait, there is a number C such that every run that makes C wait steps in a row is an anchor from then on.

*Proof.* Take T from Lemma 3.

*There is one G for all endless waits.* Let a row agree with x in K at the places 0 to G. Use Lemma 4 for T steps. After t steps they agree at least up to G − t(S + 1). So the insertions of x that count are at least those behind the places 0 to G − T(S + 1) in all T steps. As G grows, this number grows to the number of all insertions, which is at least T(S + 1). For each x some G is enough, and it is then enough for all histories near x. By compactness one G is enough for all x. Take also G ≥ T(S + 1) + S + 1.

*Agreement is never lost.* So after T steps the row agrees with x again at least up to G. In between, and at the end, it agrees at least up to S + 1. *So each step is a wait step, as it is one for x.* This uses the agreement on both sides of the step. Before it, the digits at 0 and 1 and the length at S + 1 are those of x, so a run is inserted behind place 0. Before and after it, the lengths at 0 to S are those of x, so they do not change. (Agreement up to S + 1 before the step would not be enough by itself: the new lengths up to S can depend on places up to 2S + 1.) This repeats for ever. So a run whose row agrees with a member of K up to G is an anchor.

*Long waits agree.* Suppose that for every L some wait of 2L steps does not agree, after L steps, with any row of K up to G. Put these rows, at that moment, at time 0 and take a limit. It is a history in K, and the rows close to the limit agree with it up to G. That is a contradiction. So for some L every wait of 2L steps agrees after L steps, and is endless. Take C = 2L. ∎

If there are no endless waits at all, K is empty. Then no run makes C wait steps in a row, and there are no anchors. The rest covers this case too.

## 4. Stretches that are not permanent melt

Take a stretch J after a step, long enough. By NO_ENDLESS_WAIT.md it has a *parent*: a stretch P before the step such that J is what the ends of P make of it.

> **Lemma 6.** For long stretches, J is permanent exactly if P is.

*Proof.* Let P be permanent, with anchor p. The step is a wait step, so p is not frozen after it, and J ends right before p. So J is permanent. Now let J be permanent. By MELTING.md the step of P was one of three kinds.

- It lost runs at the right end. Then every later step loses runs there (statement 3), so the next one is not a wait step.
- It ended a wait and gained one run. Then the next step loses S + 1 runs.
- It was a wait step.

The first two are impossible, so P has the same last run as J and is permanent. ∎

So all ancestors of a long stretch that is not permanent are not permanent either. By Lemma 5 they wait for fewer than C steps. So the parts "The ends", "Long stretches get shorter" and "The end" of NO_ENDLESS_WAIT.md apply to these stretches as they stand, with W = C. The only change is that m(t) now means the longest stretch *that is not permanent*. The result:

> There is a number B, depending on S only, such that from some time t₁ on every stretch that is not permanent has fewer than B runs.

## 5. Ages and marks

Whether a stretch is permanent is a question about the future. To use it in labels, it has to be something a run can carry with it.

**Age.** From time t₁ on every run carries a number from 0 to C. It is 0 at t₁, and 0 for inserted runs. A wait step raises it by 1, up to C. Any other step puts it back to 0. By Lemma 5 a run of age C is an anchor. Call it a *marked anchor*, and *mark* all runs of the stretch right before it. By Lemma 1 marks are never lost.

> **Lemma 7.** There is a number B′, depending on S only, such that from t₂ = t₁ + C + 1 on
> - every stretch that is not marked has fewer than B′ runs, and
> - every stretch whose anchor has reached the age C in this very step has fewer than B′ runs.

*Proof.* Let H be the length that Lemma 6 and the existence of a parent need, and B′ = max(B, H + S(C + 1) + 2). A stretch of B′ runs or more is permanent, by section 4. Go back C + 1 steps from parent to parent. That takes away at most S(C + 1) + 1 runs, all at the left, so all these ancestors have at least H runs. By Lemma 6 all of them are permanent, with the same anchor. So this run has made C + 1 wait steps in a row since t₁, and had the age C already one step ago. ∎

**Ages and marks can be found nearby.** For the age of a run one needs the lengths 0 to S places on, before and after the step. A run has a mark if it had one before, or if it is frozen and joined through frozen runs to a marked anchor or an old mark. The number of runs between is less than B′ for a new marked anchor (Lemma 7), and at most S for an old mark (Lemma 2). A stretch may have been empty when its anchor was marked. Then there is no old mark, but the runs that it gains later are at most S runs before the anchor, again by Lemma 2. So there is a number h, depending on S only, such that a run's digit, length, age and mark after a step follow from the runs from its parent to h places further on, with their ages and marks. If there is a wall on the way, only the runs up to the wall are needed.

## 6. Labels that stop at a wall

Let r be a number to be chosen. The *label* of run i is the list of the runs i, i + 1, … with digits, lengths, ages and marks. It stops as soon as one of these happens:

- **W1.** A marked anchor p > i has been reached. Then only the lengths at p + 1 to p + S are added, without digits, ages or marks.
- **W2.** S + 2 neighbouring marked runs of a stretch have been reached.
- **W3.** The list has r runs.

If W1 or W2 happens at the r-th run, it counts and not W3. (W1 and W2 cannot happen at the same run, as an anchor is not frozen.)

Labels have at most r + S entries, so for each S there are finitely many.

> **Lemma 8 (nothing gets past a wall).** Let the label of a run i stop at a wall, by W1 or W2. Then the label alone decides, one step later, the whole row from the first run that comes from run i up to the same wall: digits, lengths, ages and marks, and for W1 the S lengths behind the anchor. In particular it decides whether there is a new wall before the old one, and all that a label stopping there needs.

*Proof for W1.* The label holds all about the runs i to p, and the lengths at p + 1 to p + S. Let j be one of the runs i to p − 1.

1. *What becomes of run j.* It depends on the digits of j and j + 1 ≤ p, and on the lengths at j + S and j + S + 1 ≤ p + S. So all runs that come from i to p − 1 are known, with their order.
2. *The wall.* As p is an anchor, its digit, its length and the S lengths behind it stay the same. **What is not known are the digits behind p,** also that of the run inserted behind p. They are not in the label, and by point 1 no run before p ever asks for them.
3. *Ages.* The step was a wait step for run j if a run was inserted behind it and the lengths at the places 0 to S from it on are the same before and after. No run disappears, so between run j and p there are at least as many runs after the step as before. So in both rows these places lie at p + S or before it, and the lengths are known. Inserted runs have the age 0, and p keeps the age C.
4. *Marks.* A run before p with the age C is a marked anchor. Any other run before p is marked if all runs from it up to the next marked anchor are frozen. That anchor is p or comes before p. Whether a run before p is frozen in the new row depends on lengths at p + S or before it, as in point 1. So all marks are known.
5. *A new wall.* So one can see each new marked anchor q before p. A label that stops at q also needs the lengths at q + 1 to q + S. These places lie before p + S, so they are known. A new wall of the kind W2 consists of runs before p, and all about them is known.

*Proof for W2.* Let the wall be the runs w to w + S + 1. They are marked, so they are frozen for ever, with nothing inserted between them. A run j < w asks for digits up to w and lengths up to w + S. For ages and marks the places needed are at w + S or before it, for the same reason as above. A run before w is marked if it is joined through frozen runs to run w or to a marked anchor before it. So the same five points hold. If i = w, then run i just stays, and so does its label. ∎

> **Lemma 9.** For a suitable r the label of a run, from t₂ on, decides the labels of everything that comes from this run in five steps.

*Proof for W1 and W2.* Use Lemma 8 five times. Each time all is known from the runs that come from run i up to the old wall. A label of such a run stops at that wall, or earlier at a new one, or after r runs.
*Proof for W3.* Here no marked anchor is among the runs i + 1 to i + r − 1. A marked run is followed by marked runs up to its anchor. So at most the last S + 1 of these runs are marked, as W2 did not happen. The runs i + 1 to i + r − S − 2 are not marked.

*They make many new runs.* Let A be the number in fact 1 for finite stretches (NO_ENDLESS_WAIT.md): if a row of neighbouring runs makes no new run in five steps, all but at most A at each end are frozen at the start. Let M = B′ + 2A. If M neighbouring runs without marks made no new run in five steps, then B′ of them would lie in one stretch. It has a run without a mark, so it is not marked, against Lemma 7. So M such runs make a new run in five steps.

*Enough is known.* Let k = 5h, and take h ≥ S + 1. In each step we lose sight of what comes from the last h known runs at most, so after five steps everything that comes from all but the last k runs is known. A new wall that appears on the way can be ignored here, also one near the end of what is known: what we count is the runs that are known with their ages and marks, and the reach h holds for them with or without a wall. Only after the five steps we look where the new labels stop. Let N = (k + S + 3)M and r = N + k + 1. Then N ≤ r − S − 2, so the runs i + 1 to i + N have no marks, and what comes from them is known. They fall into k + S + 3 separate blocks of M, and each makes a new run. With the last run that comes from run i itself, at least

> 1 + N + k + S + 3 = r + S + 3

runs in a row are known, starting at any run that comes from run i. That covers a label of r runs, and also the S lengths behind an anchor. ∎

*Proof of Theorem A.* Take a circle that is not frozen, from its time t₂ on, and take five steps as one. By Lemma 9 each label is replaced by a fixed list of labels. This is a substitution on finitely many labels. The first entry of a label holds the length of its run, so the length of the circle is a fixed linear function of the numbers of each label. These numbers are multiplied by one fixed matrix every five steps. So by Cayley–Hamilton the lengths follow the recurrence with the polynomial P(x⁵), where P is the characteristic polynomial. All the numbers C, B′, h, M and r depend on S only. So the labels of all circles together, each from its own t₂ on, are still a finite set, and one matrix serves them all. A factor x − 1 takes in the frozen circles. ∎

## 7. Slow endless waits

**What one looks like.** In its first five steps it inserts at most 5(S + 1) runs. So from some place on nothing is inserted in five steps. By fact 1 the row is frozen from some place on. So a slow endless wait has a finite active part and then an endless frozen tail.

It cannot simply be allowed in the proof. There Lemma 5 fails: a stretch could wait for as long as a second long stretch behind it lasts, and that one could depend on a third. We have no bound for this. (Later: [bounded chains of this kind would be enough](CHAINS_OF_WAITS.md), and [without a circle that grows linearly](LINEAR_CIRCLE.md) such waits are bounded.)

**Theorem B, precisely.** Suppose that in an endless wait, at all times, every insertion lands at one of the places 1 to S, and that there is a place f ≤ S − 1 from which on nothing is inserted and no run changes its length. This is impossible.

*Places and runs.* The number f is the same at all times, but the runs move. A run that stands at a place p ≥ f stands D places further on after the step, as D runs were inserted before it. It is the *run* that keeps its length, not the place: the length found at one fixed place beyond S may change from step to step. Only at the places 0 to S does the length stay the same as well, by the definition of a wait.

*Proof.* For v₀ = 2 there is no endless wait at all (ChatGPT, in NO_ENDLESS_WAIT.md). Let v₀ be 1 or 3. We use the text c₁ v₁ c₂ v₂ … of that page. There c_i is the length at place S + i, and the groups of equal symbols are the runs of the next row. The groups 1 to S are cut in the same way at all times.

1. *The number D of insertions is the same in every step,* as insertions are groups that consist of one count alone, and they all lie in the groups 1 to S. Also D ≥ 1, as c₁ is always one.
2. *Final runs move by D places.* The run that stands at the place S + i now stood at S + i − D one step before. If f ≤ S + i − D ≤ S, it has kept its length, and one step before that was the length at a place up to S. The length at that place is the same at all times. So c_i, the length at the place S + i, is then the same at all times too.
3. *Those lengths are v₀.* By the mirror lemma every symbol in the groups 1 to S changes at each step into its mirror image. The mirror exchanges the two digits other than v₀. The counts c₁ to c_D lie in these groups, as D counts stand alone there. So each c_i with i ≤ D that is the same at all times is v₀.
4. *Two neighbours.* As f ≤ S − 1, point 2 covers i = D − 1 and i = D. If D = 1, then c₁ = v₀, but c₁ is never v₀. If D ≥ 2, then the places S + D − 1 and S + D both have the length v₀, so both have 1 or both have 3.
5. *That is impossible.* Both places are f or later, so both runs are frozen. In a frozen row k_i = 2 + e_i − e_{i+1} with e_i = [k_{i+S} = v_i]. Length 3 at i needs e_{i+1} = 0, and at i + 1 it needs e_{i+1} = 1. Length 1 needs the opposite. ∎

**Later the same day** [REPEATING_WAITS.md](REPEATING_WAITS.md) replaced Theorem B by a stronger one: in no endless wait do all new runs land at the places 1 to S. And if there is a slow endless wait, there is one that repeats exactly.

**Open.** Slow endless waits whose active part reaches the place S or further. ChatGPT suggests to go on here: use the frozen tail, the mirror lemma and the counts that the wait itself makes, for any f. For S ≤ 34 there are none, as there are no endless waits at all.

## 8. Where to look for a mistake

These are the steps the author would check first.

1. Lemma 5, "one G for all": the number of insertions behind the first n places must grow with n and depend on finitely many places only.
2. Lemma 6, second half: it leans on statement 3 of MELTING.md, and needs P long enough for that statement.
3. Section 4: the melting proof is used for some of the stretches only. Is any step of it about *all* stretches at once?
4. Lemma 7: the ages start at t₁ and not earlier.
5. Lemma 8, points 3 to 5, and in Lemma 9 a wall that appears near the end of what is known.

## 9. What was tested

**[Empirical]** [fast_waits.py](code/melting/fast_waits.py) tries four steps on random rows, each written out as text. With 60,000 rounds for each of S = 1 to 6 and 8 nothing was wrong:

| Step | Cases | Of these, S ≥ 4 |
|---|---|---|
| Lemma 4: agreement after a step | 420,000 | 240,000 |
| Lemma 2: before a wait step a stretch gains 0 to S + 1 runs | 71,034 | 4,149 |
| Lemma 8: new digits and runs behind the S lengths of a wait step change nothing before it | 18,256 | 110 |
| Lemma 6: a long stretch that makes a wait step made one in the step before | 339 | 0 |

So for larger slips the last two rest on the proof. In Lemma 8 this tests one step, for runs, wait steps and what is frozen, and not the ages and marks themselves. ChatGPT tested one step with simplified ages and marks in a program of its own (not kept here): 5,184 comparisons for S = 1 to 3, 456 of them with a new wall, and no difference. An earlier program had about 2 million cases of Lemma 4, 500,000 of Lemma 2 and 2,512 of Lemma 6, also without an exception. CI runs a shorter version as `slipped-digits-fast-waits`; its output is in [data/fast_waits.txt](data/fast_waits.txt).

Two more points:
- **[Finite]** An earlier kind of label, without ages and with only W2 as a wall, on the line from 1 for S = 1 and 2, where a permanent frozen part does grow at the right end. With r = 90 there are 538,532 and 3,241,399 labels. The words made from them are right symbol by symbol up to about 2 million symbols. (The program is not kept here.)
- **Not tested:** the ages, the labels of section 6 as they are defined here, and anything on a real endless wait, as none is known.

## History

The first version said that each slip has only finitely many endless waits, and that each repeats every two steps. That is known only if no length is needed before it is known itself (no *crossing* in NO_ENDLESS_WAIT.md). With about S or more insertions in a step there always is one. So the claim had no proof for exactly the waits it was used for. The compactness argument in section 3 replaces it. Labels first recognised an endless wait by its look; the ages are simpler.

[Why frozen pieces melt](MELTING.md) · [No endless wait for slips 1 to 34](NO_ENDLESS_WAIT.md) · [What an endless wait must look like](WAIT_STRUCTURE.md) · [Slipped look-and-say](README.md)
