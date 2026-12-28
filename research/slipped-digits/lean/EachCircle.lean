import RecurrenceAll
/-!
# Each circle, from the first step on, without Lemma 6

Lemma 6 of PROOF.md bounds the number of neutral steps. It is needed for *one* recurrence for
all circles of a slip. It is not needed for a recurrence for each circle: a temporary stretch
never has many more runs than it had at the start (`back_to_start`), and there it was shorter
than the circle. So `B` may depend on the size of the circle, and everything holds from the
first step on. `recurrence_each` is the result: one recurrence for all circles of at most `n`
runs, from the first step on.
-/
namespace Slipped

section
variable {S : Nat} {f : Nat → Run}

theorem later_next (t : Nat) : later S f (t+1) = later S (next S f) t := by
  rw [Nat.add_comm, later_add]; rfl

/-- How much longer than at the start a temporary stretch can be. -/
def extra (S C : Nat) : Nat := (S+2)*(C+1)

/-- All stretches of a chain have more than this many runs. -/
def least' (S C : Nat) : Nat := big S + extra S C

/-- A stretch, followed for `T` steps. `a t` to `b t` are its runs at time `t`. -/
structure Chain (S W : Nat) (f : Nat → Run) (T : Nat) (a b : Nat → Nat) : Prop where
  st : ∀ t, t ≤ T → Stretch S (later S f t) (a t) (b t) ∧ 1 ≤ a t ∧ a t + W ≤ b t
  temp : ¬ Endless S (drop (b 0 + 1) f)
  li : ∀ t, t < T → a (t+1) ≤ pos (later S f t) S (a t) ∧
    pos (later S f t) S (a t) ≤ a (t+1) + S + 1 ∧
    b (t+1) ≤ pos (later S f t) S (a t) + (b t - a t) + 1

/-- After a loss the next step loses at least `S` runs at the right end. -/
theorem Chain.loss {W T : Nat} {a b : Nat → Nat} (h : Chain S W f T a b) (hS : 1 ≤ S)
    (hW : 3*S+3 ≤ W) {t : Nat} (ht : t+2 ≤ T)
    (l : b (t+1) + a t < b t + pos (later S f t) S (a t)) :
    b (t+2) + a (t+1) + S ≤ b (t+1) + pos (later S f (t+1)) S (a (t+1)) := by
  obtain ⟨P0, _, w0⟩ := h.st t (by omega)
  obtain ⟨P1, _, w1⟩ := h.st (t+1) (by omega)
  obtain ⟨P2, _, w2⟩ := h.st (t+2) ht
  obtain ⟨x0, y0, _⟩ := h.li t (by omega)
  obtain ⟨x1, y1, _⟩ := h.li (t+1) (by omega)
  rw [show t+1+1 = t+2 by omega] at x1 y1
  have E0 := P0.endAt (Nat.le_refl (a t)) (by omega)
  have E1 := P1.endAt x0 (by omega)
  have pr : pos (later S f (t+1)) S (pos (later S f t) S (a t)) =
      pos (later S f (t+1)) S (a (t+1)) + (pos (later S f t) S (a t) - a (t+1)) := by
    have := pos_run (S := S) (f := later S f (t+1)) (a := a (t+1))
      (pos (later S f t) S (a t) - a (t+1)) fun i u v => (P1.frozen i u (by omega)).2
    rwa [show a (t+1) + (pos (later S f t) S (a t) - a (t+1)) = pos (later S f t) S (a t) by omega] at this
  have E2 := P2.endAt (p := pos (later S f (t+1)) S (pos (later S f t) S (a t)))
    (by omega) (by omega)
  have e1 : next S (drop (a t) (later S f t)) =
      drop (pos (later S f t) S (a t)) (later S f (t+1)) := next_drop _
  have e2 : next S (next S (drop (a t) (later S f t))) =
      drop (pos (later S f (t+1)) S (pos (later S f t) S (a t))) (later S f (t+2)) := by
    rw [e1]; exact next_drop _
  rw [← e1] at E1; rw [← e2] at E2
  rcases next_loss hS E0 E1 E2 (by omega) with z | ⟨z, _⟩ <;> omega

