import FiniteRows
/-!
# The two ends of a stretch (section 3 of PROOF.md)

* `left_gain` is Lemma 4: in `T` steps the left end gains at most `S*T+1` runs.
* `right_step` and `next_loss` are Lemma 5: one step at the right end, and the step after a loss.
* `few_neutral` is Lemma 6: after a loss, `2*S+12` steps in a row never all lose just `S` runs.
* `right_loss`: so the right end loses more than `S` runs a step, in the long run.
* `parent` is Lemma 7: where long stretches come from.

For the right end the row begins inside the stretch, so the runs `0` to `b` are frozen.
-/
namespace Slipped

theorem least (Q : Nat → Prop) (h : ∃ n, Q n) : ∃ n, Q n ∧ ∀ k, k < n → ¬ Q k := by
  obtain ⟨n, hn⟩ := h
  induction n using Nat.strongRecOn with
  | _ n ih =>
    by_cases h : ∃ k, k < n ∧ Q k
    · obtain ⟨k, a, b⟩ := h; exact ih k a b
    · exact ⟨n, hn, fun k a b => h ⟨k, a, b⟩⟩

theorem pos_run {S : Nat} {f : Nat → Run} {a : Nat} (n : Nat)
    (h : ∀ i, a ≤ i → i < a+n → ¬ Ins f S i) : pos f S (a+n) = pos f S a + n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [← Nat.add_assoc, pos_succ, ite_eq_right (h _ (by omega) (by omega)),
      ih fun i x y => h i x (by omega)]
    omega

theorem Frozen.congr {S : Nat} {f g : Nat → Run} {i j : Nat} (h : Frozen S f i)
    (h0 : g j = f i) (h1 : (g (j+1)).digit = (f (i+1)).digit)
    (h2 : (g (j+S)).len = (f (i+S)).len) (h3 : (g (j+S+1)).len = (f (i+S+1)).len) :
    Frozen S g j := by
  unfold Frozen own Ins at *; rw [h0, h1, h2, h3]; exact h

/-! ### The left end -/

/-- The first run of a stretch with at least `S+1` runs, which is not the first of the row. -/
structure LeftEnd (S : Nat) (f : Nat → Run) (a : Nat) : Prop where
  one : 1 ≤ a
  before : ¬ Frozen S f (a-1)
  frozen : ∀ i, a ≤ i → i ≤ a+S → Frozen S f i

section Left
variable {S : Nat} {f : Nat → Run} {a : Nat}

theorem LeftEnd.stay (h : LeftEnd S f a) (i : Nat) (hi : i ≤ S) :
    next S f (pos f S a + i) = f (a+i) := by
  rw [← pos_run i fun j x y => (h.frozen j x (by omega)).2, next_own]
  exact (h.frozen _ (by omega) (by omega)).1

/-- A run inserted at most `S+1` places before the stretch, with nothing inserted after it,
is not frozen. -/
theorem LeftEnd.inserted (h : LeftEnd S f a) (n : Nat) (hn : n ≤ S) (na : n < a)
    (quiet : ∀ i, a-n ≤ i → i < a → ¬ Ins f S i) (ins : Ins f S (a-1-n)) :
    1 + n ≤ pos f S a ∧ ¬ Frozen S (next S f) (pos f S a - 1 - n) := by
  have p1 := pos_run (S := S) (f := f) (a := a-n) n fun i x y => quiet i x (by omega)
  rw [Nat.sub_add_cancel (by omega)] at p1
  have p2 : pos f S (a-n) = pos f S (a-1-n) + 2 := by
    rw [show a-n = (a-1-n)+1 by omega, pos_succ, ite_eq_left ins]
  refine ⟨by omega, fun fz => ?_⟩
  have e := next_ins S f _ ins
  have l := congrArg Run.len fz.1
  rw [show pos f S a - 1 - n = pos f S (a-1-n) + 1 by omega] at l
  simp only [own] at l
  rw [show pos f S (a-1-n) + 1 + S + 1 = pos f S a + (S-n) by omega, h.stay _ (by omega), e,
    show a-1-n+S+1 = a+(S-n) by omega] at l
  simp only [ite_true] at l
  omega

/-- If a run was inserted right before the stretch, nothing is gained. -/
theorem LeftEnd.no_gain (h : LeftEnd S f a) (ins : Ins f S (a-1)) :
    1 ≤ pos f S a ∧ ¬ Frozen S (next S f) (pos f S a - 1) := by
  have := h.one
  exact h.inserted 0 (by omega) (by omega) (fun i x y => by omega) ins

