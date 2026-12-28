import Ends
/-!
# Runs that wait for ever (section 4 of PROOF.md)

`Endless S x`: every step of the row `x`, for ever, is a wait step for place 0. This is the set
`K` of PROOF.md. `slow_or_fast` is Proposition 8: if there are such rows, then either all of them
insert at least `T*(S+1)` runs in the first `T` steps, for one `T`, or one of them is the same
again after `P` steps, with at most `P*S` insertions, and is frozen far out. `two_rows_exist`
adds Proposition 9.

PROOF.md takes the best rate `r`, a real number. Here whole numbers are enough. If the active
part of a row runs away, a limit of later rows inserts one run fewer in every five steps
(`descend`). This cannot go on, as each step inserts a run.
-/
namespace Slipped

/-! ### What a step depends on -/

section Agree
variable {S : Nat} {f g : Nat → Run}

theorem out_agree {n : Nat} (h : ∀ i, i < n+S+1 → f i = g i) : out f S n = out g S n := by
  have bl (i : Nat) (hi : i < n) : block f S i = block g S i := by
    have a := h i (by omega); have b := h (i+1) (by omega)
    have c := h (i+S) (by omega); have d := h (i+S+1) (by omega)
    have e : Ins f S i ↔ Ins g S i := by unfold Ins; rw [a, b, d]
    unfold block own
    by_cases u : Ins g S i
    · rw [ite_eq_left (e.mpr u), ite_eq_left u, a, c, d]
    · rw [ite_eq_right (fun v => u (e.mp v)), ite_eq_right u, a, c, d]
  have : ∀ m, m ≤ n → out f S m = out g S m := by
    intro m
    induction m with
    | zero => intro _; rfl
    | succ m ih => intro hm; rw [out_succ, out_succ, ih (by omega), bl m (by omega)]
  exact this n (Nat.le_refl _)

theorem next_agree {L : Nat} (h : ∀ i, i < L+S+1 → f i = g i) (q : Nat) (hq : q < L) :
    next S f q = next S g q := by
  unfold next; rw [out_agree fun i hi => h i (by omega)]

theorem later_agree {L t : Nat} (h : ∀ i, i < L + t*(S+1) → f i = g i) (q : Nat) (hq : q < L) :
    later S f t q = later S g t q := by
  induction t generalizing L q with
  | zero => exact h q (by omega)
  | succ t ih =>
    refine next_agree (L := L) (fun i hi => ?_) q hq
    exact ih (L := L+S+1) (fun j hj => h j (by rw [Nat.succ_mul]; omega)) i hi
end Agree

/-! ### A row that begins further on -/

def drop (a : Nat) (f : Nat → Run) (i : Nat) : Run := f (a+i)

section Drop
variable {S : Nat} {f : Nat → Run}

theorem GoodRow.drop (h : GoodRow f) (a : Nat) : GoodRow (drop a f) :=
  ⟨fun _ => h.digit _, fun _ => h.len _, fun i => h.ne (a+i)⟩

theorem ins_drop (a i : Nat) : Ins (drop a f) S i ↔ Ins f S (a+i) := by
  unfold Ins drop; rw [show a+(i+S+1) = a+i+S+1 by omega, show a+(i+1) = a+i+1 by omega]

theorem own_drop (a i : Nat) : own (drop a f) S i = own f S (a+i) := by
  unfold own drop; rw [show a+(i+S+1) = a+i+S+1 by omega, show a+(i+S) = a+i+S by omega]

theorem pos_drop (a i : Nat) : pos f S a + pos (drop a f) S i = pos f S (a+i) := by
  induction i with
  | zero => rfl
  | succ i ih =>
    rw [pos_succ, show a+(i+1) = a+i+1 by omega, pos_succ, ← ih]
    simp only [ins_drop]; omega

theorem next_drop (a : Nat) : next S (drop a f) = drop (pos f S a) (next S f) := by
  funext q
  obtain ⟨j, e | ⟨hi, e⟩⟩ := cover S (drop a f) q
  · show _ = next S f (pos f S a + q)
    rw [e, next_own, pos_drop, next_own, own_drop]
  · show _ = next S f (pos f S a + q)
    rw [e, next_ins S _ j hi, ← Nat.add_assoc, pos_drop, next_ins S f _ ((ins_drop a j).mp hi)]
    unfold drop; rw [show a+(j+S+1) = a+j+S+1 by omega]

theorem later_drop (a t : Nat) : ∃ p, a ≤ p ∧ later S (drop a f) t = drop p (later S f t) := by
  induction t with
  | zero => exact ⟨a, Nat.le_refl _, rfl⟩
  | succ t ih =>
    obtain ⟨p, h, e⟩ := ih
    refine ⟨pos (later S f t) S p, Nat.le_trans h (lt_pos S _ p), ?_⟩
    show next S (later S (drop a f) t) = _
    rw [e, next_drop]; rfl

theorem Frozen.undrop {a i : Nat} (h : Frozen S (drop a f) i) : Frozen S f (a+i) :=
  ⟨by rw [← own_drop]; exact h.1, fun x => h.2 ((ins_drop a i).mpr x)⟩