/-- **A temporary stretch never gets much longer than it was.** -/
theorem Chain.bound {W T C : Nat} {a b : Nat → Nat} (h : Chain S W f T a b) (hS : 1 ≤ S)
    (hf : GoodRow f) (bd : Bound S C) (hW : least' S C ≤ W) :
    b T + a 0 ≤ b 0 + a T + extra S C := by
  have ex : extra S C = S*(C+1) + 2*(C+1) := Nat.add_mul _ _ _
  unfold least' big endB at hW
  let g := fun t => pos (later S f t) S (a t) - a (t+1)
  have hg (t : Nat) (ht : t < T) : a (t+1) + g t = pos (later S f t) S (a t) ∧ g t ≤ S+1 := by
    have := h.li t ht; simp only [g]; omega
  have G (t : Nat) : t ≤ T → total g t ≤ S*t + t := by
    induction t with
    | zero => intro _; exact Nat.zero_le _
    | succ t ih =>
      intro u; have := ih (by omega); have := hg t (by omega)
      rw [Nat.mul_succ]; simp only [total]; omega
  -- in any case both ends gain only little
  have crude (t : Nat) : t ≤ T → b t + a 0 ≤ b 0 + a t + total g t + t := by
    induction t with
    | zero => intro _; simp only [total]; omega
    | succ t ih =>
      intro u
      have := ih (by omega); have := hg t (by omega); have := h.li t (by omega)
      have := (h.st t (by omega)).2.2
      simp only [total]; omega
  by_cases few : T ≤ C
  · have := crude T (Nat.le_refl _); have := G T (Nat.le_refl _)
    have := Nat.mul_le_mul_left S (show T ≤ C+1 by omega)
    omega
  -- the first loss, seen from the first run of the stretch at time 0
  have small (t : Nat) (ht : t ≤ C+1) : total g t + S + 1 ≤ W := by
    have := G t (by omega); have := Nat.mul_le_mul_left S ht; omega
  have mv (t : Nat) : t ≤ C+1 → later S (drop (a 0) f) t = drop (a t + total g t) (later S f t) := by
    induction t with
    | zero => intro _; rfl
    | succ t ih =>
      intro u
      obtain ⟨P, _, h2⟩ := h.st t (by omega)
      have := small t (by omega)
      show next S (later S (drop (a 0) f) t) = _
      rw [ih (by omega), next_drop, pos_run _ fun i x y => (P.frozen i x (by omega)).2,
        ← (hg t (by omega)).1, Nat.add_assoc, Nat.add_comm (g t)]
      rfl
  let e := fun t => b t - (a t + total g t)
  have ends (t : Nat) (ht : t ≤ C+1) : EndAt S (later S (drop (a 0) f) t) (e t) := by
    obtain ⟨P, _, h2⟩ := h.st t (by omega)
    have := small t ht
    rw [mv t ht]; exact P.endAt (by omega) (by omega)
  have s0 := (h.st 0 (Nat.zero_le _)).2.2
  have e0 : e 0 = b 0 - a 0 := rfl
  obtain ⟨s, hs, l1, l2⟩ := first_loss hS (hf.drop (a 0)) bd (T := C+1) (Nat.le_refl _) e ends (by
    rw [drop_drop, e0, show a 0 + (b 0 - a 0 + 1) = b 0 + 1 by omega]; exact h.temp)
  -- from then on every step loses at least `S` runs
  have run (r : Nat) : s+1+r ≤ T →
      b (s+1+r) + a 0 + S*r ≤ b 0 + a (s+1+r) + total g (s+1+r) ∧
      b (s+1+r) + a (s+r) < b (s+r) + pos (later S f (s+r)) S (a (s+r)) := by
    induction r with
    | zero =>
      intro u
      have a1 := small s (by omega); have a2 := small (s+1) (by omega)
      have b1 := (h.st s (by omega)).2.2; have b2 := (h.st (s+1) (by omega)).2.2
      have := hg s (by omega)
      have t1 : total g (s+1) = total g s + g s := rfl
      simp only [e] at l1 l2
      simp only [Nat.add_zero, Nat.mul_zero]
      omega
    | succ r ih =>
      intro u
      obtain ⟨i1, i2⟩ := ih (by omega)
      have n := h.loss hS (by omega) (t := s+r) (by omega) (by
        rw [show s+r+1 = s+1+r by omega]; exact i2)
      rw [show s+r+2 = s+1+(r+1) by omega, show s+r+1 = s+1+r by omega] at n
      have q := hg (s+1+r) (by omega)
      have t1 : total g (s+1+(r+1)) = total g (s+1+r) + g (s+1+r) := rfl
      rw [show s+1+r+1 = s+1+(r+1) by omega] at q
      rw [show s+(r+1) = s+1+r by omega, Nat.mul_succ]
      omega
  have lg := left_gain (T := T) hS a g
    (fun t ht => by
      obtain ⟨P, h1, h2⟩ := h.st t ht
      exact ⟨h1, P.left.resolve_left (by omega), fun i x y => P.frozen i x (by omega)⟩)
    (fun t ht => (hg t ht).1)
    (fun t ht q x y => by
      obtain ⟨P, h1, h2⟩ := h.st (t+1) (by omega)
      have := h.li t ht
      exact P.frozen q x (by omega))
  obtain ⟨r, hr⟩ : ∃ r, T = s+1+r := ⟨T-s-1, by omega⟩
  have fin := (run r (by omega)).1
  rw [← hr] at fin
  have ms : S*(s+1) ≤ S*(C+1) := Nat.mul_le_mul_left S (by omega)
  have mT : S*T = S*(s+1) + S*r := by rw [hr, Nat.mul_add]
  omega

/-- A long temporary stretch can be followed back to the start. -/
theorem chain_back {C : Nat} (hS : 1 ≤ S) (bd : Bound S C) (T : Nat) : ∀ (f : Nat → Run) (m c d : Nat),
    GoodRow f → (∀ t, ∀ n, ∃ i, n ≤ i ∧ ¬ Frozen S (later S f t) i) →
    Stretch S (later S f T) c d → c + least' S C + extra S C + S + 2 ≤ d → 1 ≤ m → 2^T*m ≤ c →
    ¬ Endless S (drop (d+1) (later S f T)) →
    ∃ a b, a T = c ∧ b T = d ∧ m ≤ a 0 ∧ Chain S (least' S C) f T a b := by
  induction T with
  | zero =>
    intro f m c d _ _ J long hm hc temp
    exact ⟨fun _ => c, fun _ => d, rfl, rfl, by simpa using hc, fun t ht => by
      have : t = 0 := by omega
      subst this; exact ⟨J, by simp at hc; omega, by omega⟩, temp, fun t ht => by omega⟩
  | succ T ih =>
    intro f m c d hf fin J long hm hc temp
    rw [later_next] at J temp
    obtain ⟨a, b, ea, eb, a0, h⟩ := ih (next S f) (2*m) c d hf.next
      (fun t n => by rw [← later_next]; exact fin (t+1) n) J long (by omega)
      (by rw [Nat.pow_succ, Nat.mul_assoc] at hc; exact hc) temp
    have B := h.bound hS hf.next bd (Nat.le_refl _)
    rw [ea, eb] at B
    obtain ⟨x, y, P, m1, m2, m3, m4, tp, rt⟩ := back_step hf (fin 0) (k := extra S C)
      (m := m) (h.st 0 (Nat.zero_le _)).1 (by unfold least' at long; omega) hm a0 h.temp
    refine ⟨fun t => match t with | 0 => x | t+1 => a t, fun t => match t with | 0 => y | t+1 => b t,
      ea, eb, m1, ?_, tp, ?_⟩
    · intro t ht
      match t with
      | 0 => exact ⟨P, by show 1 ≤ x; omega, by show x + least' S C ≤ y; unfold least'; omega⟩
      | t+1 => rw [later_next]; exact h.st t (by omega)
    · intro t ht
      match t with
      | 0 => exact ⟨m3, m4, rt⟩
      | t+1 => rw [later_next]; exact h.li t (by omega)

/-- **A long temporary stretch had nearly as many runs at the start.** -/
theorem back_to_start {C T c d : Nat} (hS : 1 ≤ S) (bd : Bound S C) (hf : GoodRow f)
    (fin : ∀ t, ∀ n, ∃ i, n ≤ i ∧ ¬ Frozen S (later S f t) i)
    (J : Stretch S (later S f T) c d) (long : c + least' S C + extra S C + S + 2 ≤ d)
    (hc : 2^T ≤ c) (temp : ¬ Endless S (drop (d+1) (later S f T))) :
    ∃ a b, Stretch S f a b ∧ 1 ≤ a ∧ ¬ Endless S (drop (b+1) f) ∧ d + a ≤ b + c + extra S C := by
  obtain ⟨a, b, ea, eb, a0, h⟩ := chain_back hS bd T f 1 c d hf fin J long (Nat.le_refl _)
    (by omega) temp
  have B := h.bound hS hf bd (Nat.le_refl _)
  rw [ea, eb] at B
  exact ⟨a 0, b 0, (h.st 0 (Nat.zero_le _)).1, a0, h.temp, by omega⟩
end

/-! ### Circles -/

/-- For circles of at most `n` runs, so many frozen runs in a row are always permanent. -/
def limC (S C n : Nat) : Nat := least' S C + extra S C + S + 3 + n

/-- **Lemma 11 for each circle, from the start.** -/
theorem short_each {S C n : Nat} (hS : 1 ≤ S) (bd : Bound S C) {c : List Run} (h : Good c)
    (small : c.length ≤ n) (nf : step S c ≠ c) (T : Nat) :
    Settled S (limC S C n) (at' (iter S T c)) := by
  refine settled_of (h.iter T) (never_frozen h nf T) (by unfold limC; omega) ?_
  rintro ⟨a, b, a1, P, tp, ab⟩
  have hN : 0 < (iter S T c).length := by have := (h.iter (S := S) T).two; omega
  let k := 2^T
  have big1 : k ≤ k*(iter S T c).length := Nat.le_mul_of_pos_right _ hN
  have P' : Stretch S (at' (iter S T c)) (k*(iter S T c).length + a) (k*(iter S T c).length + b) := by
    refine ⟨by have := P.le; omega, fun i h1 h2 => ?_, Or.inr ?_, ?_⟩
    · have := (frozen_circle (S := S) (iter S T c) k (i - k*(iter S T c).length)).mpr
        (P.frozen _ (by omega) (by omega))
      rwa [show k*(iter S T c).length + (i - k*(iter S T c).length) = i by omega] at this
    · rw [show k*(iter S T c).length + a - 1 = k*(iter S T c).length + (a-1) by omega, frozen_circle]
      exact P.left.resolve_left (by omega)
    · rw [Nat.add_assoc, frozen_circle]; exact P.right
  rw [← later_circle h] at P'
  obtain ⟨x, y, Q, x1, tq, xy⟩ := back_to_start hS bd h.row
    (fun t n => by
      rw [later_circle h]
      obtain ⟨i, h1, _, h3⟩ := turn (h.iter t) (never_frozen h nf t) n
      exact ⟨i, h1, h3⟩) P'
    (by unfold limC at ab; omega) (by omega)
    (by rw [later_circle h, Nat.add_assoc, drop_circle]; exact tp)
  have := Long.lt h nf (m := c.length) ⟨x, y, x1, Q, tq, by unfold limC least' at ab; omega⟩
  omega

/-- **One recurrence for all circles of at most `n` runs, from the first step on.** -/
theorem recurrence_each {S : Nat} (no : ¬ TwoRows S) (n : Nat) :
    ∃ (d : Nat) (a : Nat → Int), ∀ c, Good c → c.length ≤ n → ∀ t,
      wordLength S c (t+d) = isum (fun i => a i * wordLength S c (t+i)) d := by
  by_cases z : S = 0
  · subst z
    obtain ⟨d, a, h⟩ := recurrence_from (B := 5) bound_zero (fun c => c.length ≤ n) (fun _ => 0)
      fun c h _ _ t _ => settled_zero (h.iter t).row
    exact ⟨d, a, fun c hc hn t => h c hc hn t (Nat.zero_le _)⟩
  · have hS : 1 ≤ S := by omega
    obtain ⟨C, bd⟩ := long_wait (fast_of_no_rows hS no)
    obtain ⟨d, a, h⟩ := recurrence_from bd (fun c => c.length ≤ n) (fun _ => 0)
      fun c h hn nf t _ => short_each hS bd h hn nf t
    exact ⟨d, a, fun c hc hn t => h c hc hn t (Nat.zero_le _)⟩

/-- At slip 0 one recurrence serves all circles from the first step on. -/
theorem recurrence_zero : ∃ (d : Nat) (a : Nat → Int), ∀ c, Good c → ∀ t,
    wordLength 0 c (t+d) = isum (fun i => a i * wordLength 0 c (t+i)) d := by
  obtain ⟨d, a, h⟩ := recurrence_from (B := 5) bound_zero (fun _ => True) (fun _ => 0)
    fun c h _ _ t _ => settled_zero (h.iter t).row
  exact ⟨d, a, fun c hc t => h c hc trivial t (Nat.zero_le _)⟩

/-- The same for every whole number `s` as a slip. -/
theorem recurrence_each_all (s : Int) (no : ¬ TwoRows (side s)) (n : Nat) :
    ∃ (d : Nat) (a : Nat → Int), ∀ c, Good c → c.length ≤ n → ∀ t,
      wordLengthZ s c (t+d) = isum (fun i => a i * wordLengthZ s c (t+i)) d := by
  obtain ⟨d, a, h⟩ := recurrence_each no n
  refine ⟨d, a, fun c hc hn => ?_⟩
  by_cases p : 0 ≤ s
  · have e (t : Nat) : wordLengthZ s c t = wordLength (side s) c t := by
      unfold wordLengthZ wordLength side; rw [iterZ_nonneg p, ite_eq_left p]
    simp only [e]; exact h c hc hn
  · have e (t : Nat) : wordLengthZ s c t = wordLength (side s) c.reverse t := by
      unfold wordLengthZ wordLength side
      rw [iterZ_neg p, ite_eq_right p, expand_reverse, List.length_reverse]
    simp only [e]; exact h _ hc.reverse (by rw [List.length_reverse]; exact hn)

end Slipped
