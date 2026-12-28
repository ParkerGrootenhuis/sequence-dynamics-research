import Recurrence
import AllSlips
/-!
# The recurrence for negative slips

Slip `-1-S` is slip `S` in a mirror, and a mirrored circle has the same word lengths. So the
Theorem holds for every whole number as a slip but 0 and -1, which are look-and-say and its
mirror image.
-/
namespace Slipped

/-- The slip `S ≥ 0` that is `s`, or `s` in a mirror. -/
def side (s : Int) : Nat := if 0 ≤ s then s.toNat else (-1-s).toNat

/-- The length of the word after `t` steps of slip `s`. -/
def wordLengthZ (s : Int) (c : List Run) (t : Nat) : Int := (expand (iterZ s t c)).length

theorem recurrence_all {s : Int} (h0 : s ≠ 0) (h1 : s ≠ -1) (no : ¬ TwoRows (side s)) :
    ∃ (d : Nat) (a : Nat → Int), ∀ c, Good c → ∃ t1, ∀ t, t1 ≤ t →
      wordLengthZ s c (t+d) = isum (fun i => a i * wordLengthZ s c (t+i)) d := by
  have hS : 1 ≤ side s := by unfold side; split <;> omega
  obtain ⟨d, a, h⟩ := recurrence hS no
  refine ⟨d, a, fun c hc => ?_⟩
  by_cases p : 0 ≤ s
  · have e (t : Nat) : wordLengthZ s c t = wordLength (side s) c t := by
      unfold wordLengthZ wordLength side; rw [iterZ_nonneg p, ite_eq_left p]
    simp only [e]; exact h c hc
  · have e (t : Nat) : wordLengthZ s c t = wordLength (side s) c.reverse t := by
      unfold wordLengthZ wordLength side
      rw [iterZ_neg p, ite_eq_right p, expand_reverse, List.length_reverse]
    simp only [e]; exact h _ hc.reverse

end Slipped
