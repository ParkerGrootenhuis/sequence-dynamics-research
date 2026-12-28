import Anchors
import RowCircle
/-!
# Stretches that end before no anchor become short (section 7 of PROOF.md)

A stretch is permanent if the run right behind it waits for ever, and temporary if not.
`round_back` follows a long temporary stretch back for `T` steps: it was longer then.
`short` is Lemma 11: in every circle that is not frozen, from some time on, `B` frozen runs in
a row always lie in a permanent stretch, and `B` depends on the slip only.
`permanent_local`: from then on one can see nearby whether a run is permanent.
-/
namespace Slipped

section
variable {S : Nat} {f : Nat → Run}

theorem frozen_drop (a i : Nat) : Frozen S (drop a f) i ↔ Frozen S f (a+i) := by
  refine ⟨Frozen.undrop, fun h => ⟨?_, fun x => h.2 ((ins_drop a i).mp x)⟩⟩
  rw [own_drop]; exact h.1

theorem pos_le (n : Nat) : pos f S n ≤ 2*n := by
  induction n with
  | zero => exact Nat.le_refl _
  | succ n ih => rw [pos_succ]; split <;> omega

theorem drop_drop (a b : Nat) : drop b (drop a f) = drop (a+b) f := by
  funext i; unfold drop; rw [Nat.add_assoc]

/-- The right end of a stretch, seen from a run in it. -/
theorem Stretch.endAt {a b : Nat} (h : Stretch S f a b) {p : Nat} (h1 : a ≤ p) (h2 : p+S+1 ≤ b) :
    EndAt S (drop p f) (b-p) := by
  refine ⟨by omega, fun i hi => (frozen_drop p i).mpr (h.frozen _ (by omega) (by omega)), ?_⟩
  rw [frozen_drop, show p+(b-p+1) = b+1 by omega]; exact h.right

theorem Chg.eq {b b1 q : Nat} (h : EndAt S f b) (c : Chg S f b q) (h1 : EndAt S (next S f) b1) :
    b1+S+2 = q := by
  obtain ⟨fz, nf⟩ := h.loss c
  have := c.lo; have := h.big
  have := h1.unique (c := q-S-2) (fun i hi => fz i (by omega))
    (by rw [show q-S-2+1 = q-S-1 by omega]; exact nf)
  omega

/-- What a parent must have at least. -/
def big (S : Nat) : Nat := 2*endB S + S + 1

