import Recurrence
import AllSlips
/-!
# The recurrence for every whole number as a slip

Slip `-1-S` is slip `S` in a mirror, and a mirrored circle has the same word lengths. So the
Theorem holds for every whole number. For the slips 0 and -1, look-and-say on a circle and its
mirror image, nothing has to be assumed (`recurrence_look_and_say`).
-/
namespace Slipped

/-- The slip `S ≥ 0` that is `s`, or `s` in a mirror. -/
def side (s : Int) : Nat := if 0 ≤ s then s.toNat else (-1-s).toNat

/-- The length of the word after `t` steps of slip `s`. -/
def wordLengthZ (s : Int) (c : List Run) (t : Nat) : Int := (expand (iterZ s t c)).length

/-- **The Theorem, for every whole number `s` as a slip.** -/
theorem recurrence_all (s : Int) (no : ¬ TwoRows (side s)) :
    ∃ (d : Nat) (a : Nat → Int), ∀ c, Good c → ∃ t1, ∀ t, t1 ≤ t →
      wordLengthZ s c (t+d) = isum (fun i => a i * wordLengthZ s c (t+i)) d := by
  obtain ⟨d, a, h⟩ := recurrence no
  refine ⟨d, a, fun c hc => ?_⟩
  by_cases p : 0 ≤ s
  · have e (t : Nat) : wordLengthZ s c t = wordLength (side s) c t := by
      unfold wordLengthZ wordLength side; rw [iterZ_nonneg p, ite_eq_left p]
    simp only [e]; exact h c hc
  · have e (t : Nat) : wordLengthZ s c t = wordLength (side s) c.reverse t := by
      unfold wordLengthZ wordLength side
      rw [iterZ_neg p, ite_eq_right p, expand_reverse, List.length_reverse]
    simp only [e]; exact h _ hc.reverse

/-- For the slips 0 and -1 nothing has to be assumed. -/
theorem recurrence_look_and_say (s : Int) (h : s = 0 ∨ s = -1) :
    ∃ (d : Nat) (a : Nat → Int), ∀ c, Good c → ∃ t1, ∀ t, t1 ≤ t →
      wordLengthZ s c (t+d) = isum (fun i => a i * wordLengthZ s c (t+i)) d := by
  refine recurrence_all s ?_
  rcases h with rfl | rfl <;> exact no_rows_zero

end Slipped
