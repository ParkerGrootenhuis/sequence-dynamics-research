import Rule
/-!
# Two rows that make each other (section 5 of PROOF.md)

A row begins at place 0 and goes on for ever to the right. `next S f` is the row one step
later, seen from the same run at place 0. `two_rows` is Proposition 9: let every step of a
row `R` be a wait step, let `R` be the same again after `P` steps, and let these insert at
most `P*S` runs in all. Then `R` and `next S R` make each other, and they differ.
-/
namespace Slipped

/-- Digits and lengths are 1, 2 or 3, and neighbours differ. -/
structure GoodRow (f : Nat → Run) : Prop where
  digit : ∀ i, 1 ≤ (f i).digit ∧ (f i).digit ≤ 3
  len : ∀ i, 1 ≤ (f i).len ∧ (f i).len ≤ 3
  ne : ∀ i, (f i).digit ≠ (f (i+1)).digit

/-- The row one step later, seen from the same run at place 0. -/
def next (S : Nat) (f : Nat → Run) (q : Nat) : Run := (out f S (q+1)).getD q default

def later (S : Nat) (f : Nat → Run) : Nat → Nat → Run
  | 0 => f
  | t+1 => next S (later S f t)

/-- A wait step for place 0: a run is inserted behind it, and the lengths at the places
0 to `S` stay. -/
def Wait (S : Nat) (f : Nat → Run) : Prop :=
  Ins f S 0 ∧ ∀ i, i ≤ S → (next S f i).len = (f i).len

/-! ### Where the runs go -/

section
variable (S : Nat) (f : Nat → Run)

theorem lt_pos (n : Nat) : n ≤ pos f S n := by
  have := pos_mono f S (Nat.zero_le n); omega

theorem next_eq {q n : Nat} (h : q < pos f S n) : next S f q = (out f S n).getD q default := by
  have a : q < pos f S (q+1) := lt_pos S f (q+1)
  unfold next
  rcases Nat.le_total (q+1) n with l | l
  · obtain ⟨r, e⟩ := out_prefix f S l
    rw [e, List.getD_eq_getElem?_getD, List.getD_eq_getElem?_getD, List.getElem?_append_left a]
  · obtain ⟨r, e⟩ := out_prefix f S l
    rw [e, List.getD_eq_getElem?_getD, List.getD_eq_getElem?_getD, List.getElem?_append_left h]

theorem next_own (j : Nat) : next S f (pos f S j) = own f S j := by
  rw [next_eq S f (n := j+1) (by rw [pos_succ]; omega), out_succ]
  simp [pos, block, List.getD_eq_getElem?_getD]

theorem next_ins (j : Nat) (h : Ins f S j) :
    next S f (pos f S j + 1) = ⟨(f (j+S+1)).len, 1⟩ := by
  rw [next_eq S f (n := j+1) (by rw [pos_succ, ite_eq_left h]; omega), out_succ]
  have hb : block f S j = [own f S j, ⟨(f (j+S+1)).len, 1⟩] := by simp [block, h]
  rw [hb]
  simp [pos, List.getD_eq_getElem?_getD]

theorem next_zero : next S f 0 = own f S 0 := next_own S f 0

theorem GoodRow.next {S : Nat} {f : Nat → Run} (h : GoodRow f) : GoodRow (next S f) := by
  refine ⟨?_, ?_, ?_⟩ <;> intro q <;> obtain ⟨j, e | ⟨hi, e⟩⟩ := cover S f q
  · rw [e, next_own]; exact h.digit j
  · rw [e, next_ins S f j hi]; exact h.len _
  · rw [e, next_own]; unfold own; constructor <;> (dsimp only; split <;> split <;> omega)
  · rw [e, next_ins S f j hi]; exact ⟨Nat.le_refl 1, (by decide : 1 ≤ 3)⟩
  · by_cases hi : Ins f S j
    · rw [e, next_own, next_ins S f j hi]; exact fun x => hi.1 x.symm
    · have p : pos f S j + 1 = pos f S (j+1) := by rw [pos_succ, ite_eq_right hi]
      rw [e, p, next_own, next_own]; exact h.ne j
  · have p : pos f S j + 1 + 1 = pos f S (j+1) := by rw [pos_succ, ite_eq_left hi]
    rw [e, p, next_ins S f j hi, next_own]; exact hi.2