/-- One step back. -/
theorem back_step (hf : GoodRow f) (fin : ∀ n, ∃ i, n ≤ i ∧ ¬ Frozen S f i) {c d k m : Nat}
    (J : Stretch S (next S f) c d) (long : c + big S + k + S + 2 ≤ d) (hm : 1 ≤ m) (hc : 2*m ≤ c)
    (temp : ¬ Endless S (drop (d+1) (next S f))) :
    ∃ a b, Stretch S f a b ∧ m ≤ a ∧ a + big S + k ≤ b ∧ c ≤ pos f S a ∧ pos f S a ≤ c+S+1 ∧
      ¬ Endless S (drop (b+1) f) ∧ d ≤ pos f S a + (b-a) + 1 := by
  obtain ⟨a, b, P, ab, st⟩ := parent hf fin J (by unfold big at long; omega)
  obtain ⟨_, p1, p2⟩ := st a (Nat.le_refl _) ab
  have pa := pos_le (S := S) (f := f) a
  have L : LeftEnd S f a := ⟨by omega, by
    rcases P.left with h | h
    · omega
    · exact h, fun i h1 h2 => P.frozen i h1 (by omega)⟩
  have left : pos f S a ≤ c+S+1 := by
    apply Nat.le_of_not_lt; intro l
    exact (J.frozen (pos f S a - S - 2) (by omega) (by omega)).2
      (L.full (by omega) fun q h1 h2 => J.frozen q (by omega) (by omega))
  have E := P.endAt (Nat.le_refl a) ab
  have fzJ (i : Nat) (hi : pos f S a + i ≤ d) : Frozen S (next S (drop a f)) i := by
    rw [next_drop, frozen_drop]; exact J.frozen _ (by omega) hi
  have right : d ≤ pos f S a + (b-a) + 1 := by
    apply Nat.le_of_not_lt; intro l
    rcases right_step E with same | ⟨q, ch⟩
    · rcases (E.wait same).2.2 with x | ⟨_, x, _⟩
      · exact x (fzJ _ (by omega))
      · exact x (fzJ _ (by omega))
    · have := ch.hi; exact (E.loss ch).2 (fzJ _ (by omega))
  refine ⟨a, b, P, by omega, by omega, p1, left, fun en => temp ?_, right⟩
  -- a permanent stretch stays the permanent stretch before the same anchor
  have q1 : pos (drop a f) S (b-a+1) = b-a+1 :=
    pos_quiet (L := b-a+1) (fun i hi => (E.frozen i (by omega)).2) _ (Nat.le_refl _)
  have pb := pos_drop (S := S) (f := f) a (b-a+1)
  rw [q1, show a+(b-a+1) = b+1 by omega] at pb
  have same : ∀ i, i ≤ b-a+S+1 → (next S (drop a f) i).len = (drop a f i).len := by
    intro i hi
    by_cases l : i ≤ b-a
    · rw [E.keep i l]
    · have := (en.2 0).2 (i-(b-a+1)) (by omega)
      change (next S (drop (b+1) f) _).len = (drop (b+1) f _).len at this
      rw [next_drop, ← pb] at this
      rw [next_drop]
      unfold drop at this ⊢
      rwa [show pos f S a + (b-a+1) + (i-(b-a+1)) = pos f S a + i by omega,
        show b+1+(i-(b-a+1)) = a+i by omega] at this
  have fz := (E.wait same).2.1
  have en1 : Endless S (drop (pos f S (b+1)) (next S f)) := by
    have := en.later 1
    change Endless S (next S (drop (b+1) f)) at this
    rwa [next_drop] at this
  have nf : ¬ Frozen S (next S f) (pos f S (b+1)) := fun x =>
    ((frozen_drop (pos f S (b+1)) 0).mpr x).2 (en1.2 0).1
  have : d+1 = pos f S (b+1) := by
    apply Nat.le_antisymm
    · apply Nat.le_of_not_lt; intro l
      exact nf (J.frozen _ (by omega) (by omega))
    · apply Nat.le_of_not_lt; intro l
      have := fz (d+1-pos f S a) (by omega)
      rw [next_drop, frozen_drop, show pos f S a + (d+1-pos f S a) = d+1 by omega] at this
      exact J.right this
  rwa [this]