/-- If `S+1` runs are gained, a run is inserted behind the run before them in the next step. -/
theorem LeftEnd.full (h : LeftEnd S f a) (hp : S+2 ≤ pos f S a)
    (full : ∀ q, q < pos f S a → pos f S a ≤ q+S+1 → Frozen S (next S f) q) :
    Ins (next S f) S (pos f S a - S - 2) := by
  have quiet : ∀ n, n ≤ S → n < a → ¬ Ins f S (a-1-n) := by
    intro n
    induction n using Nat.strongRecOn with
    | _ n ih =>
      intro hn na ins
      obtain ⟨l, nf⟩ := h.inserted n hn na (fun i x y => by
        have := ih (a-1-i) (by omega) (by omega) (by omega)
        rwa [show a-1-(a-1-i) = i by omega] at this) ins
      exact nf (full _ (by omega) (by omega))
  have quiet' (i : Nat) (x : a ≤ i+S+1) (y : i < a) : ¬ Ins f S i := by
    have := quiet (a-1-i) (by omega) (by omega)
    rwa [show a-1-(a-1-i) = i by omega] at this
  have big : S+2 ≤ a := by
    apply Nat.le_of_not_lt; intro lt
    have := pos_run (S := S) (f := f) (a := 0) a fun i x y => quiet' i (by omega) (by omega)
    rw [Nat.zero_add, pos_zero] at this; omega
  obtain ⟨i, hi⟩ : ∃ i, a = i+S+2 := ⟨a-S-2, by omega⟩
  subst hi
  have p (n : Nat) (hn : n ≤ S+1) : pos f S (i+1+n) = pos f S (i+1) + n :=
    pos_run n fun j x y => quiet' j (by omega) (by omega)
  have p0 := p (S+1) (by omega)
  rw [show i+1+(S+1) = i+S+2 by omega] at p0
  have pS := p S (by omega)
  rw [show i+1+S = i+S+1 by omega] at pS
  -- the run before the stretch changed its length
  have yS := next_own S f (i+S+1)
  rw [pS] at yS
  have chg : (next S f (pos f S (i+1) + S)).len ≠ (f (i+S+1)).len := by
    intro e
    apply h.before
    rw [show i+S+2-1 = i+S+1 by omega]
    refine ⟨run_eq rfl ?_, quiet' _ (by omega) (by omega)⟩
    rw [← yS]; exact e
  have y0 := next_own S f (i+1)
  have st := h.stay 0 (by omega)
  rw [p0, Nat.add_zero, Nat.add_zero] at st
  have fz := full (pos f S (i+1)) (by omega) (by omega)
  have l := congrArg Run.len fz.1
  rw [y0] at l
  simp only [own] at l
  rw [y0, show pos f S (i+1) + S + 1 = pos f S (i+1) + (S+1) by omega, st] at l
  simp only [own] at l
  rw [show i+1+S = i+S+1 by omega, show i+S+1+1 = i+S+2 by omega] at l
  change 1 + (if (next S f (pos f S (i+1) + S)).len = (f (i+1)).digit then 1 else 0) +
      (if (f (i+S+2)).len = (f (i+1)).digit then 1 else 0) =
    1 + (if (f (i+S+1)).len = (f (i+1)).digit then 1 else 0) +
      (if (f (i+S+2)).len = (f (i+1)).digit then 1 else 0) at l
  have nv : (f (i+S+1)).len ≠ (f (i+1)).digit ∧
      (next S f (pos f S (i+1) + S)).len ≠ (f (i+1)).digit := by
    constructor
    · intro u; have : ¬ (next S f (pos f S (i+1) + S)).len = (f (i+1)).digit := fun v => chg (v.trans u.symm)
      rw [ite_eq_right this, ite_eq_left u] at l; omega
    · intro v; have : ¬ (f (i+S+1)).len = (f (i+1)).digit := fun u => chg (v.trans u.symm)
      rw [ite_eq_right this, ite_eq_left v] at l; omega
  have w : 1 ≤ pos f S (i+1) ∧ (next S f (pos f S (i+1) - 1)).digit = (f (i+S+1)).len := by
    by_cases ins : Ins f S i
    · have e := pos_succ f S i
      rw [ite_eq_left ins] at e
      refine ⟨by omega, ?_⟩
      rw [show pos f S (i+1) - 1 = pos f S i + 1 by omega, next_ins S f i ins]
    · have e := pos_succ f S i
      rw [ite_eq_right ins] at e
      refine ⟨by omega, ?_⟩
      rw [show pos f S (i+1) - 1 = pos f S i by omega, next_own]
      show (f i).digit = _
      exact Classical.byContradiction fun u => ins ⟨fun x => u x.symm, nv.1⟩
  rw [show pos f S (i+S+2) - S - 2 = pos f S (i+1) - 1 by omega]
  unfold Ins
  rw [show pos f S (i+1) - 1 + S + 1 = pos f S (i+1) + S by omega,
    show pos f S (i+1) - 1 + 1 = pos f S (i+1) by omega, w.2, y0]
  exact ⟨chg, nv.2⟩
end Left

/-- **Lemma 4.** `a t` is the first run of the stretch at time `t`, and `g t` runs are gained
before it in the step from `t` to `t+1`. -/
theorem left_gain {S T : Nat} {f : Nat → Run} (hS : 1 ≤ S) (a g : Nat → Nat)
    (ends : ∀ t, t ≤ T → LeftEnd S (later S f t) (a t))
    (gain : ∀ t, t < T → a (t+1) + g t = pos (later S f t) S (a t))
    (fz : ∀ t, t < T → ∀ q, a (t+1) ≤ q → q < pos (later S f t) S (a t) →
      Frozen S (later S f (t+1)) q) :
    total g T ≤ S*T + 1 := by
  have one (t : Nat) (ht : t < T) : g t ≤ S+1 ∧
      (g t = S+1 → Ins (later S f (t+1)) S (a (t+1) - 1)) := by
    have e := gain t ht
    have l := ends (t+1) (by omega)
    have l1 := l.one
    have key (h : S+1 ≤ g t) : Ins (later S f (t+1)) S (pos (later S f t) S (a t) - S - 2) :=
      (ends t (by omega)).full (by omega) fun q x y => fz t ht q (by omega) x
    constructor
    · apply Nat.le_of_not_lt; intro h
      exact (fz t ht (pos (later S f t) S (a t) - S - 2) (by omega) (by omega)).2 (key (by omega))
    · intro h
      have := key (by omega)
      rwa [show pos (later S f t) S (a t) - S - 2 = a (t+1) - 1 by omega] at this
  have inv : ∀ n, n ≤ T → total g n ≤ S*n ∨
      (total g n ≤ S*n + 1 ∧ (n < T → g n = 0)) := by
    intro n
    induction n with
    | zero => intro _; left; exact Nat.zero_le _
    | succ n ih =>
      intro hn
      have o := one n (by omega)
      rw [Nat.mul_succ]; simp only [total]
      rcases ih (by omega) with h | ⟨h, z⟩
      · by_cases full : g n = S+1
        · right
          refine ⟨by omega, fun lt => ?_⟩
          have ng := (ends (n+1) hn).no_gain (o.2 full)
          have e := gain (n+1) lt
          apply Classical.byContradiction; intro nz
          exact ng.2 (fz (n+1) lt _ (by omega) (by omega))
        · left; omega
      · left; have := z (by omega); omega
  rcases inv T (Nat.le_refl _) with h | h <;> omega

/-! ### The right end -/

/-- The runs `0` to `b` are frozen, at least `S+2` of them, and run `b+1` is not. -/
structure EndAt (S : Nat) (f : Nat → Run) (b : Nat) : Prop where
  big : S+1 ≤ b
  frozen : ∀ i, i ≤ b → Frozen S f i
  behind : ¬ Frozen S f (b+1)

theorem EndAt.unique {S : Nat} {f : Nat → Run} {b c : Nat} (h : EndAt S f b)
    (fz : ∀ i, i ≤ c → Frozen S f i) (nf : ¬ Frozen S f (c+1)) : b = c := by
  rcases Nat.lt_trichotomy b c with l | l | l
  · exact (h.behind (fz _ l)).elim
  · exact l
  · exact (nf (h.frozen _ l)).elim

/-- `q` is the first place at which the step changes a length, and it is near the stretch. -/
structure Chg (S : Nat) (f : Nat → Run) (b q : Nat) : Prop where
  lo : b < q
  hi : q ≤ b+S+1
  same : ∀ i, i < q → (next S f i).len = (f i).len
  ne : (next S f q).len ≠ (f q).len