/-- If run `i` is not frozen, then in five steps a run is inserted at place `L` or behind it,
for every `L` well before `i`. -/
theorem moves (hf : GoodRow f) {i L : Nat} (nf : ¬ Frozen S f i) (hL : L + endA S ≤ i) :
    ∃ t, t < 5 ∧ ∃ j, L ≤ j ∧ Ins (later S f t) S j := by
  apply Classical.byContradiction; intro no
  apply nf
  have := quiet_piece (L := (i-L)+endA S+1) (hf.drop L) (fun t ht k _ ins => by
    obtain ⟨p, hp, e⟩ := later_drop (S := S) (f := f) L t
    rw [e, ins_drop] at ins
    exact no ⟨t, ht, p+k, by omega, ins⟩) (i-L) (by omega) (by omega)
  have := this.undrop
  rwa [show L+(i-L) = i by omega] at this
end Drop

/-! ### Counting insertions -/

/-- The insertions behind the first `L` runs in each of the first `n` steps. -/
def cnt (S : Nat) (x : Nat → Run) (n L : Nat) : Nat :=
  total (fun t => inserted S (later S x t) L) n

theorem total_split (g : Nat → Nat) (t n : Nat) :
    total g (t+n) = total g t + total (fun s => g (t+s)) n := by
  induction n with
  | zero => rfl
  | succ n ih => rw [← Nat.add_assoc]; simp only [total]; rw [ih]; omega

theorem total_le {g h : Nat → Nat} {n : Nat} (le : ∀ t, t < n → g t ≤ h t) :
    total g n ≤ total h n := by
  induction n with
  | zero => exact Nat.le_refl _
  | succ n ih => have := ih fun t ht => le t (by omega); have := le n (by omega); simp only [total]; omega

theorem total_eq {g h : Nat → Nat} {n : Nat} (e : ∀ t, t < n → g t = h t) :
    total g n = total h n :=
  Nat.le_antisymm (total_le fun t ht => Nat.le_of_eq (e t ht))
    (total_le fun t ht => Nat.le_of_eq (e t ht).symm)

/-- If `h` is more than `g` at least once in every five steps, the sums drift apart. -/
theorem total_gap {g h : Nat → Nat} (le : ∀ t, g t ≤ h t) (n : Nat)
    (more : ∀ s, s+5 ≤ n → ∃ t, t < 5 ∧ g (s+t) + 1 ≤ h (s+t)) :
    total g n + n/5 ≤ total h n := by
  induction n using Nat.strongRecOn with
  | _ n ih =>
    by_cases c : n < 5
    · rw [Nat.div_eq_of_lt c]; exact total_le fun t _ => le t
    · obtain ⟨m, rfl⟩ : ∃ m, n = m+5 := ⟨n-5, by omega⟩
      have i := ih m (by omega) fun s hs => more s (by omega)
      obtain ⟨t, ht, e⟩ := more m (Nat.le_refl _)
      have a := le m; have b := le (m+1); have c := le (m+2); have d := le (m+3); have f := le (m+4)
      have five (u : Nat → Nat) :
          total u (m+5) = total u m + u m + u (m+1) + u (m+2) + u (m+3) + u (m+4) := rfl
      rw [five, five]
      have : t = 0 ∨ t = 1 ∨ t = 2 ∨ t = 3 ∨ t = 4 := by omega
      rcases this with rfl | rfl | rfl | rfl | rfl <;> (try simp only [Nat.add_zero] at e) <;> omega

theorem cnt_add (S : Nat) (x : Nat → Run) (n m L : Nat) :
    cnt S x (n+m) L = cnt S x n L + cnt S (later S x n) m L := by
  unfold cnt; rw [total_split]; simp only [later_add]

theorem cnt_mono (S : Nat) (x : Nat → Run) (n : Nat) {L M : Nat} (h : L ≤ M) :
    cnt S x n L ≤ cnt S x n M := total_le fun _ _ => inserted_mono S _ h

theorem inserted_succ (S : Nat) (f : Nat → Run) (L : Nat) :
    inserted S f (L+1) = inserted S f L + if Ins f S L then 1 else 0 := by
  have := lt_pos S f L; unfold inserted; rw [pos_succ]; omega

/-! ### The frozen tail -/

/-- All runs from place `m` on are frozen. -/
def From (S : Nat) (f : Nat → Run) (m : Nat) : Prop := ∀ i, m ≤ i → Frozen S f i

section Tail
variable {S : Nat} {f : Nat → Run} {m : Nat}

theorem From.inserted (h : From S f m) (L : Nat) : inserted S f L ≤ inserted S f m := by
  rcases Nat.le_total L m with l | l
  · exact inserted_mono S f l
  · obtain ⟨k, rfl⟩ : ∃ k, L = m+k := ⟨L-m, by omega⟩
    clear l
    induction k with
    | zero => exact Nat.le_refl _
    | succ k ih => rw [← Nat.add_assoc, inserted_succ, ite_eq_right (h _ (by omega)).2]; exact ih

theorem From.stay (h : From S f m) (k : Nat) : next S f (pos f S m + k) = f (m+k) := by
  rw [← pos_run k fun i x _ => (h i x).2, next_own]; exact (h _ (by omega)).1

theorem From.next (h : From S f m) : From S (next S f) (pos f S m) := by
  intro i hi
  obtain ⟨k, rfl⟩ : ∃ k, i = pos f S m + k := ⟨i - pos f S m, by omega⟩
  refine (h (m+k) (by omega)).congr (h.stay k) ?_ ?_ ?_
  · rw [Nat.add_assoc, h.stay, Nat.add_assoc]
  · rw [Nat.add_assoc, h.stay, Nat.add_assoc]
  · rw [show pos f S m + k + S + 1 = pos f S m + (k+S+1) by omega, h.stay,
      show m + (k+S+1) = m+k+S+1 by omega]

