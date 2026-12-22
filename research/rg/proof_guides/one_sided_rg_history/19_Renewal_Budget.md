# One-sided RG: the residual cycle's two-DS constraint

Continuation of AGE_RESET_REDUCTION.md (level-400 guarded reduced-map archive). The target N(t)=4 sqrt(t/3)+O(log t) remains open. All results are conditional on the earlier separated, protected event grammar, coherent labels and fixed-site asymptotics, including the alternating A,C reduction in that report. This attack is symbolic: no new physical trajectory levels are computed. The hypothetical periodic cycle was not observed in the archive.

## 1. Notation, resonance and two consecutive anchors

Use A for the quiet one-DD escape and C for the SS-based quiet two-DD escape. Fix a late A seed at t, scale b. Write tau for the preceding C child double expiry, so tau=t+o(b), tau<t. At A's child expiry r=t+B, B/b=beta, the preceding report proves the event is DS, meeting a singleton N with charge J, deadline P. N then executes one D event at P before being consumed by the SS event in the following C word. The previously proved resonance is

    R_t = P+2J+t = (5 phi+6-3 beta+o(1)) b.

Use phi=(1+sqrt(5))/2, x_* = phi^2-3/(2phi), and beta_- and beta_+ as in (10) of AGE_RESET_REDUCTION.md. Put R_-=5phi+6-3beta_+, R_+=5phi+6-3beta_-. Thus R_-=7.0712423..., R_+=7.3117785....

Let t_old,b_old,beta_old,x_old denote the preceding A cycle. Its right neighbor's D event P_old is followed by the inserted R's D event Q_old in the C word. Q_old is the left anchor of the group presented to the C child D at tau. P_old is in turn the left anchor of the group presented to R at Q_old: the intermediate SS consumes the singleton on that group's left, and the parent DD2 inserts on the left, without touching the anchored group. These facts follow from the ordered SS, D, DS, DD2 cuts in the previous reduction, and require its coherent-label and untouched-cut hypotheses. In particular the groups are interior. At Q_old the D event has an ordinary DS or DD right partner.

Suppress the old subscripts for Q_old,P_old only. Define normalized ages lambda=(tau-Q)/b, mu=(Q-P_old)/b. The previous return map and Q equation give

    b/b_old -> phi^5;
    (Q-t_old)/b_old = phi^2 (1+x_old)+o(1);
    (tau-t_old)/b_old = phi^2+2phi^4+o(1);
    Q-P_old = (5phi+6-beta_old-phi^2(1+x_old)+o(1)) b_old.

The last follows by substituting Q=P_old+J_old+r_old+2+f_N and R_t. Thus

    lambda_- = (2phi^2-2)/phi^3 <= lambda+o(1)
    lambda <= lambda_+ +o(1), lambda_+=(2phi^2-x_*)/phi^3;
    mu_- = (5phi+6-beta_+-3phi^2)/phi^5 <= mu+o(1)
    mu <= mu_+ +o(1), mu_+=(5phi+6-beta_--phi^2(1+x_*))/phi^5.

Numerically the lambda bounds are .7639320 and .8368810; mu bounds .3513405 and .4315192. All bounds refer to a hypothetical infinite late alternating tail. In subsequent normalized computations all bounded-duration and unit-fault terms are o(1).

## 2. Renewal budget lemma

At singleton returns the ledger gives Delta R_t=3 Sigma+W. If the right partner at a singleton expiry x is D-anchored at q, then a completed SD->D renewal has wait w>=x-q-O(1), gain w+1+f, so costs >=4(x-q)-O(1) in R_t. A completed SS->D has inherited second magnitude K>=1.5(x-q)-O(1) by the age lower bound, gain K+1+f, so costs >=4.5(x-q)-O(1). The same lower costs hold with a regular anchor q and bounded return offsets. Each completed cycle leaves the next partner D-anchored at its final D event. These applications exclude S+/S- as the first S event by the interior partner. Monotonicity of R_t bounds all extra cycles by the cost of the first one (or first two); error terms do not accumulate over an unbounded number.