theorem GoodRow.later {S : Nat} {f : Nat → Run} (h : GoodRow f) : ∀ t, GoodRow (later S f t)
  | 0 => h
  | t+1 => (GoodRow.later h t).next

/-! ### Which part of the text a block covers

The text is `c₀ v₀ c₁ v₁ c₂ …`, where `v_j` is the digit at place `j` and `c_j` the length
at place `j+S`. Count `c_j` stands at position `2j-1` and digit `v_j` at `2j`, with `c₀`
left out, or counted, as it belongs to run 0 or not. -/

/-- 1 if the count before the digit of run `j` belongs to it. -/
def near (j : Nat) : Nat := if (f (j+S)).len = (f j).digit then 1 else 0
/-- 1 if the count behind the digit of run `j` belongs to it. -/
def far (j : Nat) : Nat := if (f (j+S+1)).len = (f j).digit then 1 else 0

/-- The symbols of the text in the first `q` blocks. -/
def cut (f : Nat → Run) : Nat → Nat
  | 0 => 0
  | q+1 => cut f q + (f q).len

theorem own_len (j : Nat) : (own f S j).len = 1 + near S f j + far S f j := rfl

theorem cut_own {S : Nat} {f : Nat → Run} (h : GoodRow f) (j : Nat) :
    cut (next S f) (pos f S j) + near S f j = 2*j + near S f 0 := by
  induction j with
  | zero => simp [pos_zero, cut]
  | succ j ih =>
    have ne := h.ne j
    by_cases hi : Ins f S j
    · have p : pos f S (j+1) = pos f S j + 1 + 1 := by rw [pos_succ, ite_eq_left hi]
      rw [p, cut, cut, next_own, next_ins S f j hi, own_len]
      have a : far S f j = 0 := ite_eq_right hi.1
      have b : near S f (j+1) = 0 := by
        unfold near; rw [show j+1+S = j+S+1 by omega]; exact ite_eq_right hi.2
      dsimp only; omega
    · have p : pos f S (j+1) = pos f S j + 1 := by rw [pos_succ, ite_eq_right hi]
      rw [p, cut, next_own, own_len]
      have a : far S f j + near S f (j+1) = 1 := by
        unfold far near Ins at *; rw [show j+1+S = j+S+1 by omega]
        split <;> split <;> omega
      omega

theorem near_le (j) : near S f j ≤ 1 := by unfold near; split <;> omega
theorem far_le (j) : far S f j ≤ 1 := by unfold far; split <;> omega

