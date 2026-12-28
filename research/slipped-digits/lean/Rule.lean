/-!
# Slipped look-and-say on a circle

A circle is a list of runs, read cyclically. For a slip `S`, say each run's digit with
the length of the run `S` places further on before it (`say`). `step` is the same rule
written on runs. `expand_step` proves that the two agree up to rotation, and
`Good.step` that neighbours differ after a step, so `step` really lists the runs.
-/
namespace Slipped

structure Run where
  digit : Nat
  len : Nat
deriving DecidableEq, Repr, Inhabited

/-- Run number `i` of a circle, counted round and round. -/
def at' (c : List Run) (i : Nat) : Run := c.getD (i % c.length) default

/-- A new run is inserted behind run `i`. -/
def Ins (f : Nat → Run) (S i : Nat) : Prop :=
  (f (i+S+1)).len ≠ (f i).digit ∧ (f (i+S+1)).len ≠ (f (i+1)).digit
instance (f S i) : Decidable (Ins f S i) := inferInstanceAs (Decidable (_ ∧ _))

/-- Run `i` itself, one step later. -/
def own (f : Nat → Run) (S i : Nat) : Run :=
  ⟨(f i).digit, 1 + (if (f (i+S)).len = (f i).digit then 1 else 0)
                  + (if (f (i+S+1)).len = (f i).digit then 1 else 0)⟩

/-- Everything that comes from run `i` in one step. -/
def block (f : Nat → Run) (S i : Nat) : List Run :=
  own f S i :: if Ins f S i then [⟨(f (i+S+1)).len, 1⟩] else []

def out (f : Nat → Run) (S n : Nat) : List Run := (List.range n).flatMap (block f S)