## 3. If the preceding C child D is DS, its right group has exactly one own D before A

Let the pre-tau right singleton have magnitude g and deadline tau+p, with p>0. This group was D-anchored at Q, so the lower age inequality 2J-D>=-3Q implies 2g+p>=3(tau-Q)-2. After the DS at tau the new D inherits that deadline. N must be S at r, so it executes its first own D at tau+p<r. Its charge after that event is g+p-tau+1+f, and deadline tau+g+2p+3+f. Consequently its singleton potential is exactly

    R_t = 3g+4p+(t-tau)+5+3f

at that return. If it undergoes another completed renewal before r, the partner was D-anchored at tau+p, and its age at the first renewed S expiry is g+p+3+f. The budget then requires

    R_t(r) >= 7g+8p-O(1) >= (21/2)(tau-Q)-O(1).

Since (21/2) lambda_- > R_+ (gap .7095077...), this is impossible sufficiently late. An unfinished S cycle cannot give the required S at r. The first own D is therefore the only own event of N between tau and r. It may be DS, DD or a protected terminal D branch if appropriate; only its binary fault is used. Its right partner is interior by the prior D event and cut assumptions, so a hypothetical extra S would be SS or SD. In normalized notation, with g,p scaled by b, at r

    (P-t)/b = g+2p+o(1), (J+t)/b = g+p+o(1),
    3g+4p = 5phi+6-3beta+o(1).

## 4. The preceding C child D cannot be DD

Suppose that at tau the C child instead meets a double with first magnitude h. The D anchor Q gives h/b in [lambda_- -o(1), 2lambda_++o(1)]. The DD creates a new singleton N with charge h-tau+1 and deadline tau+h; its R_t at birth is 3h+t-tau+2. Since beta_->2lambda_+, its first own S expiry precedes r. It must have at least one completed S->D->S renewal by r. The next partner has a regular anchor tau+5, so the cost bound gives R_t(r)>=7h-O(1). Hence h/b <= R_+/7+o(1).

### 4a. Ancestry of the double at tau

If at Q the R D event was DD, its immediate right singleton was born with charge c-Q+1, c>=Q-P_old-O(1) by the earlier D anchor P_old. To be D at tau it must have converted by an own S event; charge gains are nonnegative, so h>=tau-Q+c-O(1)>=tau-P_old-O(1).

If at Q the R D event was DS, it created a double with first intercept -Q-1. If that group has already executed its own D before tau, its new S charge relative Q is at least g0+p0+O(1), where g0 is the right singleton magnitude at Q and p0 its remaining deadline. The P_old age bound gives 2g0+p0>=3(Q-P_old)-2, hence g0+p0>=1.5(Q-P_old)-O(1). To be D again at tau, it must have converted via an own S event; thus h>=tau-Q+1.5(Q-P_old)-O(1).

Both alternatives give h/b>=lambda_-+mu_--o(1), incompatible with the budget since 7(lambda_-+mu_-)>R_+ (gap .4951289...). The only remaining way to present a double at tau is a quiet, still-unexpired DS-created double from Q. Its two magnitudes at tau are h=tau-Q-1 and h2=g0+tau-Q+2, so h2>=h. Write its remaining deadline as tau+p, p>0.

### 4b. Even the quiet double is impossible

At tau the hypothetical C-child DD creates N and its right singleton O. The DD rightmost singleton formula gives O initial charge j0=h2+p-tau-1 and deadline v0=tau+p. These are exact (right guard p+2). At N's own first expiry x=tau+h, O is either D or S (protected grammar, interior).

If O is D, its first magnitude K>=j0+x+1>=2h+p. N does SD, waits K until its own D and gains K+1+f. Thus R_t(r)>=3h+4K-O(1)>=11h-O(1), impossible since 11lambda_->R_+.

