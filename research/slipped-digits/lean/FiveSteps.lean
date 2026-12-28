import Rule
import Graph
/-!
# A circle is frozen from the start, or makes a new run at least once in every five steps

* `fact_one`: a circle that makes no new run in five steps is frozen.
* `fact_two`: a circle that is frozen after a step was frozen before it.
* `five_steps`: the theorem, for every slip `S`.
* `four_not_enough`: for every slip, some circle makes no new run in four steps and one in the fifth.

A step never removes a run, so "makes a new run" is "has more runs afterwards".
-/
namespace Slipped

theorem run_eq {a b : Run} (h : a.digit = b.digit) (l : a.len = b.len) : a = b := by
  cases a; cases b; simp_all

def dig {V : Nat → Nat} (hV : ∀ i, 1 ≤ V i ∧ V i ≤ 3) (i : Nat) : Fin 3 := ⟨V i - 1, by have := hV i; omega⟩

theorem dig_val {V : Nat → Nat} (hV : ∀ i, 1 ≤ V i ∧ V i ≤ 3) (i : Nat) : (dig hV i).val + 1 = V i := by
  have := hV i; simp only [dig]; omega

section Rows
variable {S N : Nat} {V : Nat → Nat} {k : Nat → Nat → Nat}

def E (V : Nat → Nat) (k : Nat → Nat → Nat) (S t i : Nat) : Bool := decide (k t (i+S) = V i)

variable (hN : 0 < N) (hV : ∀ i, 1 ≤ V i ∧ V i ≤ 3) (ne : ∀ i, V i ≠ V (i+1))
  (hk : ∀ t, t < 4 → ∀ i, k (t+1) i =
    1 + (if k t (i+S) = V i then 1 else 0) + (if k t (i+S+1) = V i then 1 else 0))
  (hq : ∀ t, t ≤ 4 → ∀ i, k t (i+S+1) = V i ∨ k t (i+S+1) = V (i+1))
  (pV : ∀ i, V (i+N) = V i) (pk : ∀ t, t ≤ 4 → ∀ i, k t (i+N) = k t i)

