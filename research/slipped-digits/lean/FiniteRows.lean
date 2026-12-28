import FiveSteps
import TwoRows
/-!
# Finite pieces of a row (section 2 of PROOF.md)

* `quiet_piece` is Lemma 3(a): if the first `L` runs of a row insert nothing in five steps,
  all of them but `endA S` at each end are frozen at the start.
* `frozen_piece` is Lemma 3(b): take neighbouring runs that are frozen after a step, and leave
  out `endB S` at each end. Each of the others is an old run, and was frozen before the step.
* `lemma_two` and `lemma_one` are the same for rows that are endless both ways.

A row that begins further on is a row too, so it is no loss that pieces begin at place 0.
No limits are taken: the rank of the graph never rises along a row, so it must stand still
near both ends of a long piece, and it can do so for long in one group only.
-/
namespace Slipped

/-- The step leaves run `i` as it is and inserts nothing behind it. -/
def Frozen (S : Nat) (f : Nat → Run) (i : Nat) : Prop := own f S i = f i ∧ ¬ Ins f S i

/-- The rank of the big group of the graph. -/
def core : Nat := 924

set_option maxRecDepth 100000 in
/-- If the rank stands still and the label is 0, we are in the big group. -/
theorem arrow_core :
    ∀ a0 b0 a0' b0' : Bool, ∀ u0 v0 : Fin 3, loc a0 b0 a0' b0' u0 v0 = true →
    ∀ a1 b1 : Bool, nxt a0 b0 a0' b0' v0 a1 b1 = true →
    ∀ a1' b1' : Bool, ∀ u1 v1 : Fin 3, loc a1 b1 a1' b1' u1 v1 = true →
    ∀ a2 b2' : Bool, nxt a1 b1 a1' b1' v1 a2 b2' = true →
    ∀ a2' b2'' : Bool, ∀ u2 v2 : Fin 3, loc a2 b2' a2' b2'' u2 v2 = true →
      (rank a0' b0' a1' b1' a2' b2'' v0 v1 v2 != rank a0 b0 a1 b1 a2 b2' u0 u1 u2 ||
        label (rank a0 b0 a1 b1 a2 b2' u0 u1 u2) != 0 ||
        rank a0 b0 a1 b1 a2 b2' u0 u1 u2 == core) = true := by
  decide +kernel

theorem label_core : label core = 0 := by decide +kernel

section Piece
variable {S L : Nat} {V : Nat → Nat} {k : Nat → Nat → Nat}
variable (hV : ∀ i, 1 ≤ V i ∧ V i ≤ 3) (ne : ∀ i, V i ≠ V (i+1))
  (hk : ∀ t, t < 4 → ∀ i, i < L → k (t+1) i =
    1 + (if k t (i+S) = V i then 1 else 0) + (if k t (i+S+1) = V i then 1 else 0))
  (hq : ∀ t, t ≤ 4 → ∀ i, i < L → k t (i+S+1) = V i ∨ k t (i+S+1) = V (i+1))

include ne hk hq in
theorem lengthLaw' (t : Nat) (ht : t < 4) (i : Nat) (hi : i < L) :
    k (t+1) i + b2 (E V k S t (i+1)) = 2 + b2 (E V k S t i) := by
  have a := hk t ht i hi
  have b := hq t (by omega) i hi
  have c := ne i
  unfold E b2
  simp only [decide_eq_true_eq]
  rw [show i+1+S = i+S+1 by omega, a]
  (repeat' split) <;> omega

include hq in
theorem back' (t : Nat) (ht : t ≤ 4) (i : Nat) (hi : i < L) (h : E V k S t (i+1) = false) :
    k t (i+1+S) = V i := by
  have b := hq t ht i hi
  have h' : k t (i+1+S) ≠ V (i+1) := by simpa [E] using h
  rw [show i+1+S = i+S+1 by omega] at *
  exact b.resolve_right h'

include ne hk hq in
theorem no_flip' (t : Nat) (ht : t < 3) (c : Nat) (hc : c+S+4 ≤ L) (b : Bool)
    (h0 : ∀ j, j < S+4 → E V k S t (j+c) = b)
    (h1 : ∀ j, j < S+4 → E V k S (t+1) (j+c) = !b) : False := by
  have two : ∀ j, j < S+3 → k (t+1) (j+c) = 2 := by
    intro j hj
    have a := lengthLaw' ne hk hq t (by omega) (j+c) (by omega)
    rw [h0 j (by omega), show j+c+1 = (j+1)+c by omega, h0 (j+1) (by omega)] at a
    omega
  cases b with
  | false =>
    have a (j : Nat) (hj : j < 2) : V (j+c) = 2 := by
      have := forth (t+1) (j+c) (h1 j (by omega))
      rw [← this, show j+c+S = (j+S)+c by omega]; exact two _ (by omega)
    have x := a 0 (by omega); have y := a 1 (by omega)
    exact ne (0+c) (by rw [x, show 0+c+1 = 1+c by omega, y])
  | true =>
    have a (j : Nat) (hj : j < 2) : V (j+c) = 2 := by
      have := back' hq (t+1) (by omega) (j+c) (by omega)
        (by rw [show j+c+1 = (j+1)+c by omega]; exact h1 _ (by omega))
      rw [← this, show j+c+1+S = (j+1+S)+c by omega]; exact two _ (by omega)
    have x := a 0 (by omega); have y := a 1 (by omega)
    exact ne (0+c) (by rw [x, show 0+c+1 = 1+c by omega, y])

include ne hk hq in
theorem layer' (t : Nat) (ht : t ≤ 2) (i : Nat) (hi : i+1+S < L) :
    loc (E V k S t (i+1+S)) (E V k S (t+1) (i+1+S)) (E V k S t (i+1+1+S)) (E V k S (t+1) (i+1+1+S))
      (dig hV i) (dig hV (i+1)) = true ∧
    nxt (E V k S t (i+1+S)) (E V k S (t+1) (i+1+S)) (E V k S t (i+1+1+S)) (E V k S (t+1) (i+1+1+S))
      (dig hV (i+1)) (E V k S (t+1) (i+1)) (E V k S (t+2) (i+1)) = true := by
  have a := lengthLaw' ne hk hq t (by omega) (i+1+S) hi
  have b : k (t+2) (i+1+S) + b2 (E V k S (t+1) (i+1+S+1)) = 2 + b2 (E V k S (t+1) (i+1+S)) :=
    lengthLaw' ne hk hq (t+1) (by omega) (i+1+S) hi
  rw [show i+1+S+1 = i+1+1+S by omega] at a b
  have x : 2 + b2 (E V k S t (i+1+S)) - b2 (E V k S t (i+1+1+S)) = k (t+1) (i+1+S) := by omega
  have y : 2 + b2 (E V k S (t+1) (i+1+S)) - b2 (E V k S (t+1) (i+1+1+S)) = k (t+2) (i+1+S) := by omega
  have qa := hq (t+1) (by omega) i (by omega)
  have qb := hq (t+2) (by omega) i (by omega)
  rw [show i+S+1 = i+1+S by omega] at qa qb
  have hd : dig hV i ≠ dig hV (i+1) := by
    intro h
    have := congrArg (fun z : Fin 3 => z.val + 1) h
    simp only [dig_val] at this
    exact ne i this
  constructor
  · simp only [loc, x, y, dig_val, Bool.and_eq_true, Bool.or_eq_true, beq_iff_eq, bne_iff_ne]
    exact ⟨⟨hd, qa⟩, qb⟩
  · simp only [nxt, x, y, dig_val]
    simp only [E, Bool.and_eq_true, beq_iff_eq]
    exact ⟨rfl, rfl⟩

include hV ne hk hq in
theorem piece_frozen (y : Nat) (lo : 2048*(S+4) + 4*S+4 ≤ y) (hi : y + (2048*(S+4) + 4*S+4) < L) :
    k 1 y = k 0 y := by
  let P := fun t i => E V k S t (i+1+S)
  let d := dig hV
  let R := fun j => rank (P 0 (j+2*S)) (P 1 (j+2*S)) (P 1 (j+S)) (P 2 (j+S)) (P 2 j) (P 3 j)
    (d (j+2*S)) (d (j+S)) (d j)
  have arrow (j : Nat) (hj : j+3*S+1 < L) : R (j+1) ≤ R j ∧ (R (j+1) = R j →
      Says (label (R j)) (P 0 (j+2*S)) (P 1 (j+2*S)) (P 1 (j+S)) (P 2 (j+S)) (P 2 j) (P 3 j) = true
      ∧ (label (R j) = 0 → R j = core)) := by
    have l0 := layer' hV ne hk hq 0 (by omega) (j+2*S) (by omega)
    have l1 := layer' hV ne hk hq 1 (by omega) (j+S) (by omega)
    have l2 := layer' hV ne hk hq 2 (by omega) j (by omega)
    have n0 : nxt (P 0 (j+2*S)) (P 1 (j+2*S)) (P 0 (j+2*S+1)) (P 1 (j+2*S+1)) (d (j+2*S+1))
        (P 1 (j+S)) (P 2 (j+S)) = true := by
      have := l0.2
      simpa only [P, d, show j+2*S+1 = j+S+1+S by omega] using this
    have n1 : nxt (P 1 (j+S)) (P 2 (j+S)) (P 1 (j+S+1)) (P 2 (j+S+1)) (d (j+S+1))
        (P 2 j) (P 3 j) = true := by
      have := l1.2
      simpa only [P, d, show j+S+1 = j+1+S by omega] using this
    have key := arrow_ok (P 0 (j+2*S)) (P 1 (j+2*S)) (P 0 (j+2*S+1)) (P 1 (j+2*S+1))
      (d (j+2*S)) (d (j+2*S+1)) l0.1 (P 1 (j+S)) (P 2 (j+S)) n0
      (P 1 (j+S+1)) (P 2 (j+S+1)) (d (j+S)) (d (j+S+1)) l1.1 (P 2 j) (P 3 j) n1
      (P 2 (j+1)) (P 3 (j+1)) (d j) (d (j+1)) l2.1
    have key' := arrow_core (P 0 (j+2*S)) (P 1 (j+2*S)) (P 0 (j+2*S+1)) (P 1 (j+2*S+1))
      (d (j+2*S)) (d (j+2*S+1)) l0.1 (P 1 (j+S)) (P 2 (j+S)) n0
      (P 1 (j+S+1)) (P 2 (j+S+1)) (d (j+S)) (d (j+S+1)) l1.1 (P 2 j) (P 3 j) n1
      (P 2 (j+1)) (P 3 (j+1)) (d j) (d (j+1)) l2.1
    simp only [R]
    rw [show j+1+2*S = j+2*S+1 by omega, show j+1+S = j+S+1 by omega]
    exact ⟨key.1, fun e => ⟨key.2 e, fun z => by
      simp only [Bool.or_eq_true, bne_iff_ne, beq_iff_eq] at key'
      exact key'.resolve_left fun x => x.elim (fun x => x e) (fun x => x z)⟩⟩
  have down (j n : Nat) (h : j+n+3*S+1 ≤ L) : R (j+n) ≤ R j := by
    induction n with
    | zero => exact Nat.le_refl _
    | succ n ih => exact Nat.le_trans (arrow (j+n) (by omega)).1 (ih (by omega))
  -- where the rank stands still for S+4 places, we are in the big group
  have still (n : Nat) (hn : n+4*S+6 ≤ L) (e : R (n+(S+4)) = R n) : R n = core := by
    have same (j : Nat) (hj : j ≤ S+4) : R (n+j) = R n := by
      apply Nat.le_antisymm (down n j (by omega))
      have := down (n+j) (S+4-j) (by omega)
      rwa [show n+j+(S+4-j) = n+(S+4) by omega, e] at this
    have says (j : Nat) (hj : j < S+4) := (arrow (n+j) (by omega)).2
      ((same (j+1) (by omega)).trans (same j (by omega)).symm)
    have z := (says 0 (by omega)).2
    rw [same 0 (by omega)] at z
    have flip (t : Nat) (ht : t < 3) (c : Nat) (hc : c ≤ 2*S) (b : Bool)
        (h : ∀ j, j < S+4 → P t (n+j+c) = b ∧ P (t+1) (n+j+c) = !b) : False :=
      no_flip' ne hk hq t ht (n+c+1+S) (by omega) b
        (fun j hj => by
          have := (h j hj).1
          simpa only [P, show n+j+c+1+S = j+(n+c+1+S) by omega] using this)
        (fun j hj => by
          have := (h j hj).2
          simpa only [P, show n+j+c+1+S = j+(n+c+1+S) by omega] using this)
    have s (j : Nat) (hj : j < S+4) := (says j hj).1
    have s' : ∀ j, j < S+4 → Says (label (R n)) (P 0 (n+j+2*S)) (P 1 (n+j+2*S)) (P 1 (n+j+S))
        (P 2 (n+j+S)) (P 2 (n+j)) (P 3 (n+j)) = true := by
      intro j hj; have := s j hj; rwa [same j (by omega)] at this
    generalize label (R n) = l at s' z
    match l, s', z with
    | 0, _, z => exact z rfl
    | 1, s', _ => exact (flip 0 (by omega) (2*S) (by omega) false (fun j hj => by simpa [Says] using s' j hj)).elim
    | 2, s', _ => exact (flip 0 (by omega) (2*S) (by omega) true (fun j hj => by simpa [Says] using s' j hj)).elim
    | 3, s', _ => exact (flip 1 (by omega) S (by omega) false (fun j hj => by simpa [Says] using s' j hj)).elim
    | 4, s', _ => exact (flip 1 (by omega) S (by omega) true (fun j hj => by simpa [Says] using s' j hj)).elim
    | 5, s', _ => exact (flip 2 (by omega) 0 (by omega) false (fun j hj => by simpa [Says] using s' j hj)).elim
    | 6, s', _ => exact (flip 2 (by omega) 0 (by omega) true (fun j hj => by simpa [Says] using s' j hj)).elim
    | l+7, s', _ => have := s' 0 (by omega); simp [Says] at this
  -- the rank is below 2048, so it stands still somewhere in every long piece
  have found (n : Nat) (hn : n + 2048*(S+4) + 3*S+2 ≤ L) :
      ∃ m, n ≤ m ∧ m ≤ n + 2048*(S+4) ∧ R m = core := by
    apply Classical.byContradiction
    intro no
    have fall : ∀ q, q ≤ 2048 → R (n+q*(S+4)) + q ≤ R n := by
      intro q
      induction q with
      | zero => intro _; simp
      | succ q ih =>
        intro hq'
        have i := ih (by omega)
        have b : (q+1)*(S+4) ≤ 2048*(S+4) := Nat.mul_le_mul_right _ hq'
        rw [Nat.succ_mul] at b ⊢
        have dn := down (n+q*(S+4)) (S+4) (by omega)
        rw [show n+(q*(S+4)+(S+4)) = n+q*(S+4)+(S+4) by omega]
        by_cases e : R (n+q*(S+4)+(S+4)) = R (n+q*(S+4))
        · exact (no ⟨_, by omega, by omega, still _ (by omega) e⟩).elim
        · omega
    have a := fall 2048 (Nat.le_refl _)
    have b : R n < 2048 := Nat.mod_lt _ (by decide)
    omega
  obtain ⟨j, hj⟩ : ∃ j, y = j+4*S+2 := ⟨y-4*S-2, by omega⟩
  obtain ⟨m1, _, a1, c1⟩ := found 0 (by omega)
  obtain ⟨m2, a2, a3, c2⟩ := found (j+2) (by omega)
  have mid (x : Nat) (h1 : m1 ≤ x) (h2 : x ≤ m2) : R x = core := by
    have p := down m1 (x-m1) (by omega)
    have q := down x (m2-x) (by omega)
    rw [show m1+(x-m1) = x by omega] at p
    rw [show x+(m2-x) = m2 by omega] at q
    omega
  have rj := mid j (by omega) (by omega)
  have s := ((arrow j (by omega)).2 ((mid (j+1) (by omega) (by omega)).trans rj.symm)).1
  rw [rj, label_core] at s
  have e : P 0 (j+2*S) = P 1 (j+2*S) := by simpa [Says] using s
  simp only [P] at e
  rw [show j+2*S+1+S = (j+3*S)+1 by omega] at e
  by_cases big : y = (j+3*S)+1+S+1
  · -- place y is one further on than the flag, so use the next flag
    have s2 := ((arrow (j+1) (by omega)).2 ((mid (j+1+1) (by omega) (by omega)).trans
      (mid (j+1) (by omega) (by omega)).symm)).1
    rw [mid (j+1) (by omega) (by omega), label_core] at s2
    have e2 : P 0 (j+1+2*S) = P 1 (j+1+2*S) := by simpa [Says] using s2
    simp only [P] at e2
    rw [show j+1+2*S+1+S = (j+1+3*S)+1 by omega] at e2
    rw [show y = (j+1+3*S)+1+S by omega]
    cases h : E V k S 0 (j+1+3*S+1) with
    | true => rw [forth (k := k) (V := V) 0 _ h, forth (k := k) (V := V) 1 _ (e2 ▸ h)]
    | false => rw [back' hq 0 (by omega) _ (by omega) h, back' hq 1 (by omega) _ (by omega) (e2 ▸ h)]
  · omega
