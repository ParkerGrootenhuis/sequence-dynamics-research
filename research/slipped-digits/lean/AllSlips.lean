import FiveSteps
/-!
# Every whole number as a slip

`sayZ s` is the rule for any whole number `s`: before each digit stands the length of the
run `s` places further on, so for negative `s` the digits come early. Slip `-1-S` is slip
`S` in a mirror. `stepZ` is defined that way for negative slips, and `expand_stepZ` proves
that it writes the word `sayZ s`, up to where one starts reading. So the five-step theorem
holds for every whole number.
-/
namespace Slipped

/-- Run number `i` of a circle, for any whole number `i`. -/
def atZ (c : List Run) (i : Int) : Run := at' c (i % c.length).toNat

/-- The rule on words, for any whole number `s`. -/
def sayZ (s : Int) (c : List Run) : List Nat :=
  (List.range c.length).flatMap fun i : Nat => [(atZ c ((i:Int)+s)).len, (atZ c i).digit]

/-- One step of slip `s`. A negative slip is done in the mirror. -/
def stepZ (s : Int) (c : List Run) : List Run :=
  if 0 ≤ s then step s.toNat c else (step (-1-s).toNat c.reverse).reverse

def iterZ (s : Int) : Nat → List Run → List Run
  | 0, c => c
  | t+1, c => stepZ s (iterZ s t c)

/-- Two words are the same on a circle. -/
def Rot (a b : List Nat) : Prop := ∃ u w, a = u ++ w ∧ b = w ++ u

theorem Rot.trans {a b c : List Nat} (h : Rot a b) (g : Rot b c) : Rot a c := by
  obtain ⟨u, w, rfl, rfl⟩ := h
  obtain ⟨u', w', e, rfl⟩ := g
  rcases List.append_eq_append_iff.mp e with ⟨t, rfl, rfl⟩ | ⟨t, rfl, rfl⟩
  · exact ⟨t, w' ++ w, by simp, by simp⟩
  · exact ⟨u ++ u', t, by simp, by simp⟩

theorem Rot.reverse {a b : List Nat} (h : Rot a b) : Rot a.reverse b.reverse := by
  obtain ⟨u, w, rfl, rfl⟩ := h
  exact ⟨w.reverse, u.reverse, by simp, by simp⟩

theorem atZ_nat (c : List Run) (i : Nat) : atZ c i = at' c i := by
  unfold atZ; rw [← Int.natCast_emod, Int.toNat_natCast, at_mod]

theorem atZ_add (c : List Run) (i : Int) : atZ c (i + c.length) = atZ c i := by
  unfold atZ; rw [Int.add_emod_right]

theorem at_reverse {c : List Run} (hN : 0 < c.length) (i : Nat) :
    at' c.reverse i = atZ c (-1 - i) := by
  have hr : i % c.length < c.length := Nat.mod_lt _ hN
  have e : (-1 - (i:Int)) % c.length = ((c.length - 1 - i % c.length : Nat) : Int) := by
    have d := Nat.mod_add_div i c.length
    have : -1 - (i:Int) = ((c.length - 1 - i % c.length : Nat) : Int)
        + (c.length : Int) * (-1 - (i / c.length : Nat)) := by
      rw [Int.mul_sub]
      have d' : (i:Int) = (i % c.length : Nat) + (c.length:Int) * (i / c.length : Nat) := by
        exact_mod_cast d.symm
      omega
    rw [this, Int.add_mul_emod_self_left]
    exact Int.emod_eq_of_lt (by omega) (by omega)
  unfold atZ
  rw [e, Int.toNat_natCast]
  unfold at'
  rw [List.length_reverse, Nat.mod_eq_of_lt (show c.length - 1 - i % c.length < c.length by omega)]
  simp [List.getD_eq_getElem?_getD, List.getElem?_reverse hr]