/-- `m` is the first place of the frozen tail, and not the first place of the row. -/
structure TailAt (S : Nat) (f : Nat → Run) (m : Nat) : Prop where
  one : 1 ≤ m
  tail : From S f m
  before : ¬ Frozen S f (m-1)

theorem TailAt.le (h : TailAt S f m) {k : Nat} (hk : From S f k) : m ≤ k :=
  Nat.le_of_not_lt fun l => h.before (hk _ (by have := h.one; omega))

theorem TailAt.exists (ins : Ins f S 0) (h : ∃ m, From S f m) : ∃ m, TailAt S f m := by
  obtain ⟨m, hm, mn⟩ := least _ h
  have one : 1 ≤ m := by
    apply Nat.le_of_not_lt; intro l; exact (hm 0 (by omega)).2 ins
  refine ⟨m, one, hm, fun fz => mn (m-1) (by omega) fun i hi => ?_⟩
  by_cases e : i = m-1
  · subst e; exact fz
  · exact hm i (by omega)
end Tail

/-- Every step is a wait step for place 0. -/
def Endless (S : Nat) (x : Nat → Run) : Prop := GoodRow x ∧ ∀ t, Wait S (later S x t)

theorem Endless.later {S : Nat} {x : Nat → Run} (h : Endless S x) (n : Nat) :
    Endless S (later S x n) :=
  ⟨h.1.later n, fun t => by rw [← later_add]; exact h.2 _⟩

/-- If only finitely many runs are inserted in five steps, the row ends in a frozen tail. -/
theorem from_exists {S : Nat} {f : Nat → Run} (hf : GoodRow f) {b : Nat}
    (few : ∀ L, cnt S f 5 L ≤ b) : ∃ m, From S f m := by
  have quiet (t : Nat) (ht : t < 5) : ∃ m, ∀ i, m ≤ i → ¬ Ins (later S f t) S i := by
    apply Classical.byContradiction; intro no
    have more : ∀ n, ∃ L, n ≤ inserted S (later S f t) L := by
      intro n
      induction n with
      | zero => exact ⟨0, Nat.zero_le _⟩
      | succ n ih =>
        obtain ⟨L, hL⟩ := ih
        have : ∃ i, L ≤ i ∧ Ins (later S f t) S i := by
          apply Classical.byContradiction; intro x
          exact no ⟨L, fun i hi ins => x ⟨i, hi, ins⟩⟩
        obtain ⟨i, hi, ins⟩ := this
        have := inserted_mono S (later S f t) hi
        exact ⟨i+1, by rw [inserted_succ, ite_eq_left ins]; omega⟩
    obtain ⟨L, hL⟩ := more (b+1)
    have := few L
    have : inserted S (later S f t) L ≤ cnt S f 5 L := by
      have h5 : cnt S f 5 L = 0 + inserted S (later S f 0) L + inserted S (later S f 1) L +
        inserted S (later S f 2) L + inserted S (later S f 3) L + inserted S (later S f 4) L := rfl
      rw [h5]
      have : t = 0 ∨ t = 1 ∨ t = 2 ∨ t = 3 ∨ t = 4 := by omega
      rcases this with rfl | rfl | rfl | rfl | rfl <;> omega
    omega
  have all : ∀ n, n ≤ 5 → ∃ m, ∀ t, t < n → ∀ i, m ≤ i → ¬ Ins (Slipped.later S f t) S i := by
    intro n
    induction n with
    | zero => intro _; exact ⟨0, fun t ht => by omega⟩
    | succ n ih =>
      intro hn
      obtain ⟨m, hm⟩ := ih (by omega)
      obtain ⟨k, hk⟩ := quiet n (by omega)
      refine ⟨m+k, fun t ht i hi => ?_⟩
      by_cases e : t = n
      · subst e; exact hk i (by omega)
      · exact hm t (by omega) i (by omega)
  obtain ⟨m, hm⟩ := all 5 (Nat.le_refl _)
  refine ⟨m+endA S, fun i hi => Classical.byContradiction fun nf => ?_⟩
  obtain ⟨t, ht, j, hj, ins⟩ := moves hf nf hi
  exact hm t ht j hj ins

/-! ### Limits -/

theorem pigeon (B : Nat) (Q : Nat → Prop) (p : Nat → Nat) (inf : ∀ n, ∃ i, n ≤ i ∧ Q i)
    (lt : ∀ i, Q i → p i < B) : ∃ v, ∀ n, ∃ i, n ≤ i ∧ Q i ∧ p i = v := by
  induction B generalizing Q with
  | zero => obtain ⟨i, _, q⟩ := inf 0; exact absurd (lt i q) (by omega)
  | succ B ih =>
    by_cases h : ∀ n, ∃ i, n ≤ i ∧ Q i ∧ p i = B
    · exact ⟨B, h⟩
    · obtain ⟨n0, hn⟩ : ∃ n0, ∀ i, n0 ≤ i → Q i → p i ≠ B := by
        apply Classical.byContradiction; intro no
        apply h; intro n
        apply Classical.byContradiction; intro x
        exact no ⟨n, fun i hi q e => x ⟨i, hi, q, e⟩⟩
      obtain ⟨v, hv⟩ := ih (fun i => Q i ∧ n0 ≤ i)
        (fun n => by obtain ⟨i, hi, q⟩ := inf (n+n0); exact ⟨i, by omega, q, by omega⟩)
        (fun i q => by have := lt i q.1; have := hn i q.2 q.1; omega)
      exact ⟨v, fun n => by obtain ⟨i, hi, q, e⟩ := hv n; exact ⟨i, hi, q.1, e⟩⟩