If O is S with deadline V>x, the renewal premium Sigma>=W for its completed cycles gives J_O>=j0+(V-v0)/2. Its inherited second magnitude in N's SS is K=J_O+x+1, so

    K >= h2+h+p+(V-tau-p)/2 >= (5/2)h+p/2.

N's next D at V must have completed before r; its gain is K+1+f, and waiting V-x>=0. Therefore R_t(r)>=3h+3K-O(1)>=(21/2)h-O(1), also impossible. No terminal S branch at N because O is an interior singleton/double inserted at tau.

This excludes the preceding C child DD entirely. Terminal D branches at the C child D are excluded by its interior D-anchored right neighbor from Q (the same geometry used in the preceding alternating reduction). Therefore **both A and C child double expiries must be DS**, and the same right group N between them has exactly one own D before A converts it again. This is a conditional necessary property of the infinite late periodic word, not proof of its exclusion.

## 5. Additional restriction before the C child DS

Now the group N at tau is known to be S. Keep its preceding left anchor Q and scale b. Its post-tau potential at r is determined by 3g+4p+o(b) from section 3. We can classify the allowed own events of N between Q and tau.

### Q was DD

N born with first right-double input magnitude h0, and h0/b in [mu_- -o(1),2mu_++o(1)] by the two-sided age theorem at Q relative to P_old. Its ledger at tau gives g=2(tau-Q)-W+O(1), p=h0+Sigma+W-(tau-Q)+O(1). Thus

    R_t(r) = 2(tau-Q)+4h0+4Sigma+W+O(1).

If quiet, its normalized R is at most 2lambda_++8mu_+ < R_-, impossible. If it has expired, at least one S->D->S cycle must have completed by tau. Its next partner at the first S has regular anchor Q+5. SD gives next singleton deadline >=Q+3h0-O(1), SS >=Q+2.5h0-O(1); 2.5mu_->lambda_+ guarantees no second S expiry by tau. In SD, W=w, Sigma=w+1+f and h0+w<=tau-Q, so R_t/b<=7lambda_+-mu_-+o(1)<R_-. Therefore if Q was DD, N must undergo exactly SS then D before tau.

### Q was DS

N starts D and has first own D at Q+u before tau, with inherited input singleton magnitude g0. 2g0+u>=3(Q-P_old)-2. After this D its renewed S deadline is Q+g0+2u+3+f. If this S expires before tau, the next partner is D-anchored at Q+u. SD would yield a double expiry >=Q+2g0+3u-O(1)>=Q+3(Q-P_old)-O(1)>tau, so N could not be S at tau. SS would give a renewed singleton deadline >=Q+2.5g0+3.5u-O(1)>=Q+3.75(Q-P_old)-O(1)>tau. Therefore the only alternatives before tau are one own D, or one D followed by SS and another D.

The three surviving ancestry types (own events of N after Q and before tau):

    Q DD: SS,D;
    Q DS: D;
    Q DS: D,SS,D.

Together with the forced C DS, one N own D, A DS, and one N own D before its consumption by C's inserted right group, this restricts the active neighboring history to finitely many local patterns. No theorem that these patterns cannot be linked indefinitely has been obtained. In particular the magnitudes and deadlines inherited from one more group to the right remain unknown.

## 6. Exact checks, scope and next target

`verify_renewal_budget_constants.py` checks all strict constant inequalities using exact Q(sqrt(5)) arithmetic (the inherited Q class from verify_age_constants.py). It also constructs an explicit normalized feasible scalar point with beta=23/10, satisfying the inherited return map, resonance, age bounds, new section 3 equations and the Q DS -> one own D ancestry scalar constraints. This is not a physical configuration or counterexample; it demonstrates that these scalar constraints alone do not exclude the residual cycle. A further proof must constrain the three ancestry patterns using their right partners. There is no new level simulation or event census, and no global timer separation, uniform-in-site delay bound or unconditional asymptotic claim. All inherited hypotheses are essential. The previous finite archive contained no instance of the hypothetical recurrent pattern, so no numerical assertion about its full dynamics is made.