theorem atZ_next {c : List Run} (hN : 0 < c.length) (z : Int) :
    ∃ m : Nat, atZ c z = at' c m ∧ atZ c (z+1) = at' c (m+1) := by
  refine ⟨(z % c.length).toNat, rfl, ?_⟩
  have p : 0 ≤ z % c.length := Int.emod_nonneg _ (by omega)
  have e : (z+1) % c.length = (((z % c.length).toNat + 1 : Nat) : Int) % c.length := by
    rw [Int.natCast_add, Int.toNat_of_nonneg p]; simp
  rw [← atZ_nat]; unfold atZ; rw [e]

theorem Good.reverse {c : List Run} (h : Good c) : Good c.reverse := by
  have hN : 0 < c.length := by have := h.two; omega
  refine ⟨by simpa using h.two, ?_, ?_, ?_⟩ <;> intro i <;> simp only [at_reverse hN]
  · exact h.digit _
  · exact h.len _
  · obtain ⟨m, a, b⟩ := atZ_next hN (-1 - ((i+1 : Nat) : Int))
    rw [show -1 - ((i+1 : Nat) : Int) + 1 = -1 - (i:Int) by omega] at b
    rw [a, b]; exact (h.ne m).symm

theorem Good.stepZ {s : Int} {c : List Run} (h : Good c) : Good (stepZ s c) := by
  unfold Slipped.stepZ; split
  · exact h.step
  · exact h.reverse.step.reverse

theorem expand_reverse (c : List Run) : expand c.reverse = (expand c).reverse := by
  induction c with
  | nil => rfl
  | cons r c ih => simp_all [expand]

theorem say_eq (S : Nat) (c : List Run) : sayZ S c = say S c := by
  unfold sayZ say
  congr 1; funext i
  rw [← Int.natCast_add, atZ_nat, atZ_nat]

theorem flat_congr {l : List Nat} {f g : Nat → List Nat} (h : ∀ x ∈ l, f x = g x) :
    l.flatMap f = l.flatMap g := by
  induction l with
  | nil => rfl
  | cons a l ih =>
    rw [List.flatMap_cons, List.flatMap_cons, h a (by simp), ih fun x hx => h x (by simp [hx])]

theorem flat_reverse (f : Nat → List Nat) (n : Nat) :
    ((List.range n).flatMap f).reverse =
      (List.range n).flatMap fun i => (f (n-1-i)).reverse := by
  induction n generalizing f with
  | zero => rfl
  | succ n ih =>
    rw [List.range_succ_eq_map, List.flatMap_cons, List.reverse_append, List.flatMap_map, ih,
      ← List.range_succ_eq_map, List.range_succ, List.flatMap_append]
    congr 1
    · apply flat_congr
      intro i hi
      have := List.mem_range.mp hi
      rw [show (n-1-i).succ = n+1-1-i by omega]
    · simp

/-- **The mirror.** Slip `-1-S` writes the mirror image of what slip `S` writes on the
mirrored circle. -/
theorem mirror (S : Nat) {c : List Run} (hN : 0 < c.length) :
    Rot (sayZ (-1-S) c) (say S c.reverse).reverse := by
  let x := fun m : Nat => (atZ c ((m:Int) + (-1-S))).len
  let y := fun m : Nat => (atZ c m).digit
  have b : (say S c.reverse).reverse = (List.range c.length).flatMap fun m => [y m, x (m+1)] := by
    unfold say
    rw [flat_reverse, List.length_reverse]
    apply flat_congr
    intro m hm
    have := List.mem_range.mp hm
    simp only [at_reverse hN, x, y]
    rw [← atZ_add c (-1 - ((c.length - 1 - m + S : Nat) : Int)),
        ← atZ_add c (-1 - ((c.length - 1 - m : Nat) : Int)),
        show -1 - ((c.length - 1 - m + S : Nat) : Int) + c.length = ((m+1 : Nat) : Int) + (-1-S) by omega,
        show -1 - ((c.length - 1 - m : Nat) : Int) + c.length = m by omega]
    rfl
  have key (n : Nat) : ((List.range n).flatMap fun m => [x m, y m]) ++ [x n] =
      [x 0] ++ (List.range n).flatMap fun m => [y m, x (m+1)] := by
    induction n with
    | zero => rfl
    | succ n ih =>
      rw [List.range_succ, List.flatMap_append, List.flatMap_append, ← List.append_assoc, ← ih]
      simp
  have wrap : x c.length = x 0 := by
    simp only [x]
    rw [show (c.length:Int) + (-1-S) = ((0:Nat):Int) + (-1-S) + c.length by omega, atZ_add]
  have k := key c.length
  rw [wrap, ← b] at k
  change sayZ (-1-S) c ++ [x 0] = _ at k
  obtain ⟨n, hn⟩ : ∃ n, c.length = n+1 := ⟨c.length - 1, by omega⟩
  have hd : ∃ w, sayZ (-1-S) c = [x 0] ++ w := by
    unfold sayZ; rw [hn, List.range_succ_eq_map]; exact ⟨_, rfl⟩
  obtain ⟨w, hw⟩ := hd
  refine ⟨[x 0], w, hw, ?_⟩
  rw [hw, List.append_assoc] at k
  exact (List.append_cancel_left k).symm

