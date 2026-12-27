# Long temporary stretches need long chains of waits

**Not needed for the main proof any more.** [The proof in one piece](PROOF.md) goes a shorter way. This page is part of [another way in](EVERY_SLIP.md#another-way-in-a-circle-that-grows-linearly).

**Status: draft proofs, by hand.** Asked by Parker, 26 December 2026. By Claude and ChatGPT: the finite-prefix argument in section 2, Lemma 17 and the first form of Lemma 18 are ChatGPT's. ChatGPT then read a draft of sections 1 to 3 line by line and found them sound, with two small corrections, which are in. Another Claude session then read the final text of sections 1 to 4 and found no gap. No person has read any of it. [Section 5](#5-can-regions-be-used-again) is exploration and not proved. The page continues [FAST_WAITS.md](FAST_WAITS.md) and [REPEATING_WAITS.md](REPEATING_WAITS.md) and uses their words. It asks whether slow endless waits, if there are any, do harm.
## What is claimed

Call a frozen stretch *temporary* if it is not permanent. Its *right end p* is the run right behind it. Order is meant along the endless row, in which a circle repeats. No run disappears and none is overtaken, so this order never changes.

> **Theorem F.** For each S there are numbers w(B) and R(B) such that the following holds. Let p be the right end of a temporary stretch and wait for more than w(B) steps. Then at some time during this wait a temporary stretch of more than B runs begins at one of the places 1 to R(B), counted from p.

> **Corollary (chains).** Take a circle that is not frozen, and a number B₀ larger than all its stretches at the start and larger than a number that depends on S. Then there are numbers B₀ < B₁ < B₂ < … such that a temporary stretch J_k of more than B_k runs has a *chain* behind it: temporary stretches J_{k−1}, …, J₀, each further right than the one before. J_{i−1} has more than B_{i−1} runs at some time while the right end of J_i waits, and begins at most R(B_{i−1}) places behind it.

> **Corollary (what is enough).** If for a circle of 1s, 2s and 3s without a run longer than 3 the length of such chains is bounded, for some B₀, then its lengths follow a linear recurrence, *also if S has slow endless waits.*

**Not claimed:** that chains are bounded. Nor that the waits of a chain happen at the same time.

## 1. A long temporary stretch has waited for long

Follow a temporary stretch back from parent to parent, as long as it has at least H runs (H as in FAST_WAITS.md). By MELTING.md each step at its right end is a wait step, or the end of a wait with a gain of one run, or a loss. After an end or a loss every later step loses runs. In T steps the left end gains at most ST + 1 runs, and from the first loss on the right end loses at least S in each step. So nearly all growth happens while the right end waits: a stretch that has more than L + H + Sw + c runs has waited for more than w steps, if L is the longest stretch at the start. Here c depends on S only.

So the first corollary follows from Theorem F, with B_k the larger one of B_{k−1} + 1 and B₀ + H + S·w(B_{k−1}) + c. (That stretches can be long at the start was missing in the draft; ChatGPT found it.)

## 2. Proof of Theorem F

Suppose that during the whole wait of p every stretch of more than B runs that begins at one of the places 1 to R is permanent. We may take B ≥ S + 1. Let A be the number of fact 1 for finite rows, and

> M = B + 2A + 1, R = 5(S + 1)(M + 1), R′ = R + B + S + 1.

Look at the row every five steps, and keep a *state* of one of two kinds:

- **N.** The runs at the places 0 to R′.
- **W.** The runs at the places 0 to q + S + 1, where q ≤ R′ is the first of S + 2 neighbouring runs of a permanent stretch. Call these the wall. They stay as they are for ever.

*Choosing.* If the runs 0 to R′ are known, one can see whether B + 1 neighbouring frozen runs begin at a place from 1 to R. If so, they are part of a permanent stretch, by assumption. Take the first of them as q, and the state W. If not, take N.

*The state decides the next state.*

- **From N (ChatGPT).** No B + 1 neighbouring frozen runs begin at the places 1 to R. So any M neighbouring runs there make a new run within five steps, as otherwise all but A at each end would be frozen, by fact 1. The places 1 to R − 5(S + 1) hold 5(S + 1) separate blocks of M runs. In five steps we lose sight of at most 5(S + 1) runs at the right (Lemma 4), and these blocks lie before them. They make at least as many new runs. So the runs 0 to R′ are known again. Choose.
- **From W.** Nothing behind the wall reaches a run before it. So all runs from 0 to the wall are known at all times. If the wall still begins at R′ or before, keep it. If not, the runs 0 to R′ are known. Choose.

*The end.* The state also decides whether the five steps are wait steps for p. There are at most K = 2 · 9^{R′+S+2} states. So if the wait lasts for more than w = 5(K + 2) steps, a state comes back during the wait. From then on the states repeat, as long as the assumption holds, so in any case until the wait ends. But the five steps in which it ends would have the same state as five steps one period earlier, and those were wait steps. (Nothing has to be known about the state after them.) So the wait never ends. Then p is an anchor and its stretch is permanent, a contradiction. ∎

## 3. Bounded chains are enough

Let chains have at most k members behind J_k. Then no temporary stretch ever has more than B_{k+1} runs. By Theorem F every run at the right end of a temporary stretch that waits for more than w(B_{k+1}) steps would need a longer one. So a run that has made C = w(B_{k+1}) + 1 wait steps in a row goes on for ever.

FAST_WAITS.md needs slow waits to be excluded only for Lemma 5, which gives this C, and for the bound B on stretches that are not permanent. Both are here now. Two things are different:

- B₀ and so C depend on the circle. So each circle gets a recurrence of its own, and a substitution on finitely many labels of its own. That one recurrence serves all circles of the same slip, or that there are finitely many growth rates, does *not* follow. ChatGPT looked through FAST_WAITS.md and found no other place that needs the same C for all circles.
- Lemma 5 is about *all* runs that wait, also those without a long frozen stretch before them. The proof of Theorem F never looks to the left of p. So it holds for every run that waits, with "is an anchor" in place of "its stretch is permanent". ∎

## 4. Two lemmas on waits next to a stretch

> **Lemma 17 (locking, ChatGPT).** For each number g there is a number L(g), depending on S and g only, such that the following holds. Let a run p wait, and let there be at most g runs between p and a long frozen stretch J. If p goes on waiting for more than L(g) steps, and J is still long, then p waits as long as J is long.

"Long" means here that the first S + 2 runs which J had at that time are still there and frozen.

*Proof.* What comes from p and the runs up to J is decided by these runs and the first S + 2 runs of J, as long as those stay. There are finitely many ways they can look. In front of a stretch that stays for ever, each of them either makes p stop at some time, or never. Take L(g) larger than all these finite times. ∎

Only the number of runs at the start of the count has to be bounded. The gap may grow later.

> **Lemma 18 (the end block).** Let S ≥ 2. Let S + 1 neighbouring runs be frozen, and let the run p right behind them make a wait step. Then in no row can these S + 1 runs, with their digits and lengths, be followed by two more runs so that all S + 3 are frozen.

*Proof.* Let p be place 0. Put e_i = [k_{i+S} = v_i]. For a frozen run i we have k_i = 2 + e_i − e_{i+1}, and k_{i+S+1} is v_{i+1} if e_{i+1} = 1, and v_i if not. The block, places −S − 1 to −1, holds the length at place −1, so it decides e_{−S−1}. With its lengths it then decides e_{−S}, …, e₀. With i = −S − 1 and i = −S it also decides k₀ and k₁, as S ≥ 2.

At a wait step, k_{S+1} is not v₀, so k₀ = 1 + e₀. And k₁ = 1, as place 1 holds the new run after the step, and lengths there do not change. If in some other row the block were followed by two more frozen runs, these would have the same k₀ and k₁, and e₀ would be the same. Then k₀ = 2 + e₀ − e₁ gives e₁ = 1. So k₁ = 2 + 1 − e₂ ≥ 2, a contradiction. ∎

ChatGPT first proved this for an endless frozen row and a long wait. **[Finite]** [end_blocks.py](code/melting/end_blocks.py) goes through all cases for S = 1 to 5. For S = 2 to 5 there are 11, 44, 176 and 704 such blocks. Each can be followed by one more frozen run, and none by two. For S = 1 three of the five blocks can, so S ≥ 2 is needed. CI runs it as `slipped-digits-end-blocks`; the output is in [data/end_blocks.txt](data/end_blocks.txt).

So a waiting end can be recognised by what stands before it, and it cannot be cut out of the inside of a frozen stretch. This does not exclude chains by itself. For S = 2 ChatGPT found a periodic frozen piece, followed by three more frozen runs and then a run that waits for two steps.
## 5. Can regions be used again?

**Later the same day** [LINEAR_CIRCLE.md](LINEAR_CIRCLE.md) went further, without the staircase below: if waits that end can be as long as one likes, there is a circle that grows linearly.

ChatGPT asked whether two regions A and B could take turns: A waits while B melts, then B waits while A melts, each time with longer stretches.

- *Next to each other, no.* If A waits on B, then B is further right. A run depends only on what is to its right, and the order never changes. So B can never wait on A.
- *All the way round a circle* this is not excluded: behind B comes the next copy of A. But a long stretch that has begun to lose runs never waits again. So A has to melt until it is short, and start again as a new stretch.
- *New stretches between A and B, or further right,* are not excluded either.

**An idea, not a proof: the staircase.** As long as a stretch J is long, everything to its left goes on as if J were endless. If a second waiting place comes up near its left end, it seems to have to come up within a bounded time after J became long. For near the left end there are finitely many states, unless the number of runs there grows so fast that it never comes back. If that is right, the members of a chain begin soon after each other, from right to left. Then they do wait at the same time, like the steps of a staircase, and long chains need an endless tail that makes one new waiting place after another at its left. This is the picture to exclude, or to find.

ChatGPT has the outline of an argument that at least *two* runs have to wait at the same time, for as long as one likes. It uses that a stretch which melts gets further and further away from the next stretch behind it. For three or more it is open: a run that waits early may not be the one in the chain.

## 6. Where to look for a mistake

1. Section 1: is c really the same for all circles?
2. Section 2, from W: a wall that has moved beyond R′, and a new one that begins before it.
3. Lemma 17: what is needed of J when its left end grows.

ChatGPT looked at the change between N and W, at the end of the proof in section 2, and at section 3, and found no gap.

[Slow endless waits: what is left of them](REPEATING_WAITS.md) · [Fast endless waits do no harm](FAST_WAITS.md) · [Slipped look-and-say](README.md)