end Piece

/-! ### Lemma 3(a) -/

/-- The number `A` for Lemma 3(a). It is far larger than needed. -/
def endA (S : Nat) : Nat := 2048*(S+4) + 4*S+4

theorem pos_quiet {S : Nat} {f : Nat → Run} {L : Nat} (h : ∀ i, i < L → ¬ Ins f S i) :
    ∀ n, n ≤ L → pos f S n = n := by
  intro n
  induction n with
  | zero => intro _; rfl
  | succ n ih => intro hn; rw [pos_succ, ite_eq_right (h n (by omega)), ih (by omega)]

theorem next_quiet {S : Nat} {f : Nat → Run} {L : Nat} (h : ∀ i, i < L → ¬ Ins f S i)
    (i : Nat) (hi : i ≤ L) : next S f i = own f S i := by
  have := next_own S f i; rwa [pos_quiet h i hi] at this

/-- **Lemma 3(a).** -/
theorem quiet_piece {S L : Nat} {f : Nat → Run} (hf : GoodRow f)
    (quiet : ∀ t, t < 5 → ∀ i, i < L → ¬ Ins (later S f t) S i)
    (i : Nat) (lo : endA S ≤ i) (hi : i + endA S < L) : Frozen S f i := by
  have dg (t : Nat) (ht : t ≤ 5) (i : Nat) (hi : i ≤ L) : (later S f t i).digit = (f i).digit := by
    induction t with
    | zero => rfl
    | succ t ih =>
      show (next S (later S f t) i).digit = _
      rw [next_quiet (quiet t (by omega)) i hi]; exact ih (by omega)
  have q0 := quiet 0 (by omega) i (by omega)
  have fz := piece_frozen (S := S) (L := L) (V := fun i => (f i).digit)
    (k := fun t i => (later S f t i).len) hf.digit hf.ne
    (fun t ht i hi => by
      have := congrArg Run.len (next_quiet (quiet t (by omega)) i (by omega))
      simp only [own, dg t (by omega) i (by omega)] at this
      exact this)
    (fun t ht i hi => by
      have := quiet t (by omega) i hi
      unfold Ins at this
      rw [dg t (by omega) i (by omega), dg t (by omega) (i+1) (by omega)] at this
      omega) i lo hi
  refine ⟨run_eq rfl ?_, q0⟩
  have := next_quiet (quiet 0 (by omega)) i (by omega)
  rw [show later S f 0 = f from rfl] at this
  rw [← this]; exact fz

