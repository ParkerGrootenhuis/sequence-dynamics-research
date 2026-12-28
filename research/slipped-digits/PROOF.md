# The proof for every slip, in one piece

**Status: Theorem, [checked in Lean](lean/README.md) on 28 December 2026.** Lean has all of the Theorem below, for every whole number as a slip. Some steps became simpler on the way, and the text now has the simpler form: [what changed](#9-what-is-new-here). Asked by Parker, 27 December 2026. Written by Claude from the separate pages, with the ideas of both AIs: the graph in section 2, the end of the neutral steps in section 3 and the two rows in section 5 are ChatGPT's. Parker has read it and found nothing wrong. ChatGPT has [read it too](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/issues/162), found no gap, and asked for six small changes, which are made. Both read it before the changes of 28 December. **No mathematician has read it, and no person has checked the statements in Lean.** The pages it comes from were read by both AIs, and most of them by a third reader. What is new here is listed [at the end](#9-what-is-new-here).

It proves everything but one step, and that step is stated exactly. Nothing from other pages is needed to follow it.

## 1. The rule and the theorem

**Rows.** A *run* is a block of equal digits. It has a digit v and a length k, both 1, 2 or 3. A *row* is a sequence of runs in which neighbours have different digits. A row goes on for ever to the right. To the left it goes on for ever too, or it begins at some run. A circle of at least two runs is read as a row that repeats for ever both ways.

**The step.** Fix a slip S ≥ 0. Negative slips are mirror images, and come [at the end](#every-whole-number). Number the runs, and write the *text*

> … k_{i+S} v_i k_{i+S+1} v_{i+1} k_{i+S+2} v_{i+2} …

Before each digit stands a *count*, the length of the run S places further on. The blocks of equal symbols in this text are the runs of the next row. As v_i ≠ v_{i+1}, a block contains at most one digit. So there are two kinds of blocks:

- *Run i itself.* It keeps its digit v_i, and its new length is

  > (1) 1 + [k_{i+S} = v_i] + [k_{i+S+1} = v_i],

  where [ ] is 1 if the statement is true and 0 if not.
- *A count that stands alone.* If d = k_{i+S+1} is neither v_i nor v_{i+1}, then a new run with the digit d and the length 1 is *inserted* behind run i.

*If a row begins at place 0,* its text begins with the count k_S before v₀. If this count is v₀, it belongs to run 0, as (1) says. If not, it is a block of its own in front of the row. We leave it out, and do not count it as an inserted run.

So no run ever disappears, and the order never changes. All lengths and digits stay 1, 2 or 3. What becomes of run i depends only on the runs i to i + S + 1: on their lengths, and on the digits v_i and v_{i+1}. We say that a run *comes from* run i if it is run i or was inserted behind it, now or in later steps behind such a run.

**Wait step.** Call a run *place 0* and number the runs behind it 1, 2, 3, …, again after each step. The step is a *wait step* for this run if a run is inserted behind it, and the lengths at the places 0 to S are the same after the step as before.

> **Theorem.** Let s be any whole number, positive, negative or 0. Put S = s if s ≥ 0, and S = −1 − s if s < 0. Suppose that for slip S there are **no** two rows A and B that begin at place 0 and have these properties:
> - A becomes B in one step and B becomes A;
> - both steps are wait steps for place 0;
> - from some place on, no step ever changes a run of A or B or inserts anything there.
>
> Then, for slip s, look at the circles of at least two runs, with digits and lengths 1, 2 and 3.
>
> 1. *Each circle.* The word lengths of every such circle satisfy a linear recurrence with integer coefficients and leading coefficient 1, from the first step on. For every n, one recurrence serves all circles that begin with at most n runs.
> 2. *All circles.* One recurrence of this kind serves all such circles, each from some step on.
>
> For s = 0 and s = −1, look-and-say on a circle and its mirror image, there are no such rows, and one recurrence serves all circles from the first step on.

Part 1 is the main result, and is proved first. Part 2 needs one more lemma, which has the longest proof by hand. So it has [its own section](#one-recurrence-for-the-whole-slip), which can be left out.

**What is open** is whether there are two such rows for some S. For S = 1 to 34 a [computer search](NO_ENDLESS_WAIT.md) finds that no run can make wait steps for ever, so there are none. (S = 34 rests on one program.) So for these slips, and for their mirror images −2 to −35, the recurrence follows.

**Taking limits.** There are nine kinds of runs. So from any sequence of rows one can pick a subsequence that settles at each place, and its limit is a row. One step is continuous: a stretch of the new row depends on a finite stretch of the old one. We call this *taking a limit*. It is needed in the sections 4 and 6 only.

**Frozen.** A run is *frozen* if this one step leaves it as it is and inserts nothing behind it. Put e_i = [k_{i+S} = v_i]. If nothing is inserted behind run i, then k_{i+S+1} is v_i or v_{i+1}. So

> (2) k_{i+S+1} = v_{i+1} if e_{i+1} = 1, and k_{i+S+1} = v_i if e_{i+1} = 0.
>
> (3) The new length of run i is 2 + e_i − e_{i+1}.

So a frozen run satisfies (2) and k_i = 2 + e_i − e_{i+1}. In particular, two neighbouring frozen runs never both have the length 3. A *stretch* is a row of neighbouring frozen runs that cannot be made longer.

## 2. Five steps

Rows in this section are endless both ways.

> **Lemma 1.** If every run is frozen after a step, every run was frozen before it.

*Proof.* Let Y be the row after the step, with digits w_p, lengths l_p and numbers e_p = [l_{p+S} = w_p].

*Nothing was inserted.* Suppose the run at place p of Y was inserted behind the old run i. Its length is 1 = 2 + e_p − e_{p+1}, so e_{p+1} = 1. The next run, at p + 1, is the old run i + 1. The count before its digit was the inserted digit, so it was not v_{i+1}, and l_{p+1} ≤ 2. But l_{p+1} = 2 + 1 − e_{p+2} ≥ 2. So l_{p+1} = 2 and e_{p+2} = 1, and the count behind its digit was v_{i+1}. So nothing was inserted behind run i + 1, and the count before the next digit was v_{i+1}, not v_{i+2}. Now the same holds for the run at p + 2, and so on. So all runs from p + 1 on have the length 2 and e = 1. Then w_{p+1} = l_{p+1+S} = 2 and w_{p+2} = 2. But neighbours differ.

*So both rows have the same digits at the same places.* Let e_i belong to the row before the step and e′_i to Y. Both rows become Y. So by (3) e_i − e_{i+1} = e′_i − e′_{i+1}, and e_i − e′_i is the same number for all i. If it is 0, then by (2) both rows have the same lengths, so they are equal. If not, one of e and e′ is 1 everywhere and the other is 0 everywhere. So all lengths of Y are 2. By (2) for Y, all digits are 2 as well, a contradiction. ∎

> **Lemma 2.** If nothing is inserted anywhere in five steps, every run is frozen from the start.

*Proof.* Let k_i(t) and e_i(t) belong to the time t = 0, …, 4. The digits and places never change. By (3) and (2)

> k_i(t + 1) = 2 + e_i(t) − e_{i+1}(t), and k_{i+S}(t) is v_i if e_i(t) = 1 and v_{i−1} if e_i(t) = 0.

*A state for each place.* For place j and r = 0, 1, 2 write down the pair p_r = (e_{j−rS}(r), e_{j−rS}(r + 1)) and the digit u_r = v_{j−(r+1)S−1}. There are 4³ · 3³ = 1728 possible states.

*Which state can follow.* Let (p, u) be the state at j and (q, w) the state at j + 1. Then L_r = 2 + p_r − q_r, taken entry by entry, holds the lengths at place j − rS at the times r + 1 and r + 2. By the second formula, for the run i = j − (r + 1)S with the digit w_r and the left neighbour u_r:

- u_r ≠ w_r, and both entries of L_r are u_r or w_r;
- for r = 0 and 1, the entries of p_{r+1} say which entries of L_r are w_r.

This does not contain S. So for every S our row is an endless walk in one fixed graph.

*The graph.* **[Finite]** Two programs, [by ChatGPT](code/frozen/five_steps.py) and [by Claude](code/frozen/five_steps_second.py), find: 1,628 states are touched by an arrow (768 have one going out), and there are 5,424 arrows, none from a state to itself. The other 100 states play no part. Call two states connected if one can go from each to the other. This gives 1,406 single states, twelve groups of 4, 5 or 12 states, and one group C of 138 states. In C both entries of each p_r are equal. Each of the other twelve groups has an r such that p_r is (0, 1) in all its states, or (1, 0) in all its states.

*The walk does not stay in one of the twelve groups.* Suppose it is there for S + 3 places in a row. Then there are places i to i + S + 2 at which e(r) is constant and e(r + 1) is the other constant. So the lengths at the places i + S and i + S + 1 are 2 at time r + 1. By the second formula at time r + 1, either v_i = v_{i+1} = 2 or v_{i−1} = v_i = 2. But neighbours differ.

*So the whole walk is in C.* A walk that has left a group never comes back. So far to the left it stays in one group, and far to the right too. By what was just shown, and as no state has an arrow to itself, both are C. A walk that begins in C and ends in C has never left it. So e_i(0) = e_i(1) for all i. By the second formula no length changes in the first step, and nothing is inserted. ∎

**The same for finite pieces.** Put A = 2048(S + 4) + 4S + 4. This is far larger than needed.

> **Lemma 3.** (a) If neighbouring runs a to b insert nothing in five steps, neither they nor what comes from them, then all of them but at most A at each end are frozen at the start.
> (b) Take neighbouring runs that are frozen after a step, and leave out A at each end. Each of the others is an old run, and was frozen before the step. (Here 2S + 10 in place of A is enough.)

*Proof of (a).* Follow the walk from the proof of Lemma 2. It has a state for each place of the piece, but for fewer than 4S + 4 places near the ends. Number the groups of the graph, single states included, so that no arrow goes to a group with a larger number. There are fewer than 2048 groups. In S + 4 steps the walk goes to a group with a smaller number, or it is in C, as it stays nowhere else for so long. So it is in C at some place among the first 2048(S + 4), and also at some place among the last 2048(S + 4). A walk that has left a group never comes back. So it is in C at all places between. There e_i(0) = e_i(1), and as in Lemma 2 no length changes in the first step.

*Proof of (b).* The proof of Lemma 1 never looks far. If the run at place p was inserted, then the runs at p + 1, p + 2, … have the length 2 and e = 1, one after the other. After S + 2 of them two neighbours have the digit 2. So inside the piece, but for the last S + 3 places, no run was inserted. So the digits are the same before and after the step, and e_i − e′_i is the same number along the piece. If it is not 0, all lengths there are 2, and again two neighbours have the digit 2. So it is 0, and by (2) the lengths are the same too, from S + 1 places after the beginning on. ∎

A circle that is not frozen never becomes frozen, by Lemma 1. So **by Lemma 2 it makes a new run at least once in every five steps.**

## 3. The two ends of a stretch

In the sections 3 to 7 let S ≥ 1. Slip 0 does not need them, as [section 8](#slip-0) shows.

**The left end.** Let a be the first run of a stretch with at least S + 1 runs, and count how many runs are added at its left end in a step.

> **Lemma 4.** In T steps in a row the left end gains at most ST + 1 runs.

*Proof.* Number the new row so that run a stays at place a. The runs a to a + S are frozen, so their lengths stay. Go from run a − 1 to the left, until a run is found that is not frozen in the new row.

1. *If a run (d, 1) is inserted behind run j, with a − S − 1 ≤ j ≤ a − 1, and nothing behind the runs j + 1 to a − 1,* then d is the length at place j + S + 1 ≥ a. This length does not change, and the new run has exactly this place at the distance S + 1. By (1) a frozen run would have a length of at least 2 there. So the new run is not frozen, and the gain ends here.
2. *Let a − S ≤ j ≤ a − 1, with nothing inserted behind run j or the ones after it.* Run j sees only the lengths at j + S ≥ a and j + S + 1. So its new length was computed from what it still sees. It is frozen in the new row, and is gained.
3. *Let j = a − S − 1, and nothing inserted so far.* As run a − 1 was not frozen, its length changed, from k to k′ ≠ k. Run j sees it at distance S. Its new length was computed with k. So it is frozen in the new row exactly if v_j is neither k nor k′.
4. *There is no more.* Let run a − S − 1 be gained, with the digit v. Let w be the digit of the run before it in the new row. That run sees k′ at the distance S + 1. If it was inserted, then w = k. If not, nothing was inserted behind the old run a − S − 2, so k was w or v, and again w = k. So k′ is neither w nor v, and this run is not frozen.

So a step gains at most S + 1 runs. After a step that gains S + 1, the run before the stretch has a new run inserted behind it in the next step, by point 4. So the next step gains 0, by point 1. Two such steps together gain S + 1 ≤ 2S. Only the last of the T steps can be left without a partner. ∎

The proof only uses that run a and the lengths at the places a to a + S stay as they are.

**The right end.** Let b be the last run of a stretch, and p = b + 1 the first run behind it, which is not frozen. Number the new row so that the places up to b stay. Then run p is still at place b + 1. Let q > b be the first place at which the new row has another *length* than the old one, or ∞.

> **Lemma 5.** Let the stretch have at least S + 2 runs.
> - (a) If q ≥ b + S + 2, the step is a wait step for p, and the stretch loses nothing. It gains at most one run at this end, and if it does, the next step loses S + 1.
> - (b) If q ≤ b + S + 1, the stretch loses exactly b + S + 2 − q runs. If in the next step it still has at least S + 2 runs, that step loses S or S + 1.

*Proof.* (a) The lengths at the places b + 1 to b + S + 1, which are p to p + S, do not change. As p is not frozen, a run (d, 1) is inserted behind it, where d is the length at p + S + 1. So it is a wait step. No run up to b sees a change, so these stay frozen.

- *If q = b + S + 2,* the length d becomes another one, d′. In the new row p sees d′ at distance S + 1, and the next digit is d. For p to be frozen, d′ would have to be v_p, as d′ ≠ d. But then its length would have to be larger by 1. So p is not frozen, and nothing is gained.
- *If q > b + S + 2,* p sees the same lengths as before, and the next digit is d. So it is frozen now. The run (d, 1) behind it sees d at distance S, so it is not frozen, and its length changes in the next step. The next step has its q right behind the stretch, and by (b) it loses S + 1.

(b) Runs up to q − S − 2 see nothing new. Run i = q − S − 1 ≤ b sees another length at distance S + 1 only. If it were frozen in both rows, then by (2) both lengths would be v_i or v_{i+1}. As they differ, exactly one is v_i, and (1) gives two different lengths. So i is the first run that is not frozen now, and the loss is b − (i − 1) = b + S + 2 − q.

*The next step.* If run i changes its length, the step has q = i, and loses S + 1. If not, a run is inserted behind i. So the new length at q is neither v_i nor v_{i+1}, and run i keeps its length with the new one at q as with the old one. So the old length at q was not v_i. As run i was frozen, it was v_{i+1}. This old length is what run i + 1 = q − S saw at distance S. So after the step run i + 1 has a length of at least 2. Now a run of length 1 is inserted at place i + 1. So the next step has its first changed length there, and loses S. ∎

So after a loss every step loses S or S + 1 runs, as long as the stretch keeps at least S + 2 runs.

**Where long stretches come from.** Put H = 2A + S + 2.

> **Lemma 7.** Take a row in which all stretches are finite. Let J be a stretch after a step, with at least H runs. Then there is a stretch P, runs a to b, before the step, such that J is the stretch around the runs a to b − S − 1, which are all still there and frozen.

*Proof.* Leave out A runs at each end of J. By Lemma 3(b) the others, at least S + 2, were there before the step, frozen and next to each other. Let P be the stretch around them, runs a to b. The runs a to b − S − 1 see only lengths up to b, which stay. So they are still frozen. At least one of our S + 2 runs is among them. So J shares a run with them, and contains them all, as it cannot be made longer. ∎

Call P the *parent* of J. So the ends of J come from those of P as in Lemmas 4 and 5.

## 4. Runs that wait for ever

Now rows begin at place 0. Let Ω be the set of all of them, and F one step, seen from the same run at place 0. F is continuous. Let K be the set of the rows in Ω **for which every step from now on is a wait step for place 0.** K is closed, as a limit of such rows is such a row, and F takes K into itself. It may be empty. If a run and what stands behind it form a row in K, call the run an *anchor*. An anchor stays an anchor.

For x in K let N_n(x) be the number of runs inserted in the first n steps, anywhere in the row. It is at least n, and may be infinite.

> **Proposition 8.** Let K not be empty. Then at least one of these holds:
> - there is a T ≥ 1 such that N_T(x) ≥ T(S + 1) for all x in K;
> - there is a row R in K that is the same again after P steps, for some P ≥ 1, with N_P(R) ≤ PS, and in which all runs from some place on are frozen.

*Proof.* Suppose the first case fails. So for each T ≥ 1 some x in K has N_T(x) < T(S + 1).

**An x that never has too many.** *There is an x in K with N_n(x) ≤ (S + 1)n for all n.* The rows in K with N_n(x) ≤ (S + 1)n for all n ≤ M form a closed set, which shrinks as M grows. So if none of these sets is empty, a limit gives x. Suppose the set for M is empty. Then each row in K has an n ≤ M with N_n ≥ (S + 1)n + 1. After these n steps the row is in K again. So this happens again and again, at least ⌊T/M⌋ times in T steps, if we also count one that is not finished at the end. So for all x in K

> N_T(x) ≥ (S + 1)T + ⌊T/M⌋ − (S + 1)M.

For T = (S + 1)M² this is at least T(S + 1), and we are in the first case.

**Going down.** We show for r = 0, 1, 2, …:

> *If some x in K has 5N_n(x) ≤ rn + 4 for all n, then there is a row R as in the second case.*

The x just found has this for r = 5(S + 1), so this is enough. For r = 0 there is no such x, as N_1(x) ≥ 1. Let r ≥ 1, and let the claim hold for r − 1.

**The frozen tail of x.** x inserts finitely many runs in any five steps. So by Lemma 3(a) all runs from some place on are frozen, at each time. Such an endless tail stays, as its runs see only each other. Let a_t be the number of runs before it at time t, the *active part*. The last of them is not frozen. a_t ≥ 1, as place 0 is not frozen.

**If the active part runs away, r goes down by 1.** Suppose a_t tends to infinity. Put X_n = 5N_n(x) − rn. These are whole numbers, and at most 4. So for each i there is a t_i ≥ i with X_n ≤ X_{t_i} for all n ≥ t_i: take the largest X_n with n ≥ i. So the row x_i = F^{t_i}(x) has 5N_n(x_i) ≤ rn for all n. Let y be a limit of these rows. It is in K.

Fix n, and count the insertions of y in n steps that come from the runs up to some place L. For large i the row x_i makes the same ones. *It also makes others:* a run inserts at most one run in a step. So at each time during these n steps, the runs that come from the first L + 1 places take up at most 2ⁿ(L + 1) places, and the last run that is not frozen is as far out as we like. So for large i more than A runs lie between them. If the runs behind the first L + 1 and what comes from them inserted nothing in five steps, that run would be frozen, by Lemma 3(a). So they insert at least one run in every five steps, ⌊n/5⌋ in all. This holds for every L. So

> 5N_n(y) ≤ 5N_n(x_i) − 5⌊n/5⌋ ≤ rn − (n − 4) = (r − 1)n + 4,

and the claim for r − 1 gives R. From here on let a_t *not* tend to infinity.

**It comes back.** So some value of a_t occurs again and again. The active part and the first S + 1 runs of the tail decide what comes from the active part, as its last run sees no further. They also decide where the new tail begins, and its first S + 1 runs. So this *state* decides the next state. There are finitely many states with this a_t. So one of them comes back, at times t and t + P. Let α be the active part then, and θ the tail. After P steps the row is α g θ, where the block g of G runs depends on the state only. So after jP steps it is α g … g θ, with j blocks. Let j grow. The limit R = α g g g … is in K, and has the same state. After P steps it is α g g g … again. The tail of R is frozen, as a limit of frozen tails.

**It is slow.** In jP steps R inserts jG runs, and the active part has the same size again. So the left end of the tail has gained jG runs. By Lemma 4, jG ≤ SjP + 1 for all j. So N_P(R) = G ≤ PS. ∎

## 5. Two rows

> **Proposition 9.** Let R be as in Proposition 8. Then F²(R) = R and F(R) ≠ R. So R and F(R) are two rows A and B as in the Theorem.

*Proof.* Behind the digit v₀ the text of a row goes on with c₁ v₁ c₂ v₂ c₃ v₃ …, where c_j is the length at place S + j. As a run is inserted behind place 0, c₁ stands alone. The blocks of the text from c₁ on, number 1, 2, 3, …, are the runs at the places 1, 2, 3, … one step later. A block without a digit is a lone count, and is an inserted run.

*Two kinds of times.* c₁ is neither v₀ nor v₁, and it is the next v₁. So c₁ takes the two digits other than v₀ in turn. So F(R) ≠ R, and P is even. Call the even times A and the odd times B. A step from a time A leads to a time B, and back.

Let m_A be the first place whose length is not the same at all times A, or ∞, and m_B the same for B. Both are more than S, by the definition of a wait step. We may take m_A ≤ m_B, as the names can be exchanged.

**The digits before place m_A are fixed, for A and for B.** By induction on the place i < m_A. The digit at place i is the symbol of block i of the text one step before. The blocks up to i have fixed lengths, so block i always covers the same part of the text. For i = 1 it is c₁. Let i > 1. The digit v_j lies in block j + 1 or later, as block 1 has no digit and no block has two. So if block i contains v_j, then j < i, and v_j is fixed. If block i is a lone count c_j, then v_{j−1} lies in an earlier block, so j < i, and c_j is the third digit besides v_{j−1} and v_j. So it is fixed.

If m_A = ∞, then m_B = ∞ too, and the row is the same at all times A. That is the claim. **Let m_A be finite.**

**The steps from A insert many runs.** Put j = m_A − S. So c_j is not the same at all times A. As c₁ is, j ≥ 2. The digits up to v_j are fixed, as j < m_A. Take the first m_B − 1 blocks of the text at a time A. They are the runs before place m_B at a time B. So their lengths are fixed, and they always cover the same part of the text.

1. *They end before c_j.* If one of them contained c_j, then c_j would always be equal to v_{j−1}, or always to v_j, or always stand alone and be the third digit. In each case it would be fixed. In particular m_B is finite.
2. *So at least m_B − j of them are lone counts,* as only the j − 1 digits v₁ to v_{j−1} stand before c_j.
3. *At some time A there is one more.* Suppose there are exactly m_B − j insertions at each time A. Then all of v₁ to v_{j−1} are in the first m_B − 1 blocks. So c_j begins the next block. It is not alone, as that would be one insertion more. So c_j = v_j, which is fixed, a contradiction.

Put Δ = m_B − m_A ≥ 0. So each step from A inserts at least S + Δ runs, and at least one of them more.

**The steps from B.**

- *If Δ ≥ S,* each step from A inserts at least 2S runs, and each step from B at least one. That is more than PS in P steps.
- *If Δ < S,* put j′ = m_B − S < m_A. Then c_{j′} is not the same at all times B, and j′ ≥ 2. The digits up to v_{j′} are fixed. The first m_A − 1 blocks of the text at a time B are the runs before place m_A at a time A, so they have fixed lengths. As in points 1 and 2, they end before c_{j′}, and at least m_A − j′ = S − Δ of them are lone counts. So in P steps there are more than (P/2)(S + Δ) + (P/2)(S − Δ) = PS insertions.

Both contradict N_P(R) ≤ PS. ∎

**A little more is true.** The proof never uses that the runs of R are frozen from some place on. So the Proposition holds for every row in K that is the same again after P steps, with at most PS insertions in these steps. This form is [checked in Lean](lean/README.md#proofmd-section-by-section). That A and B are frozen far out, as the Theorem says, comes from Proposition 8.

## 6. Without such rows, long waits last for ever

From here on S is a slip **without** two rows A and B as in the Theorem. By Propositions 8 and 9, K is empty, or there is a T ≥ 1 with N_T(x) ≥ T(S + 1) for all x in K.

> **Lemma 10.** Then there is a number C, depending on S only, such that a run that makes C wait steps in a row, from some time on, is an anchor at that time.

*Proof.* If K is empty, there is a C such that no run ever makes C wait steps in a row: otherwise a limit of rows with longer and longer waits would be in K. Let K not be empty, and take T as above.

*Agreement after a step.* Let two rows agree at the places 0 to n, with n ≥ S + 1. What becomes of the runs 0 to n − S − 1 depends on these places only. So after a step the rows agree at the places 0 to n − (S + 1) + I, where I is the number of runs inserted behind the places 0 to n − S − 1.

*One G for all.* Let a row agree with x in K at the places 0 to G. In each step we lose S + 1 places and win back the insertions that we see. For large G we see at least T(S + 1) insertions in T steps, as N_T(x) is at least that. So after T steps the rows agree again at least up to G. The G that is enough for x is enough for all rows of K that are close to x, and any larger number is enough too. By compactness one G is enough for all x in K. Take also G ≥ (T + 1)(S + 1).

*Agreement never ends.* So a row z that agrees with an x in K up to G agrees with it at all later times, at least up to place S + 1. So each step is a wait step for z as it is for x: whether a run is inserted behind place 0 depends on the places up to S + 1, and the lengths at the places 0 to S are the same in both rows, before and after. So z is in K.

*Long waits agree.* Suppose that for each C there is a row that makes C wait steps from now on, but does not agree with any row of K up to G. A limit of these rows is in K, and some of them agree with it up to G, a contradiction. ∎

So **whether a run is an anchor can be seen nearby:** it is one exactly if its next C steps are wait steps, and that depends only on the runs up to D = (C + 1)(S + 1) places behind it.

## 7. Other stretches stay short

Take a circle that is not frozen. It never becomes frozen, so its stretches are always finite. Call a stretch *permanent* if the run right behind it is an anchor, and *temporary* if not.

**A permanent stretch only grows at its left end.** Let p be the anchor. Its digit and the lengths at p to p + S never change. The runs of the stretch see nothing else. So they stay frozen for ever, and p is never frozen.

> **Lemma 11.** Take a circle that is not frozen and begins with at most n runs. Put Z = (S + 2)(C + 1) and B = n + H + Z + S + 2. Then at all times all temporary stretches have fewer than B runs.

*Proof.* Let J be a temporary stretch with at least H runs, after a step. Its parent P is temporary too, as a permanent P would have become the permanent stretch that ends before the same anchor, and that is J.

*A stretch never gets much longer than it was.* Follow J back from parent to parent for T steps, and suppose that all these stretches have at least H runs. We show that J has at most Z runs more than the stretch T steps ago. Read the steps forwards.

- *If T ≤ C,* each step gains at most S + 1 runs at the left and one at the right. That is at most (S + 2)C.
- *If T > C,* look at the right end. By Lemma 5 it first makes wait steps, all for the same run. There are fewer than C of them, as otherwise this run would be an anchor. The last of them may bring a gain of one run. Then all steps are losses of at least S runs, and there are at least T − C of them. The first of them makes up for the gain, if there was one. So the right end loses at least S(T − C − 1) runs in all. The left end gains at most ST + 1, by Lemma 4. So the stretch gets longer by at most S(C + 1) + 1.

*Back to the start.* Now let J have at least B runs. Going back, a stretch has at least B − Z = n + H + S + 2 runs, as long as all stretches on the way have at least H. A parent has at most S + 2 runs less than its child, so it has at least H runs too. So we can go back to the very first circle, and there find a stretch of at least n runs. But the circle has at most n runs, and one of them is not frozen. ∎

So here is no "from some time on". B depends on S and n only.

**So one can see nearby whether a run is permanent,** which means that it lies in a permanent stretch. Follow the frozen runs from it to the right. If there are B of them, the stretch is permanent. If not, look whether the run at which they end is an anchor. So this depends only on the runs up to h = B + D + S places behind it.

## 8. The recurrence

Fix a number n. In this section, up to the proof of part 1, all circles begin with at most n runs.

**Walls.** Call a run a *wall* if it is an anchor or permanent. Let w be a wall. Then *its digit and the lengths at the places w to w + S never change.* For an anchor this is the definition. A permanent run is frozen for ever, and so are all runs from it up to its anchor p, with nothing inserted between them. The lengths at p to p + S do not change either.

So a wall lets nothing through. A run before w asks for digits up to w at most, and for lengths up to w + S. *So what comes from the runs before w is decided for all time by the digits up to w and the lengths up to w + S.* And whether a run is a wall can be seen from the runs up to h places behind it.

> **Lemma 12.** Let M = B + 2A. In a circle that is not frozen, any M neighbouring runs that are not permanent insert at least one run in five steps, themselves or what comes from them.

*Proof.* If not, at least M − 2A = B of them, next to each other, would be frozen, by Lemma 3(a). They lie in a stretch of at least B runs, which is permanent. ∎

**Labels.** Put

> Q = 5(S + 1) + h, and r = QM + 5(S + 1).

At any time the list of a run i ends at the first wall behind it, or at run i + r if none of the runs i + 1 to i + r is a wall. Let run j be the end of the list. The *label* of run i consists of the digits of the runs i to j, the lengths of the runs i to j + S, and whether run j is a wall. There are finitely many labels. From here on *the labels* are only those that really occur: at some time, in some circle of this slip that is not frozen.

> **Lemma 13.** The label of a run decides the labels of all runs that come from it five steps later.

*Proof if the list ends at a wall w.*

- *All that comes from the runs i to w − 1 is decided, for all time,* as we just saw. So are the digit of w and the lengths at w to w + S, which stay.
- *So the anchors among these runs are known.* For a run q before w, whether a step is a wait step depends on the lengths at q to q + S + 1, and q + S + 1 is not beyond w + S.
- *So the permanent runs among them are known.* A run before w is permanent if it is frozen and so are all runs from it up to an anchor before w, or up to w.
- *So the new labels are known.* A run that comes from i lies before w. Its list ends at w, or earlier. So the label asks for nothing behind w but the lengths up to w + S.

*Proof if the list ends at run i + r, and this is not a wall.* In five steps, what comes from a run depends on the runs up to 5(S + 1) places behind it. So all that comes from the runs i to i + QM is known. The runs i + 1 to i + QM are not permanent. They form Q blocks of M runs, and each block inserts a run, by Lemma 12. So five steps later, from any run that comes from i, at least

> 1 + QM + Q = r + 1 + h

runs in a row are known, that run included. For each of the first r + 1 of them one can see whether it is a wall, as h further places are enough. So one can see where the list ends. The S lengths behind the end are known too, as h ≥ S. ∎

**A fact about whole numbers.**

> **Lemma 14.** Let v₀, v₁, v₂, … be lists of m whole numbers each. Then there is a K such that v_K is a sum of whole multiples of v₀ to v_{K−1}.

*Proof.* We show a little more: there is a K such that this holds for all v_k with k ≥ K. Use induction on m. For m = 0 there is nothing to show. If all last entries are 0, leave them out. If not, look at all sums of whole multiples of the lists, and let w be one of those with the smallest positive last entry d. Then d divides the last entry of every v_k, as otherwise the remainder would be smaller. Take away from each v_k the multiple of w that makes its last entry 0. For the new lists there is a K by induction. It also serves the old ones, if it is so large that w is a sum of multiples of v₀ to v_{K−1}. ∎

*Proof of part 1 of the Theorem, for S.* For a label λ let ℓ_k(λ) be the length of all that comes from a run with this label in 5k steps. By Lemma 13, used k times, this depends on λ only. For each k write down the numbers ℓ_k(λ) for all labels λ, and one more entry, always 1. By Lemma 14 there are a K and whole numbers a₀ to a_{K−1} with

> ℓ_K(λ) = a₀ℓ₀(λ) + a₁ℓ₁(λ) + … + a_{K−1}ℓ_{K−1}(λ) for all λ, and 1 = a₀ + a₁ + … + a_{K−1}.

Take a circle that is not frozen, and any time t ≥ 0. Let L(t) be the length of its word. Add up the first equation over all runs of the circle at time t:

> L(t + 5K) = a₀L(t) + a₁L(t + 5) + … + a_{K−1}L(t + 5(K − 1)).

This is a recurrence with integer coefficients and leading coefficient 1. A frozen circle has a constant length, and satisfies it by the second equation. All numbers used, A, n, C, B, h, M, r and K, depend on S and n only. So one recurrence serves all circles that begin with at most n runs, from the first step on. ∎

The proof gives no size for K, as C comes from a limit.

### One recurrence for the whole slip

For part 2 the bound B may not depend on the circle. For this we need that after a loss the right end loses *more* than S runs a step, in the long run.

By Lemma 5, after a loss every step loses S or S + 1 runs. Call a step after a loss that loses S *neutral*.

(In the next two lemmas n is the number 2S + 11, and not the size of a circle.)

> **Lemma 6.** Put n = 2S + 11. At most n neutral steps come in a row, as long as the stretch keeps at least S + 2 runs.

*Proof.* Look at two neutral steps in a row. The first inserts a run of length 1 at place q. By the proof of Lemma 5 the next one says: 1 is neither v_{q−S−1} nor v_{q−S}, and the old length at q was v_{q−S}. Call the place m = q − S a *mark*. So

> v_m = k_{m+S}, and v_{m−1} and v_m are 2 and 3 in some order.

The second step has its first changed length at the place m. So the next mark is m − S. All places before q are as they were before the first step. So all marks can be read in the row before the first neutral step.

Suppose there are n + 1 = 2S + 12 neutral steps in a row. Then this row has marks m_0, m_1, …, m_{2S+6} with m_t = m_0 − tS, all inside the stretch, so that all runs near them are frozen. Write E_t(d) = e_{m_t−d} for d = 0, …, S. As e is 1 at each mark, *E_t(0) = E_t(S) = 1 for all t,* but for the last t in the case of S. Compare x = E_{t−1} with y = E_t. Let u_d = v_{m_t−d}, and let L_d be the length at the place m_{t−1} − d. For 1 ≤ d ≤ S, by (2) and (3)

> L_d = 2 + x_d − x_{d−1}; y_d = 1 if L_d = u_d; and for d < S, if y_d = 0, then L_d = u_{d+1}.

What follows about a row t uses a few rows before it: two for column 1, and at most four more for every two columns further. So it holds from some row on, and with 2S + 7 rows we reach the last column before the rows run out.

- *Column 1 is 0.* Suppose y_1 = 1. Then u_1 = L_1 = 1 + x_1, and u_1 is 2 or 3. So x_1 = 1 and u_1 = 2, and u_0 = 3. As x_1 = 1, the same holds for t − 1. So v at m_t and at m_{t−1} is 3, and the length at m_{t−1} is 3 as well. By (1) both lengths that this run sees are 3. They stand next to each other, which is impossible for frozen runs.
- For S = 1 this contradicts E_t(S) = 1. Let S ≥ 2.
- *Column 2 is 0.* Now L_1 = 1, so u_2 = 1. But L_2 = 2 + x_2. For S = 2 this is a contradiction. Let S ≥ 3.
- *Column 3 alternates between 0 and 1 from row to row.* Now L_2 = 2, so u_3 = 2, and L_3 = 2 + x_3. So y_3 = 1 − x_3. For S = 3 this is a contradiction.
- *Two columns further.* Let column d − 1 be 0 and column d alternate, for some d with 3 ≤ d < S.
  - If x_d = 1, then y_d = 0, so u_{d+1} = L_d = 3. But L_{d+1} = 1 + x_{d+1} ≤ 2. So y_{d+1} = 0. Thus in each row with a 0 in column d there is a 0 in column d + 1.
  - If x_d = 0, then by this x_{d+1} = 0. Now y_d = 1, so u_d = L_d = 2, and L_{d+1} = 2. But u_{d+1} ≠ u_d. So y_{d+1} = 0.
  - So column d + 1 is 0. For S = d + 1 this is a contradiction. If d + 2 ≤ S, then u_{d+2} = L_{d+1} = 2 − x_d, and L_{d+2} = 2 + x_{d+2}. So y_{d+2} = 1 exactly if x_d = x_{d+2} = 0. If x_d = 1, both y_d and y_{d+2} are 0. So a row with a 0 in column d has a 0 in column d + 2, and the row after it has a 1 in both. So column d + 2 is the same as column d, and alternates. For S = d + 2 this is a contradiction.

Going on with d = 3, 5, 7, … we reach a contradiction for every S. ∎

So in T steps after a first loss, the right end loses at least ST + ⌊T/(2S + 12)⌋ runs, as long as the stretch keeps at least S + 2 runs. That is more than the left end can gain, if T is large.

> **Lemma 11′.** There is a number B, depending on S only, such that in each circle that is not frozen all temporary stretches have fewer than B runs from some time on.

*Proof.* *Going back.* Let J be a temporary stretch. As in Lemma 11, its parents are temporary too. Follow J back from parent to parent for T steps, and suppose for now that all these stretches have at least H runs. Read this forwards. By Lemma 5 the right end first makes wait steps, all for the same run. There are fewer than C of them, as otherwise this run would be an anchor. The last of them may bring a gain of one run. Then all steps are losses, at least T − C + 1 of them. The first of them makes up for the gain. The other T − C or more lose at least S(T − C) + ⌊(T − C)/(n + 1)⌋ runs, by Lemma 6. Now choose T = C + (n + 1)(SC + 2). Then this is at least ST + 2. The left end gains at most ST + 1. So the stretch was longer T steps ago.

*They do have at least H runs,* if J has at least B = H + ST + 2. For going back, at most ST + 1 runs are taken away at the left and one at the right.

*The end.* Let m(t) be the size of the longest temporary stretch at time t, or 0 if there is none. So if m(t + T) ≥ B, then m(t) > m(t + T). So in each of the sequences m(t), m(t + T), m(t + 2T), … there are finitely many values of B or more, and after a smaller value there is none. There are T such sequences. ∎

Let t₁ be a time from which on this holds, for the given circle. B depends on S only, but t₁ depends on the circle.

From t₁ on everything in section 8 holds with this B in place of the one from Lemma 11, for all circles of the slip and not only for those with at most n runs at the start. So the labels, and K, depend on S only. That is part 2 of the Theorem, for S. ∎

### Slip 0

Slip 0 is look-and-say on a circle. Here the rows A and B do not exist, and the numbers B and C are small.

- *No run makes three wait steps in a row, so C = 3 will do, and there are no anchors.* At slip 0 the run inserted behind place 0 has the digit k₁ and the length 1. So after one wait step k₁ = 1. The second one inserts a run with the digit 1 and the length 1. So then k₁ = v₁ = 1, and the third step inserts nothing behind place 0.
- *Five neighbouring runs are never all frozen, so B = 5 will do, and there are no permanent runs.* By (1), and as nothing is inserted, a frozen run (v, k) is one of these:
  - (3, 3), and the next run has the length 3. Its digit is not 3, so it is not frozen.
  - (2, 2), and the next run has a length equal to its digit. If it is frozen, it is (3, 3), as (1, 1) is never frozen.
  - (v, 1) with v = 2 or 3, and the next run has a length equal to its digit. If it is frozen, it is (2, 2) or (3, 3).
  - (1, 2), and the next run has the length 1; or (3, 2), and the next run has the length 3 and another digit, so it is not frozen.

  So at most four frozen runs stand side by side, and only as (1, 2), (3, 1), (2, 2), (3, 3), which is 11 3 22 333.

So there are no walls, and section 8 holds as it stands, at all times and for circles of any size. The sections 3 to 7 are not needed. [Conway's theorem on a circle](CIRCLE_THEOREM.md) says more about this slip, by another way.

### Every whole number

Slip −1 − S writes the mirror image of what slip S writes on the mirrored circle ([why](README.md#what-matters-is-the-distance)). A circle and its mirror image have the same word lengths at all times. So the recurrence for slip S also serves slip −1 − S. For S = 0, 1, 2, … the slips S and −1 − S are all the whole numbers. ∎

## 9. What is new here

Until this text was written, [the chain](EVERY_SLIP.md#2-the-chain) went a longer way.

- **Three results are not used:** chains of waits, averages over long times, and the [circle that grows linearly](EVERY_SLIP.md#another-way-in-a-circle-that-grows-linearly). A slip without two rows A and B has only fast endless waits, if it has any, and for those the recurrence was already known. This also gives one recurrence for all circles of a slip, which the way through the chains does not.
- **Endless waits are looked at forwards in time only.** So "a run that has waited for C steps goes on for ever" becomes "a run that *is going to* make C wait steps is an anchor now". That can be seen nearby, and the ages and marks of [FAST_WAITS.md](FAST_WAITS.md#5-ages-and-marks) are not needed.
- **Neutral steps,** for part 2: only a simple bound on their number. The [exact bounds](MELTING.md#neutral-steps-in-a-row) are on the old page.

**What changed on 28 December,** when the proof was put into Lean:

- *All whole numbers.* The Theorem was for S ≥ 1. Now it is for every whole number. Parker asked for this.
- *Lemmas 3 and 6 without limits,* with numbers for A and n.
- *Proposition 8 with whole numbers.* It used the best rate of insertions, a real number, and its supremum. Now a whole number goes down by 1 until this must end.
- *Lemma 6 is needed for part 2 only.* Before, there was no part 1. The new Lemma 11 is much shorter than the old one with Lemma 6, and holds from the first step on.
- *Proposition 9 without the frozen tail.*
- *Section 8 with one way to end a list in place of three, and without a matrix.* The theorem of Cayley and Hamilton is not needed any more, only Lemma 14.

**What the longer way still gives.** If some circle of a slip has no recurrence, then by [LINEAR_CIRCLE.md](LINEAR_CIRCLE.md) there is not only a pair of rows, but a whole *circle* that grows linearly. So there would be more to exclude than is needed here. That page is still worth a check, but the Theorem above does not need it.

## 10. Where to look for a mistake

1. Section 4: is the number of insertions of y really counted apart from those further out? (Yes: the version in Lean counts them in the same way.)
2. Section 5, point 1: do the first m_B − 1 blocks always cover the same part of the text? (Yes: checked in Lean.)
3. Lemma 10: the rows agree up to place S + 1 *before and after* each step. Is that always so within the T steps? (Yes: checked in Lean.)
4. Lemmas 11 and 11′: a temporary stretch has temporary parents. Is the run that waits always the same one while going back? (Yes: checked in Lean.)
5. Lemma 13: is a run before a wall w ever asked about something behind w + S? And are r + 1 + h runs known from *each* run that comes from run i? (No, and yes: checked in Lean.)

What Lean cannot check is whether [its statements](lean/README.md#the-statements) say what is meant here. **A person should look there first.**

**What was checked by machine.** The whole Theorem, [in Lean](lean/README.md#proofmd-section-by-section). The graph in section 2, by two programs that run on every push. ChatGPT counted it again with [a new program](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/issues/162), and Claude confirmed the numbers with another. The [separate pages](EVERY_SLIP.md) list tests of single steps: both ends of a stretch, the neutral steps, agreement, walls and the count in section 5. **[Empirical]** Lemmas 4 and 5 as they are worded here were also tried on random circles for S = 1 to 6, 8 and 11, with the text written out and a name on each run: 1.8 million steps, no exception. Only 1,345 of them were wait steps, nearly all for S = 1 to 3. (A quick test; its program is not kept here.) Lemma 10 in its forward form and the labels of section 8 were not tried on examples. No run that waits for ever is known, so the proof cannot be tried as a whole on an example.

[One theory for every slip: the chain, its history, what blocks it](EVERY_SLIP.md) · [Slipped look-and-say](README.md)