section Right
variable {S : Nat} {f : Nat → Run} {b : Nat}

theorem EndAt.keep (h : EndAt S f b) (i : Nat) (hi : i ≤ b) : next S f i = f i :=
  (next_quiet (L := b+1) (fun i hi => (h.frozen i (by omega)).2) i (by omega)).trans
    (h.frozen i hi).1

theorem EndAt.first (h : EndAt S f b) : next S f (b+1) = own f S (b+1) :=
  next_quiet (L := b+1) (fun i hi => (h.frozen i (by omega)).2) _ (Nat.le_refl _)

theorem EndAt.digit (h : EndAt S f b) (i : Nat) (hi : i ≤ b+1) :
    (next S f i).digit = (f i).digit := by
  by_cases e : i = b+1
  · subst e; rw [h.first]; rfl
  · rw [h.keep i (by omega)]

/-- **Lemma 5(a).** If no length up to place `b+S+1` changes, a run is inserted behind run
`b+1`, and nothing is lost. At most one run is gained, and then the next step changes the
length right behind the stretch. -/
theorem EndAt.wait (h : EndAt S f b) (same : ∀ i, i ≤ b+S+1 → (next S f i).len = (f i).len) :
    Ins f S (b+1) ∧ (∀ i, i ≤ b → Frozen S (next S f) i) ∧
    (¬ Frozen S (next S f) (b+1) ∨ (Frozen S (next S f) (b+1) ∧ ¬ Frozen S (next S f) (b+2) ∧
      (next S (next S f) (b+2)).len ≠ (next S f (b+2)).len)) := by
  have ins : Ins f S (b+1) := by
    apply Classical.byContradiction; intro no
    apply h.behind
    refine ⟨run_eq rfl ?_, no⟩
    rw [← h.first]; exact same _ (by omega)
  have fz (i : Nat) (hi : i ≤ b) : Frozen S (next S f) i :=
    (h.frozen i hi).congr (h.keep i hi) (h.digit _ (by omega)) (same _ (by omega)) (same _ (by omega))
  refine ⟨ins, fz, ?_⟩
  by_cases g : Frozen S (next S f) (b+1)
  · right
    have p : pos f S (b+1) = b+1 := pos_quiet (L := b+1) (fun i hi => (h.frozen i (by omega)).2) _ (Nat.le_refl _)
    have new := next_ins S f (b+1) ins
    rw [p, show b+1+1 = b+2 by omega] at new
    have l0 := same (b+1) (by omega)
    rw [h.first] at l0
    have l1 := congrArg Run.len g.1
    have ni := g.2
    have dd := h.digit (b+1) (Nat.le_refl _)
    unfold Ins at ni ins
    simp only [own] at l0 l1
    rw [show b+1+1 = b+2 by omega, new, dd] at ni
    rw [dd, same (b+1+S) (by omega), same (b+1) (by omega), ← l0] at l1
    dsimp only at ni
    have dv := ins.1
    rw [ite_eq_right dv] at l1
    have d' : (next S f (b+1+S+1)).len = (f (b+1+S+1)).len := by
      apply Classical.byContradiction; intro x
      by_cases y : (next S f (b+1+S+1)).len = (f (b+1)).digit
      · rw [ite_eq_left y] at l1; omega
      · exact ni ⟨y, x⟩
    have grow : (own (next S f) S (b+2)).len ≠ (next S f (b+2)).len := by
      simp only [own]
      rw [new, show b+2+S = b+1+S+1 by omega, d', ite_eq_left rfl]; dsimp only; omega
    refine ⟨g, fun x => grow (congrArg Run.len x.1), ?_⟩
    rwa [next_quiet (L := b+2) (fun i hi => by
      by_cases e : i = b+1
      · subst e; exact g.2
      · exact (fz i (by omega)).2) _ (Nat.le_refl _)]
  · exact Or.inl g

/-- **Lemma 5(b), the loss.** The runs before `q-S-1` stay frozen, and that run does not. -/
theorem EndAt.loss (h : EndAt S f b) {q : Nat} (c : Chg S f b q) :
    (∀ j, j < q-S-1 → Frozen S (next S f) j) ∧ ¬ Frozen S (next S f) (q-S-1) := by
  have := h.big; have c1 := c.lo; have c2 := c.hi
  constructor
  · intro j hj
    exact (h.frozen j (by omega)).congr (h.keep j (by omega)) (h.digit _ (by omega))
      (c.same _ (by omega)) (c.same _ (by omega))
  · obtain ⟨i, rfl⟩ : ∃ i, q = i+S+1 := ⟨q-S-1, by omega⟩
    rw [show i+S+1-S-1 = i by omega]
    intro g
    have f1 := h.frozen i (by omega)
    have l := congrArg Run.len f1.1; have l' := congrArg Run.len g.1
    have n := f1.2; have n' := g.2
    unfold Ins at n n'
    simp only [own] at l l'
    rw [h.keep i (by omega)] at l' n'
    rw [h.digit (i+1) (by omega)] at n'
    rw [c.same (i+S) (by omega)] at l'
    have ne := c.ne
    (repeat' split at l) <;> (repeat' split at l') <;> omega

/-- **Lemma 5(b), the next step.** It changes the length right behind the stretch, or inserts
a run one place further on. In the second case the old length at `q` was the digit of the run
`S` places before it. -/
theorem EndAt.after (h : EndAt S f b) {q i : Nat} (c : Chg S f b q) (hi : q = i+S+1) :
    (next S (next S f) i).len ≠ (next S f i).len ∨
    ((next S (next S f) i).len = (next S f i).len ∧
      (next S (next S f) (i+1)).len ≠ (next S f (i+1)).len ∧
      (next S (next S f) (i+1)).len = 1 ∧ Ins (next S f) S i ∧ (f q).len = (f (i+1)).digit) := by
  have hb := h.big; have c1 := c.lo; have c2 := c.hi
  obtain ⟨fz, nf⟩ := h.loss c
  rw [show q-S-1 = i by omega] at fz nf
  subst hi
  have q1 : ∀ j, j < i → ¬ Ins (next S f) S j := fun j hj => (fz j hj).2
  have z := next_quiet (L := i) q1 i (Nat.le_refl _)
  by_cases e : (next S (next S f) i).len = (next S f i).len
  · right
    have ins : Ins (next S f) S i := by
      apply Classical.byContradiction; intro no
      exact nf ⟨run_eq rfl (by rw [← z]; exact e), no⟩
    have new := next_ins S _ i ins
    rw [pos_quiet (L := i) q1 i (Nat.le_refl _)] at new
    have f1 := h.frozen i (by omega)
    have l := congrArg Run.len f1.1
    have n := f1.2
    have e' := e
    have ins' := ins
    unfold Ins at n ins'
    rw [z] at e'
    simp only [own] at l e'
    rw [h.keep i (by omega)] at e' ins'
    rw [c.same (i+S) (by omega), ite_eq_right ins'.1] at e'
    have old : (f (i+S+1)).len = (f (i+1)).digit := by
      apply Classical.byContradiction; intro x
      by_cases y : (f (i+S+1)).len = (f i).digit
      · rw [ite_eq_left y] at l; omega
      · exact n ⟨y, x⟩
    refine ⟨e, ?_, by rw [new], ins, old⟩
    have y : next S f (i+1) = own f S (i+1) := by
      by_cases x : i+1 = b+1
      · rw [x]; exact h.first
      · rw [h.keep _ (by omega)]; exact (h.frozen _ (by omega)).1.symm
    rw [new, y]; simp only [own]
    rw [show i+1+S = i+S+1 by omega, ite_eq_left old]; omega
  · exact Or.inl e

/-- One step at the right end. -/
theorem right_step (h : EndAt S f b) :
    (∀ i, i ≤ b+S+1 → (next S f i).len = (f i).len) ∨ ∃ q, Chg S f b q := by
  by_cases same : ∀ i, i ≤ b+S+1 → (next S f i).len = (f i).len
  · exact Or.inl same
  · right
    have ex : ∃ i, i ≤ b+S+1 ∧ (next S f i).len ≠ (f i).len := by
      apply Classical.byContradiction; intro no
      exact same fun i hi => Classical.byContradiction fun x => no ⟨i, hi, x⟩
    obtain ⟨q, ⟨h1, h2⟩, mn⟩ := least _ ex
    refine ⟨q, ⟨?_, h1, fun i hi => ?_, h2⟩⟩
    · apply Nat.lt_of_not_le; intro x; exact h2 (by rw [h.keep q x])
    · exact Classical.byContradiction fun x => mn i hi ⟨by omega, x⟩

/-- A step that loses runs has a first changed place, and it tells how many. -/
theorem lossy (h : EndAt S f b) {b1 : Nat} (h1 : EndAt S (next S f) b1) (lt : b1 < b) :
    Chg S f b (b1+S+2) := by
  rcases right_step h with same | ⟨q, c⟩
  · exact (h1.behind ((h.wait same).2.1 _ (by omega))).elim
  · obtain ⟨fz, nf⟩ := h.loss c
    have := c.lo; have := h.big
    have e := h1.unique (c := q-S-2) (fun i hi => fz i (by omega))
      (by rw [show q-S-2+1 = q-S-1 by omega]; exact nf)
    rwa [show b1+S+2 = q by omega]

/-- **Lemma 5(b).** The step after a loss loses `S+1` runs or `S` runs. -/
theorem next_loss (hS : 1 ≤ S) (h : EndAt S f b) {b1 b2 : Nat} (h1 : EndAt S (next S f) b1)
    (h2 : EndAt S (next S (next S f)) b2) (lt : b1 < b) :
    b1 = b2+S+1 ∨ (b1 = b2+S ∧ Chg S (next S f) b1 (b1+2) ∧
      (next S (next S f) (b1+2)).len = 1 ∧ Ins (next S f) S (b1+1) ∧
      (f (b1+S+2)).len = (f (b1+2)).digit) := by
  have c := lossy h h1 lt
  have big := h1.big
  have fin (q : Nat) (c' : Chg S (next S f) b1 q) : q = b2+S+2 := by
    obtain ⟨fz, nf⟩ := h1.loss c'
    have := c'.lo
    have := h2.unique (c := q-S-2) (fun i hi => fz i (by omega))
      (by rw [show q-S-2+1 = q-S-1 by omega]; exact nf)
    omega
  have low (i : Nat) (hi : i < b1+1) : (next S (next S f) i).len = (next S f i).len := by
    rw [h1.keep i (by omega)]
  rcases h.after c (i := b1+1) (by omega) with x | ⟨x, y, l1, ins, old⟩
  · left; have := fin (b1+1) ⟨by omega, by omega, low, x⟩; omega
  · right
    have c' : Chg S (next S f) b1 (b1+2) := ⟨by omega, by omega, fun i hi => by
      by_cases e : i = b1+1
      · subst e; exact x
      · exact low i (by omega), y⟩
    have := fin _ c'
    exact ⟨by omega, c', l1, ins, old⟩
end Right

/-! ### Neutral steps -/

/-- 1 if the count before the digit of run `i` is that digit. -/
def flag (S : Nat) (g : Nat → Run) (i : Nat) : Nat :=
  if (g (i+S)).len = (g i).digit then 1 else 0

theorem frozen_law {S : Nat} {g : Nat → Run} (hg : GoodRow g) {i : Nat} (h : Frozen S g i) :
    (g i).len + flag S g (i+1) = 2 + flag S g i := by
  have l := congrArg Run.len h.1
  have n := h.2
  have d := hg.ne i
  unfold Ins at n; unfold flag
  simp only [own] at l
  rw [show i+1+S = i+S+1 by omega]
  (repeat' split at l) <;> (repeat' split) <;> omega

/-- The heart of Lemma 6: a frozen piece has no long chain of marks. `m t` are the marks,
each `S` places before the last one. -/
theorem no_marks {S B : Nat} {g : Nat → Run} (hS : 1 ≤ S) (hg : GoodRow g)
    (fz : ∀ i, i ≤ B → Frozen S g i) (m : Nat → Nat) (top : m 0 + 1 ≤ B)
    (hm : ∀ t, t < 2*S+6 → m t = m (t+1) + S) (low : ∀ t, t ≤ 2*S+6 → 2 ≤ m t)
    (mark : ∀ t, t ≤ 2*S+6 → (g (m t + S)).len = (g (m t)).digit ∧
      (g (m t)).digit ≠ 1 ∧ (g (m t - 1)).digit ≠ 1) : False := by
  have le (t : Nat) (ht : t ≤ 2*S+6) : m t ≤ m 0 := by
    induction t with
    | zero => exact Nat.le_refl _
    | succ t ih => have := ih (by omega); have := hm t (by omega); omega
  let E := fun t d => flag S g (m t - d)
  let u := fun t d => (g (m t - d)).digit
  let L := fun t d => (g (m t - d + S)).len
  have bit (t d) : E t d = 0 ∨ E t d = 1 := by simp only [E, flag]; split <;> simp
  have on (t d) (h : L t d = u t d) : E t d = 1 := ite_eq_left h
  have off (t d) (h : L t d ≠ u t d) : E t d = 0 := ite_eq_right h
  have on' (t d) (h : E t d = 1) : L t d = u t d := by
    apply Classical.byContradiction; intro x; have := off t d x; omega
  have ud (t d) : 1 ≤ u t d ∧ u t d ≤ 3 := hg.digit _
  have E0 (t) (ht : t ≤ 2*S+6) : E t 0 = 1 := on t 0 (mark t ht).1
  have ES (t) (ht : t < 2*S+6) : E t S = 1 := by
    have := E0 (t+1) (by omega)
    simp only [E] at *
    rwa [show m t - S = m (t+1) - 0 by have := hm t ht; omega]
  have R1 (t d) (ht : t+1 < 2*S+6) (h1 : 1 ≤ d) (h2 : d ≤ S) :
      L (t+1) d + E t (d-1) = 2 + E t d := by
    have a := hm t (by omega); have b := hm (t+1) ht; have c := le t (by omega)
    have := low (t+2) (by omega)
    have := frozen_law hg (fz (m t - d) (by omega))
    simp only [L, E]
    rwa [show m (t+1) - d + S = m t - d by omega, show m t - (d-1) = m t - d + 1 by omega]
  have R3 (t d) (ht : t < 2*S+6) (hd : d ≤ S) (h : E t d = 0) : L t d = u t (d+1) := by
    have a := hm t ht; have b := low (t+1) (by omega); have c := le t (by omega)
    have n := (fz (m t - (d+1)) (by omega)).2
    unfold Ins at n
    rw [show m t - (d+1) + S + 1 = m t - d + S by omega,
      show m t - (d+1) + 1 = m t - d by omega] at n
    simp only [L, u]
    apply Classical.byContradiction; intro x
    exact n ⟨x, fun y => by have := on t d y; omega⟩
  have R4 (t d) (ht : t < 2*S+6) (hd : d ≤ S) : u t d ≠ u t (d+1) := by
    have a := hm t ht; have b := low (t+1) (by omega)
    have := hg.ne (m t - (d+1))
    rw [show m t - (d+1) + 1 = m t - d by omega] at this
    exact fun x => this x.symm
  have R6 (t) (ht : t ≤ 2*S+6) : u t 0 ≠ 1 ∧ u t 1 ≠ 1 := (mark t ht).2
  -- column 1 is 0
  have C1 (t) (h2 : 2 ≤ t) (ht : t+1 < 2*S+6) : E t 1 = 0 := by
    have st (s) (hs : s+2 < 2*S+6) (h : E (s+1) 1 = 1) : E s 1 = 1 ∧ u (s+1) 0 = 3 := by
      have a := R1 s 1 (by omega) (by omega) hS
      have b := on' _ _ h
      have c := E0 s (by omega)
      have d := R6 (s+1) (by omega)
      have e := R4 (s+1) 0 (by omega) (by omega)
      have f := ud (s+1) 0
      have := bit s 1
      simp only [Nat.sub_self, Nat.zero_add] at a e
      omega
    rcases bit t 1 with h | h
    · exact h
    · exfalso
      obtain ⟨s, rfl⟩ : ∃ s, t = s+2 := ⟨t-2, by omega⟩
      obtain ⟨x, y⟩ := st (s+1) (by omega) h
      obtain ⟨_, z⟩ := st s (by omega) x
      have a := hm s (by omega); have b : m (s+1) = m (s+2) + S := hm (s+1) (by omega); have c := le s (by omega)
      have k1 := (mark (s+2) (by omega)).1
      have k0 := (mark (s+1) (by omega)).1
      simp only [u, Nat.sub_zero] at y z
      rw [show s+1+1 = s+2 by omega] at y
      rw [show m (s+2) + S = m (s+1) by omega, y] at k1
      rw [show m (s+1) + S = m s by omega, z] at k0
      have l := congrArg Run.len (fz (m (s+1)) (by omega)).1
      simp only [own] at l
      rw [k1, z, show m (s+1) + S = m s by omega] at l
      have k : (g (m s + 1)).len = 3 := by
        apply Classical.byContradiction; intro x; rw [ite_eq_right x] at l; split at l <;> omega
      have p := frozen_law hg (fz (m s) (by omega))
      have q := frozen_law hg (fz (m s + 1) (by omega))
      have bb (i) : flag S g i = 0 ∨ flag S g i = 1 := by unfold flag; split <;> simp
      have := bb (m s); have := bb (m s + 1); have := bb (m s + 1 + 1)
      omega
  by_cases S1 : S = 1
  · subst S1; have := C1 2 (by omega) (by omega); have := ES 2 (by omega); omega
  -- column 2 is 0
  have C2 (t) (h2 : 3 ≤ t) (ht : t+1 < 2*S+6) : E t 2 = 0 := by
    obtain ⟨s, rfl⟩ : ∃ s, t = s+1 := ⟨t-1, by omega⟩
    have a := R1 s 1 (by omega) (by omega) (by omega)
    have b := R1 s 2 (by omega) (by omega) (by omega)
    have c := C1 s (by omega) (by omega)
    have d := R3 (s+1) 1 (by omega) (by omega) (C1 (s+1) (by omega) ht)
    have e := E0 s (by omega)
    simp only [Nat.sub_self, Nat.reduceSub, Nat.reduceAdd] at a b d
    exact off _ _ (by omega)
  by_cases S2 : S = 2
  · subst S2; have := C2 3 (by omega) (by omega); have := ES 3 (by omega); omega
  -- the columns 3, 5, 7, … alternate
  have alt (n) : 2*n+3 ≤ S → ∀ t, 4*n+4 ≤ t → t+2 < 2*S+6 →
      E t (2*n+2) = 0 ∧ E t (2*n+3) + E (t+1) (2*n+3) = 1 := by
    induction n with
    | zero =>
      intro _ t h4 ht
      have a := R1 t 2 (by omega) (by omega) (by omega)
      have b := R1 t 3 (by omega) (by omega) (by omega)
      have c1 := C1 t (by omega) (by omega)
      have c2 := C2 t (by omega) (by omega)
      have d := R3 (t+1) 2 (by omega) (by omega) (C2 (t+1) (by omega) (by omega))
      simp only [Nat.reduceSub, Nat.reduceAdd] at a b d
      refine ⟨c2, ?_⟩
      show E t 3 + E (t+1) 3 = 1
      rcases bit t 3 with x | x
      · have := on (t+1) 3 (by omega); omega
      · have := off (t+1) 3 (by omega); omega
    | succ n ih =>
      intro hS' t h4 ht
      have ih := ih (by omega)
      generalize hd : 2*n+3 = d at ih
      rw [show 2*n+2 = d-1 by omega] at ih
      rw [show 2*(n+1)+2 = d+1 by omega, show 2*(n+1)+3 = d+2 by omega]
      -- a 0 in column d has a 0 beside it
      have side (s) (h1 : 4*n+5 ≤ s) (h2 : s+1 < 2*S+6) (z : E s d = 0) : E s (d+1) = 0 := by
        obtain ⟨r, rfl⟩ : ∃ r, s = r+1 := ⟨s-1, by omega⟩
        obtain ⟨i1, i2⟩ := ih r (by omega) (by omega)
        have a := R1 r d (by omega) (by omega) (by omega)
        have b := R1 r (d+1) (by omega) (by omega) (by omega)
        have c := R3 (r+1) d (by omega) (by omega) z
        have := bit r (d+1)
        simp only [Nat.add_sub_cancel] at b
        exact off _ _ (by omega)
      have zero (s) (h1 : 4*n+6 ≤ s) (h2 : s+1 < 2*S+6) : E s (d+1) = 0 := by
        rcases bit s d with z | z
        · exact side s (by omega) h2 z
        · obtain ⟨r, rfl⟩ : ∃ r, s = r+1 := ⟨s-1, by omega⟩
          obtain ⟨i1, i2⟩ := ih r (by omega) (by omega)
          have a := R1 r d (by omega) (by omega) (by omega)
          have b := R1 r (d+1) (by omega) (by omega) (by omega)
          have c := side r (by omega) (by omega) (by omega)
          have e := on' _ _ z
          have f := R4 (r+1) d (by omega) (by omega)
          simp only [Nat.add_sub_cancel] at b
          exact off _ _ (by omega)
      have two (s) (h1 : 4*n+6 ≤ s) (h2 : s+2 < 2*S+6) :
          (E s d = 1 → E (s+1) (d+2) = 0) ∧
          (E s d = 0 → E s (d+2) = 0 → E (s+1) (d+2) = 1) := by
        have a := R1 s (d+1) (by omega) (by omega) (by omega)
        have b := R1 s (d+2) (by omega) (by omega) (by omega)
        have c := R3 (s+1) (d+1) (by omega) (by omega) (zero (s+1) (by omega) (by omega))
        have z := zero s h1 (by omega)
        have := bit s (d+2)
        simp only [Nat.add_sub_cancel, show d+2-1 = d+1 by omega] at a b
        rw [show d+1+1 = d+2 by omega] at c
        exact ⟨fun _ => off _ _ (by omega), fun _ _ => on _ _ (by omega)⟩
      have eq (s) (h1 : 4*n+8 ≤ s) (h2 : s+1 < 2*S+6) : E s (d+2) = E s d := by
        obtain ⟨r, rfl⟩ : ∃ r, s = r+2 := ⟨s-2, by omega⟩
        have i1 := (ih r (by omega) (by omega)).2
        have i2 := (ih (r+1) (by omega) (by omega)).2
        have t1 := two r (by omega) (by omega)
        have t2 := two (r+1) (by omega) (by omega)
        rw [show r+1+1 = r+2 by omega] at i2 t2
        rcases bit (r+1) d with z | z
        · rw [t2.2 z (t1.1 (by omega))]; omega
        · rw [t2.1 z]; omega
      refine ⟨zero t (by omega) (by omega), ?_⟩
      rw [eq t (by omega) (by omega), eq (t+1) (by omega) (by omega)]
      exact (ih t (by omega) (by omega)).2
  have last := alt ((S-3)/2) (by omega) (4*((S-3)/2)+4) (Nat.le_refl _) (by omega)
  have e1 := ES (4*((S-3)/2)+4) (by omega)
  have e2 := ES (4*((S-3)/2)+4+1) (by omega)
  by_cases odd : S % 2 = 1
  · rw [show 2*((S-3)/2)+3 = S by omega] at last; omega
  · -- S is even: the column behind the last alternating one is 0
    generalize hd : 2*((S-3)/2)+3 = d at last
    have hS' : S = d+1 := by omega
    have al := alt ((S-3)/2) (by omega)
    rw [hd, show 2*((S-3)/2)+2 = d-1 by omega] at al
    -- a row with a 1 in column d, and the row after it
    have fin (s) (h1 : 4*((S-3)/2)+4 ≤ s) (h2 : s+2 < 2*S+6) (z : E s d = 1) : False := by
      obtain ⟨i1, i2⟩ := al s h1 h2
      have a := R1 s d (by omega) (by omega) (by omega)
      have b := R1 s (d+1) (by omega) (by omega) (by omega)
      have c := R3 (s+1) d (by omega) (by omega) (by omega)
      have e := on' _ _ (ES (s+1) (by omega))
      have f := bit s (d+1)
      rw [hS'] at e
      simp only [Nat.add_sub_cancel] at b
      omega
    rcases bit (4*((S-3)/2)+4) d with z | z
    · exact fin (4*((S-3)/2)+4+1) (by omega) (by omega) (by omega)
    · exact fin _ (Nat.le_refl _) (by omega) z

/-- **Lemma 6.** After a loss, `2*S+12` steps in a row do not all lose just `S` runs. -/
theorem few_neutral {S : Nat} {f : Nat → Run} (hS : 1 ≤ S) (hf : GoodRow f) (b : Nat → Nat)
    (ends : ∀ t, t ≤ 2*S+13 → EndAt S (later S f t) (b t)) (first : b 1 < b 0) :
    ¬ ∀ t, 1 ≤ t → t ≤ 2*S+12 → b t = b (t+1) + S := by
  intro neu
  have dec (t : Nat) (ht : t ≤ 2*S+12) : b (t+1) < b t := by
    by_cases e : t = 0
    · subst e; exact first
    · have := neu t (by omega) ht; omega
  have N (t : Nat) (ht : t+2 ≤ 2*S+13) : Chg S (later S f (t+1)) (b (t+1)) (b (t+1) + 2) ∧
      (later S f (t+2) (b (t+1) + 2)).len = 1 ∧ Ins (later S f (t+1)) S (b (t+1) + 1) ∧
      (later S f t (b (t+1) + S + 2)).len = (later S f t (b (t+1) + 2)).digit := by
    rcases next_loss hS (ends t (by omega)) (ends (t+1) (by omega)) (ends (t+2) (by omega))
      (dec t (by omega)) with x | ⟨_, c, l, i, o⟩
    · have := neu (t+1) (by omega) (by omega); rw [show t+1+1 = t+2 by omega] at this; omega
    · exact ⟨c, l, i, o⟩
  -- everything can be read in the row at time 1
  have mono (t : Nat) : 1 ≤ t → t ≤ 2*S+13 → b t ≤ b 1 := by
    induction t with
    | zero => omega
    | succ t ih =>
      intro _ h
      by_cases e : t = 0
      · subst e; exact Nat.le_refl _
      · have := ih (by omega) (by omega); have := dec t (by omega); omega
  have read (t : Nat) : t+2 ≤ 2*S+13 → ∀ i, i ≤ b (t+1) + 1 →
      later S f (t+2) i = later S f 1 i := by
    induction t with
    | zero =>
      intro h i hi
      exact run_eq ((ends 1 (by omega)).digit i hi) ((N 0 h).1.same i (by omega))
    | succ t ih =>
      intro h i hi
      have := dec (t+1) (by omega)
      rw [← ih (by omega) i (by rw [show t+1+1 = t+2 by omega] at *; omega)]
      exact run_eq ((ends (t+2) (by omega)).digit i hi) ((N (t+1) h).1.same i (by omega))
  apply no_marks (B := b 1) hS (hf.later 1) (ends 1 (by omega)).frozen (fun t => b (t+4) + 2)
  · have := neu 1 (by omega) (by omega); have := neu 2 (by omega) (by omega)
    have := neu 3 (by omega) (by omega)
    simp only [Nat.zero_add, Nat.reduceAdd] at *; omega
  · intro t ht
    have := neu (t+4) (by omega) (by omega)
    rw [show t+1+4 = t+4+1 by omega]; omega
  · intro t _; omega
  · intro t ht
    have a := N (t+3) (by omega)
    have p := N (t+2) (by omega)
    have n1 := neu (t+3) (by omega) (by omega)
    have n2 := neu (t+2) (by omega) (by omega)
    rw [show t+3+1 = t+4 by omega] at a n1
    rw [show t+2+1 = t+3 by omega, show t+2+2 = t+4 by omega] at p
    rw [show t+2+1 = t+3 by omega] at n2
    have r3 := read (t+1) (by omega)
    have r4 := read (t+2) (by omega)
    rw [show t+1+2 = t+3 by omega, show t+1+1 = t+2 by omega] at r3
    rw [show t+2+2 = t+4 by omega, show t+2+1 = t+3 by omega] at r4
    obtain ⟨_, _, ins, old⟩ := a
    have one := p.2.1
    rw [show b (t+3) + 2 = b (t+4) + 1 + S + 1 by omega] at one
    unfold Ins at ins
    rw [one, r4 _ (by omega), show b (t+4) + 1 + 1 = b (t+4) + 2 by omega, r4 _ (by omega)] at ins
    rw [r3 _ (by omega), r3 _ (by omega)] at old
    rw [show b (t+4) + 2 + S = b (t+4) + S + 2 by omega,
      show b (t+4) + 2 - 1 = b (t+4) + 1 by omega]
    exact ⟨old, fun x => ins.2 x.symm, fun x => ins.1 x.symm⟩

/-- **The right end in the long run.** After a first loss, `r` more steps lose at least `S*r`
runs, and one more for every `2*S+12` steps. -/
theorem right_loss {S : Nat} {f : Nat → Run} (hS : 1 ≤ S) (hf : GoodRow f) (b : Nat → Nat)
    (r : Nat) (ends : ∀ t, t ≤ r+1 → EndAt S (later S f t) (b t)) (first : b 1 < b 0) :
    b (1+r) + S*r + r/(2*S+12) ≤ b 1 := by
  have dec (t : Nat) : t ≤ r → b (t+1) < b t := by
    induction t with
    | zero => intro _; exact first
    | succ t ih =>
      intro h
      rcases next_loss hS (ends t (by omega)) (ends (t+1) (by omega)) (ends (t+2) (by omega))
        (ih (by omega)) with x | ⟨x, _⟩
      · rw [show t+1+1 = t+2 by omega]; omega
      · rw [show t+1+1 = t+2 by omega]; omega
  have one (t : Nat) (h1 : 1 ≤ t) (h2 : t ≤ r) : b t = b (t+1)+S+1 ∨ b t = b (t+1)+S := by
    obtain ⟨s, rfl⟩ : ∃ s, t = s+1 := ⟨t-1, by omega⟩
    rcases next_loss hS (ends s (by omega)) (ends (s+1) (by omega)) (ends (s+2) (by omega))
      (dec s (by omega)) with x | ⟨x, _⟩
    · exact Or.inl x
    · exact Or.inr x
  have plain (t n : Nat) (h1 : 1 ≤ t) : t+n ≤ r+1 → b (t+n) + S*n ≤ b t := by
    induction n with
    | zero => intro _; simp
    | succ n ih =>
      intro h
      have := ih (by omega); have := one (t+n) (by omega) (by omega)
      rw [Nat.mul_succ, show t+(n+1) = t+n+1 by omega]; omega
  have win (t : Nat) (h1 : 1 ≤ t) (h : t+(2*S+12) ≤ r+1) :
      b (t+(2*S+12)) + S*(2*S+12) + 1 ≤ b t := by
    apply Classical.byContradiction; intro no
    obtain ⟨s, rfl⟩ : ∃ s, t = s+1 := ⟨t-1, by omega⟩
    refine few_neutral hS (hf.later s) (fun n => b (s+n))
      (fun n hn => by rw [← later_add]; exact ends _ (by omega)) (dec s (by omega)) ?_
    intro n n1 n2
    obtain ⟨k, rfl⟩ : ∃ k, n = k+1 := ⟨n-1, by omega⟩
    rcases one (s+(k+1)) (by omega) (by omega) with x | x
    · exfalso
      obtain ⟨l, hl⟩ : ∃ l, 2*S+12 = k+1+l := ⟨2*S+12-(k+1), by omega⟩
      have p1 := plain (s+1) k (by omega) (by omega)
      have p2 := plain (s+(k+1)+1) l (by omega) (by omega)
      rw [hl, Nat.mul_add, Nat.mul_succ] at no
      rw [show s+1+k = s+(k+1) by omega] at p1
      rw [show s+(k+1)+1+l = s+1+(k+1+l) by omega] at p2
      omega
    · exact x
  have all (n : Nat) : ∀ t, 1 ≤ t → t+n ≤ r+1 → b (t+n) + S*n + n/(2*S+12) ≤ b t := by
    induction n using Nat.strongRecOn with
    | _ n ih =>
      intro t h1 h
      by_cases lt : n < 2*S+12
      · rw [Nat.div_eq_of_lt lt]; exact plain t n h1 h
      · obtain ⟨k, rfl⟩ : ∃ k, n = k+(2*S+12) := ⟨n-(2*S+12), by omega⟩
        have w := win t h1 (by omega)
        have i := ih k (by omega) (t+(2*S+12)) (by omega) (by omega)
        rw [Nat.add_div_right _ (by omega : 0 < 2*S+12), Nat.mul_add,
          show t+(k+(2*S+12)) = t+(2*S+12)+k by omega]
        omega
  exact all r 1 (Nat.le_refl _) (by omega)

/-! ### Where long stretches come from -/

/-- The runs `a` to `b` are a stretch: frozen, and it cannot be made longer. -/
structure Stretch (S : Nat) (f : Nat → Run) (a b : Nat) : Prop where
  le : a ≤ b
  frozen : ∀ i, a ≤ i → i ≤ b → Frozen S f i
  left : a = 0 ∨ ¬ Frozen S f (a-1)
  right : ¬ Frozen S f (b+1)

/-- **Lemma 7.** Let `c` to `d` be a stretch after a step, with at least `2*endB S+S+2` runs.
Then it is the stretch around the runs `a` to `b-S-1` of a stretch `a` to `b` before the step,
and these runs are all still there and frozen. -/
theorem parent {S c d : Nat} {f : Nat → Run} (hf : GoodRow f)
    (finite : ∀ n, ∃ i, n ≤ i ∧ ¬ Frozen S f i) (J : Stretch S (next S f) c d)
    (long : c + 2*endB S + S + 1 ≤ d) :
    ∃ a b, Stretch S f a b ∧ a+S+1 ≤ b ∧ ∀ i, a ≤ i → i+S+1 ≤ b →
      next S f (pos f S i) = f i ∧ c ≤ pos f S i ∧ pos f S i ≤ d := by
  have old := frozen_piece hf (lo := c) (hi := d+1) (fun p x y => J.frozen p x (by omega))
  obtain ⟨j, pj, fj⟩ := old (c+endB S) (by omega) (by omega)
  have mono {x y : Nat} (h : pos f S x < pos f S y) : x < y := by
    apply Nat.lt_of_not_le; intro l; have := pos_mono f S l; omega
  have core (n : Nat) : n ≤ S+1 → Frozen S f (j+n) ∧ pos f S (j+n) = c+endB S+n := by
    induction n with
    | zero => intro _; exact ⟨fj, pj.symm⟩
    | succ n ih =>
      intro h
      obtain ⟨f1, p1⟩ := ih (by omega)
      have p2 : pos f S (j+n+1) = c+endB S+(n+1) := by
        rw [pos_succ, ite_eq_right f1.2]; omega
      obtain ⟨k, pk, fk⟩ := old (c+endB S+(n+1)) (by omega) (by omega)
      have : k = j+n+1 := by
        rcases Nat.lt_trichotomy k (j+n+1) with l | l | l
        · have := pos_mono f S (Nat.le_of_lt l); omega
        · exact l
        · have := pos_mono f S (Nat.le_of_lt l); omega
      subst this; exact ⟨fk, p2⟩
  -- the stretch around these runs
  obtain ⟨e, ⟨e1, e2⟩, emin⟩ := least _ (finite j)
  have ebig : j+S+1 < e := by
    apply Nat.lt_of_not_le; intro l
    have := (core (e-j) (by omega)).1
    rw [show j+(e-j) = e by omega] at this; exact e2 this
  obtain ⟨n, ⟨n1, n2⟩, nmin⟩ := least (fun n => n ≤ j ∧ (n = j ∨ ¬ Frozen S f (j-n-1)))
    ⟨j, Nat.le_refl _, Or.inl rfl⟩
  have fr (i : Nat) (h1 : j-n ≤ i) (h2 : i < e) : Frozen S f i := by
    apply Classical.byContradiction; intro x
    by_cases l : j ≤ i
    · exact emin i h2 ⟨l, x⟩
    · exact nmin (j-i-1) (by omega) ⟨by omega, Or.inr (by rwa [show j-(j-i-1)-1 = i by omega])⟩
  refine ⟨j-n, e-1, ⟨by omega, fun i x y => fr i x (by omega), ?_, ?_⟩, by omega, ?_⟩
  · rcases n2 with h | h
    · left; omega
    · right; exact h
  · rwa [show e-1+1 = e by omega]
  have pr (i k : Nat) (h1 : j-n ≤ i) (h2 : i+k ≤ e) : pos f S (i+k) = pos f S i + k :=
    pos_run k fun l x y => (fr l (by omega) (by omega)).2
  have st (i : Nat) (h1 : j-n ≤ i) (h2 : i < e) : next S f (pos f S i) = f i := by
    rw [next_own]; exact (fr i h1 h2).1
  have fy (i : Nat) (h1 : j-n ≤ i) (h2 : i+S+1 < e) : Frozen S (next S f) (pos f S i) := by
    have s (k : Nat) (h : k ≤ S+1) : next S f (pos f S i + k) = f (i+k) := by
      rw [← pr i k h1 (by omega)]; exact st _ (by omega) (by omega)
    exact (fr i h1 (by omega)).congr (s 0 (by omega)) (by rw [s 1 (by omega)])
      (by rw [s S (by omega)]) (by rw [Nat.add_assoc, s (S+1) (by omega), Nat.add_assoc])
  intro i h1 h2
  have pj' : pos f S j = c+endB S := pj.symm
  refine ⟨st i h1 (by omega), ?_, ?_⟩
  · apply Nat.le_of_not_lt; intro l
    have ij : i < j := mono (by omega)
    have p := pr i (j-i) h1 (by omega)
    rw [show i+(j-i) = j by omega] at p
    have q := pr i (c-1-pos f S i) h1 (by omega)
    rcases J.left with z | z
    · omega
    · apply z
      have := fy (i+(c-1-pos f S i)) (by omega) (by omega)
      rwa [q, show pos f S i + (c-1-pos f S i) = c-1 by omega] at this
  · apply Nat.le_of_not_lt; intro l
    have ij : j < i := mono (by omega)
    have p := pr j (i-j) (by omega) (by omega)
    rw [show j+(i-j) = i by omega] at p
    have q := pr j (d+1-pos f S j) (by omega) (by omega)
    apply J.right
    have := fy (j+(d+1-pos f S j)) (by omega) (by omega)
    rwa [q, show pos f S j + (d+1-pos f S j) = d+1 by omega] at this

end Slipped