/-- `stepZ` writes exactly the word `sayZ`, up to where one starts reading the circle. -/
theorem expand_stepZ (s : Int) {c : List Run} (h : Good c) :
    Rot (sayZ s c) (expand (stepZ s c)) := by
  unfold stepZ; split
  · rename_i p
    obtain ⟨S, rfl⟩ := Int.eq_ofNat_of_zero_le p
    rw [say_eq, Int.toNat_natCast]; exact expand_step S h
  · rename_i p
    have hN : 0 < c.length := by have := h.two; omega
    have e : s = -1 - ((-1-s).toNat : Int) := by omega
    have m := mirror (-1-s).toNat hN
    rw [← e] at m
    rw [expand_reverse]
    exact m.trans (Rot.reverse (expand_step _ h.reverse))

theorem iterZ_nonneg {s : Int} (p : 0 ≤ s) (t : Nat) (c : List Run) :
    iterZ s t c = iter s.toNat t c := by
  induction t with
  | zero => rfl
  | succ t ih => rw [iterZ, ih, stepZ, ite_eq_left p]; rfl

theorem iterZ_neg {s : Int} (p : ¬ 0 ≤ s) (t : Nat) (c : List Run) :
    iterZ s t c = (iter (-1-s).toNat t c.reverse).reverse := by
  induction t with
  | zero => simp [iterZ, iter]
  | succ t ih => rw [iterZ, ih, stepZ, ite_eq_right p, List.reverse_reverse]; rfl

/-- **The five-step theorem, for every whole number `s` as a slip.** -/
theorem five_steps_all (s : Int) {c : List Run} (h : Good c) :
    (∀ t, iterZ s t c = c) ∨
    (∀ t, ∃ r, t ≤ r ∧ r < t+5 ∧ (iterZ s r c).length < (iterZ s (r+1) c).length) := by
  by_cases p : 0 ≤ s
  · simp only [iterZ_nonneg p]; exact five_steps _ h
  · simp only [iterZ_neg p, List.length_reverse]
    rcases five_steps (-1-s).toNat h.reverse with a | a
    · left; intro t; rw [a t, List.reverse_reverse]
    · exact Or.inr a

/-- Five is the best possible number, for every whole number `s`. -/
theorem four_not_enough_all (s : Int) : ∃ c, Good c ∧
    (∀ t, t ≤ 4 → (iterZ s t c).length = c.length) ∧
    (iterZ s 4 c).length < (iterZ s 5 c).length := by
  by_cases p : 0 ≤ s
  · simp only [iterZ_nonneg p]; exact four_not_enough _
  · obtain ⟨c, g, a, b⟩ := four_not_enough (-1-s).toNat
    refine ⟨c.reverse, g.reverse, ?_, ?_⟩
    · intro t ht; simpa [iterZ_neg p] using a t ht
    · simpa [iterZ_neg p] using b

end Slipped
