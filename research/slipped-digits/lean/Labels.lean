import Melting
/-!
# Labels (section 8 of PROOF.md, Lemmas 12 and 13)

A run is a *wall* if it waits for ever or is permanent. Then its digit and the lengths at the
places 0 to `S` from it never change, and no run before it ever asks for more. The *stop* of a
row is its first wall behind place 0, or place `r` if there is none up to there. `Alike` says
that two rows have the same stop, both or neither a wall there, and the same digits up to it
and lengths up to `S` places further. `alike_children` is Lemma 13: then the runs that come
from place 0 in five steps are as many in both rows, and alike one by one.
-/
namespace Slipped

/-! ### Where a run goes in `t` steps -/

def place (S : Nat) (f : Nat → Run) : Nat → Nat → Nat
  | 0, n => n
  | t+1, n => pos (later S f t) S (place S f t n)

section Place
variable {S : Nat} {f g : Nat → Run}

theorem later_drop' (a t : Nat) : later S (drop a f) t = drop (place S f t a) (later S f t) := by
  induction t with
  | zero => rfl
  | succ t ih => show next S (later S (drop a f) t) = _; rw [ih, next_drop]; rfl

theorem place_drop (a m t : Nat) :
    place S f t a + place S (drop a f) t m = place S f t (a+m) := by
  induction t with
  | zero => rfl
  | succ t ih => simp only [place]; rw [later_drop', pos_drop, ih]

theorem place_add (s t n : Nat) :
    place S f (s+t) n = place S (later S f s) t (place S f s n) := by
  induction t with
  | zero => rfl
  | succ t ih =>
    show pos (later S f (s+t)) S (place S f (s+t) n) = _
    rw [ih, later_add]; rfl

theorem place_time {s t : Nat} (h : s ≤ t) (n : Nat) : place S f s n ≤ place S f t n := by
  induction t with
  | zero => have : s = 0 := by omega
            subst this; exact Nat.le_refl _
  | succ t ih =>
    by_cases e : s = t+1
    · subst e; exact Nat.le_refl _
    · exact Nat.le_trans (ih (by omega)) (lt_pos S _ _)

theorem place_gap (t a k : Nat) : place S f t a + k ≤ place S f t (a+k) := by
  rw [← place_drop]; have := place_time (S := S) (f := drop a f) (Nat.zero_le t) k
  exact Nat.add_le_add_left this _

/-- Agreement, with the insertions won back. -/
theorem place_agree (t : Nat) : ∀ n, (∀ i, i < n + t*(S+1) → f i = g i) →
    place S f t n = place S g t n ∧ ∀ i, i < place S f t n → later S f t i = later S g t i := by
  induction t with
  | zero => intro n h; exact ⟨rfl, fun i hi => h i (by rw [Nat.zero_mul]; exact hi)⟩
  | succ t ih =>
    intro n h
    rw [Nat.succ_mul] at h
    obtain ⟨_, a⟩ := ih (n+S+1) fun i hi => h i (by omega)
    obtain ⟨p, _⟩ := ih n fun i hi => h i (by omega)
    have gp := place_gap (S := S) (f := f) t n (S+1)
    rw [← Nat.add_assoc n S 1] at gp
    have o : out (later S f t) S (place S f t n) = out (later S g t) S (place S f t n) :=
      out_agree fun i hi => a i (by omega)
    have q : pos (later S f t) S (place S f t n) = pos (later S g t) S (place S f t n) :=
      congrArg List.length o
    refine ⟨by simp only [place]; rw [← p, q], fun i hi => ?_⟩
    show next S _ i = next S _ i
    simp only [place] at hi
    rw [next_eq S _ hi, next_eq S _ (q ▸ hi), o]
end Place

/-! ### Walls -/

def Wall (S : Nat) (f : Nat → Run) (n : Nat) : Prop :=
  Endless S (drop n f) ∨ Permanent S f n

/-- The same digits up to place `n`, and the same lengths up to place `n+S`. -/
def Same (S n : Nat) (f g : Nat → Run) : Prop :=
  (∀ i, i ≤ n → (f i).digit = (g i).digit) ∧ ∀ i, i ≤ n+S → (f i).len = (g i).len

section
variable {S : Nat} {f g : Nat → Run} {n : Nat}

theorem Same.symm (h : Same S n f g) : Same S n g f :=
  ⟨fun i hi => (h.1 i hi).symm, fun i hi => (h.2 i hi).symm⟩

theorem Same.le (h : Same S n f g) {m : Nat} (hm : m ≤ n) : Same S m f g :=
  ⟨fun i hi => h.1 i (by omega), fun i hi => h.2 i (by omega)⟩

theorem Same.drop (h : Same S n f g) {j : Nat} (hj : j ≤ n) :
    Same S (n-j) (drop j f) (drop j g) :=
  ⟨fun i hi => h.1 (j+i) (by omega), fun i hi => h.2 (j+i) (by omega)⟩

theorem Permanent.keep (h : Permanent S f n) :
    (∀ k, k ≤ S → (next S f (pos f S n + k)).len = (f (n+k)).len) ∧
      Permanent S (next S f) (pos f S n) := by
  obtain ⟨b, nb, fz, en⟩ := h
  have pr (k : Nat) (hk : n+k ≤ b+1) : pos f S (n+k) = pos f S n + k :=
    pos_run k fun i x y => (fz i x (by omega)).2
  have pb := pr (b+1-n) (by omega)
  rw [show n+(b+1-n) = b+1 by omega] at pb
  have lens (k : Nat) (hk : n+k ≤ b+1+S) : (next S f (pos f S n + k)).len = (f (n+k)).len := by
    by_cases l : n+k ≤ b
    · rw [← pr k (by omega), next_own]; exact congrArg Run.len (fz _ (by omega) l).1
    · have := (en.2 0).2 (n+k-(b+1)) (by omega)
      change (next S (Slipped.drop (b+1) f) _).len = (Slipped.drop (b+1) f _).len at this
      rw [next_drop, pb] at this
      unfold Slipped.drop at this
      rwa [show pos f S n + (b+1-n) + (n+k-(b+1)) = pos f S n + k by omega,
        show b+1+(n+k-(b+1)) = n+k by omega] at this
  have digs (k : Nat) (hk : n+k ≤ b+1) : (next S f (pos f S n + k)).digit = (f (n+k)).digit := by
    rw [← pr k hk, next_own]; rfl
  refine ⟨fun k hk => lens k (by omega), pos f S n + (b-n), by omega, fun j h1 h2 => ?_, ?_⟩
  · obtain ⟨k, rfl⟩ : ∃ k, j = pos f S n + k := ⟨j - pos f S n, by omega⟩
    refine (fz (n+k) (by omega) (by omega)).congr
      (run_eq (digs k (by omega)) (lens k (by omega))) ?_ ?_ ?_
    · rw [Nat.add_assoc, digs (k+1) (by omega), Nat.add_assoc]
    · rw [Nat.add_assoc, lens (k+S) (by omega), Nat.add_assoc]
    · rw [show pos f S n + k + S + 1 = pos f S n + (k+S+1) by omega, lens (k+S+1) (by omega),
        show n + (k+S+1) = n+k+S+1 by omega]
  · have := en.later 1
    change Endless S (next S (Slipped.drop (b+1) f)) at this
    rw [next_drop, pb] at this
    rwa [show pos f S n + (b-n) + 1 = pos f S n + (b+1-n) by omega]

/-- A wall stays a wall, and what one sees of it stays the same. -/
theorem Wall.keep (h : Wall S f n) :
    (∀ k, k ≤ S → (next S f (pos f S n + k)).len = (f (n+k)).len) ∧
      Wall S (next S f) (pos f S n) := by
  rcases h with en | p
  · constructor
    · intro k hk
      have := (en.2 0).2 k hk
      change (next S (Slipped.drop n f) k).len = _ at this
      rw [next_drop] at this; exact this
    · left
      have := en.later 1
      change Endless S (next S (Slipped.drop n f)) at this
      rwa [next_drop] at this
  · exact ⟨p.keep.1, Or.inr p.keep.2⟩

/-- What comes from the runs before a wall is decided by the runs before it. -/
theorem Same.out (h : Same S n f g) {q : Nat} (hq : q ≤ n) : out f S q = out g S q := by
  have bl (i : Nat) (hi : i < n) : block f S i = block g S i := by
    have a := h.1 i (by omega); have b := h.1 (i+1) (by omega)
    have c := h.2 (i+S) (by omega); have d := h.2 (i+S+1) (by omega)
    have e : Ins f S i ↔ Ins g S i := by unfold Ins; rw [a, b, d]
    unfold block own
    by_cases u : Ins g S i
    · rw [ite_eq_left (e.mpr u), ite_eq_left u, a, c, d]
    · rw [ite_eq_right (fun v => u (e.mp v)), ite_eq_right u, a, c, d]
  induction q with
  | zero => rfl
  | succ q ih => rw [out_succ, out_succ, ih (by omega), bl q (by omega)]

theorem Same.pos (h : Same S n f g) {q : Nat} (hq : q ≤ n) : pos f S q = pos g S q :=
  congrArg List.length (h.out hq)

theorem Same.next (h : Same S n f g) (wf : Wall S f n) (wg : Wall S g n) :
    Same S (Slipped.pos f S n) (next S f) (next S g) := by
  have p := h.pos (Nat.le_refl n)
  have low (i : Nat) (hi : i < Slipped.pos f S n) : Slipped.next S f i = Slipped.next S g i := by
    rw [next_eq S f hi, next_eq S g (p ▸ hi), h.out (Nat.le_refl n)]
  constructor
  · intro i hi
    by_cases l : i < Slipped.pos f S n
    · rw [low i l]
    · have : i = Slipped.pos f S n := by omega
      subst this
      rw [next_own, p, next_own]; exact h.1 n (Nat.le_refl _)
  · intro i hi
    by_cases l : i < Slipped.pos f S n
    · rw [low i l]
    · obtain ⟨k, rfl⟩ : ∃ k, i = Slipped.pos f S n + k := ⟨i - Slipped.pos f S n, by omega⟩
      rw [wf.keep.1 k (by omega), p, wg.keep.1 k (by omega)]
      exact h.2 _ (by omega)

/-- Two rows with the same runs before a wall, for all time. -/
structure Twin (S n : Nat) (f g : Nat → Run) : Prop where
  same : Same S n f g
  left : Wall S f n
  right : Wall S g n

theorem Twin.symm (h : Twin S n f g) : Twin S n g f := ⟨h.same.symm, h.right, h.left⟩

theorem Twin.later (h : Twin S n f g) (t : Nat) :
    Twin S (place S f t n) (later S f t) (later S g t) ∧
      ∀ q, q ≤ n → place S f t q = place S g t q := by
  induction t with
  | zero => exact ⟨h, fun q _ => rfl⟩
  | succ t ih =>
    obtain ⟨w, p⟩ := ih
    refine ⟨⟨w.same.next w.left w.right, w.left.keep.2, ?_⟩, fun q hq => ?_⟩
    · have := w.right.keep.2
      rwa [← w.same.pos (Nat.le_refl _)] at this
    · simp only [place]
      rw [← p q hq]
      refine w.same.pos ?_
      have := place_gap (S := S) (f := f) t q (n-q)
      rw [show q+(n-q) = n by omega] at this; omega

/-- So it is known which runs before the wall wait for ever. -/
theorem Twin.endless (h : Twin S n f g) (hg : GoodRow g) {q : Nat} (hq : q < n)
    (en : Endless S (Slipped.drop q f)) : Endless S (Slipped.drop q g) := by
  refine ⟨hg.drop q, fun t => ?_⟩
  obtain ⟨w, p⟩ := h.later t
  obtain ⟨w', p'⟩ := h.later (t+1)
  have e := en.2 t
  have gp := place_gap (S := S) (f := f) t q (n-q)
  have gp' := place_gap (S := S) (f := f) (t+1) q (n-q)
  rw [show q+(n-q) = n by omega] at gp gp'
  have lf := later_drop' (S := S) (f := f) q t
  have lg := later_drop' (S := S) (f := g) q t
  have lf' : Slipped.next S (Slipped.later S (Slipped.drop q f) t) = _ := later_drop' (S := S) (f := f) q (t+1)
  have lg' : Slipped.next S (Slipped.later S (Slipped.drop q g) t) = _ := later_drop' (S := S) (f := g) q (t+1)
  rw [← p q (by omega)] at lg
  rw [← p' q (by omega)] at lg'
  constructor
  · have := e.1
    rw [lf, ins_drop] at this
    rw [lg, ins_drop]
    unfold Ins at this ⊢
    rwa [w.same.1 _ (by omega), w.same.1 _ (by omega), w.same.2 _ (by omega)] at this
  · intro i hi
    have := e.2 i hi
    rw [lf', lf] at this
    rw [lg', lg]
    unfold Slipped.drop at this ⊢
    rwa [w'.same.2 _ (by omega), w.same.2 _ (by omega)] at this

/-- And which runs before it are walls. -/
theorem Twin.wall (h : Twin S n f g) (hg : GoodRow g) {q : Nat} (hq : q ≤ n)
    (w : Wall S f q) : Wall S g q := by
  by_cases e : q = n
  · subst e; exact h.right
  have fr (i : Nat) (hi : i < n) (x : Frozen S f i) : Frozen S g i :=
    x.congr (run_eq (h.same.1 i (by omega)).symm (h.same.2 i (by omega)).symm)
      (h.same.1 _ (by omega)).symm (h.same.2 _ (by omega)).symm (h.same.2 _ (by omega)).symm
  rcases w with en | ⟨b, qb, fz, en⟩
  · exact Or.inl (h.endless hg (by omega) en)
  · right
    by_cases l : b+1 < n
    · exact ⟨b, qb, fun j h1 h2 => fr j (by omega) (fz j h1 h2), h.endless hg l en⟩
    · rcases h.right with en' | ⟨b', nb, fz', en'⟩
      · refine ⟨n-1, by omega, fun j h1 h2 => fr j (by omega) (fz j h1 (by omega)), ?_⟩
        rwa [show n-1+1 = n by omega]
      · refine ⟨b', by omega, fun j h1 h2 => ?_, en'⟩
        by_cases l' : j < n
        · exact fr j l' (fz j h1 (by omega))
        · exact fz' j (by omega) h2

theorem wall_drop (j k : Nat) : Wall S (Slipped.drop j f) k ↔ Wall S f (j+k) := by
  unfold Wall Permanent
  rw [drop_drop]
  refine or_congr Iff.rfl ⟨fun ⟨b, h1, h2, h3⟩ => ⟨j+b, by omega, fun i x y => ?_, ?_⟩,
    fun ⟨b, h1, h2, h3⟩ => ⟨b-j, by omega, fun i x y => ?_, ?_⟩⟩
  · have := (frozen_drop j (i-j)).mp (h2 (i-j) (by omega) (by omega))
    rwa [show j+(i-j) = i by omega] at this
  · rwa [drop_drop] at h3
  · exact (frozen_drop j i).mpr (h2 _ (by omega) (by omega))
  · rwa [drop_drop, show j+(b-j+1) = b+1 by omega]
end

/-! ### Stops -/

/-- The rows we label: good, and settled at all times. -/
structure Calm (S B : Nat) (f : Nat → Run) : Prop where
  good : GoodRow f
  settled : ∀ t, Settled S B (later S f t)

theorem Calm.later {S B : Nat} {f : Nat → Run} (h : Calm S B f) (t : Nat) :
    Calm S B (later S f t) :=
  ⟨h.good.later t, fun s => by rw [← later_add]; exact h.settled _⟩

theorem Calm.drop {S B : Nat} {f : Nat → Run} (h : Calm S B f) (j : Nat) :
    Calm S B (drop j f) := by
  refine ⟨h.good.drop j, fun t a fz => ?_⟩
  rw [later_drop'] at fz ⊢
  have := h.settled t (place S f t j + a) fun i h1 h2 => by
    have := (frozen_drop _ _).mp (fz (i - place S f t j) (by omega) (by omega))
    rwa [show place S f t j + (i - place S f t j) = i by omega] at this
  obtain ⟨b, h1, h2, h3⟩ := this
  refine ⟨b - place S f t j, by omega, fun i x y => (frozen_drop _ _).mpr (h2 _ (by omega) (by omega)), ?_⟩
  rwa [drop_drop, show place S f t j + (b - place S f t j + 1) = b+1 by omega]

structure IsStop (S r : Nat) (f : Nat → Run) (n : Nat) : Prop where
  one : 1 ≤ n
  le : n ≤ r
  here : Wall S f n ∨ n = r
  first : ∀ k, 1 ≤ k → k < n → ¬ Wall S f k

theorem stop_exists {S r : Nat} (hr : 1 ≤ r) (f : Nat → Run) : ∃ n, IsStop S r f n := by
  obtain ⟨n, ⟨h1, h2⟩, mn⟩ := least (fun n => 1 ≤ n ∧ (Wall S f n ∨ n = r)) ⟨r, hr, Or.inr rfl⟩
  exact ⟨n, h1, Nat.le_of_not_lt fun l => mn r l ⟨hr, Or.inr rfl⟩, h2,
    fun k x y w => mn k y ⟨x, Or.inl w⟩⟩

def Alike (S r : Nat) (f g : Nat → Run) : Prop := ∃ n, IsStop S r f n ∧ IsStop S r g n ∧
  (Wall S f n ↔ Wall S g n) ∧ Same S n f g

/-- Rows that look the same far enough are alike. -/
theorem alike_of {S r D : Nat} {f g : Nat → Run} (hr : 1 ≤ r) (hD : 1 ≤ D)
    (iff : ∀ k, k ≤ D → (Wall S f k ↔ Wall S g k)) (s : Same S D f g)
    (far : r ≤ D ∨ Wall S f D) : Alike S r f g := by
  obtain ⟨n, h⟩ := stop_exists (S := S) hr f
  have nD : n ≤ D := by
    apply Nat.le_of_not_lt; intro l
    rcases far with x | x
    · have := h.le; omega
    · exact h.first D hD l x
  refine ⟨n, h, ⟨h.one, h.le, h.here.imp (iff n nD).mp id, fun k x y w => ?_⟩, iff n nD, s.le nD⟩
  exact h.first k x y ((iff k (by omega)).mpr w)

/-! ### Lemma 12 -/

/-- The size of a block that inserts a run in five steps. -/
def width (S B : Nat) : Nat := B + 2*endA S + 1

/-- **Lemma 12.** -/
theorem block_inserts {S B : Nat} {f : Nat → Run} (h : Calm S B f) {a : Nat}
    (no : ∀ k, a ≤ k → k < a + width S B → ¬ Wall S f k) :
    place S f 5 a + width S B + 1 ≤ place S f 5 (a + width S B) := by
  have ex : ∃ t, t < 5 ∧ ∃ k, k < width S B ∧ Ins (later S (drop a f) t) S k := by
    apply Classical.byContradiction; intro n
    have fz := quiet_piece (L := width S B) (h.good.drop a)
      fun t ht k hk ins => n ⟨t, ht, k, hk, ins⟩
    refine no (a + endA S) (by omega) (by unfold width; omega) (Or.inr ?_)
    refine h.settled 0 _ fun i h1 h2 => ?_
    have := (frozen_drop _ _).mp (fz (i-a) (by omega) (by unfold width; omega))
    rwa [show a+(i-a) = i by omega] at this
  obtain ⟨t, ht, k, hk, ins⟩ := ex
  rw [← place_drop, Nat.add_assoc]
  apply Nat.add_le_add_left
  refine Nat.le_trans ?_ (place_time (show t+1 ≤ 5 by omega) _)
  have a1 := place_time (S := S) (f := drop a f) (Nat.zero_le t) (width S B)
  change width S B ≤ _ at a1
  have a2 := pos_mono (later S (drop a f) t) S (show k+1 ≤ place S (drop a f) t (width S B) by omega)
  have a3 := lt_pos S (later S (drop a f) t) k
  rw [pos_succ, ite_eq_left ins] at a2
  simp only [place]; omega

theorem blocks_insert {S B : Nat} {f : Nat → Run} (h : Calm S B f) (Q : Nat)
    (no : ∀ k, 1 ≤ k → k < 1 + Q*width S B → ¬ Wall S f k) :
    place S f 5 1 + Q*width S B + Q ≤ place S f 5 (1 + Q*width S B) := by
  induction Q with
  | zero => simp
  | succ Q ih =>
    rw [Nat.succ_mul] at no ⊢
    have a := ih fun k h1 h2 => no k h1 (by omega)
    have b := block_inserts h (a := 1 + Q*width S B) fun k h1 h2 => no k (by omega) (by omega)
    rw [← Nat.add_assoc 1]; omega

/-! ### Lemma 13 -/

/-- How far one has to look to see whether a run is a wall. -/
def look (S B C : Nat) : Nat := B + (C+1)*(S+1) + S + 1

theorem wall_local {S B C : Nat} (bd : Bound S C) {f g : Nat → Run} (hg : GoodRow g)
    (sg : Settled S B g) {i : Nat} (e : ∀ k, k < i + look S B C → f k = g k)
    (w : Wall S f i) : Wall S g i := by
  unfold look at e
  rcases w with en | p
  · exact Or.inl (anchor_local bd en (hg.drop i) fun k hk => e _ (by omega))
  · exact Or.inr (permanent_local bd hg sg (fun k hk => e _ (by omega)) p)

/-- The number of blocks, and the longest list. -/
def blocks (S B C : Nat) : Nat := 5*(S+1) + look S B C
def reach (S B C : Nat) : Nat := blocks S B C * width S B + 5*(S+1)

/-- **Lemma 13.** -/
theorem alike_children {S B C : Nat} (bd : Bound S C) {f g : Nat → Run} (hf : Calm S B f)
    (hg : Calm S B g) (h : Alike S (reach S B C) f g) :
    place S f 5 1 = place S g 5 1 ∧ ∀ j, j < place S f 5 1 →
      Alike S (reach S B C) (drop j (later S f 5)) (drop j (later S g 5)) := by
  have hr : 1 ≤ reach S B C := by unfold reach; omega
  obtain ⟨n, sf, sg, iff, same⟩ := h
  have F := hf.later 5; have G := hg.later 5
  by_cases w : Wall S f n
  · -- the list stops at a wall
    have tw : Twin S n f g := ⟨same, w, iff.mp w⟩
    obtain ⟨t5, p⟩ := tw.later 5
    refine ⟨p 1 sf.one, fun j hj => ?_⟩
    have gp := place_gap (S := S) (f := f) 5 1 (n-1)
    rw [show 1+(n-1) = n by have := sf.one; omega] at gp
    refine alike_of (D := place S f 5 n - j) hr (by omega) (fun k hk => ?_)
      (t5.same.drop (by omega)) (Or.inr ?_)
    · rw [wall_drop, wall_drop]
      exact ⟨t5.wall G.good (by omega), t5.symm.wall F.good (by omega)⟩
    · rw [wall_drop, show j + (place S f 5 n - j) = place S f 5 n by omega]; exact t5.left
  · -- the list is long
    have nr : n = reach S B C := sf.here.resolve_left w
    have none (k : Nat) (h1 : 1 ≤ k) (h2 : k ≤ n) : ¬ Wall S f k := by
      by_cases e : k = n
      · subst e; exact w
      · exact sf.first k h1 (by omega)
    have eq (i : Nat) (hi : i ≤ n) : f i = g i := run_eq (same.1 i hi) (same.2 i (by omega))
    have R : n = blocks S B C * width S B + 5*(S+1) := nr
    have Q : blocks S B C = 5*(S+1) + look S B C := rfl
    obtain ⟨_, ag⟩ := place_agree (S := S) (f := f) (g := g) 5 (1 + blocks S B C * width S B)
      fun i hi => eq i (by omega)
    obtain ⟨p1, _⟩ := place_agree (S := S) (f := f) (g := g) 5 1 fun i hi => eq i (by omega)
    have more := blocks_insert hf (blocks S B C) fun k h1 h2 => none k h1 (by omega)
    refine ⟨p1, fun j hj => ?_⟩
    have near (k : Nat) (hk : k < n + 1 + look S B C) :
        drop j (later S f 5) k = drop j (later S g 5) k := ag (j+k) (by omega)
    have lS : S ≤ look S B C := by unfold look; omega
    rw [← nr] at hr ⊢
    refine alike_of (D := n) hr hr (fun k hk => ?_) ?_ (Or.inl (Nat.le_refl _))
    · exact ⟨wall_local bd (G.drop j).good ((G.drop j).settled 0) fun i hi => near i (by omega),
        wall_local bd (F.drop j).good ((F.drop j).settled 0) fun i hi => (near i (by omega)).symm⟩
    · exact ⟨fun i hi => by rw [near i (by omega)], fun i hi => by rw [near i (by omega)]⟩

/-! ### Finitely many labels -/

/-- A list of `m` numbers as one number. -/
def code (b : Nat) (g : Nat → Nat) : Nat → Nat
  | 0 => 0
  | m+1 => code b g m * b + g m

theorem code_lt {b : Nat} {g : Nat → Nat} (h : ∀ i, g i < b) (m : Nat) : code b g m < b^m := by
  induction m with
  | zero => exact Nat.one_pos
  | succ m ih =>
    have := h m
    have a := Nat.mul_le_mul_right b (Nat.succ_le_of_lt ih)
    rw [Nat.succ_mul] at a
    rw [Nat.pow_succ]; simp only [code]; omega

theorem code_inj {b : Nat} {g h : Nat → Nat} (hg : ∀ i, g i < b) (hh : ∀ i, h i < b) (m : Nat)
    (e : code b g m = code b h m) : ∀ i, i < m → g i = h i := by
  induction m with
  | zero => intro i hi; omega
  | succ m ih =>
    simp only [code] at e
    have a := hg m; have c := hh m
    have e1 : g m = h m := by
      have := congrArg (· % b) e
      simpa [Nat.mod_eq_of_lt a, Nat.mod_eq_of_lt c] using this
    have e2 : code b g m = code b h m :=
      Nat.eq_of_mul_eq_mul_right (by omega : 0 < b) (by omega)
    intro i hi
    by_cases x : i = m
    · subst x; exact e1
    · exact ih e2 i (by omega)

open Classical in
/-- What a label records, item by item. -/
noncomputable def item (S r : Nat) (f : Nat → Run) (n : Nat) : Nat → Nat
  | 0 => if Wall S f n then 1 else 0
  | 1 => if n ≤ r then n else 0
  | i+2 => (if i ≤ n ∧ (f i).digit < 4 then (f i).digit else 0) * 4 +
      (if i ≤ n+S ∧ (f i).len < 4 then (f i).len else 0)

theorem item_lt (S r : Nat) (f : Nat → Run) (n i : Nat) : item S r f n i < r+16 := by
  unfold item
  split
  · split <;> omega
  · split <;> omega
  · split <;> split <;> omega

/-- The label of a row, as a number. -/
noncomputable def label' {S r : Nat} (hr : 1 ≤ r) (f : Nat → Run) : Nat :=
  code (r+16) (item S r f (Classical.choose (stop_exists (S := S) hr f))) (r+S+3)

theorem label_alike {S r : Nat} (hr : 1 ≤ r) {f g : Nat → Run} (hf : GoodRow f) (hg : GoodRow g)
    (e : label' (S := S) hr f = label' (S := S) hr g) : Alike S r f g := by
  have sf := Classical.choose_spec (stop_exists (S := S) hr f)
  have sg := Classical.choose_spec (stop_exists (S := S) hr g)
  unfold label' at e
  generalize Classical.choose (stop_exists (S := S) hr f) = n at *
  generalize Classical.choose (stop_exists (S := S) hr g) = m at *
  have it := code_inj (item_lt S r f n) (item_lt S r g m) _ e
  have nm : n = m := by
    have := it 1 (by omega)
    simp only [item] at this
    rwa [ite_eq_left sf.le, ite_eq_left sg.le] at this
  subst nm
  have le := sf.le
  have each (i : Nat) (hi : i ≤ n+S) : (i ≤ n → (f i).digit = (g i).digit) ∧
      (f i).len = (g i).len := by
    have := it (i+2) (by omega)
    simp only [item] at this
    have a := hf.digit i; have b := hf.len i; have c := hg.digit i; have d := hg.len i
    rw [ite_eq_left (⟨hi, by omega⟩ : i ≤ n+S ∧ (f i).len < 4),
      ite_eq_left (⟨hi, by omega⟩ : i ≤ n+S ∧ (g i).len < 4)] at this
    by_cases l : i ≤ n
    · rw [ite_eq_left (⟨l, by omega⟩ : i ≤ n ∧ (f i).digit < 4),
        ite_eq_left (⟨l, by omega⟩ : i ≤ n ∧ (g i).digit < 4)] at this
      exact ⟨fun _ => by omega, by omega⟩
    · rw [ite_eq_right (fun x => l x.1), ite_eq_right (fun x => l x.1)] at this
      exact ⟨fun x => (l x).elim, by omega⟩
  refine ⟨n, sf, sg, ?_, fun i hi => (each i (by omega)).1 hi, fun i hi => (each i hi).2⟩
  have := it 0 (by omega)
  simp only [item] at this
  by_cases x : Wall S f n <;> by_cases y : Wall S g n <;> simp_all

end Slipped