include ne hk hq in
theorem lengthLaw (t : Nat) (ht : t < 4) (i : Nat) :
    k (t+1) i + b2 (E V k S t (i+1)) = 2 + b2 (E V k S t i) := by
  have a := hk t ht i
  have b := hq t (by omega) i
  have c := ne i
  unfold E b2
  simp only [decide_eq_true_eq]
  rw [show i+1+S = i+S+1 by omega, a]
  (repeat' split) <;> omega

include hq in
theorem back (t : Nat) (ht : t ≤ 4) (i : Nat) (h : E V k S t (i+1) = false) :
    k t (i+1+S) = V i := by
  have b := hq t ht i
  have h' : k t (i+1+S) ≠ V (i+1) := by simpa [E] using h
  rw [show i+1+S = i+S+1 by omega] at *
  exact b.resolve_right h'

theorem forth (t i : Nat) (h : E V k S t i = true) : k t (i+S) = V i := by simpa [E] using h

include ne hk hq in
/-- No layer can have one constant now and the other constant one step later. -/
theorem no_flip (t : Nat) (ht : t < 3) (c : Nat) (b : Bool)
    (h0 : ∀ j, E V k S t (j+c) = b) (h1 : ∀ j, E V k S (t+1) (j+c) = !b) : False := by
  have two : ∀ j, k (t+1) (j+c) = 2 := by
    intro j
    have a := lengthLaw ne hk hq t (by omega) (j+c)
    rw [h0 j, show j+c+1 = (j+1)+c by omega, h0 (j+1)] at a
    omega
  cases b with
  | false =>
    have a (j : Nat) : V (j+c) = 2 := by
      have := forth (t+1) (j+c) (h1 j)
      rw [← this, show j+c+S = (j+S)+c by omega]; exact two _
    have x := a 0; have y := a 1
    exact ne (0+c) (by rw [x, show 0+c+1 = 1+c by omega, y])
  | true =>
    have a (j : Nat) : V (j+c) = 2 := by
      have := back hq (t+1) (by omega) (j+c) (by rw [show j+c+1 = (j+1)+c by omega]; exact h1 _)
      rw [← this, show j+c+1+S = (j+1+S)+c by omega]; exact two _
    have x := a 0; have y := a 1
    exact ne (0+c) (by rw [x, show 0+c+1 = 1+c by omega, y])

include ne hk hq in
theorem layer (t : Nat) (ht : t ≤ 2) (i : Nat) :
    loc (E V k S t (i+1+S)) (E V k S (t+1) (i+1+S)) (E V k S t (i+1+1+S)) (E V k S (t+1) (i+1+1+S))
      (dig hV i) (dig hV (i+1)) = true ∧
    nxt (E V k S t (i+1+S)) (E V k S (t+1) (i+1+S)) (E V k S t (i+1+1+S)) (E V k S (t+1) (i+1+1+S))
      (dig hV (i+1)) (E V k S (t+1) (i+1)) (E V k S (t+2) (i+1)) = true := by
  have a := lengthLaw ne hk hq t (by omega) (i+1+S)
  have b : k (t+2) (i+1+S) + b2 (E V k S (t+1) (i+1+S+1)) = 2 + b2 (E V k S (t+1) (i+1+S)) :=
    lengthLaw ne hk hq (t+1) (by omega) (i+1+S)
  rw [show i+1+S+1 = i+1+1+S by omega] at a b
  have x : 2 + b2 (E V k S t (i+1+S)) - b2 (E V k S t (i+1+1+S)) = k (t+1) (i+1+S) := by omega
  have y : 2 + b2 (E V k S (t+1) (i+1+S)) - b2 (E V k S (t+1) (i+1+1+S)) = k (t+2) (i+1+S) := by omega
  have qa := hq (t+1) (by omega) i
  have qb := hq (t+2) (by omega) i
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

include hN hV ne hk hq pV pk in
theorem rows_frozen (i : Nat) : k 1 i = k 0 i := by
  let P := fun t i => E V k S t (i+1+S)
  let d := dig hV
  let R := fun j => rank (P 0 (j+2*S)) (P 1 (j+2*S)) (P 1 (j+S)) (P 2 (j+S)) (P 2 j) (P 3 j)
    (d (j+2*S)) (d (j+S)) (d j)
  have arrow (j : Nat) : R (j+1) ≤ R j ∧ (R (j+1) = R j →
      Says (label (R j)) (P 0 (j+2*S)) (P 1 (j+2*S)) (P 1 (j+S)) (P 2 (j+S)) (P 2 j) (P 3 j) = true) := by
    have l0 := layer hV ne hk hq 0 (by omega) (j+2*S)
    have l1 := layer hV ne hk hq 1 (by omega) (j+S)
    have l2 := layer hV ne hk hq 2 (by omega) j
    have key := arrow_ok (P 0 (j+2*S)) (P 1 (j+2*S)) (P 0 (j+2*S+1)) (P 1 (j+2*S+1)) (d (j+2*S)) (d (j+2*S+1)) l0.1
      (P 1 (j+S)) (P 2 (j+S)) (by
        have := l0.2
        simpa only [P, d, show j+2*S+1 = j+S+1+S by omega] using this)
      (P 1 (j+S+1)) (P 2 (j+S+1)) (d (j+S)) (d (j+S+1)) l1.1
      (P 2 j) (P 3 j) (by
        have := l1.2
        simpa only [P, d, show j+S+1 = j+1+S by omega] using this)
      (P 2 (j+1)) (P 3 (j+1)) (d j) (d (j+1)) l2.1
    simp only [R]
    rw [show j+1+2*S = j+2*S+1 by omega, show j+1+S = j+S+1 by omega]
    exact key
  have down (j n : Nat) : R (j+n) ≤ R j := by
    induction n with
    | zero => exact Nat.le_refl _
    | succ n ih => exact Nat.le_trans (arrow (j+n)).1 ih
  have pE (t : Nat) (ht : t ≤ 4) (i : Nat) : E V k S t (i+N) = E V k S t i := by
    unfold E; rw [show i+N+S = (i+S)+N by omega, pk t ht, pV]
  have pP (t : Nat) (ht : t ≤ 4) (i : Nat) : P t (i+N) = P t i := by
    simp only [P]; rw [show i+N+1+S = (i+1+S)+N by omega, pE t ht]
  have pd (i : Nat) : d (i+N) = d i := by simp only [d, dig]; congr 1; rw [pV]
  have pR (j : Nat) : R (j+N) = R j := by
    simp only [R]
    rw [show j+N+2*S = (j+2*S)+N by omega, show j+N+S = (j+S)+N by omega,
      pP 0 (by omega), pP 1 (by omega), pP 1 (by omega), pP 2 (by omega), pP 2 (by omega),
      pP 3 (by omega), pd, pd, pd]
  have same (j : Nat) : R (j+1) = R j := by
    apply Nat.le_antisymm (arrow j).1
    have := down (j+1) (N-1)
    rwa [show j+1+(N-1) = j+N by omega, pR] at this
  have const (j : Nat) : R j = R 0 := by
    induction j with
    | zero => rfl
    | succ j ih => rw [same, ih]
  have says (j : Nat) := (arrow j).2 (same j)
  simp only [const] at says
  -- the constant pairs
  have flip (t : Nat) (ht : t < 3) (c : Nat) (b : Bool)
      (h : ∀ j, P t (j+c) = b ∧ P (t+1) (j+c) = !b) : False :=
    no_flip ne hk hq t ht (c+1+S) b
      (fun j => by have := (h j).1; simpa only [P, show j+c+1+S = j+(c+1+S) by omega] using this)
      (fun j => by have := (h j).2; simpa only [P, show j+c+1+S = j+(c+1+S) by omega] using this)
  have eq (j : Nat) : P 0 (j+2*S) = P 1 (j+2*S) := by
    generalize label (R 0) = l at says
    match l, says with
    | 0, says => simpa [Says] using says j
    | 1, says => exact (flip 0 (by omega) (2*S) false (fun j => by simpa [Says] using says j)).elim
    | 2, says => exact (flip 0 (by omega) (2*S) true (fun j => by simpa [Says] using says j)).elim
    | 3, says => exact (flip 1 (by omega) S false (fun j => by simpa [Says] using says j)).elim
    | 4, says => exact (flip 1 (by omega) S true (fun j => by simpa [Says] using says j)).elim
    | 5, says => exact (flip 2 (by omega) 0 false (fun j => by simpa [Says] using says j)).elim
    | 6, says => exact (flip 2 (by omega) 0 true (fun j => by simpa [Says] using says j)).elim
    | l+7, says => simpa [Says] using says j
  -- far enough on, the lengths agree; by periodicity they agree everywhere
  have far (m : Nat) : k 1 (m + (4*S+2)) = k 0 (m + (4*S+2)) := by
    have e := eq (m+1)
    simp only [P] at e
    rw [show m+1+2*S+1+S = (m+3*S+1)+1 by omega] at e
    rw [show m+(4*S+2) = (m+3*S+1)+1+S by omega]
    cases h : E V k S 0 (m+3*S+1+1) with
    | true => rw [forth (k := k) (V := V) 0 _ h, forth (k := k) (V := V) 1 _ (e ▸ h)]
    | false => rw [back hq 0 (by omega) _ h, back hq 1 (by omega) _ (e ▸ h)]
  have many (t : Nat) (ht : t ≤ 4) (q : Nat) : k t (i + N*q) = k t i := by
    induction q with
    | zero => rfl
    | succ q ih => rw [Nat.mul_succ, ← Nat.add_assoc, pk t ht, ih]
  have big : 4*S+2 ≤ i + N*(4*S+2) := by
    have := Nat.le_mul_of_pos_left (4*S+2) hN; omega
  have := far (i + N*(4*S+2) - (4*S+2))
  rwa [Nat.sub_add_cancel big, many 1 (by omega), many 0 (by omega)] at this

end Rows

/-- **Fact 1.** A circle that makes no new run in five steps is frozen. -/
theorem fact_one (S : Nat) {c : List Run} (h : Good c)
    (quiet : (iter S 5 c).length = c.length) : step S c = c := by
  have hN : 0 < c.length := by have := h.two; omega
  have up (t : Nat) : (iter S t c).length ≤ (iter S (t+1) c).length := length_le_step S _
  have u0 := up 0; have u1 := up 1; have u2 := up 2; have u3 := up 3; have u4 := up 4
  have z : (iter S 0 c).length = c.length := rfl
  have len (t : Nat) (ht : t ≤ 5) : (iter S t c).length = c.length := by
    have : t = 0 ∨ t = 1 ∨ t = 2 ∨ t = 3 ∨ t = 4 ∨ t = 5 := by omega
    simp only [Nat.zero_add, Nat.reduceAdd] at u0 u1 u2 u3 u4
    rcases this with rfl|rfl|rfl|rfl|rfl|rfl <;> omega
  have next (t : Nat) (ht : t ≤ 4) (i : Nat) :
      at' (iter S (t+1) c) i = own (at' (iter S t c)) S i :=
    at_step S _ (by rw [len t (by omega)]; exact hN)
      (by rw [len t (by omega)]; exact len (t+1) (by omega)) i
  have dg (t : Nat) (ht : t ≤ 5) (i : Nat) : (at' (iter S t c) i).digit = (at' c i).digit := by
    induction t with
    | zero => rfl
    | succ t ih => rw [next t (by omega)]; exact ih (by omega)
  have fz := rows_frozen (S := S) (N := c.length) (V := fun i => (at' c i).digit)
    (k := fun t i => (at' (iter S t c) i).len) hN h.digit h.ne
    (fun t ht i => by
      have := congrArg Run.len (next t (by omega) i)
      simp only [own, dg t (by omega)] at this
      exact this)
    (fun t ht i => by
      have := no_ins S (iter S t c) (by rw [len t (by omega)]; exact hN)
        (by rw [len t (by omega)]; exact len (t+1) (by omega)) i
      unfold Ins at this
      rw [dg t (by omega), dg t (by omega)] at this
      omega)
    (fun i => by simp only [at_add])
    (fun t ht i => by
      have := at_add (iter S t c) i
      rw [len t (by omega)] at this
      simp only [this])
  apply ext_at (len 1 (by omega))
  intro i
  have a := dg 1 (by omega) i
  have b := fz i
  change (at' (step S c) i).digit = _ at a
  change (at' (step S c) i).len = (at' c i).len at b
  exact run_eq a b

/-- **Fact 2.** A circle that is frozen after a step was frozen before it. -/
theorem fact_two (S : Nat) {c : List Run} (h : Good c)
    (fz : step S (step S c) = step S c) : step S c = c := by
  have hN : 0 < c.length := by have := h.two; omega
  have hY : Good (step S c) := h.step
  have hM : 0 < (step S c).length := by have := hY.two; omega
  have quiet : (step S (step S c)).length = (step S c).length := congrArg _ fz
  have hq (p : Nat) := no_ins S _ hM quiet p
  have hl (p : Nat) : at' (step S c) p = own (at' (step S c)) S p := by
    have := at_step S _ hM quiet p
    rwa [fz] at this
  -- no run was inserted in the first step
  have ni (i : Nat) : ¬ Ins (at' c) S i := by
    intro hi
    let g := at' (step S c)
    -- from there on every run has length 2 and is followed by its own digit, S places on
    have go (n : Nat) : ∃ j, pos (at' c) S j = pos (at' c) S i + 2 + n ∧
        (at' c (j+S)).len ≠ (at' c j).digit ∧
        (g (pos (at' c) S i + 2 + n + S)).len = (g (pos (at' c) S i + 2 + n)).digit ∧
        (g (pos (at' c) S i + 2 + n)).len = 2 := by
      -- a run whose near count was not its digit, and with its digit S places on, has length 2
      have len2 (j : Nat) (a : (at' c (j+S)).len ≠ (at' c j).digit)
          (b : (g (pos (at' c) S j + S)).len = (g (pos (at' c) S j)).digit) :
          (g (pos (at' c) S j)).len = 2 := by
        have x := congrArg Run.len (at_own S c hN j)
        have y := congrArg Run.len (hl (pos (at' c) S j))
        simp only [own] at x y
        simp only [g] at b ⊢
        rw [ite_eq_right a] at x
        rw [ite_eq_left b] at y
        split at x <;> split at y <;> omega
      induction n with
      | zero =>
        have p : pos (at' c) S (i+1) = pos (at' c) S i + 2 := by
          rw [pos_succ, ite_eq_left hi]
        have near : (at' c (i+1+S)).len ≠ (at' c (i+1)).digit := by
          rw [show i+1+S = i+S+1 by omega]; exact hi.2
        have e : (g (pos (at' c) S i + 2 + S)).len = (g (pos (at' c) S i + 2)).digit := by
          have y := congrArg Run.len (hl (pos (at' c) S i + 1))
          have q := hq (pos (at' c) S i + 1)
          have o := congrArg Run.len (at_ins S c hN i hi)
          simp only [own] at y
          simp only [Ins] at q
          rw [show pos (at' c) S i + 1 + S + 1 = pos (at' c) S i + 2 + S by omega,
            show pos (at' c) S i + 1 + 1 = pos (at' c) S i + 2 by omega] at q
          rw [show pos (at' c) S i + 1 + S + 1 = pos (at' c) S i + 2 + S by omega, o] at y
          simp only [g]
          split at y <;> split at y <;> simp_all
        refine ⟨i+1, p, near, e, ?_⟩
        have := len2 (i+1) near (by rw [p]; exact e)
        rwa [p] at this
      | succ n ih =>
        obtain ⟨j, p, near, e, l⟩ := ih
        have x := congrArg Run.len (at_own S c hN j)
        have xd := congrArg Run.digit (at_own S c hN j)
        have y := congrArg Run.len (hl (pos (at' c) S i + 2 + n))
        have q := hq (pos (at' c) S i + 2 + n)
        rw [p] at x xd
        simp only [own] at x xd y
        simp only [Ins] at q
        simp only [g] at e l
        rw [l, ite_eq_right near] at x
        rw [l, ite_eq_left e] at y
        have farc : (at' c (j+S+1)).len = (at' c j).digit := by
          by_cases u : (at' c (j+S+1)).len = (at' c j).digit
          · exact u
          · rw [ite_eq_right u] at x; omega
        have quietj : ¬ Ins (at' c) S j := fun u => u.1 farc
        have p' : pos (at' c) S (j+1) = pos (at' c) S i + 2 + (n+1) := by
          rw [pos_succ, ite_eq_right quietj, p]; omega
        have near' : (at' c (j+1+S)).len ≠ (at' c (j+1)).digit := by
          rw [show j+1+S = j+S+1 by omega, farc]; exact h.ne j
        have e' : (g (pos (at' c) S i + 2 + (n+1) + S)).len =
            (g (pos (at' c) S i + 2 + (n+1))).digit := by
          simp only [g]
          rw [show pos (at' c) S i + 2 + (n+1) + S = pos (at' c) S i + 2 + n + S + 1 by omega,
            show pos (at' c) S i + 2 + (n+1) = pos (at' c) S i + 2 + n + 1 by omega]
          have far : (at' (step S c) (pos (at' c) S i + 2 + n + S + 1)).len ≠
              (at' (step S c) (pos (at' c) S i + 2 + n)).digit := by
            intro u; rw [ite_eq_left u] at y; omega
          exact Classical.byContradiction fun u => q ⟨far, u⟩
        refine ⟨j+1, p', near', e', ?_⟩
        have := len2 (j+1) near' (by rw [p']; exact e')
        rwa [p'] at this
    have dig2 (n : Nat) : (g (pos (at' c) S i + 2 + n)).digit = 2 := by
      obtain ⟨_, _, _, e, _⟩ := go n
      obtain ⟨_, _, _, _, l⟩ := go (n+S)
      rw [← e, show pos (at' c) S i + 2 + n + S = pos (at' c) S i + 2 + (n+S) by omega]; exact l
    exact hY.ne (pos (at' c) S i + 2) ((dig2 0).trans (dig2 1).symm)
  -- so places and digits are the same before and after
  have same : (step S c).length = c.length := by
    have p (n : Nat) : pos (at' c) S n = n := by
      induction n with
      | zero => rfl
      | succ n ih => rw [pos_succ, ite_eq_right (ni n), ih]
    rw [step_length, p]
  have st (i : Nat) := at_step S c hN same i
  have dg (i : Nat) : (at' (step S c) i).digit = (at' c i).digit := by rw [st i]; rfl
  have yq (i : Nat) := hq i
  simp only [Ins, dg] at yq
  have cq (i : Nat) := ni i
  simp only [Ins] at cq
  have ylen (i : Nat) := congrArg Run.len (hl i)
  simp only [own, dg] at ylen
  have clen (i : Nat) := congrArg Run.len (st i)
  simp only [own] at clen
  -- the difference of the two flags is the same everywhere
  let e := fun i => if (at' c (i+S)).len = (at' c i).digit then 1 else 0
  let e' := fun i => if (at' (step S c) (i+S)).len = (at' c i).digit then 1 else 0
  have el (i : Nat) : (at' (step S c) i).len + e (i+1) = 2 + e i := by
    have a := clen i; have b := cq i; have d := h.ne i
    simp only [e]; rw [show i+1+S = i+S+1 by omega, a]
    (repeat' split) <;> omega
  have el' (i : Nat) : (at' (step S c) i).len + e' (i+1) = 2 + e' i := by
    have a := ylen i; have b := yq i; have d := h.ne i
    simp only [e']; rw [show i+1+S = i+S+1 by omega, a]
    (repeat' split) <;> omega
  have diff (i : Nat) : e i + e' 0 = e' i + e 0 := by
    induction i with
    | zero => omega
    | succ i ih => have := el i; have := el' i; omega
  have b (i : Nat) : e i = 0 ∨ e i = 1 := by simp only [e]; split <;> simp
  have b' (i : Nat) : e' i = 0 ∨ e' i = 1 := by simp only [e']; split <;> simp
  have on (i : Nat) (u : e' i = 1) : (at' (step S c) (i+S)).len = (at' c i).digit := by
    simp only [e'] at u; split at u
    · assumption
    · omega
  have off (i : Nat) (u : e' (i+1) = 0) : (at' (step S c) (i+S+1)).len = (at' c i).digit := by
    have q := yq i
    simp only [e'] at u; rw [show i+1+S = i+S+1 by omega] at u
    split at u
    · omega
    · rename_i w; exact Classical.byContradiction fun z => q ⟨z, w⟩
  by_cases zero : e 0 = e' 0
  · -- the flags agree, so the lengths do
    apply ext_at same
    have near (i : Nat) : (at' (step S c) (i+S+1)).len = (at' c (i+S+1)).len := by
      have d : e (i+1) = e' (i+1) := by have := diff (i+1); omega
      have q := cq i; have q' := yq i
      simp only [e, e'] at d
      rw [show i+1+S = i+S+1 by omega] at d
      (repeat' split at d) <;> omega
    have all (i : Nat) : (at' (step S c) i).len = (at' c i).len := by
      have m1 (q : Nat) : at' (step S c) (i + c.length*q) = at' (step S c) i := by
        induction q with
        | zero => rfl
        | succ q ih =>
          rw [Nat.mul_succ, ← Nat.add_assoc]
          have := at_add (step S c) (i + c.length*q)
          rw [same] at this; rw [this, ih]
      have m2 (q : Nat) : at' c (i + c.length*q) = at' c i := by
        induction q with
        | zero => rfl
        | succ q ih => rw [Nat.mul_succ, ← Nat.add_assoc, at_add, ih]
      have big := Nat.le_mul_of_pos_left (S+1) hN
      have := near (i + c.length*(S+1) - (S+1))
      rwa [show i + c.length*(S+1) - (S+1) + S + 1 = i + c.length*(S+1) by omega, m1, m2] at this
    intro i
    exact run_eq (dg i) (all i)
  · -- otherwise all lengths and all digits are 2
    exfalso
    have c' (i : Nat) : e' i = e' 0 := by
      have := diff i; have := b i; have := b' i; have := b 0; have := b' 0; omega
    have two (i : Nat) : (at' (step S c) i).len = 2 := by
      have := el' i; rw [c' i, c' (i+1)] at this; omega
    have d2 (i : Nat) : (at' c i).digit = 2 := by
      rcases b' 0 with z | z
      · rw [← off i (by rw [c', z])]; exact two _
      · rw [← on i (by rw [c', z])]; exact two _
    exact h.ne 0 ((d2 0).trans (d2 1).symm)

theorem iter_add (S : Nat) (c : List Run) (t n : Nat) : iter S (t+n) c = iter S n (iter S t c) := by
  induction n with
  | zero => rfl
  | succ n ih => exact congrArg (step S) ih

/-- **The five-step theorem.** For every slip `S`, a circle of at least two runs, with digits
1, 2, 3 and no run longer than 3, either is never changed by any step, or makes a new run at
least once in every five steps, for ever. -/
theorem five_steps (S : Nat) {c : List Run} (h : Good c) :
    (∀ t, iter S t c = c) ∨
    (∀ t, ∃ s, t ≤ s ∧ s < t+5 ∧ (iter S s c).length < (iter S (s+1) c).length) := by
  by_cases fz : step S c = c
  · left
    intro t
    induction t with
    | zero => rfl
    | succ t ih => rw [iter, ih, fz]
  · right
    intro t
    apply Classical.byContradiction
    intro no
    have eq (s : Nat) (a : t ≤ s) (b : s < t+5) :
        (iter S (s+1) c).length = (iter S s c).length := by
      apply Nat.le_antisymm _ (length_le_step S _)
      exact Nat.le_of_not_lt fun x => no ⟨s, a, b, x⟩
    have quiet : (iter S 5 (iter S t c)).length = (iter S t c).length := by
      rw [← iter_add]
      rw [show t+5 = t+4+1 by omega, eq (t+4) (by omega) (by omega), show t+4 = t+3+1 by omega,
        eq (t+3) (by omega) (by omega), show t+3 = t+2+1 by omega, eq (t+2) (by omega) (by omega),
        show t+2 = t+1+1 by omega, eq (t+1) (by omega) (by omega), eq t (by omega) (by omega)]
    have last := fact_one S (h.iter t) quiet
    have all : ∀ n, step S (iter S n c) = iter S n c → step S c = c := by
      intro n
      induction n with
      | zero => exact id
      | succ n ih => exact fun x => ih (fact_two S (h.iter n) x)
    exact fz (all t last)

/-! ### Four steps are never enough -/

/-- Four circles, one for each remainder of the slip by 4. -/
def example4 : Nat → List Run
  | 0 => [⟨1,2⟩, ⟨2,1⟩, ⟨3,3⟩, ⟨2,3⟩]
  | 1 => [⟨2,2⟩, ⟨1,2⟩, ⟨2,2⟩, ⟨3,1⟩]
  | 2 => [⟨3,1⟩, ⟨2,2⟩, ⟨1,2⟩, ⟨2,2⟩]
  | _ => [⟨3,3⟩, ⟨2,1⟩, ⟨1,2⟩, ⟨2,3⟩]

theorem step_mod4 (S : Nat) (c : List Run) (h : c.length = 4) : step S c = step (S%4) c := by
  have e (i : Nat) : at' c (i+S) = at' c (i+S%4) := by
    unfold at'; rw [h]; congr 1; omega
  have e1 (i : Nat) : at' c (i+S+1) = at' c (i+S%4+1) := by
    unfold at'; rw [h]; congr 1; omega
  unfold step out
  congr 1
  funext i
  simp only [block, own, Ins, e, e1]
  congr

theorem four_not_enough (S : Nat) : ∃ c, Good c ∧ (∀ t, t ≤ 4 → (iter S t c).length = c.length) ∧
    (iter S 4 c).length < (iter S 5 c).length := by
  have key : ∀ r : Fin 4, (example4 r).length = 4 ∧
      (∀ t : Fin 5, (iter r t (example4 r)).length = 4) ∧ 4 < (iter r 5 (example4 r)).length ∧
      (∀ i : Fin 4, 1 ≤ (at' (example4 r) i).digit ∧ (at' (example4 r) i).digit ≤ 3 ∧
        1 ≤ (at' (example4 r) i).len ∧ (at' (example4 r) i).len ≤ 3 ∧
        (at' (example4 r) i).digit ≠ (at' (example4 r) (i.val+1)).digit) := by decide +kernel
  obtain ⟨l, q, up, g⟩ := key ⟨S%4, Nat.mod_lt _ (by decide)⟩
  dsimp only at l q up g
  generalize example4 (S%4) = c at *
  have m (i : Nat) : at' c (i%4) = at' c i := by have := at_mod c i; rwa [l] at this
  have m1 (i : Nat) : at' c (i%4+1) = at' c (i+1) := by
    unfold at'; rw [l]; congr 1; omega
  have good : Good c := by
    refine ⟨by omega, ?_, ?_, ?_⟩ <;> intro i <;>
      have x := g ⟨i%4, Nat.mod_lt _ (by decide)⟩ <;> dsimp only at x <;> rw [m, m1] at x
    · exact ⟨x.1, x.2.1⟩
    · exact ⟨x.2.2.1, x.2.2.2.1⟩
    · exact x.2.2.2.2
  have same (t : Nat) (ht : t ≤ 5) : iter S t c = iter (S%4) t c := by
    induction t with
    | zero => rfl
    | succ t ih =>
      show step S (iter S t c) = step (S%4) (iter (S%4) t c)
      rw [ih (by omega), step_mod4 S _ (q ⟨t, by omega⟩)]
  refine ⟨c, good, ?_, ?_⟩
  · intro t ht; rw [same t (by omega), l]; exact q ⟨t, by omega⟩
  · rw [same 4 (by omega), same 5 (by omega)]
    have := q ⟨4, by decide⟩
    dsimp only at this
    omega

end Slipped
