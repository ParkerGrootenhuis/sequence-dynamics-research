import TwoRows
/-! The rule on rows, played on a circle read round and round, is the rule on circles. -/
namespace Slipped
theorem next_circle (S : Nat) {c : List Run} (h : 0 < c.length) :
    next S (at' c) = at' (step S c) := by
  funext q
  obtain ⟨j, e | ⟨hi, e⟩⟩ := cover S (at' c) q
  · rw [e, next_own, at_own S c h]
  · rw [e, next_ins S _ j hi, at_ins S c h j hi]
end Slipped