/-- `y` is a limit of some of the rows `x i`. -/
def Limit (x : Nat → Nat → Run) (y : Nat → Run) : Prop :=
  ∀ L n, ∃ i, n ≤ i ∧ ∀ j, j < L → x i j = y j

/-- From any sequence of rows one can pick a subsequence that settles at each place. -/
theorem limit_exists (x : Nat → Nat → Run) (good : ∀ i, GoodRow (x i)) : ∃ y, Limit x y := by
  let Inf := fun Q : Nat → Prop => ∀ n, ∃ i, n ≤ i ∧ Q i
  have pick (Q : Nat → Prop) (h : Inf Q) (k : Nat) : ∃ v, Inf fun i => Q i ∧ x i k = v := by
    obtain ⟨d, hd⟩ := pigeon 4 Q (fun i => (x i k).digit) h
      (fun i _ => by have := (good i).digit k; omega)
    obtain ⟨l, hl⟩ := pigeon 4 _ (fun i => (x i k).len) hd
      (fun i _ => by have := (good i).len k; omega)
    refine ⟨⟨d, l⟩, fun n => ?_⟩
    obtain ⟨i, hi, ⟨q, e⟩, e'⟩ := hl n
    exact ⟨i, hi, q, run_eq e e'⟩
  let st : Nat → {Q : Nat → Prop // Inf Q} := fun n => Nat.rec ⟨fun _ => True, fun n => ⟨n, Nat.le_refl _, trivial⟩⟩
    (fun k s => ⟨fun i => s.1 i ∧ x i k = Classical.choose (pick s.1 s.2 k),
      Classical.choose_spec (pick s.1 s.2 k)⟩) n
  let y := fun k => Classical.choose (pick (st k).1 (st k).2 k)
  have same : ∀ n i, (st n).1 i → ∀ j, j < n → x i j = y j := by
    intro n
    induction n with
    | zero => intro i _ j hj; omega
    | succ n ih =>
      intro i h j hj
      have h' : (st n).1 i ∧ x i n = y n := h
      by_cases e : j = n
      · subst e; exact h'.2
      · exact ih i h'.1 j (by omega)
  refine ⟨y, fun L n => ?_⟩
  obtain ⟨i, hi, q⟩ := (st L).2 n
  exact ⟨i, hi, same L i q⟩

theorem Limit.later {S : Nat} {x : Nat → Nat → Run} {y : Nat → Run} (h : Limit x y) (T L n : Nat) :
    ∃ i, n ≤ i ∧ ∀ t, t ≤ T → ∀ j, j < L → later S (x i) t j = later S y t j := by
  obtain ⟨i, hi, e⟩ := h (L + T*(S+1)) n
  refine ⟨i, hi, fun t ht j hj => later_agree (L := L) (fun k hk => e k ?_) j hj⟩
  have := Nat.mul_le_mul_right (S+1) ht; omega

/-- A row that is close to rows that wait for ever waits for ever. -/
theorem Endless.closed {S : Nat} {y : Nat → Run} (h : ∀ T L, ∃ z, Endless S z ∧
    ∀ t, t ≤ T → ∀ j, j < L → Slipped.later S z t j = Slipped.later S y t j) : Endless S y := by
  refine ⟨⟨fun i => ?_, fun i => ?_, fun i => ?_⟩, fun t => ?_⟩
  · obtain ⟨z, g, e⟩ := h 0 (i+1)
    have := e 0 (by omega) i (by omega); change z i = y i at this; rw [← this]; exact g.1.digit i
  · obtain ⟨z, g, e⟩ := h 0 (i+1)
    have := e 0 (by omega) i (by omega); change z i = y i at this; rw [← this]; exact g.1.len i
  · obtain ⟨z, g, e⟩ := h 0 (i+2)
    have a := e 0 (by omega) i (by omega); have b := e 0 (by omega) (i+1) (by omega)
    change z i = y i at a; change z (i+1) = y (i+1) at b
    rw [← a, ← b]; exact g.1.ne i
  · obtain ⟨z, g, e⟩ := h (t+1) (S+2)
    have w := g.2 t
    have e0 := e t (by omega)
    have e1 (j : Nat) (hj : j < S+2) : next S (Slipped.later S z t) j =
      next S (Slipped.later S y t) j := e (t+1) (Nat.le_refl _) j hj
    refine ⟨?_, fun i hi => ?_⟩
    · have := w.1; unfold Ins at this ⊢
      rwa [e0 0 (by omega), e0 (0+S+1) (by omega), e0 (0+1) (by omega)] at this
    · rw [← e0 i (by omega), ← e1 i (by omega)]; exact w.2 i hi

/-! ### The tails at all times -/

section Active
variable {S : Nat} {x : Nat → Run} {a : Nat → Nat}

/-- The insertions of a whole step, if the frozen tail begins at `a t`. -/
def all (S : Nat) (x : Nat → Run) (a : Nat → Nat) (t : Nat) : Nat :=
  inserted S (later S x t) (a t)

theorem tails (h : Endless S x) (fr : ∀ t, ∃ m, From S (later S x t) m) :
    ∃ a : Nat → Nat, ∀ t, TailAt S (later S x t) (a t) := by
  have (t : Nat) : ∃ m, TailAt S (later S x t) m := TailAt.exists (h.2 t).1 (fr t)
  exact ⟨fun t => Classical.choose (this t), fun t => Classical.choose_spec (this t)⟩

theorem cnt_le_all (ta : ∀ t, TailAt S (later S x t) (a t)) (n L : Nat) :
    cnt S x n L ≤ total (all S x a) n := total_le fun t _ => (ta t).tail.inserted L

theorem all_eq_cnt (ta : ∀ t, TailAt S (later S x t) (a t)) (n : Nat) :
    ∃ L, cnt S x n L = total (all S x a) n := by
  have : ∃ L, ∀ t, t < n → a t ≤ L := by
    induction n with
    | zero => exact ⟨0, fun t ht => by omega⟩
    | succ n ih =>
      obtain ⟨L, hL⟩ := ih
      refine ⟨L + a n, fun t ht => ?_⟩
      by_cases e : t = n
      · subst e; omega
      · have := hL t (by omega); omega
  obtain ⟨L, hL⟩ := this
  exact ⟨L, total_eq fun t ht => Nat.le_antisymm ((ta t).tail.inserted L)
    (inserted_mono S _ (hL t ht))⟩
end Active

/-! ### The active part comes back -/

/-- What Proposition 8 looks for: a row that waits for ever, comes back after `P` steps, inserts
at most `P*S` runs in these steps, and is frozen far out. -/
def SlowRow (S : Nat) : Prop := ∃ R P, 1 ≤ P ∧ Endless S R ∧ later S R P = R ∧
  (∀ L, cnt S R P L ≤ P*S) ∧ ∃ m, From S R m

/-- Two rows with frozen tails from place `M` on that agree there and `S+1` places further. -/
structure Pair (S : Nat) (f g : Nat → Run) (M : Nat) : Prop where
  left : From S f M
  right : From S g M
  same : ∀ i, i < M+S+1 → f i = g i

theorem Pair.next {S M : Nat} {f g : Nat → Run} (h : Pair S f g M) :
    Pair S (next S f) (next S g) (pos f S M) := by
  have o := out_agree h.same
  have p : pos f S M = pos g S M := congrArg List.length o
  refine ⟨h.left.next, p ▸ h.right.next, fun i hi => ?_⟩
  by_cases l : i < pos f S M
  · rw [next_eq S f l, next_eq S g (p ▸ l), o]
  · obtain ⟨k, rfl⟩ : ∃ k, i = pos f S M + k := ⟨i - pos f S M, by omega⟩
    rw [h.left.stay, p, h.right.stay]; exact h.same _ (by omega)

theorem Pair.later {S M : Nat} {f g : Nat → Run} (h : Pair S f g M) (ef : Endless S f)
    (hM : 1 ≤ M) (n : Nat) : ∃ M', M+n ≤ M' ∧ Pair S (later S f n) (later S g n) M' := by
  induction n with
  | zero => exact ⟨M, Nat.le_refl _, h⟩
  | succ n ih =>
    obtain ⟨K, hK, p⟩ := ih
    refine ⟨_, ?_, p.next⟩
    have a := pos_mono (Slipped.later S f n) S (show 1 ≤ K by omega)
    rw [pos_succ, pos_zero, ite_eq_left (ef.2 n).1] at a
    omega

/-- A row that comes back after `P` steps does so with at most `P*S` insertions. -/
theorem slow {S P : Nat} {R : Nat → Run} (hS : 1 ≤ S) (h : Endless S R) (hP : later S R P = R)
    {m : Nat} (hm : From S R m) (L : Nat) : cnt S R P L ≤ P*S := by
  have fr : ∀ t, ∃ m, From S (later S R t) m := by
    intro t
    induction t with
    | zero => exact ⟨m, hm⟩
    | succ t ih => obtain ⟨k, hk⟩ := ih; exact ⟨_, hk.next⟩
  obtain ⟨b, tb⟩ := tails h fr
  have per (t : Nat) : later S R (P+t) = later S R t := by rw [later_add, hP]
  have pb (t : Nat) : b (P+t) = b t := by
    have u := tb (P+t); rw [per] at u
    exact Nat.le_antisymm (u.le (tb t).tail) ((tb t).le u.tail)
  have go (t : Nat) : b (t+1) ≤ pos (later S R t) S (b t) := (tb (t+1)).le (tb t).tail.next
  let g := fun t => pos (later S R t) S (b t) - b (t+1)
  have lg := left_gain (T := P+P) hS b g
    (fun t _ => ⟨(tb t).one, (tb t).before, fun i hi _ => (tb t).tail i hi⟩)
    (fun t _ => by have := go t; simp only [g]; omega)
    (fun t _ q hq _ => (tb (t+1)).tail q hq)
  have sum (n : Nat) : total g n + b n = total (all S R b) n + b 0 := by
    induction n with
    | zero => rfl
    | succ n ih =>
      have := go n; have := lt_pos S (later S R n) (b n)
      simp only [total, g, all, inserted] at *; omega
  have e := sum (P+P)
  rw [pb, show b P = b 0 from pb 0, total_split (all S R b)] at e
  have e2 : total (fun s => all S R b (P+s)) P = total (all S R b) P :=
    total_eq fun t _ => by simp only [all, per, pb]
  have := cnt_le_all tb P L
  rw [e2] at e
  rw [Nat.mul_add] at lg
  rw [Nat.mul_comm P S]; omega

/-- If the active part and `S+1` runs behind it come back, there is a slow row. -/
theorem comeback {S P v : Nat} {f : Nat → Run} (hS : 1 ≤ S) (h : Endless S f) (hP : 1 ≤ P)
    (hv : 1 ≤ v) (pr : Pair S f (later S f P) v) : SlowRow S := by
  let F := fun j => later S f (j*P)
  have F1 (j : Nat) : F (j+1) = later S (F j) P := by
    simp only [F]; rw [Nat.succ_mul, later_add]
  have F0 : F 0 = f := by simp only [F, Nat.zero_mul]; rfl
  have inv (j : Nat) : From S (F j) v ∧ ∃ M, v+j ≤ M ∧ Pair S (F j) (F (j+1)) M := by
    induction j with
    | zero => rw [F1, F0]; exact ⟨pr.left, v, Nat.le_refl _, pr⟩
    | succ j ih =>
      obtain ⟨fz, M, hM, p⟩ := ih
      constructor
      · intro i hi
        by_cases l : M ≤ i
        · exact p.right i l
        · exact (fz i hi).congr (p.same _ (by omega)).symm
            (congrArg Run.digit (p.same _ (by omega)).symm)
            (congrArg Run.len (p.same _ (by omega)).symm)
            (congrArg Run.len (p.same _ (by omega)).symm)
      · obtain ⟨M', h', p'⟩ := p.later (h.later _) (by omega) P
        rw [← F1, ← F1] at p'
        exact ⟨M', by omega, p'⟩
  let R := fun i => F i i
  have stab (i k : Nat) : F (i+k) i = R i := by
    induction k with
    | zero => rfl
    | succ k ih =>
      obtain ⟨_, M, hM, p⟩ := inv (i+k)
      rw [← ih, ← Nat.add_assoc]; exact (p.same i (by omega)).symm
  have near (T L : Nat) : ∀ t, t ≤ T → ∀ j, j < L →
      later S (F (L + T*(S+1))) t j = later S R t j := by
    intro t ht j hj
    refine later_agree (L := L) (fun i hi => ?_) j hj
    have := Nat.mul_le_mul_right (S+1) ht
    have := stab i (L + T*(S+1) - i)
    rwa [show i + (L + T*(S+1) - i) = L + T*(S+1) by omega] at this
  have eR : Endless S R := Endless.closed fun T L => ⟨_, h.later _, near T L⟩
  have back : later S R P = R := by
    funext i
    have := near P (i+1) P (Nat.le_refl _) i (by omega)
    rw [← this, ← F1]
    have := stab i (i+1+P*(S+1)+1-i)
    rwa [show i + (i+1+P*(S+1)+1-i) = i+1+P*(S+1)+1 by omega] at this
  have fR : From S R v := by
    intro i hi
    have e (j : Nat) (hj : j ≤ i+S+1) : R j = F (i+S+1) j := by
      have := stab j (i+S+1-j)
      rw [show j + (i+S+1-j) = i+S+1 by omega] at this; exact this.symm
    exact ((inv (i+S+1)).1 i hi).congr (e _ (by omega)) (by rw [e _ (by omega)])
      (by rw [e _ (by omega)]) (by rw [e _ (by omega)])
  exact ⟨R, P, hP, eR, back, slow hS eR back fR, v, fR⟩

/-! ### Proposition 8 -/

/-- From some time on, arbitrarily late, a sum is never again as far above its rate. -/
theorem best (u : Nat → Nat) (r c : Nat) (h : ∀ n, 5*u n ≤ r*n + c) (n0 : Nat) :
    ∃ t, n0 ≤ t ∧ ∀ n, 5*u (t+n) ≤ 5*u t + r*n := by
  obtain ⟨d, ⟨t, ht, e⟩, mn⟩ := least (fun d => ∃ t, n0 ≤ t ∧ r*t + c - 5*u t = d) ⟨_, n0, Nat.le_refl _, rfl⟩
  refine ⟨t, ht, fun n => ?_⟩
  apply Nat.le_of_not_lt; intro lt
  have a := h t; have b := h (t+n)
  refine mn _ ?_ ⟨t+n, by omega, rfl⟩
  rw [Nat.mul_add] at *; omega

/-- If some row inserts at most `r/5` runs a step on average, there is a slow row. If its active
part does not come back it runs away, and a limit of later rows has a smaller rate. -/
theorem descend {S : Nat} (hS : 1 ≤ S) (r : Nat) : ∀ x, Endless S x →
    (∀ n L, 5*cnt S x n L ≤ r*n + 4) → SlowRow S := by
  induction r with
  | zero =>
    intro x h few
    have a := few 1 1
    have b : cnt S x 1 1 = 0 + inserted S x 1 := rfl
    have w : Ins x S 0 := (h.2 0).1
    rw [b, inserted_succ, ite_eq_left w] at a; omega
  | succ r ih =>
    intro x h few
    have fr (t : Nat) : ∃ m, From S (later S x t) m := by
      refine from_exists (h.1.later t) (b := (r+1)*(t+5)+4) fun L => ?_
      have := few (t+5) L; rw [cnt_add] at this; omega
    obtain ⟨a, ta⟩ := tails h fr
    have few' (n : Nat) : 5*total (all S x a) n ≤ (r+1)*n + 4 := by
      obtain ⟨L, e⟩ := all_eq_cnt ta n; rw [← e]; exact few n L
    by_cases c : ∃ B, ∀ n, ∃ t, n ≤ t ∧ a t ≤ B
    · -- the active part has some size again and again
      obtain ⟨B, hB⟩ := c
      obtain ⟨v, hv⟩ := pigeon (B+1) (fun t => a t ≤ B) a hB (fun t ht => by omega)
      let s := fun i => Classical.choose (hv i)
      have hs (i : Nat) : i ≤ s i ∧ a (s i) = v := by
        have := Classical.choose_spec (hv i); exact ⟨this.1, this.2.2⟩
      obtain ⟨y, hy⟩ := limit_exists (fun i => later S x (s i)) fun i => h.1.later _
      obtain ⟨i, _, ei⟩ := hy (v+S+1) 0
      obtain ⟨j, hj, ej⟩ := hy (v+S+1) (s i + 1)
      have := (hs j).1
      obtain ⟨P, hP⟩ : ∃ P, s j = s i + P := ⟨s j - s i, by omega⟩
      have t1 := ta (s i); have t2 := ta (s j)
      rw [(hs i).2] at t1; rw [(hs j).2] at t2
      rw [hP, later_add] at t2
      refine comeback hS (h.later (s i)) (P := P) (by omega) t1.one ⟨t1.tail, t2.tail, fun k hk => ?_⟩
      rw [← later_add, ← hP]; exact (ei k hk).trans (ej k hk).symm
    · -- the active part runs away
      have away (B : Nat) : ∃ n, ∀ t, n ≤ t → B < a t := by
        apply Classical.byContradiction; intro no
        apply c; refine ⟨B, fun n => ?_⟩
        apply Classical.byContradiction; intro no'
        exact no ⟨n, fun t ht => Nat.lt_of_not_le fun l => no' ⟨t, ht, l⟩⟩
      let s := fun i => Classical.choose (best _ (r+1) 4 few' i)
      have hs (i : Nat) := Classical.choose_spec (best _ (r+1) 4 few' i)
      obtain ⟨y, hy⟩ := limit_exists (fun i => later S x (s i)) fun i => h.1.later _
      have ey : Endless S y := Endless.closed fun T L => by
        obtain ⟨i, _, e⟩ := hy.later (S := S) T L 0; exact ⟨_, h.later _, e⟩
      refine ih y ey fun n L => ?_
      obtain ⟨n0, hn0⟩ := away (L + endA S + 1)
      obtain ⟨i, hi, e⟩ := hy.later (S := S) n (L+S+1) n0
      have si : i ≤ s i := (hs i).1
      have rate := (hs i).2 n
      change 5*total (all S x a) (s i + n) ≤ 5*total (all S x a) (s i) + (r+1)*n at rate
      rw [total_split] at rate
      have same : cnt S y n L = total (fun t => inserted S (later S x (s i + t)) L) n := by
        refine total_eq fun t ht => ?_
        have o : out (later S (later S x (s i)) t) S L = out (later S y t) S L :=
          out_agree fun k hk => e t (by omega) k hk
        unfold inserted pos
        rw [later_add, o]
      have gap := total_gap (g := fun t => inserted S (later S x (s i + t)) L)
        (h := fun t => all S x a (s i + t)) (fun t => (ta _).tail.inserted L) n (fun p _ => by
          have far := hn0 (s i + p) (by omega)
          obtain ⟨t, ht, j, hj, ins⟩ := moves (h.1.later (s i + p)) (ta (s i + p)).before
            (L := L) (by omega)
          refine ⟨t, ht, ?_⟩
          rw [← later_add, Nat.add_assoc] at ins
          have a1 := (ta (s i + (p+t))).tail.inserted (j+1)
          have a2 := inserted_mono S (later S x (s i + (p+t))) hj
          rw [inserted_succ, ite_eq_left ins] at a1
          simp only [all]; omega)
      rw [same]
      rw [Nat.add_mul r 1 n, Nat.one_mul] at rate
      omega

/-- **Proposition 8.** If some row waits for ever, then all such rows insert at least `S+1` runs
a step on average, seen over the first `T` steps with one `T` for all, or there is a slow row. -/
theorem slow_or_fast {S : Nat} (hS : 1 ≤ S) :
    (∃ T, 1 ≤ T ∧ ∀ x, Endless S x → ∃ L, T*(S+1) ≤ cnt S x T L) ∨ SlowRow S := by
  apply Classical.byContradiction; intro no
  have nofast (T : Nat) (hT : 1 ≤ T) : ∃ x, Endless S x ∧ ∀ L, cnt S x T L < T*(S+1) := by
    apply Classical.byContradiction; intro n
    refine no (Or.inl ⟨T, hT, fun x hx => ?_⟩)
    apply Classical.byContradiction; intro m
    exact n ⟨x, hx, fun L => Nat.lt_of_not_le fun l => m ⟨L, l⟩⟩
  -- a row that never has too many in the first `M` steps
  have upto (M : Nat) : ∃ x, Endless S x ∧ ∀ n, n ≤ M → ∀ L, cnt S x n L ≤ (S+1)*n := by
    apply Classical.byContradiction; intro bad
    have over (x) (hx : Endless S x) : ∃ n, n ≤ M ∧ ∃ L, (S+1)*n + 1 ≤ cnt S x n L := by
      apply Classical.byContradiction; intro m
      refine bad ⟨x, hx, fun n hn L => ?_⟩
      exact Nat.le_of_not_lt fun l => m ⟨n, hn, L, l⟩
    have grow (T : Nat) : ∀ x, Endless S x →
        ∃ L, (S+1)*T + T/M ≤ cnt S x T L + (S+1)*M := by
      induction T using Nat.strongRecOn with
      | _ T ih =>
        intro x hx
        by_cases lt : T < M
        · refine ⟨0, ?_⟩
          rw [Nat.div_eq_of_lt lt]
          have := Nat.mul_le_mul_left (S+1) (Nat.le_of_lt lt); omega
        · obtain ⟨n, hn, L, hL⟩ := over x hx
          have n1 : 1 ≤ n := by
            apply Nat.le_of_not_lt; intro z
            have : n = 0 := by omega
            subst this; have : cnt S x 0 L = 0 := rfl; omega
          obtain ⟨k, rfl⟩ : ∃ k, T = n+k := ⟨T-n, by omega⟩
          obtain ⟨L', hL'⟩ := ih k (by omega) _ (hx.later n)
          refine ⟨L+L', ?_⟩
          rw [cnt_add, Nat.mul_add]
          have a := cnt_mono S x n (show L ≤ L+L' by omega)
          have b := cnt_mono S (later S x n) k (show L' ≤ L+L' by omega)
          have d : (n+k)/M ≤ k/M + 1 := by
            rw [← Nat.add_div_right k (by omega : 0 < M)]
            exact Nat.div_le_div_right (by omega)
          omega
    by_cases z : M = 0
    · subst z
      obtain ⟨x, hx, _⟩ := nofast 1 (Nat.le_refl _)
      obtain ⟨n, hn, L, hL⟩ := over x hx
      have : n = 0 := by omega
      subst this; have : cnt S x 0 L = 0 := rfl; omega
    · have pos : 1 ≤ M*((S+1)*M) := Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega))
      obtain ⟨x, hx, few⟩ := nofast (M*((S+1)*M)) pos
      obtain ⟨L, hL⟩ := grow (M*((S+1)*M)) x hx
      rw [Nat.mul_div_cancel_left _ (by omega : 0 < M)] at hL
      have := few L
      rw [Nat.mul_comm _ (S+1)] at this
      omega
  let z := fun M => Classical.choose (upto M)
  have hz (M : Nat) := Classical.choose_spec (upto M)
  obtain ⟨y, hy⟩ := limit_exists z fun M => (hz M).1.1
  have ey : Endless S y := Endless.closed fun T L => by
    obtain ⟨i, _, e⟩ := hy.later (S := S) T L 0; exact ⟨_, (hz i).1, e⟩
  refine no (Or.inr (descend hS (5*(S+1)) y ey fun n L => ?_))
  obtain ⟨i, hi, e⟩ := hy.later (S := S) n (L+S+1) n
  have same : cnt S y n L = cnt S (z i) n L := total_eq fun t ht => by
    have o : out (later S (z i) t) S L = out (later S y t) S L :=
      out_agree fun k hk => e t (by omega) k hk
    unfold inserted pos; rw [o]
  have := (hz i).2 n hi L
  rw [same, Nat.mul_assoc]
  change cnt S (z i) n L ≤ (S+1)*n at this
  omega

/-- The two rows of the Theorem: `A` becomes `B` in one step and `B` becomes `A`, both steps are
wait steps for place 0, and from some place on no step ever changes a run or inserts one. -/
def TwoRows (S : Nat) : Prop := ∃ A B, GoodRow A ∧ GoodRow B ∧ next S A = B ∧ next S B = A ∧
  Wait S A ∧ Wait S B ∧ ∃ m, From S A m ∧ From S B m

/-- **Propositions 8 and 9 together.** Without two such rows, all endless waits are fast. -/
theorem two_rows_or_fast {S : Nat} (hS : 1 ≤ S) :
    TwoRows S ∨ ∃ T, 1 ≤ T ∧ ∀ x, Endless S x → ∃ L, T*(S+1) ≤ cnt S x T L := by
  rcases slow_or_fast hS with h | ⟨R, P, hP, eR, back, few, m, hm⟩
  · exact Or.inr h
  · left
    obtain ⟨two, _⟩ := two_rows hS hP eR.1 eR.2 back few
    refine ⟨R, next S R, eR.1, eR.1.next, rfl, two, eR.2 0, eR.2 1, pos R S m, ?_, hm.next⟩
    intro i hi; exact hm i (by have := lt_pos S R m; omega)

/-- Two such rows give a row that waits for ever. -/
theorem TwoRows.endless {S : Nat} (h : TwoRows S) : ∃ x, Endless S x := by
  obtain ⟨A, B, gA, gB, ab, ba, wA, wB, _⟩ := h
  have (t : Nat) : (later S A t = A ∨ later S A t = B) := by
    induction t with
    | zero => exact Or.inl rfl
    | succ t ih =>
      show next S (later S A t) = A ∨ next S (later S A t) = B
      rcases ih with e | e <;> rw [e]
      · exact Or.inr ab
      · exact Or.inl ba
  exact ⟨A, gA, fun t => by rcases this t with e | e <;> rw [e] <;> assumption⟩

end Slipped