/-- If two rows have equal lengths up to place `q` one step later, then place `q` comes from
the same part of the text in both. -/
theorem same_source {S : Nat} {f g : Nat → Run} (hf : GoodRow f) (hg : GoodRow g)
    (e0 : near S f 0 = near S g 0) {q : Nat}
    (hl : ∀ i, i ≤ q → (next S f i).len = (next S g i).len) :
    (∃ j, q = pos f S j ∧ q = pos g S j ∧ near S f j = near S g j ∧ far S f j = far S g j) ∨
    (∃ j, Ins f S j ∧ Ins g S j ∧ q = pos f S j + 1 ∧ q = pos g S j + 1) := by
  have hc : ∀ n, n ≤ q+1 → cut (next S f) n = cut (next S g) n := by
    intro n
    induction n with
    | zero => intro _; rfl
    | succ n ih => intro hn; rw [cut, cut, ih (by omega), hl n (by omega)]
  have c1 := hc q (by omega)
  have l1 := hl q (Nat.le_refl _)
  obtain ⟨j, e | ⟨hi, e⟩⟩ := cover S f q <;> obtain ⟨k, e' | ⟨hk, e'⟩⟩ := cover S g q
  · have a := cut_own (S := S) hf j; have b := cut_own (S := S) hg k
    have x := congrArg Run.len (next_own S f j); have y := congrArg Run.len (next_own S g k)
    rw [← e] at a x; rw [← e'] at b y
    rw [own_len] at x y
    have := near_le S f j; have := near_le S g k; have := far_le S f j; have := far_le S g k
    have jk : j = k := by omega
    subst jk
    exact Or.inl ⟨j, e, e', by omega, by omega⟩
  · have a := cut_own (S := S) hf j; have b := cut_own (S := S) hg k
    have x := congrArg Run.len (next_own S f j); have y := congrArg Run.len (next_ins S g k hk)
    have z := congrArg Run.len (next_own S g k)
    rw [← e] at a x; rw [← e'] at y
    have d : cut (next S g) q = cut (next S g) (pos g S k) + (next S g (pos g S k)).len := by
      rw [e', cut]
    rw [own_len] at x z
    have w : far S g k = 0 := ite_eq_right hk.1
    have := near_le S f j; dsimp only at y
    omega
  · have a := cut_own (S := S) hf j; have b := cut_own (S := S) hg k
    have x := congrArg Run.len (next_ins S f j hi); have y := congrArg Run.len (next_own S g k)
    have z := congrArg Run.len (next_own S f j)
    rw [← e'] at b y; rw [← e] at x
    have d : cut (next S f) q = cut (next S f) (pos f S j) + (next S f (pos f S j)).len := by
      rw [e, cut]
    rw [own_len] at y z
    have w : far S f j = 0 := ite_eq_right hi.1
    have := near_le S g k; dsimp only at x
    omega
  · have a := cut_own (S := S) hf j; have b := cut_own (S := S) hg k
    have z := congrArg Run.len (next_own S f j); have y := congrArg Run.len (next_own S g k)
    have d : cut (next S f) q = cut (next S f) (pos f S j) + (next S f (pos f S j)).len := by
      rw [e, cut]
    have d' : cut (next S g) q = cut (next S g) (pos g S k) + (next S g (pos g S k)).len := by
      rw [e', cut]
    rw [own_len] at z y
    have w : far S f j = 0 := ite_eq_right hi.1
    have w' : far S g k = 0 := ite_eq_right hk.1
    have jk : j = k := by omega
    subst jk
    exact Or.inr ⟨j, hi, hk, e, e'⟩
end

/-! ### Two rows two steps apart -/

/-- The third digit. -/
theorem third {a b x y : Nat} (ha : 1 ≤ a ∧ a ≤ 3) (hb : 1 ≤ b ∧ b ≤ 3) (hx : 1 ≤ x ∧ x ≤ 3)
    (hy : 1 ≤ y ∧ y ≤ 3) (ab : a ≠ b) (xa : x ≠ a) (xb : x ≠ b) (ya : y ≠ a) (yb : y ≠ b) :
    x = y := by omega

/-- What the first `M` blocks show of the text is the same in both rows. So a count that is
not the same stands behind them. -/
theorem blocks_end {S : Nat} {f g : Nat → Run} (hf : GoodRow f) (hg : GoodRow g)
    (e0 : near S f 0 = near S g 0) {M j : Nat}
    (hl : ∀ i, i < M → (next S f i).len = (next S g i).len)
    (hv : ∀ i, i ≤ j+1 → (f i).digit = (g i).digit)
    (hc : (f (j+1+S)).len ≠ (g (j+1+S)).len) :
    cut (next S f) M ≤ 2*j + 1 + near S f 0 := by
  -- the block that holds the count would show it
  have hide : ∀ q, q < M → ¬ (cut (next S f) q ≤ 2*j + 1 + near S f 0 ∧
      2*j + 1 + near S f 0 < cut (next S f) (q+1)) := by
    intro q hq ⟨lo, hi⟩
    rw [cut] at hi
    apply hc
    rcases same_source hf hg e0 (q := q) (fun i h => hl i (by omega)) with
      ⟨k, e, _, n, r⟩ | ⟨k, i1, i2, e, _⟩
    · have a := cut_own (S := S) hf k
      have x := congrArg Run.len (next_own S f k)
      rw [← e] at a x
      rw [own_len] at x
      have h1 := near_le S f k; have h2 := far_le S f k
      by_cases c : k = j
      · subst c
        have t : far S f k = 1 := by omega
        have t' : far S g k = 1 := by omega
        have u : (f (k+S+1)).len = (f k).digit := by
          unfold far at t; split at t
          · assumption
          · omega
        have u' : (g (k+S+1)).len = (g k).digit := by
          unfold far at t'; split at t'
          · assumption
          · omega
        rw [show k+1+S = k+S+1 by omega, u, u']; exact hv k (by omega)
      · have c' : k = j+1 := by omega
        subst c'
        have t : near S f (j+1) = 1 := by omega
        have t' : near S g (j+1) = 1 := by omega
        have u : (f (j+1+S)).len = (f (j+1)).digit := by
          unfold near at t; split at t
          · assumption
          · omega
        have u' : (g (j+1+S)).len = (g (j+1)).digit := by
          unfold near at t'; split at t'
          · assumption
          · omega
        rw [u, u']; exact hv _ (by omega)
    · have a := cut_own (S := S) hf k
      have z := congrArg Run.len (next_own S f k)
      have x := congrArg Run.len (next_ins S f k i1)
      rw [← e] at x
      have d : cut (next S f) q = cut (next S f) (pos f S k) + (next S f (pos f S k)).len := by
        rw [e, cut]
      rw [own_len] at z
      have w : far S f k = 0 := ite_eq_right i1.1
      dsimp only at x
      have c : k = j := by omega
      subst c
      rw [show k+1+S = k+S+1 by omega]
      have v0 := hv k (by omega); have v1 := hv (k+1) (by omega)
      have p := i2.1; have q := i2.2
      rw [← v0] at p; rw [← v1] at q
      exact third (hf.digit k) (hf.digit (k+1)) (hf.len _) (hg.len _) (hf.ne k) i1.1 i1.2 p q
  have : ∀ n, n ≤ M → cut (next S f) n ≤ 2*j + 1 + near S f 0 := by
    intro n
    induction n with
    | zero => intro _; simp [cut]
    | succ n ih =>
      intro hn
      exact Nat.le_of_not_lt fun x => hide n (by omega) ⟨ih (by omega), x⟩
  exact this M (Nat.le_refl _)

/-- So at least `M - (j+1)` runs are inserted behind the first `j+1` runs. -/
theorem many_inserted {S : Nat} {f : Nat → Run} (hf : GoodRow f) {M j : Nat}
    (h : cut (next S f) M ≤ 2*j + 1 + near S f 0) :
    M ≤ pos f S (j+1) ∧ (pos f S (j+1) = M → near S f (j+1) = 1) := by
  have a := cut_own (S := S) hf (j+1)
  have n1 := near_le S f (j+1)
  have mono : ∀ x k, cut (next S f) x + k ≤ cut (next S f) (x+k) := by
    intro x k
    induction k with
    | zero => exact Nat.le_refl _
    | succ k ih =>
      have := (hf.next (S := S)).len (x+k)
      have e : cut (next S f) (x+(k+1)) = cut (next S f) (x+k) + (next S f (x+k)).len := rfl
      omega
  constructor
  · apply Nat.le_of_not_lt; intro lt
    have m := mono (pos f S (j+1)) (M - pos f S (j+1))
    rw [show pos f S (j+1) + (M - pos f S (j+1)) = M by omega] at m
    have l := own_len S f (j+1)
    -- the block of run j+1 would be among the first M, and holds its digit
    have m' := mono (pos f S (j+1) + 1) (M - (pos f S (j+1) + 1))
    rw [show pos f S (j+1) + 1 + (M - (pos f S (j+1) + 1)) = M by omega,
      show cut (next S f) (pos f S (j+1) + 1) = cut (next S f) (pos f S (j+1)) +
        (next S f (pos f S (j+1))).len from rfl, next_own, l] at m'
    omega
  · intro e; rw [e] at a; omega

/-! ### Sums over a period -/

def total (g : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n+1 => total g n + g n

theorem total_shift {g : Nat → Nat} {P : Nat} (hp : ∀ t, g (t+P) = g t) :
    total (fun t => g (t+1)) P = total g P := by
  have : ∀ n, total (fun t => g (t+1)) n + g 0 = total g n + g n := by
    intro n
    induction n with
    | zero => rfl
    | succ n ih => simp only [total]; omega
  have a := this P
  have b := hp 0
  rw [Nat.zero_add] at b; omega

theorem total_add (g h : Nat → Nat) (n : Nat) :
    total (fun t => g t + h t) n = total g n + total h n := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [total]; omega

theorem total_ge {g : Nat → Nat} {c : Nat} (h : ∀ t, c ≤ g t) (n : Nat) : n*c ≤ total g n := by
  induction n with
  | zero => simp [total]
  | succ n ih => have := h n; rw [Nat.succ_mul]; simp only [total]; omega

theorem total_gt {g : Nat → Nat} {c n s : Nat} (h : ∀ t, c ≤ g t) (hs : s < n) (hc : c < g s) :
    n*c < total g n := by
  induction n with
  | zero => omega
  | succ n ih =>
    have := h n
    rw [Nat.succ_mul]; simp only [total]
    by_cases e : s = n
    · subst e; have := total_ge h s; omega
    · have := ih (by omega); omega

/-! ### Proposition 9 -/

theorem later_add (S : Nat) (f : Nat → Run) (a b : Nat) :
    later S f (a+b) = later S (later S f a) b := by
  induction b with
  | zero => rfl
  | succ b ih => exact congrArg (next S) ih

/-- The number of runs inserted behind the first `L` runs in one step. -/
def inserted (S : Nat) (f : Nat → Run) (L : Nat) : Nat := pos f S L - L

theorem inserted_mono (S : Nat) (f : Nat → Run) {a b : Nat} (h : a ≤ b) :
    inserted S f a ≤ inserted S f b := by
  have := pos_mono f S h; unfold inserted; have := lt_pos S f a; omega

section Prop9
variable {S P : Nat} {R : Nat → Run}

theorem two_rows (hS : 1 ≤ S) (hP : 1 ≤ P) (hR : GoodRow R)
    (wait : ∀ t, Wait S (later S R t)) (back : later S R P = R)
    (few : ∀ L, total (fun t => inserted S (later S R t) L) P ≤ P*S) :
    later S R 2 = R ∧ later S R 1 ≠ R := by
  let r := later S R
  have good (t) : GoodRow (r t) := hR.later t
  have per (t) : r (t+P) = r t := by
    show later S R (t+P) = later S R t
    rw [Nat.add_comm, later_add, back]
  -- place 0
  have v0 (t) : (r (t+1) 0).digit = (r t 0).digit := by
    have := congrArg Run.digit (next_zero S (r t)); exact this
  have p1 (t) : pos (r t) S 1 = 2 := by
    rw [pos_succ, pos_zero, ite_eq_left (wait t).1]
  have first (t) : r (t+1) 1 = ⟨(r t (0+S+1)).len, 1⟩ := by
    have := next_ins S (r t) 0 (wait t).1
    rwa [pos_zero] at this
  have v1 (t) : (r (t+2) 1).digit = (r t 1).digit := by
    have a := congrArg Run.digit (first t)
    have b := congrArg Run.digit (first (t+1))
    have i := (wait t).1; have i' := (wait (t+1)).1
    change (r t (0+S+1)).len ≠ (r t 0).digit ∧ (r t (0+S+1)).len ≠ (r t (0+1)).digit at i
    change (r (t+1) (0+S+1)).len ≠ (r (t+1) 0).digit ∧
      (r (t+1) (0+S+1)).len ≠ (r (t+1) (0+1)).digit at i'
    have z := v0 t
    have d1 := (good t).digit 0; have d2 := (good t).digit 1
    have d3 := (good t).len (0+S+1); have d4 := (good (t+1)).len (0+S+1)
    have n := (good t).ne 0
    simp only [Nat.zero_add] at *
    rw [show t+1+1 = t+2 by omega] at b
    omega
  have c1 (t) : (r (t+2) (S+1)).len = (r t (S+1)).len := by
    have a := congrArg Run.digit (first t)
    have b := congrArg Run.digit (first (t+2))
    have c := v1 (t+1)
    simp only [Nat.zero_add] at a b
    rw [← a, ← b, ← c]
  have low (t i) (h : i ≤ S) : (r (t+2) i).len = (r t i).len :=
    ((wait (t+1)).2 i h).trans ((wait t).2 i h)
  have near0 (t) : near S (r t) 0 = near S (r (t+2)) 0 := by
    unfold near
    rw [Nat.zero_add, low t S (Nat.le_refl _), show (r (t+2) 0).digit = (r t 0).digit from
      (v0 (t+1)).trans (v0 t)]
  have ge (t j) (h : 1 ≤ j) : j + 1 ≤ pos (r t) S j := by
    have := pos_mono (r t) S h; rw [p1] at this; omega
  -- the digits before the first length that is not fixed are fixed
  have digits (m : Nat) (hl : ∀ t i, i < m → (r (t+2) i).len = (r t i).len) :
      ∀ i, i < m → ∀ t, (r (t+2) i).digit = (r t i).digit := by
    intro i
    induction i using Nat.strongRecOn with
    | _ i ih =>
      intro hi t
      -- first for a later time, then back by the period
      have step (t) : (r (t+1+2) i).digit = (r (t+1) i).digit := by
        rcases same_source (S := S) (good t) (good (t+2)) (near0 t) (q := i)
          (fun k hk => (hl (t+1) k (by omega)).symm) with ⟨j, e, e', _, _⟩ | ⟨j, i1, i2, e, e'⟩
        · have a := congrArg Run.digit (next_own S (r t) j)
          have b := congrArg Run.digit (next_own S (r (t+2)) j)
          rw [← e] at a; rw [← e'] at b
          have : (r (t+2) j).digit = (r t j).digit := by
            by_cases z : j = 0
            · subst z; exact (v0 (t+1)).trans (v0 t)
            · have := ge t j (by omega); exact ih j (by omega) (by omega) t
          exact b.trans (this.trans a.symm)
        · have a := congrArg Run.digit (next_ins S (r t) j i1)
          have b := congrArg Run.digit (next_ins S (r (t+2)) j i2)
          rw [← e] at a; rw [← e'] at b
          refine b.trans (Eq.trans ?_ a.symm)
          by_cases z : j = 0
          · subst z; have := c1 t; simpa using this
          · have g := ge t j (by omega)
            have x := ih j (by omega) (by omega) t
            have y := ih (j+1) (by omega) (by omega) t
            have p := i2.1; have q := i2.2
            rw [x] at p; rw [y] at q
            exact (third ((good t).digit j) ((good t).digit (j+1)) ((good t).len _)
              ((good (t+2)).len _) ((good t).ne j) i1.1 i1.2 p q).symm
      have := step (t + (P-1))
      rw [show t+(P-1)+1+2 = (t+2)+P by omega, show t+(P-1)+1 = t+P by omega, per, per] at this
      exact this
  -- one class of times: from a count that is not fixed, many insertions
  have push (j M t0 : Nat) (hv : ∀ t i, i ≤ j+1 → (r (t+2) i).digit = (r t i).digit)
      (hM : ∀ s i, i < M → (r (t0+2*s+1+2) i).len = (r (t0+2*s+1) i).len)
      (hc : (r (t0+2) (j+1+S)).len ≠ (r t0 (j+1+S)).len) :
      (∀ s, M ≤ pos (r (t0+2*s)) S (j+1)) ∧
      (M < pos (r t0) S (j+1) ∨ M < pos (r (t0+2)) S (j+1)) := by
    have c0 := blocks_end (S := S) (good t0) (good (t0+2)) (near0 t0) (M := M) (j := j)
      (fun i hi => (hM 0 i hi).symm) (fun i hi => (hv t0 i hi).symm) (fun x => hc x.symm)
    have all (s) : cut (next S (r (t0+2*s))) M ≤ 2*j+1+near S (r (t0+2*s)) 0 := by
      induction s with
      | zero => exact c0
      | succ s ih =>
        have e : ∀ n, n ≤ M → cut (next S (r (t0+2*(s+1)))) n = cut (next S (r (t0+2*s))) n := by
          intro n
          induction n with
          | zero => intro _; rfl
          | succ n ih' =>
            intro hn
            have := hM s n (by omega)
            rw [cut, cut, ih' (by omega)]
            exact congrArg _ this
        rw [e M (Nat.le_refl _), show t0+2*(s+1) = t0+2*s+2 by omega, ← near0]
        exact ih
    refine ⟨fun s => (many_inserted (good _) (all s)).1, ?_⟩
    apply Classical.byContradiction
    intro no
    have a := many_inserted (good t0) (all 0)
    have b := many_inserted (good (t0+2)) (all 1)
    have u := a.2 (by have := a.1; have : ¬ _ := fun x => no (Or.inl x); omega)
    have w := b.2 (by have := b.1; have : ¬ _ := fun x => no (Or.inr x); omega)
    apply hc
    have ux : (r t0 (j+1+S)).len = (r t0 (j+1)).digit := by
      unfold near at u; split at u
      · assumption
      · omega
    have wx : (r (t0+2) (j+1+S)).len = (r (t0+2) (j+1)).digit := by
      unfold near at w; split at w
      · assumption
      · omega
    rw [ux, wx]; exact hv t0 _ (Nat.le_refl _)
  -- all lengths are fixed
  have fixed : ∀ i t, (r (t+2) i).len = (r t i).len := by
    apply Classical.byContradiction
    intro no
    -- the first place where a length is not fixed
    have least : ∀ (Q : Nat → Prop), (∃ n, Q n) → ∃ n, Q n ∧ ∀ k, k < n → ¬ Q k := by
      intro Q ⟨n, hn⟩
      induction n using Nat.strongRecOn with
      | _ n ih =>
        by_cases h : ∃ k, k < n ∧ Q k
        · obtain ⟨k, a, b⟩ := h; exact ih k a b
        · exact ⟨n, hn, fun k a b => h ⟨k, a, b⟩⟩
    have ex : ∃ i, ∃ t, (r (t+2) i).len ≠ (r t i).len := by
      apply Classical.byContradiction; intro h
      exact no fun i t => Classical.byContradiction fun x => h ⟨i, t, x⟩
    obtain ⟨a, ⟨t0, ha⟩, amin⟩ := least _ ex
    have la (t i) (h : i < a) : (r (t+2) i).len = (r t i).len :=
      Classical.byContradiction fun x => amin i h ⟨t, x⟩
    have a2 : S + 2 ≤ a := by
      apply Nat.le_of_not_lt; intro h
      by_cases e : a = S+1
      · subst e; exact ha (c1 t0)
      · exact ha (low t0 a (by omega))
    have dg := digits a la
    obtain ⟨j, hj⟩ : ∃ j, a = j+1+S := ⟨a-1-S, by omega⟩
    have hvj : ∀ t i, i ≤ j+1 → (r (t+2) i).digit = (r t i).digit :=
      fun t i hi => dg i (by omega) t
    -- the other class of times has such a place too
    have ex' : ∃ i, ∃ s, (r (t0+2*s+1+2) i).len ≠ (r (t0+2*s+1) i).len := by
      apply Classical.byContradiction; intro h
      have := (push j (pos (r t0) S (j+1) + 1) t0 hvj
        (fun s i _ => Classical.byContradiction fun x => h ⟨i, s, x⟩) (hj ▸ ha)).1 0
      simp only [Nat.mul_zero, Nat.add_zero] at this
      omega
    obtain ⟨b, ⟨s1, hb⟩, bmin⟩ := least _ ex'
    have lb (s i) (h : i < b) : (r (t0+2*s+1+2) i).len = (r (t0+2*s+1) i).len :=
      Classical.byContradiction fun x => bmin i h ⟨s, x⟩
    have ab : a ≤ b := Nat.le_of_not_lt fun h => hb (la _ b h)
    obtain ⟨pa, pa'⟩ := push j b t0 hvj lb (hj ▸ ha)
    -- insertions behind the first L runs
    let L := a + b
    let I := fun t => inserted S (r t) L
    have Ia (s) : b - (j+1) ≤ I (t0+2*s) := by
      have := pa s
      have m := inserted_mono S (r (t0+2*s)) (show j+1 ≤ L by omega)
      unfold inserted at m; simp only [I, inserted]; omega
    have Ia' : b - (j+1) < I t0 ∨ b - (j+1) < I (t0+2) := by
      rcases pa' with h | h
      · left
        have m := inserted_mono S (r t0) (show j+1 ≤ L by omega)
        unfold inserted at m; simp only [I, inserted]; omega
      · right
        have m := inserted_mono S (r (t0+2)) (show j+1 ≤ L by omega)
        unfold inserted at m; simp only [I, inserted]; omega
    have Ib (s) (hs : s1 ≤ s) : 2*S ≤ (b - (j+1)) + I (t0+2*s+1) := by
      by_cases big : 2*S ≤ b - (j+1)
      · omega
      · obtain ⟨k, hk⟩ : ∃ k, b = k+1+S := ⟨b-1-S, by omega⟩
        have := (push k a (t0+2*s1+1) (fun t i hi => dg i (by omega) t)
          (fun s i hi => la _ i hi) (hk ▸ hb)).1 (s-s1)
        rw [show t0+2*s1+1+2*(s-s1) = t0+2*s+1 by omega] at this
        have m := inserted_mono S (r (t0+2*s+1)) (show k+1 ≤ L by omega)
        unfold inserted at m; simp only [I, inserted]; omega
    have Iper (t) : I (t+P) = I t := by simp only [I, per]
    have Iper' (n t) : I (t+P*n) = I t := by
      induction n with
      | zero => rfl
      | succ n ih => rw [Nat.mul_succ, ← Nat.add_assoc, Iper, ih]
    -- two neighbouring steps, late enough
    have late (t) (h : t0+2*s1+1 ≤ t) : 2*S ≤ I t + I (t+1) := by
      by_cases e : (t - t0) % 2 = 0
      · have x := Ia ((t-t0)/2); have y := Ib ((t-t0)/2) (by omega)
        rw [show t0+2*((t-t0)/2) = t by omega] at x y; omega
      · have x := Ia ((t+1-t0)/2); have y := Ib ((t-t0)/2) (by omega)
        rw [show t0+2*((t+1-t0)/2) = t+1 by omega] at x
        rw [show t0+2*((t-t0)/2)+1 = t by omega] at y; omega
    have pair (t) : 2*S ≤ I t + I (t+1) := by
      have big := Nat.le_mul_of_pos_left (t0+2*s1+1) hP
      have := late (t + P*(t0+2*s1+1)) (by omega)
      rwa [Iper', show t + P*(t0+2*s1+1) + 1 = (t+1) + P*(t0+2*s1+1) by omega, Iper'] at this
    have more : ∃ t, 2*S < I t + I (t+1) := by
      have big := Nat.le_mul_of_pos_left (2*s1+2) hP
      have key (s) (h : b - (j+1) < I (t0+2*s)) : 2*S < I (t0+2*s) + I (t0+2*s+1) := by
        -- the step after it, one or more periods later (twice the period keeps the class)
        have y := Ib (s + P*(2*s1+2)) (by omega)
        rw [show t0+2*(s+P*(2*s1+2))+1 = (t0+2*s+1) + P*(2*s1+2) + P*(2*s1+2) by omega,
          Iper', Iper'] at y
        omega
      rcases Ia' with h | h
      · exact ⟨_, key 0 h⟩
      · exact ⟨_, key 1 h⟩
    obtain ⟨t, ht⟩ := more
    have ht' : 2*S < I (t%P) + I (t%P+1) := by
      have d := Nat.mod_add_div t P
      rw [← d, Iper', show t%P + P*(t/P) + 1 = (t%P+1) + P*(t/P) by omega, Iper'] at ht
      exact ht
    have s1 := total_gt (g := fun t => I t + I (t+1)) pair (Nat.mod_lt t hP) ht'
    have s2 := total_add I (fun t => I (t+1)) P
    have s3 := total_shift Iper
    have s4 : total I P ≤ P*S := few L
    have s5 : P*(2*S) = 2*(P*S) := by rw [Nat.mul_left_comm]
    omega
  constructor
  · funext i
    have l := fixed i 0
    have d := digits (i+1) (fun t k _ => fixed k t) i (by omega) 0
    show r (0+2) i = r 0 i
    cases h1 : r (0+2) i; cases h2 : r 0 i
    simp_all
  · intro e
    have a := congrArg Run.digit (first 0)
    have i := (wait 0).1.2
    have e' : r 1 = r 0 := e
    rw [show 0+1 = 1 from rfl, e'] at a
    exact i a.symm
end Prop9
end Slipped
