# The limit rule has no finite description

**Status: Theorem, draft proof.** The theorem and the proof are ChatGPT's, from [issue 74](https://github.com/ParkerGrootenhuis/sequence-dynamics-research/issues/74). Claude checked every step by hand, repeated the finite part and tested the growing patterns with a separate program, and found no gap. No person has reviewed it. A [first search](README.md#earlier-work) found no earlier work on this rule, and no priority is claimed.

## In plain words

Conway's constant is algebraic because his sequence is made of 92 pieces that only turn into each other: a finite machine. Slips 0 to 3 have finite machines too, though the last one has 1.6 million states. This page proves that the [limit rule](SLIP_LIMIT.md) for very large slips has none: **no finite machine, however large, produces its digit patterns with the right probabilities.**

The reason is a pattern that is always possible but far too rare. Long stretches 232323… do occur, at every length. But their probability shrinks faster than any finite machine allows, because each stretch must grow out of a shorter one while a long row of counts happens to contain no 1. (One special case, in which all counts can be 2, needs a separate argument.)

This does **not** decide whether the growth constant is algebraic. A finite set of equations might still fix that one number without describing all the patterns. See [what kind of number is it?](WHAT_KIND_OF_NUMBER.md)

## The theorem

At every steady state of the limit rule the law of the digits has infinite Hankel rank: the matrices with entries P(uv), for words u and v, have unbounded rank. So the digits are not given by a finite hidden Markov model, by a Markov chain of finite order, or by any finite set of matrices.