/-! ### Lemma 3(b) -/

/-- The number `A` for Lemma 3(b). -/
def endB (S : Nat) : Nat := 2*S+10

/-- Behind an inserted run some run is soon not frozen. -/
theorem inserted_moves {S lo hi : Nat} {f : Nat → Run} (h : GoodRow f)
    (fz : ∀ p, lo ≤ p → p < hi → Frozen S (next S f) p)
    (i : Nat) (h1 : lo ≤ pos f S i + 1) (h2 : pos f S i + S + 3 < hi) : ¬ Ins f S i := by
  intro ins
  have hY : GoodRow (next S f) := h.next
  let g := next S f
  have go (n : Nat) : n ≤ S+1 → ∃ j, pos f S j = pos f S i + 2 + n ∧
      (f (j+S)).len ≠ (f j).digit ∧
      (g (pos f S i + 2 + n + S)).len = (g (pos f S i + 2 + n)).digit ∧
      (g (pos f S i + 2 + n)).len = 2 := by
    have len2 (j : Nat) (l1 : lo ≤ pos f S j) (l2 : pos f S j < hi)
        (a : (f (j+S)).len ≠ (f j).digit)
        (b : (g (pos f S j + S)).len = (g (pos f S j)).digit) : (g (pos f S j)).len = 2 := by
      have x := congrArg Run.len (next_own S f j)
      have y := congrArg Run.len (fz (pos f S j) l1 l2).1.symm
      simp only [own] at x y
      simp only [g] at b ⊢
      rw [ite_eq_right a] at x
      rw [ite_eq_left b] at y
      split at x <;> split at y <;> omega
    induction n with
    | zero =>
      intro _
      have p : pos f S (i+1) = pos f S i + 2 := by rw [pos_succ, ite_eq_left ins]
      have near : (f (i+1+S)).len ≠ (f (i+1)).digit := by
        rw [show i+1+S = i+S+1 by omega]; exact ins.2
      have e : (g (pos f S i + 2 + S)).len = (g (pos f S i + 2)).digit := by
        have y := congrArg Run.len (fz (pos f S i + 1) h1 (by omega)).1.symm
        have q := (fz (pos f S i + 1) h1 (by omega)).2
        have o := congrArg Run.len (next_ins S f i ins)
        simp only [own] at y
        simp only [Ins] at q
        rw [show pos f S i + 1 + S + 1 = pos f S i + 2 + S by omega,
          show pos f S i + 1 + 1 = pos f S i + 2 by omega] at q
        rw [show pos f S i + 1 + S + 1 = pos f S i + 2 + S by omega, o] at y
        simp only [g]
        split at y <;> split at y <;> simp_all
      refine ⟨i+1, p, near, e, ?_⟩
      have := len2 (i+1) (by omega) (by omega) near (by rw [p]; exact e)
      rwa [p] at this
    | succ n ih =>
      intro hn
      obtain ⟨j, p, near, e, l⟩ := ih (by omega)
      have fp := fz (pos f S i + 2 + n) (by omega) (by omega)
      have x := congrArg Run.len (next_own S f j)
      have xd := congrArg Run.digit (next_own S f j)
      have y := congrArg Run.len fp.1.symm
      have q := fp.2
      rw [p] at x xd
      simp only [own] at x xd y
      simp only [Ins] at q
      simp only [g] at e l
      rw [l, ite_eq_right near] at x
      rw [l, ite_eq_left e] at y
      have farc : (f (j+S+1)).len = (f j).digit := by
        by_cases u : (f (j+S+1)).len = (f j).digit
        · exact u
        · rw [ite_eq_right u] at x; omega
      have quietj : ¬ Ins f S j := fun u => u.1 farc
      have p' : pos f S (j+1) = pos f S i + 2 + (n+1) := by
        rw [pos_succ, ite_eq_right quietj, p]; omega
      have near' : (f (j+1+S)).len ≠ (f (j+1)).digit := by
        rw [show j+1+S = j+S+1 by omega, farc]; exact h.ne j
      have e' : (g (pos f S i + 2 + (n+1) + S)).len = (g (pos f S i + 2 + (n+1))).digit := by
        simp only [g]
        rw [show pos f S i + 2 + (n+1) + S = pos f S i + 2 + n + S + 1 by omega,
          show pos f S i + 2 + (n+1) = pos f S i + 2 + n + 1 by omega]
        have far : (next S f (pos f S i + 2 + n + S + 1)).len ≠
            (next S f (pos f S i + 2 + n)).digit := by
          intro u; rw [ite_eq_left u] at y; omega
        exact Classical.byContradiction fun u => q ⟨far, u⟩
      refine ⟨j+1, p', near', e', ?_⟩
      have := len2 (j+1) (by omega) (by omega) near' (by rw [p']; exact e')
      rwa [p'] at this
  have dig2 (n : Nat) (hn : n ≤ 1) : (g (pos f S i + 2 + n)).digit = 2 := by
    obtain ⟨_, _, _, e, _⟩ := go n (by omega)
    obtain ⟨_, _, _, _, l⟩ := go (n+S) (by omega)
    rw [← e, show pos f S i + 2 + n + S = pos f S i + 2 + (n+S) by omega]; exact l
  exact hY.ne (pos f S i + 2) ((dig2 0 (by omega)).trans (dig2 1 (by omega)).symm)

/-- **Lemma 3(b).** -/
theorem frozen_piece {S lo hi : Nat} {f : Nat → Run} (h : GoodRow f)
    (fz : ∀ p, lo ≤ p → p < hi → Frozen S (next S f) p)
    (p : Nat) (h1 : lo + endB S ≤ p) (h2 : p + endB S < hi) :
    ∃ j, p = pos f S j ∧ Frozen S f j := by
  unfold endB at h1 h2
  obtain ⟨a, ha⟩ : ∃ a, lo = pos f S a := by
    obtain ⟨j, e | ⟨ins, e⟩⟩ := cover S f lo
    · exact ⟨j, e⟩
    · exact (inserted_moves h fz j (by omega) (by omega) ins).elim
  -- from there on the places move together
  have pl (n : Nat) : lo+n+S+2 < hi → pos f S (a+n) = lo+n := by
    induction n with
    | zero => intro _; exact ha.symm
    | succ n ih =>
      intro hn
      have i := ih (by omega)
      have := inserted_moves h fz (a+n) (by omega) (by omega)
      rw [← Nat.add_assoc, pos_succ, ite_eq_right this, i]; omega
  have cq (n : Nat) (hn : lo+n+S+3 < hi) : ¬ Ins f S (a+n) := by
    have := pl n (by omega)
    exact inserted_moves h fz (a+n) (by omega) (by omega)
  have st (n : Nat) (hn : lo+n+S+2 < hi) : next S f (lo+n) = own f S (a+n) := by
    rw [← pl n hn]; exact next_own S f _
  let V := fun n => (f (a+n)).digit
  let l := fun n => (next S f (lo+n)).len
  let k := fun n => (f (a+n)).len
  have vne (n) : V n ≠ V (n+1) := h.ne (a+n)
  have dg (n : Nat) (hn : lo+n+S+2 < hi) : (next S f (lo+n)).digit = V n := by rw [st n hn]; rfl
  have yq (n : Nat) (hn : lo+n+S+3 < hi) : ¬ (l (n+S+1) ≠ V n ∧ l (n+S+1) ≠ V (n+1)) := by
    have q := (fz (lo+n) (by omega) (by omega)).2
    unfold Ins at q
    rw [show lo+n+S+1 = lo+(n+S+1) by omega, show lo+n+1 = lo+(n+1) by omega,
      dg n (by omega), dg (n+1) (by omega)] at q
    exact q
  have cq' (n : Nat) (hn : lo+n+S+3 < hi) : ¬ (k (n+S+1) ≠ V n ∧ k (n+S+1) ≠ V (n+1)) := by
    have q := cq n hn
    unfold Ins at q
    rw [show a+n+S+1 = a+(n+S+1) by omega, show a+n+1 = a+(n+1) by omega] at q
    exact q
  have ylen (n : Nat) (hn : lo+n+S+2 < hi) : l n =
      1 + (if l (n+S) = V n then 1 else 0) + (if l (n+S+1) = V n then 1 else 0) := by
    have q := congrArg Run.len (fz (lo+n) (by omega) (by omega)).1.symm
    simp only [own] at q
    rw [show lo+n+S+1 = lo+(n+S+1) by omega, show lo+n+S = lo+(n+S) by omega, dg n hn] at q
    exact q
  have clen (n : Nat) (hn : lo+n+S+2 < hi) : l n =
      1 + (if k (n+S) = V n then 1 else 0) + (if k (n+S+1) = V n then 1 else 0) := by
    have q := congrArg Run.len (st n hn)
    simp only [own] at q
    rw [show a+n+S+1 = a+(n+S+1) by omega, show a+n+S = a+(n+S) by omega] at q
    exact q
  let e := fun n => if k (n+S) = V n then 1 else 0
  let e' := fun n => if l (n+S) = V n then 1 else 0
  have el (n : Nat) (hn : lo+n+S+3 < hi) : l n + e (n+1) = 2 + e n := by
    have a := clen n (by omega); have b := cq' n hn; have d := vne n
    simp only [e]; rw [show n+1+S = n+S+1 by omega, a]
    (repeat' split) <;> omega
  have el' (n : Nat) (hn : lo+n+S+3 < hi) : l n + e' (n+1) = 2 + e' n := by
    have a := ylen n (by omega); have b := yq n hn; have d := vne n
    simp only [e']; rw [show n+1+S = n+S+1 by omega, a]
    (repeat' split) <;> omega
  have diff (n : Nat) : lo+n+S+2 < hi → e n + e' 0 = e' n + e 0 := by
    induction n with
    | zero => intro _; omega
    | succ n ih =>
      intro hn
      have := ih (by omega); have := el n (by omega); have := el' n (by omega); omega
  have b (n : Nat) : e n = 0 ∨ e n = 1 := by simp only [e]; split <;> simp
  have b' (n : Nat) : e' n = 0 ∨ e' n = 1 := by simp only [e']; split <;> simp
  by_cases zero : e 0 = e' 0
  · obtain ⟨m, hm⟩ : ∃ m, p = lo+(m+S+1) := ⟨p-lo-S-1, by omega⟩
    refine ⟨a+(m+S+1), by rw [pl _ (by omega)]; exact hm, ?_, cq _ (by omega)⟩
    rw [← st _ (by omega)]
    refine run_eq (dg _ (by omega)) ?_
    show l (m+S+1) = k (m+S+1)
    have d : e (m+1) = e' (m+1) := by have := diff (m+1) (by omega); omega
    have q := cq' m (by omega); have q' := yq m (by omega)
    simp only [e, e'] at d
    rw [show m+1+S = m+S+1 by omega] at d
    (repeat' split at d) <;> omega
  · exfalso
    have c' (n : Nat) (hn : lo+n+S+2 < hi) : e' n = e' 0 := by
      have := diff n hn; have := b n; have := b' n; have := b 0; have := b' 0; omega
    have two (n : Nat) (hn : lo+n+S+3 < hi) : l n = 2 := by
      have := el' n hn; rw [c' n (by omega), c' (n+1) (by omega)] at this; omega
    have d2 (n : Nat) (hn : n ≤ 1) : V n = 2 := by
      rcases b' 0 with z | z
      · have u : e' (n+1) = 0 := by rw [c' _ (by omega), z]
        have q := yq n (by omega)
        have t := two (n+S+1) (by omega)
        simp only [e'] at u; rw [show n+1+S = n+S+1 by omega] at u
        split at u
        · omega
        · omega
      · have u : e' n = 1 := by rw [c' _ (by omega), z]
        have t := two (n+S) (by omega)
        simp only [e'] at u; split at u
        · omega
        · omega
    exact vne 0 ((d2 0 (by omega)).trans (d2 1 (by omega)).symm)

/-! ### Rows that are endless both ways -/

/-- The row that begins at run `a`. -/
def from' (g : Int → Run) (a : Int) (n : Nat) : Run := g (a+n)

structure GoodRowZ (g : Int → Run) : Prop where
  digit : ∀ i, 1 ≤ (g i).digit ∧ (g i).digit ≤ 3
  len : ∀ i, 1 ≤ (g i).len ∧ (g i).len ≤ 3
  ne : ∀ i, (g i).digit ≠ (g (i+1)).digit

theorem GoodRowZ.from' {g : Int → Run} (h : GoodRowZ g) (a : Int) : GoodRow (from' g a) :=
  ⟨fun _ => h.digit _, fun _ => h.len _, fun i => by
    have := h.ne (a+i); rwa [show a+(i:Int)+1 = a+((i+1:Nat):Int) by omega] at this⟩

/-- **Lemma 2.** If nothing is inserted anywhere in five steps, every run is frozen from the
start. Whatever run one begins at, nothing is inserted behind it or further on. -/
theorem lemma_two {S : Nat} {g : Int → Run} (h : GoodRowZ g)
    (quiet : ∀ a t, t < 5 → ∀ n, ¬ Ins (later S (from' g a) t) S n) (i : Int) :
    Frozen S (from' g i) 0 := by
  have := quiet_piece (L := 2*endA S+1) (h.from' (i - endA S))
    (fun t ht n _ => quiet _ t ht n) (endA S) (Nat.le_refl _) (by omega)
  unfold Frozen own Ins Slipped.from' at *
  simpa only [show ∀ m : Nat, i - (endA S : Int) + ((endA S + m : Nat) : Int) = i + m by omega,
    show i - (endA S : Int) + ((endA S : Nat) : Int) = i by omega, Nat.add_assoc, Nat.zero_add,
    Int.natCast_zero, Int.add_zero] using this

/-- **Lemma 1.** If every run is frozen after a step, every run was frozen before it. -/
theorem lemma_one {S : Nat} {g : Int → Run} (h : GoodRowZ g)
    (fz : ∀ a p, Frozen S (next S (from' g a)) p) (i : Int) : Frozen S (from' g i) 0 := by
  let f := from' g (i - endB S)
  have big := lt_pos S f (endB S)
  obtain ⟨j, e, fj⟩ := frozen_piece (lo := 0) (hi := pos f S (endB S) + endB S + 1)
    (h.from' (i - endB S)) (fun p _ _ => fz _ p) (pos f S (endB S)) (by omega) (by omega)
  change pos f S (endB S) = pos f S j at e
  have : j = endB S := by
    rcases Nat.lt_trichotomy j (endB S) with l | l | l
    · have := pos_mono f S (Nat.le_of_lt l); omega
    · exact l
    · have := pos_mono f S (Nat.le_of_lt l); omega
  subst this
  unfold Frozen own Ins Slipped.from' at *
  simpa only [show ∀ m : Nat, i - (endB S : Int) + ((endB S + m : Nat) : Int) = i + m by omega,
    show i - (endB S : Int) + ((endB S : Nat) : Int) = i by omega, Nat.add_assoc, Nat.zero_add,
    Int.natCast_zero, Int.add_zero] using fj

end Slipped