/-- A long temporary stretch, followed back for `T` steps. -/
theorem chain (hf : GoodRow f) (T : Nat) : ∀ c d,
    (∀ t, ∀ n, ∃ i, n ≤ i ∧ ¬ Frozen S (later S f t) i) →
    Stretch S (later S f T) c d → c + big S + (S*T + 2*T) ≤ d → 2^T ≤ c →
    ¬ Endless S (drop (d+1) (later S f T)) →
    ∃ a b : Nat → Nat, a T = c ∧ b T = d ∧
      (∀ t, t ≤ T → Stretch S (later S f t) (a t) (b t) ∧ 1 ≤ a t ∧
        a t + big S + (S*t + 2*t) ≤ b t) ∧ ¬ Endless S (drop (b 0 + 1) f) ∧
      ∀ t, t < T → a (t+1) ≤ pos (later S f t) S (a t) ∧
        pos (later S f t) S (a t) ≤ a (t+1) + S + 1 := by
  induction T with
  | zero =>
    intro c d _ J long hc temp
    exact ⟨fun _ => c, fun _ => d, rfl, rfl, fun t ht => by
      have : t = 0 := by omega
      subst this; exact ⟨J, hc, long⟩, temp, fun t ht => by omega⟩
  | succ T ih =>
    intro c d fin J long hc temp
    rw [Nat.mul_succ] at long
    rw [Nat.pow_succ] at hc
    obtain ⟨x, y, P, m1, m2, m3, m4, tp, _⟩ := back_step (hf.later T) (fin T) (k := S*T+2*T)
      (m := 2^T) J (by omega) Nat.one_le_two_pow (by omega) temp
    obtain ⟨a, b, ea, eb, st, t0, li⟩ := ih x y fin P m2 m1 tp
    refine ⟨fun t => if t ≤ T then a t else c, fun t => if t ≤ T then b t else d, ?_, ?_, ?_, ?_, ?_⟩
    · exact ite_eq_right (by omega)
    · exact ite_eq_right (by omega)
    · intro t ht
      by_cases l : t ≤ T
      · simp only [ite_eq_left l]; exact st t l
      · simp only [ite_eq_right l]
        have : t = T+1 := by omega
        subst this
        have := Nat.one_le_two_pow (n := T)
        rw [Nat.mul_succ]; exact ⟨J, by omega, by omega⟩
    · simpa using t0
    · intro t ht
      have l : t ≤ T := by omega
      simp only [ite_eq_left l]
      by_cases l' : t+1 ≤ T
      · simp only [ite_eq_left l']; exact li t (by omega)
      · simp only [ite_eq_right l']
        have : t = T := by omega
        subst this; rw [ea]; exact ⟨m3, m4⟩

/-- The right end begins to lose runs after at most `C` steps, if the run behind it is not an
anchor. After that loss it is before its first place. -/
theorem first_loss (hS : 1 ≤ S) (hf : GoodRow f) {C T : Nat} (bd : Bound S C) (hT : C+1 ≤ T)
    (e : Nat → Nat) (ends : ∀ t, t ≤ T → EndAt S (later S f t) (e t))
    (temp : ¬ Endless S (drop (e 0 + 1) f)) :
    ∃ s, s ≤ C ∧ e (s+1) < e s ∧ e (s+1) + 1 ≤ e 0 := by
  have ex : ∃ s, s < C ∧ e (s+1) ≠ e s := by
    apply Classical.byContradiction; intro no
    have st (s : Nat) : s ≤ C → e s = e 0 := by
      induction s with
      | zero => intro _; rfl
      | succ s ih =>
        intro h
        exact (Classical.byContradiction fun x => no ⟨s, by omega, x⟩ : e (s+1) = e s).trans (ih (by omega))
    have mv (s : Nat) : s ≤ C → later S (drop (e 0 + 1) f) s = drop (e 0 + 1) (later S f s) := by
      induction s with
      | zero => intro _; rfl
      | succ s ih =>
        intro h
        show next S (later S (drop (e 0 + 1) f) s) = _
        have E := ends s (by omega)
        rw [ih (by omega), next_drop, pos_quiet (L := e 0 + 1) (fun i hi => (E.frozen i (by
          rw [st s (by omega)]; omega)).2) _ (Nat.le_refl _)]
        rfl
    apply temp
    refine bd _ (hf.drop _) fun s hs => ?_
    have E := ends s (by omega)
    have E1 := ends (s+1) (by omega)
    have es := st s (by omega); have es1 := st (s+1) (by omega)
    rcases right_step E with same | ⟨q, ch⟩
    · refine ⟨?_, fun i hi => ?_⟩
      · rw [mv s (by omega), ins_drop, ← es]; exact (E.wait same).1
      · have a := mv (s+1) (by omega)
        change next S (later S (drop (e 0 + 1) f) s) = _ at a
        rw [a, mv s (by omega)]
        exact same (e 0 + 1 + i) (by omega)
    · have := ch.eq E E1; have := ch.hi; omega
  obtain ⟨s, ⟨hs, ne⟩, mn⟩ := least _ ex
  have st (r : Nat) : r ≤ s → e r = e 0 := by
    induction r with
    | zero => intro _; rfl
    | succ r ih =>
      intro h
      exact (Classical.byContradiction fun x => mn r (by omega) ⟨by omega, x⟩ : e (r+1) = e r).trans (ih (by omega))
  have es := st s (Nat.le_refl _)
  have E := ends s (by omega)
  have E1 := ends (s+1) (by omega)
  have E2 := ends (s+2)
  rcases right_step E with same | ⟨q, ch⟩
  · obtain ⟨_, fz, alt⟩ := E.wait same
    have ge : e s ≤ e (s+1) := Nat.le_of_not_lt fun l => E1.behind (fz _ l)
    have f1 : Frozen S (next S (later S f s)) (e s + 1) := E1.frozen _ (by omega)
    rcases alt with x | ⟨_, x, y⟩
    · exact (x f1).elim
    · have e1 : e (s+1) = e s + 1 := by
        apply Nat.le_antisymm _ (by omega)
        apply Nat.le_of_not_lt; intro l
        exact x (E1.frozen _ (by omega))
      have ch : Chg S (later S f (s+1)) (e (s+1)) (e s + 2) :=
        ⟨by omega, by omega, fun i hi => by rw [E1.keep i (by omega)], y⟩
      have := ch.eq E1 (E2 (by omega))
      exact ⟨s+1, by omega, by rw [show s+1+1 = s+2 by omega]; omega,
        by rw [show s+1+1 = s+2 by omega]; omega⟩
  · have := ch.eq E E1; have := ch.hi
    exact ⟨s, by omega, by omega, by omega⟩

/-- The number of steps to go back. -/
def rounds (S C : Nat) : Nat := C + 1 + (2*S+12)*(S*(C+1)+1)

/-- **The heart of Lemma 11.** A long temporary stretch was longer `rounds S C` steps ago. -/
theorem round_back (hS : 1 ≤ S) (hf : GoodRow f) {C : Nat} (bd : Bound S C)
    (fin : ∀ t, ∀ n, ∃ i, n ≤ i ∧ ¬ Frozen S (later S f t) i) {T c d : Nat} (hT : T = rounds S C)
    (J : Stretch S (later S f T) c d) (long : c + big S + (S*T + 2*T) ≤ d) (hc : 2^T ≤ c)
    (temp : ¬ Endless S (drop (d+1) (later S f T))) :
    ∃ a b, Stretch S f a b ∧ 1 ≤ a ∧ ¬ Endless S (drop (b+1) f) ∧ d + a + 1 ≤ b + c := by
  obtain ⟨a, b, ea, eb, st, t0, li⟩ := chain hf T c d fin J long hc temp
  have bigS : S+1 ≤ big S := by unfold big; omega
  let g := fun t => pos (later S f t) S (a t) - a (t+1)
  have hg (t : Nat) (ht : t < T) : a (t+1) + g t = pos (later S f t) S (a t) ∧ g t ≤ S+1 := by
    have := li t ht; simp only [g]; omega
  have G (t : Nat) : t ≤ T → total g t ≤ S*t + t := by
    induction t with
    | zero => intro _; exact Nat.zero_le _
    | succ t ih =>
      intro h; have := ih (by omega); have := hg t (by omega)
      rw [Nat.mul_succ]; simp only [total]; omega
  -- the left end
  have lg := left_gain (T := T) hS a g
    (fun t ht => by
      obtain ⟨P, h1, h2⟩ := st t ht
      exact ⟨h1, P.left.resolve_left (by omega), fun i x y => P.frozen i x (by omega)⟩)
    (fun t ht => (hg t ht).1)
    (fun t ht q x y => by
      obtain ⟨P, h1, h2⟩ := st (t+1) (by omega)
      have := li t ht
      exact P.frozen q x (by omega))
  -- the right end, seen from the first run of the stretch at time 0
  have mv (t : Nat) : t ≤ T → later S (drop (a 0) f) t = drop (a t + total g t) (later S f t) := by
    induction t with
    | zero => intro _; rfl
    | succ t ih =>
      intro h
      obtain ⟨P, _, h2⟩ := st t (by omega)
      have := G t (by omega)
      show next S (later S (drop (a 0) f) t) = _
      rw [ih (by omega), next_drop, pos_run _ fun i x y => (P.frozen i x (by omega)).2,
        ← (hg t (by omega)).1, Nat.add_assoc, Nat.add_comm (g t)]
      rfl
  let e := fun t => b t - (a t + total g t)
  have ends (t : Nat) (ht : t ≤ T) : EndAt S (later S (drop (a 0) f) t) (e t) := by
    obtain ⟨P, _, h2⟩ := st t ht
    have := G t ht
    rw [mv t ht]; exact P.endAt (by omega) (by omega)
  have s0 := (st 0 (Nat.zero_le _)).2.2
  have e0 : e 0 = b 0 - a 0 := rfl
  have T1 : T = C + 1 + (2*S+12)*(S*(C+1)+1) := hT
  obtain ⟨s, hs, l1, l2⟩ := first_loss hS (hf.drop (a 0)) bd (T := T) (by omega) e ends (by
    rw [drop_drop, e0, show a 0 + (b 0 - a 0 + 1) = b 0 + 1 by omega]; exact t0)
  obtain ⟨r, hr⟩ : ∃ r, T = s+1+r := ⟨T-s-1, by omega⟩
  have rl := right_loss hS ((hf.drop (a 0)).later s) (fun t => e (s+t)) r
    (fun t ht => by rw [← later_add]; exact ends _ (by omega)) l1
  have dv : S*(C+1)+1 ≤ r/(2*S+12) := by
    rw [Nat.le_div_iff_mul_le (by omega), Nat.mul_comm]; omega
  have ms : S*(s+1) ≤ S*(C+1) := Nat.mul_le_mul_left S (by omega)
  have mT : S*T = S*(s+1) + S*r := by rw [hr, Nat.mul_add]
  rw [show s+(1+r) = T by omega] at rl
  obtain ⟨P, h1, h2⟩ := st T (Nat.le_refl _)
  have gT := G T (Nat.le_refl _)
  have eT : e T = b T - (a T + total g T) := rfl
  obtain ⟨P0, p1, _⟩ := st 0 (Nat.zero_le _)
  exact ⟨a 0, b 0, P0, p1, t0, by omega⟩

/-- Run `i` lies in a permanent stretch. -/
def Permanent (S : Nat) (f : Nat → Run) (i : Nat) : Prop :=
  ∃ b, i ≤ b ∧ (∀ j, i ≤ j → j ≤ b → Frozen S f j) ∧ Endless S (drop (b+1) f)

/-- `B` frozen runs in a row always lie in a permanent stretch. -/
def Settled (S B : Nat) (f : Nat → Run) : Prop :=
  ∀ a, (∀ i, a ≤ i → i < a+B → Frozen S f i) → Permanent S f a

/-- **From then on one can see nearby whether a run is permanent.** -/
theorem permanent_local {B C : Nat} (bd : Bound S C) {g : Nat → Run} (hg : GoodRow g)
    (sg : Settled S B g) {i j : Nat} (same : ∀ k, k < B + (C+1)*(S+1) + S + 1 → f (i+k) = g (j+k))
    (h : Permanent S f i) : Permanent S g j := by
  obtain ⟨b, ib, fz, en⟩ := h
  have mv (k : Nat) (hk : k < B) (x : Frozen S f (i+k)) : Frozen S g (j+k) := by
    refine x.congr (same k (by omega)).symm ?_ ?_ ?_
    · rw [Nat.add_assoc, Nat.add_assoc, same (k+1) (by omega)]
    · rw [Nat.add_assoc, Nat.add_assoc, same (k+S) (by omega)]
    · rw [show j+k+S+1 = j+(k+S+1) by omega, show i+k+S+1 = i+(k+S+1) by omega, same _ (by omega)]
  by_cases l : i+B ≤ b+1
  · refine sg j fun m h1 h2 => ?_
    have := mv (m-j) (by omega) (fz _ (by omega) (by omega))
    rwa [show j+(m-j) = m by omega] at this
  · refine ⟨j+(b-i), by omega, fun m h1 h2 => ?_, ?_⟩
    · have := mv (m-j) (by omega) (fz _ (by omega) (by omega))
      rwa [show j+(m-j) = m by omega] at this
    · refine anchor_local bd en (hg.drop _) fun k hk => ?_
      unfold drop
      rw [show b+1+k = i+(b-i+1+k) by omega, show j+(b-i)+1+k = j+(b-i+1+k) by omega]
      exact same _ (by omega)
end

/-! ### Circles -/

section Circle
variable {S : Nat} {c : List Run}

theorem Good.row (h : Good c) : GoodRow (at' c) := ⟨h.digit, h.len, h.ne⟩

theorem later_circle (h : Good c) (t : Nat) : later S (at' c) t = at' (iter S t c) := by
  induction t with
  | zero => rfl
  | succ t ih =>
    show next S (later S (at' c) t) = _
    rw [ih, next_circle S (by have := (h.iter (S := S) t).two; omega)]; rfl

theorem drop_circle (c : List Run) (k a : Nat) : drop (k*c.length + a) (at' c) = drop a (at' c) := by
  funext i; unfold drop at'
  rw [show k*c.length + a + i = a + i + c.length*k by rw [Nat.mul_comm k]; omega,
    Nat.add_mul_mod_self_left]

theorem frozen_circle (c : List Run) (k i : Nat) :
    Frozen S (at' c) (k*c.length + i) ↔ Frozen S (at' c) i := by
  rw [← frozen_drop, show drop (k*c.length) (at' c) = at' c from by
    have := drop_circle c k 0
    rw [Nat.add_zero] at this; rw [this]; funext i; unfold drop; rw [Nat.zero_add]]

/-- Every full turn of a circle that is not frozen has a run that is not frozen. -/
theorem turn (h : Good c) (nf : step S c ≠ c) (n : Nat) :
    ∃ i, n ≤ i ∧ i < n + c.length ∧ ¬ Frozen S (at' c) i := by
  have hN : 0 < c.length := by have := h.two; omega
  apply Classical.byContradiction; intro no
  have up (i : Nat) (hi : n ≤ i) : Frozen S (at' c) i := by
    induction i using Nat.strongRecOn with
    | _ i ih =>
      by_cases l : i < n + c.length
      · exact Classical.byContradiction fun x => no ⟨i, hi, l, x⟩
      · have := (frozen_circle (S := S) c 1 (i-c.length)).mpr (ih _ (by omega) (by omega))
        rwa [Nat.one_mul, show c.length + (i-c.length) = i by omega] at this
  have all (i : Nat) : Frozen S (at' c) i := by
    refine (frozen_circle c n i).mp (up _ ?_)
    have := Nat.le_mul_of_pos_right n hN; omega
  have p : (step S c).length = c.length := by
    rw [step_length]; exact pos_quiet (L := c.length) (fun i _ => (all i).2) _ (Nat.le_refl _)
  exact nf (ext_at p fun i => by rw [at_step S c hN p]; exact (all i).1)

theorem never_frozen (h : Good c) (nf : step S c ≠ c) : ∀ t, step S (iter S t c) ≠ iter S t c := by
  intro t
  induction t with
  | zero => exact nf
  | succ t ih => exact fun x => ih (fact_two S (h.iter t) x)

/-- The circle has a temporary stretch of at least `m` runs. -/
def Long (S : Nat) (c : List Run) (m : Nat) : Prop := ∃ a b, 1 ≤ a ∧ Stretch S (at' c) a b ∧
  ¬ Endless S (drop (b+1) (at' c)) ∧ a + m ≤ b + 1

theorem Long.lt (h : Good c) (nf : step S c ≠ c) {m : Nat} (l : Long S c m) : m < c.length := by
  obtain ⟨a, b, _, P, _, hm⟩ := l
  obtain ⟨i, h1, h2, x⟩ := turn h nf a
  apply Nat.lt_of_not_le; intro y
  exact x (P.frozen i h1 (by omega))

/-- Lengths of `lim S C` or more count as long. -/
def lim (S C : Nat) : Nat := big S + (S*rounds S C + 2*rounds S C) + 1

theorem Long.back (hS : 1 ≤ S) {C : Nat} (bd : Bound S C) (h : Good c) (nf : step S c ≠ c) {m : Nat}
    (hm : lim S C ≤ m) (l : Long S (iter S (rounds S C) c) m) : Long S c (m+1) := by
  obtain ⟨a, b, a1, P, tp, ab⟩ := l
  have g := h.iter (S := S) (rounds S C)
  generalize hT : rounds S C = T at *
  have hN : 0 < (iter S T c).length := by have := g.two; omega
  -- go round the circle until there is enough room on the left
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
  obtain ⟨x, y, Q, x1, tq, xy⟩ := round_back hS h.row bd
    (fun t n => by
      rw [later_circle h]
      obtain ⟨i, h1, _, h3⟩ := turn (h.iter t) (never_frozen h nf t) n
      exact ⟨i, h1, h3⟩) hT.symm P'
    (by unfold lim at hm; rw [hT] at hm; omega) (by omega)
    (by rw [later_circle h, Nat.add_assoc, drop_circle]; exact tp)
  exact ⟨x, y, x1, Q, tq, by omega⟩

theorem iter_length (S : Nat) (c : List Run) {s t : Nat} (h : s ≤ t) :
    (iter S s c).length ≤ (iter S t c).length := by
  induction t with
  | zero => have : s = 0 := by omega
            subst this; exact Nat.le_refl _
  | succ t ih =>
    by_cases e : s = t+1
    · subst e; exact Nat.le_refl _
    · exact Nat.le_trans (ih (by omega)) (length_le_step S _)

/-- Without a long temporary stretch, `B` frozen runs in a row lie in a permanent one. -/
theorem settled_of {u : List Run} {B : Nat} (g : Good u) (nf' : step S u ≠ u) (B1 : 1 ≤ B)
    (noLong : ¬ Long S u B) : Settled S B (at' u) := by
  intro a fz
  have hN : 0 < u.length := by have := g.two; omega
  -- the stretch around these runs, one turn further on
  obtain ⟨x, ⟨x1, x2⟩, xm⟩ := least (fun i => u.length + a ≤ i ∧ ¬ Frozen S (at' u) i) (by
    obtain ⟨i, h1, _, h3⟩ := turn g nf' (u.length + a); exact ⟨i, h1, h3⟩)
  have shift (i : Nat) : Frozen S (at' u) (u.length + i) ↔ Frozen S (at' u) i := by
    have := frozen_circle (S := S) u 1 i; rwa [Nat.one_mul] at this
  have xB : u.length + a + B ≤ x := by
    apply Nat.le_of_not_lt; intro l
    have := (shift (x-u.length)).mpr (fz _ (by omega) (by omega))
    rw [show u.length + (x-u.length) = x by omega] at this; exact x2 this
  obtain ⟨n, ⟨n1, n2⟩, nm⟩ := least (fun n => n < u.length + a ∧
      ¬ Frozen S (at' u) (u.length + a - 1 - n)) (by
    obtain ⟨i, h1, h2, h3⟩ := turn g nf' a
    exact ⟨u.length+a-1-i, by omega, by rwa [show u.length+a-1-(u.length+a-1-i) = i by omega]⟩)
  have mid (i : Nat) (h1 : u.length + a - n ≤ i) (h2 : i < x) : Frozen S (at' u) i := by
    apply Classical.byContradiction; intro z
    by_cases l : u.length + a ≤ i
    · exact xm i h2 ⟨l, z⟩
    · exact nm (u.length+a-1-i) (by omega) ⟨by omega, by
        rwa [show u.length+a-1-(u.length+a-1-i) = i by omega]⟩
  have en : Endless S (drop x (at' u)) := by
    apply Classical.byContradiction; intro z
    apply noLong
    refine ⟨u.length+a-n, x-1, by omega, ⟨by omega, fun i h1 h2 => mid i h1 (by omega), Or.inr ?_, ?_⟩, ?_, by omega⟩
    · rwa [show u.length+a-n-1 = u.length+a-1-n by omega]
    · rwa [show x-1+1 = x by omega]
    · rwa [show x-1+1 = x by omega]
  refine ⟨x-1-u.length, by omega, fun j h1 h2 => ?_, ?_⟩
  · exact (shift j).mp (mid _ (by omega) (by omega))
  · have := drop_circle u 1 (x-u.length)
    rw [Nat.one_mul, show u.length + (x-u.length) = x by omega] at this
    rwa [show x-1-u.length+1 = x-u.length by omega, ← this]

/-- **Lemma 11.** `lim S C` depends on the slip only. In every circle that is not frozen, from
some time on, so many frozen runs in a row always lie in a permanent stretch. -/
theorem short (hS : 1 ≤ S) {C : Nat} (bd : Bound S C) (h : Good c) (nf : step S c ≠ c) :
    ∃ t1, ∀ t, t1 ≤ t → Settled S (lim S C) (at' (iter S t c)) := by
  generalize hT : rounds S C = T
  have T1 : 1 ≤ T := by unfold rounds at hT; omega
  refine ⟨T*((iter S T c).length + 1), fun t ht => ?_⟩
  -- a long temporary stretch now would have been longer than the circle at the beginning
  have noLong : ¬ Long S (iter S t c) (lim S C) := by
    intro l
    have go (k : Nat) : ∀ s m, lim S C ≤ m → Long S (iter S (s+k*T) c) m →
        Long S (iter S s c) (m+k) := by
      induction k with
      | zero => intro s m _ l; rw [Nat.zero_mul] at l; exact l
      | succ k ih =>
        intro s m hm l
        rw [Nat.succ_mul, ← Nat.add_assoc, iter_add] at l
        have := Long.back hS bd (h.iter (s+k*T)) (never_frozen h nf _) hm (by rw [hT]; exact l)
        have := ih s (m+1) (by omega) this
        rwa [show m+1+k = m+(k+1) by omega] at this
    have e : t = t%T + (t/T)*T := by rw [Nat.mul_comm]; exact (Nat.mod_add_div t T).symm
    rw [e] at l
    have a1 := (go _ _ _ (Nat.le_refl _) l).lt (h.iter _) (never_frozen h nf _)
    have a2 := iter_length S c (Nat.le_of_lt (Nat.mod_lt t T1))
    have a3 : (iter S T c).length + 1 ≤ t/T := by
      rw [Nat.le_div_iff_mul_le (by omega), Nat.mul_comm]; exact ht
    omega
  exact settled_of (h.iter t) (never_frozen h nf t) (by unfold lim; omega) noLong
end Circle

/-- **Sections 2 to 7 together.** If a slip has no two rows A and B, there are numbers `B` and
`C` for this slip: `C` wait steps in a row are an endless wait, and in every circle that is not
frozen `B` frozen runs in a row lie in a permanent stretch from some time on. -/
theorem without_two_rows {S : Nat} (hS : 1 ≤ S) (no : ¬ TwoRows S) :
    ∃ B C, Bound S C ∧ ∀ c, Good c → step S c ≠ c →
      ∃ t1, ∀ t, t1 ≤ t → Settled S B (at' (iter S t c)) := by
  obtain ⟨C, bd⟩ := long_wait (fast_of_no_rows hS no)
  exact ⟨lim S C, C, bd, fun c h nf => short hS bd h nf⟩

end Slipped