It uses that the growth λ is above 1, which is [proved on the limit-rule page](SLIP_LIMIT.md#2-a-steady-state-exists). It does not need uniqueness or ergodicity. The rest of this section is ChatGPT's text, unchanged except for headings and one file path.

### 1. Conventions and support

Take independent two-sided stationary rows of counts $C$ and digits $V$ over 1,2,3. Adjacent digits differ. Each old digit survives. The count between successive digits is inserted as a new digit with run length 1 if it differs from both. Otherwise it joins the matching digit. Thus the new count on an old digit is 1 plus the number of matching flanking counts. New words are sampled per output run, so expected occurrences per input digit are divided by $\lambda$. At equilibrium each output row has its original marginal law.

A word is supported if it has positive probability. Any supported count and digit blocks may be aligned arbitrarily by stationarity and independence. Every completely determined output block is then supported. This applies separately to either output row. We may recombine supported blocks at the next step.

Write $p_i,q_i$ for the count and digit frequencies. Retention plus insertion gives
$$
(\lambda-1)q_i=p_i(1-2q_i).
$$
Every $q_i\le 1/2$ since equal digits cannot touch, and equality contradicts $\lambda>1$. Thus all three $q_i$ are positive since they sum to 1, and all $p_i$ are positive too.

Every ordered unequal digit pair occurs. From any pair $ab$ insert the third symbol $c$, yielding $ac,cb$. Inserting the remaining symbol into each of these yields $bc,ca$, and inserting into $bc$ gives $ba$. This also forces all six permutations of 123 as triples.

Some unequal count pair $ab$ occurs. Otherwise the count row would be constant on each realization and the new counts could never be 2. Use these two counts around digit $a$, with the next digit the third symbol. The old run has length 2 and the following insertion length 1. Using central digit $b$ and the third symbol before it gives 12. Using the third symbol centrally and $a$ next gives 11.

**Finite lemma.** Both alternating count words on 1,2 of length 8 occur, and the digit words 12121212 and 13131313 occur. Run the accompanying `code/support_check.py` with assertions enabled. It starts with just the words above. For each supported count word of length k and digit word of length k+1, place the counts in the internal gaps. Record all output digits and all output counts except those of the two end digits. Retain factors of lengths 2 through 8. Eight synchronous rounds suffice. The pairs of set sizes are (4,27), (8,34), (16,60), (43,105), (131,276), (617,568), (1810,736), (1852,760). Only positive support is inferred. No probability cutoff or Markov approximation is used.

### 2. Growing the starting words

Suppose for $m\ge8$ both phases of alternating counts on 1,2 of length m occur, as well as at least one alternating digit word of length m on each of the pairs 1,2 and 1,3. We prove the same for m+1.

In the following calculations k consecutive old digits are flanked by k+1 counts. Read just the k old runs and their internal insertions. Periodic notation specifies finite substrings only. All phases means all cyclic shifts.

1. Use m alternating counts on 1,2 around m−1 alternating digits on 1,3. Either digit phase is available by trimming one end. Old 1s have length 2, old 3s have length 1, and exactly the internal 2s insert. The four choices of first count and first digit give these repeating output prefixes.

| First count | First digit | New counts | New digits |
|---|---|---|---|
| 1 | 1 | 211 | 123 |
| 2 | 1 | 211 | 132 |
| 1 | 3 | 112 | 321 |
| 2 | 3 | 121 | 312 |

Each output has at least $m-1+\lfloor(m-2)/2\rfloor\ge m+2$ runs. Thus all phases of 112 occur in counts to length m+2. All phases of 123 and 132 occur in digits to length m+1, since the four displayed digit starts and their shifts by one cover the six phases.

2. With repeating counts 112 and digits 123 the output counts repeat 321, with no insertions. Shift both rows together and also reflect them (reversal preserves the local rule and the required input phases are available). This gives all phases and both orientations of 123 in counts to length m+1.

3. Take m digits repeating 123 and m+1 counts repeating 213. The new counts repeat 1212, from old lengths 2,1,2 followed by an insertion. There are at least $\lfloor(m-1)/3\rfloor\ge2$ insertions. Trimming gives both alternating count phases at length m+1. Using 231 instead of 213 inserts in every internal gap and gives all 1s. Thus $1^m$ is supported. Using the newly obtained alternating 1,2 counts with the m alternating 1,2 digits, matching each digit on its left, gives $2^m$.

4. If no alternating digit word of length m+1 exists on 1,2, a supported length m word must be preceded by 3. Fill the m gaps from that 3 through the word with the symbol of the pair opposite the first digit. This inserts the desired digit at the left and preserves every internal gap, a contradiction.

5. Similarly, if the 1,3 alternation stops at m, the preceding digit must be 2. If the word starts with 3, use $1^m$ to extend it. If it starts with 1, first produce the count word $3\,1^{m-1}$. Use m counts all equal to 2 around m−1 digits starting with the preceding 2 and continuing into the alternation. The initial 2 has length 3 and all remaining runs are singletons, including m−3 internal insertions between 1 and 3. This gives enough 1s since $2m-5\ge m-1$. Now use $3\,1^{m-1}$ in the m gaps to extend the alternating digit word at the left.

This completes the induction. In particular arbitrarily long constant count blocks of 1 and of 2 occur.

### 3. The missing alternating pair

There is zero probability of a bi-infinite alternating digit row on 1,2. Such an output requires an input of that kind, since all old digits survive. Then no insertions are possible on this event, so its mass at the output is at most its input mass divided by $\lambda>1$. The same holds for any pair. By stationarity a one-sided infinite alternation also has probability zero (extend its starting point backwards and use continuity of probabilities).

Thus arbitrarily long 1,2 alternating digit blocks occur immediately after a 3. Indeed almost surely any occurrence has a previous 3, and we can start just after the last such 3. Use arbitrarily long constant count blocks of 2. The output digits contain arbitrarily long prefixes of 321212… because a 2 inserts between 3 and 1 if needed. Next use constant counts of 1 on this digit pattern. The initial 3 and the following 2 have length 1 with a singleton inserted between them. The next digit 1 has length 3. Hence the count row supports arbitrarily long prefixes of 1131313…

Align these counts around digits 131313… . The first digit matches both flanking counts, each later digit matches only the right one and nothing inserts. Thus $3\,2^k$ occurs for arbitrarily large k.

If an alternating digit word on 2,3 had maximal length M, it would be preceded by 1. Use $2^M$ if it starts with 3 and $3\,2^{M-1}$ if it starts with 2. In either case the word extends at the left. Hence alternating 2,3 words have positive probability at every length.

### 4. Two exhaustive cases

Let $B_j$ be the probability that j counts avoid 1. Its limit is the mass of rows avoiding 1 everywhere, by stationarity. Any output block avoiding 1 has no insertions and at most one 3. Indeed two triples require at least two extra matching counts beyond one per old digit, but k consecutive digits have just k+1 flanking counts. A stationary row avoiding 1 therefore has no 3 almost surely on this event, since a single exceptional position cannot carry stationary mass. Consequently $\lim B_j=P(C\equiv2)$.

**Case A. This mass is zero.** Let $A_n$ be the probability of either alternating digit word on 2,3 of length n, summed over both phases. An insertion cannot be internal to such a word because its two neighbours would coincide. Thus the middle n−2 digits are consecutive old digits, and all n−3 gaps between them avoid count 1. Each possible first old digit of this middle block determines at most one output start, one run earlier. Independence gives, for $n\ge4$,
$$
0<\lambda A_n\le A_{n-2} B_{n-3}.
$$
Hence $A_{2k}^{1/k}\to0$. In a finite linear representation with word probabilities $uM_{w_1}\cdots M_{w_n}v$, the even terms are sums of powers of two fixed matrices, $M_2M_3$ and $M_3M_2$, between u and v. Their generating function is rational. Superexponential decay makes it entire, hence polynomial, contradicting positivity at all lengths.

**Case B. The all-2 row has positive mass.** Feeding constant counts 2 produces digits alternating between 2 and a non-2, because a 2 is inserted exactly between consecutive non-2 digits. Thus that class of digit rows has positive mass. Feeding it constant counts 2 produces periodic alternating counts 1,3 with positive mass. Recombine these counts with the same digit class. Between consecutive 2s there is one old non-2 flanked by a 1 and a 3. One matches it and the other inserts. Their order is the same in every such interval because the count row has period two. Thus a periodic digit row repeating 213 or 231 has positive mass.

From any periodic digit atom containing 2 and another digit, take a longest block without 2. Align the alternating 1,3 count atom so the first gap between the preceding 2 and this block receives the missing third symbol. This extends the block by at least one. There is no insertion within that alternating block. Both input atoms have positive probability in the chosen phases by stationarity and independence. Their output is periodic, retains 2 and gives another positive-mass periodic orbit. Iteration gives infinitely many distinct periodic digit orbits.

For completeness, these atoms imply infinite Hankel rank. Pick r distinct periodic orbits and one phase of each. Form the r by r matrix of probabilities of the past L symbols of phase i followed by the next L symbols of phase j. As L grows the diagonal entries converge to the positive atom masses. Off-diagonal entries converge to zero, since the spliced bi-infinite sequence is nonperiodic and a stationary measure cannot have a nonperiodic atom. Thus for large L the matrix has rank r. A d-dimensional linear representation would bound every such rank by d.

Both cases exclude finite linear representations. Conversely finite Hankel rank gives a linear representation by taking the span of the rows $w\mapsto P(uw)$, shifting by each letter and evaluating at the empty word. This completes the draft argument.

## Checks

| Script | Written by | What it does | Time |
|---|---|---|---|
| [code/support_check.py](code/support_check.py) | ChatGPT | The finite lemma of part 1 | 1 s |
| [code/support_check_2.py](code/support_check_2.py) | Claude | The finite lemma again, from the words themselves; every growing pattern of parts 2 and 3 for all lengths from 8 to 200; the counting facts of part 4 on all short words, and case B on random circles | seconds |

CI runs both as `slipped-digits-infinite-rank`. They test the proof; the proof itself is the text above.

At the approximate steady state with windows of 8, the matrices for words of length 1, 2, 3, 4 have ranks 3, 6, 12, 24 for the digits, the largest possible, and 3, 8, 21, 54 for the counts [Numerical, singular values above 10⁻¹²]. ChatGPT found these numbers first and they led it to the theorem; Claude's program reproduced them.

[The limit rule](SLIP_LIMIT.md) · [What kind of number is it?](WHAT_KIND_OF_NUMBER.md) · [Slipped look-and-say](README.md)