/-- One step of slip `S` on a circle. -/
def step (S : Nat) (c : List Run) : List Run := out (at' c) S c.length

/-- At least two runs, digits and lengths 1, 2 or 3, and neighbours differ (cyclically). -/
structure Good (c : List Run) : Prop where
  two : 2 ≤ c.length
  digit : ∀ i, 1 ≤ (at' c i).digit ∧ (at' c i).digit ≤ 3
  len : ∀ i, 1 ≤ (at' c i).len ∧ (at' c i).len ≤ 3
  ne : ∀ i, (at' c i).digit ≠ (at' c (i+1)).digit

def iter (S : Nat) : Nat → List Run → List Run
  | 0, c => c
  | t+1, c => step S (iter S t c)

/-! ### Where the runs go -/

theorem at_add (c : List Run) (i : Nat) : at' c (i + c.length) = at' c i := by
  simp [at']

theorem at_mod (c : List Run) (i : Nat) : at' c (i % c.length) = at' c i := by
  simp [at']

def pos (f : Nat → Run) (S n : Nat) : Nat := (out f S n).length

theorem out_succ (f S n) : out f S (n+1) = out f S n ++ block f S n := by
  simp [out, List.range_succ]

theorem pos_zero (f S) : pos f S 0 = 0 := rfl

theorem pos_succ (f S n) : pos f S (n+1) = pos f S n + 1 + if Ins f S n then 1 else 0 := by
  unfold pos; rw [out_succ]; unfold block; split <;> simp

theorem pos_mono (f S) {a b : Nat} (h : a ≤ b) : pos f S a + (b - a) ≤ pos f S b := by
  induction b with
  | zero => have : a = 0 := by omega
            subst this; simp
  | succ b ih =>
    by_cases e : a = b+1
    · subst e; simp
    · have := ih (by omega); rw [pos_succ]; omega

theorem out_prefix (f S) {a b : Nat} (h : a ≤ b) : ∃ l, out f S b = out f S a ++ l := by
  induction b with
  | zero => have : a = 0 := by omega
            subst this; exact ⟨[], by simp⟩
  | succ b ih =>
    by_cases e : a = b+1
    · subst e; exact ⟨[], by simp⟩
    · obtain ⟨l, hl⟩ := ih (by omega)
      exact ⟨l ++ block f S b, by rw [out_succ, hl, List.append_assoc]⟩

section
variable (S : Nat) (c : List Run)

theorem ins_add (i : Nat) : Ins (at' c) S (i + c.length) ↔ Ins (at' c) S i := by
  unfold Ins
  rw [show i + c.length + S + 1 = (i+S+1) + c.length by omega,
      show i + c.length + 1 = (i+1) + c.length by omega, at_add, at_add, at_add]

theorem own_add (i : Nat) : own (at' c) S (i + c.length) = own (at' c) S i := by
  unfold own
  rw [show i + c.length + S + 1 = (i+S+1) + c.length by omega,
      show i + c.length + S = (i+S) + c.length by omega, at_add, at_add, at_add]

theorem step_length : (step S c).length = pos (at' c) S c.length := rfl

theorem pos_add (i : Nat) :
    pos (at' c) S (i + c.length) = pos (at' c) S i + (step S c).length := by
  induction i with
  | zero => simp [pos_zero, step_length]
  | succ i ih =>
    rw [show i + 1 + c.length = (i + c.length) + 1 by omega, pos_succ, pos_succ, ih]
    simp only [ins_add]; omega

theorem at_step_add (q : Nat) : at' (step S c) (q + (step S c).length) = at' (step S c) q :=
  at_add _ _

theorem at_own (hN : 0 < c.length) (j : Nat) :
    at' (step S c) (pos (at' c) S j) = own (at' c) S j := by
  induction j using Nat.strongRecOn with
  | _ j ih =>
    by_cases h : j < c.length
    · obtain ⟨l, hl⟩ := out_prefix (at' c) S (show j+1 ≤ c.length by omega)
      have hs : step S c = out (at' c) S j ++ (block (at' c) S j ++ l) := by
        rw [step, hl, out_succ, List.append_assoc]
      have lt : pos (at' c) S j < (step S c).length := by
        have := pos_mono (at' c) S (Nat.le_of_lt h); rw [step_length]; omega
      show (step S c).getD (pos (at' c) S j % (step S c).length) default = _
      rw [Nat.mod_eq_of_lt lt, hs]
      simp [pos, block, List.getD_eq_getElem?_getD]
    · have e : j = (j - c.length) + c.length := by omega
      rw [e, pos_add, at_step_add, own_add]; exact ih _ (by omega)

theorem at_ins (hN : 0 < c.length) (j : Nat) (hi : Ins (at' c) S j) :
    at' (step S c) (pos (at' c) S j + 1) = ⟨(at' c (j+S+1)).len, 1⟩ := by
  induction j using Nat.strongRecOn with
  | _ j ih =>
    by_cases h : j < c.length
    · obtain ⟨l, hl⟩ := out_prefix (at' c) S (show j+1 ≤ c.length by omega)
      have hs : step S c = out (at' c) S j ++ (block (at' c) S j ++ l) := by
        rw [step, hl, out_succ, List.append_assoc]
      have lt : pos (at' c) S j + 1 < (step S c).length := by
        have := pos_mono (at' c) S (show j+1 ≤ c.length by omega)
        rw [pos_succ, ite_eq_left hi] at this; rw [step_length]; omega
      have hb : block (at' c) S j = [own (at' c) S j, ⟨(at' c (j+S+1)).len, 1⟩] := by
        simp [block, hi]
      rw [hb] at hs
      show (step S c).getD ((pos (at' c) S j + 1) % (step S c).length) default = _
      rw [Nat.mod_eq_of_lt lt, hs]
      simp [pos, List.getD_eq_getElem?_getD]
    · have e : j = (j - c.length) + c.length := by omega
      have hi' : Ins (at' c) S (j - c.length) := by rw [e] at hi; exact (ins_add S c _).mp hi
      have := ih _ (by omega) hi'
      rw [e, pos_add, show ∀ a b, a + b + 1 = (a+1) + b by omega, at_step_add, this,
        show j - c.length + c.length + S + 1 = (j - c.length + S + 1) + c.length by omega, at_add]

/-- Every run after the step is an old run or an inserted one. -/
theorem cover (f : Nat → Run) (q : Nat) :
    ∃ j, q = pos f S j ∨ (Ins f S j ∧ q = pos f S j + 1) := by
  induction q with
  | zero => exact ⟨0, Or.inl rfl⟩
  | succ q ih =>
    obtain ⟨j, h | ⟨hi, h⟩⟩ := ih
    · by_cases hi : Ins f S j
      · exact ⟨j, Or.inr ⟨hi, by omega⟩⟩
      · exact ⟨j+1, Or.inl (by rw [pos_succ, ite_eq_right hi]; omega)⟩
    · exact ⟨j+1, Or.inl (by rw [pos_succ, ite_eq_left hi]; omega)⟩

theorem Good.step {S : Nat} {c : List Run} (h : Good c) : Good (step S c) := by
  have hN : 0 < c.length := by have := h.two; omega
  refine ⟨?_, ?_, ?_, ?_⟩
  · have := pos_mono (at' c) S (Nat.zero_le c.length)
    rw [step_length]; have := h.two; omega
  · intro q
    obtain ⟨j, e | ⟨hi, e⟩⟩ := cover S (at' c) q
    · rw [e, at_own S c hN]; exact h.digit j
    · rw [e, at_ins S c hN j hi]; exact h.len _
  · intro q
    obtain ⟨j, e | ⟨hi, e⟩⟩ := cover S (at' c) q
    · rw [e, at_own S c hN]; unfold own; constructor <;> (dsimp only; split <;> split <;> omega)
    · rw [e, at_ins S c hN j hi]; exact ⟨Nat.le_refl 1, (by decide : 1 ≤ 3)⟩
  · intro q
    obtain ⟨j, e | ⟨hi, e⟩⟩ := cover S (at' c) q
    · by_cases hi : Ins (at' c) S j
      · rw [e, at_own S c hN, at_ins S c hN j hi]; exact fun x => hi.1 x.symm
      · have p : pos (at' c) S j + 1 = pos (at' c) S (j+1) := by rw [pos_succ, ite_eq_right hi]
        rw [e, p, at_own S c hN, at_own S c hN]; exact h.ne j
    · have p : pos (at' c) S j + 1 + 1 = pos (at' c) S (j+1) := by rw [pos_succ, ite_eq_left hi]
      rw [e, p, at_ins S c hN j hi, at_own S c hN]; exact hi.2

theorem Good.iter {S : Nat} {c : List Run} (h : Good c) : ∀ t, Good (iter S t c)
  | 0 => h
  | t+1 => (Good.iter h t).step

/-! ### No new run -/

theorem length_le_step : c.length ≤ (step S c).length := by
  have := pos_mono (at' c) S (Nat.zero_le c.length); rw [step_length]; omega

theorem no_ins (hN : 0 < c.length) (h : (step S c).length = c.length) (j : Nat) :
    ¬ Ins (at' c) S j := by
  intro hi
  have hr : j % c.length < c.length := Nat.mod_lt _ hN
  have hi' : Ins (at' c) S (j % c.length) := by
    have key : ∀ q, Ins (at' c) S (j % c.length + c.length * q) ↔ Ins (at' c) S (j % c.length) := by
      intro q
      induction q with
      | zero => simp
      | succ q ih => rw [Nat.mul_succ, ← Nat.add_assoc, ins_add, ih]
    rw [← Nat.mod_add_div j c.length] at hi
    exact (key _).mp hi
  have a := pos_mono (at' c) S (Nat.zero_le (j % c.length))
  have b := pos_mono (at' c) S (show j % c.length + 1 ≤ c.length by omega)
  rw [pos_succ, ite_eq_left hi'] at b
  rw [step_length] at h
  omega

theorem at_step (hN : 0 < c.length) (h : (step S c).length = c.length) (j : Nat) :
    at' (step S c) j = own (at' c) S j := by
  have p : pos (at' c) S j = j := by
    induction j with
    | zero => rfl
    | succ j ih => rw [pos_succ, ite_eq_right (no_ins S c hN h j), ih]
  have := at_own S c hN j
  rwa [p] at this

theorem ext_at {a b : List Run} (h : a.length = b.length) (e : ∀ i, at' a i = at' b i) : a = b := by
  apply List.ext_getElem h
  intro i h1 h2
  have := e i
  simpa [at', Nat.mod_eq_of_lt h1, Nat.mod_eq_of_lt h2, List.getD_eq_getElem?_getD, h1, h2] using this
end

/-! ### The rule on words -/

/-- The word of a list of runs. -/
def expand (c : List Run) : List Nat := c.flatMap fun r => List.replicate r.len r.digit

/-- The rule on words: before each digit, the length of the run `S` places further on. -/
def say (S : Nat) (c : List Run) : List Nat :=
  (List.range c.length).flatMap fun i => [(at' c (i+S)).len, (at' c i).digit]

/-- `step` writes exactly the word `say`, up to where one starts reading the circle. -/
theorem expand_step (S : Nat) {c : List Run} (h : Good c) :
    ∃ u w, say S c = u ++ w ∧ expand (step S c) = w ++ u := by
  let f := at' c
  let r := fun n => if (f (n+S)).len ≠ (f n).digit then [(f (n+S)).len] else []
  have key : ∀ n, r 0 ++ expand (out f S n) =
      ((List.range n).flatMap fun i => [(f (i+S)).len, (f i).digit]) ++ r n := by
    intro n
    induction n with
    | zero => simp [out, expand]
    | succ n ih =>
      have e : expand (out f S (n+1)) = expand (out f S n) ++ expand (block f S n) := by
        rw [out_succ]; simp [expand]
      rw [e, ← List.append_assoc, ih, List.range_succ]
      simp only [List.flatMap_append, List.append_assoc]
      congr 1
      have ne : (f n).digit ≠ (f (n+1)).digit := h.ne n
      simp only [r, block, own, expand, Ins]
      rw [show n + 1 + S = n + S + 1 by omega]
      by_cases a : (f (n+S)).len = (f n).digit <;>
      by_cases b : (f (n+S+1)).len = (f n).digit <;>
      by_cases d : (f (n+S+1)).len = (f (n+1)).digit <;>
      simp_all [List.replicate_succ]
  have hr : r c.length = r 0 := by
    simp only [r, f]
    rw [show c.length + S = (0+S) + c.length by omega, at_add]
    have := at_add c 0
    rw [Nat.zero_add] at this
    rw [this]
  have k := key c.length
  rw [hr] at k
  change r 0 ++ expand (step S c) = say S c ++ r 0 at k
  by_cases a : (f (0+S)).len = (f 0).digit
  all_goals have a0 := a; rw [Nat.zero_add] at a0
  · have : r 0 = [] := by simp only [r]; simp [a0]
    rw [this] at k
    exact ⟨[], say S c, rfl, by simpa using k⟩
  · have q : r 0 = [(f (0+S)).len] := by simp only [r]; simp [a0]
    obtain ⟨m, hm⟩ : ∃ m, c.length = m+1 := ⟨c.length - 1, by have := h.two; omega⟩
    have : ∃ w, say S c = r 0 ++ w := by
      rw [q]; unfold say; rw [hm, List.range_succ_eq_map]; exact ⟨_, rfl⟩
    obtain ⟨w, hw⟩ := this
    refine ⟨r 0, w, hw, ?_⟩
    rw [hw, List.append_assoc] at k
    exact List.append_cancel_left k

end Slipped
