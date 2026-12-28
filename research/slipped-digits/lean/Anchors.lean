import Endless
/-!
# Without two rows A and B, long waits last for ever (section 6 of PROOF.md)

`Fast S` is what `two_rows_or_fast` gives if there are no such rows. `long_wait` is Lemma 10:
then there is a number `C` such that a run that makes `C` wait steps in a row does so for ever.
So whether a run is such an *anchor* can be seen nearby (`anchor_local`).
-/
namespace Slipped

/-- All rows that wait for ever insert at least `S+1` runs a step on average, seen over the
first `T` steps with one `T` for all. This also holds if there are no such rows. -/
def Fast (S : Nat) : Prop :=
  ∃ T, 1 ≤ T ∧ ∀ x, Endless S x → ∃ L, T*(S+1) ≤ cnt S x T L

theorem fast_of_no_rows {S : Nat} (hS : 1 ≤ S) (no : ¬ TwoRows S) : Fast S :=
  (two_rows_or_fast hS).resolve_left no

theorem GoodRow.closed {y : Nat → Run}
    (h : ∀ L, ∃ z, GoodRow z ∧ ∀ j, j < L → z j = y j) : GoodRow y := by
  refine ⟨fun i => ?_, fun i => ?_, fun i => ?_⟩
  · obtain ⟨z, g, e⟩ := h (i+1); rw [← e i (by omega)]; exact g.digit i
  · obtain ⟨z, g, e⟩ := h (i+1); rw [← e i (by omega)]; exact g.len i
  · obtain ⟨z, g, e⟩ := h (i+2); rw [← e i (by omega), ← e (i+1) (by omega)]; exact g.ne i

theorem Wait.agree {S : Nat} {f g : Nat → Run} (w : Wait S f) (h : ∀ i, i < S+2 → f i = g i)
    (h' : ∀ i, i < S+2 → next S f i = next S g i) : Wait S g := by
  refine ⟨?_, fun i hi => ?_⟩
  · have := w.1; unfold Ins at this ⊢
    rwa [h 0 (by omega), h (0+S+1) (by omega), h (0+1) (by omega)] at this
  · rw [← h i (by omega), ← h' i (by omega)]; exact w.2 i hi

section
variable {S : Nat}

/-- Agreement after a step: `S+1` places are lost, and the insertions that are seen are won back. -/
theorem agree_step {f g : Nat → Run} {n : Nat} (h : ∀ i, i < n+S+1 → f i = g i) :
    ∀ i, i < n + inserted S f n → next S f i = next S g i := by
  intro i hi
  have o := out_agree h
  have l := lt_pos S f n
  have l' : i < pos f S n := by unfold inserted at hi; omega
  have p : pos f S n = pos g S n := congrArg List.length o
  rw [next_eq S f l', next_eq S g (p ▸ l'), o]

/-- One number of places is enough for all rows that wait for ever. -/
theorem one_place {T : Nat} (h : ∀ x, Endless S x → ∃ L, T*(S+1) ≤ cnt S x T L) :
    ∃ G, ∀ x, Endless S x → T*(S+1) ≤ cnt S x T G := by
  apply Classical.byContradiction; intro no
  have bad (G : Nat) : ∃ x, Endless S x ∧ cnt S x T G < T*(S+1) := by
    apply Classical.byContradiction; intro n
    exact no ⟨G, fun x hx => Nat.le_of_not_lt fun l => n ⟨x, hx, l⟩⟩
  let z := fun G => Classical.choose (bad G)
  have hz (G : Nat) := Classical.choose_spec (bad G)
  obtain ⟨y, hy⟩ := limit_exists z fun G => (hz G).1.1
  have ey : Endless S y := Endless.closed fun T L => by
    obtain ⟨i, _, e⟩ := hy.later (S := S) T L 0; exact ⟨_, (hz i).1, e⟩
  obtain ⟨L, hL⟩ := h y ey
  obtain ⟨i, hi, e⟩ := hy.later (S := S) T (L+S+1) L
  have same : cnt S y T L = cnt S (z i) T L := total_eq fun t ht => by
    have o : out (later S (z i) t) S L = out (later S y t) S L :=
      out_agree fun k hk => e t (by omega) k hk
    unfold inserted pos; rw [o]
  have a := (hz i).2
  have b := cnt_mono S (z i) T hi
  change cnt S (z i) T i < T*(S+1) at a
  omega

/-- A row that agrees far enough with a row that waits for ever waits for ever. -/
theorem near_endless (fast : Fast S) : ∃ G, ∀ x z, Endless S x → GoodRow z →
    (∀ i, i < G → x i = z i) → Endless S z := by
  obtain ⟨T, hT, hf⟩ := fast
  obtain ⟨G0, hG⟩ := one_place hf
  let G := G0+S+2
  refine ⟨G + T*(S+1), fun x z hx hz h => ?_⟩
  -- within T steps
  have within (x z) (h : ∀ i, i < G + T*(S+1) → x i = z i) (t : Nat) : t ≤ T →
      ∀ i, i < G + (T-t)*(S+1) + cnt S x t G → later S x t i = later S z t i := by
    induction t with
    | zero => intro _ i hi; exact h i hi
    | succ t ih =>
      intro ht i hi
      have ih := ih (by omega)
      obtain ⟨k, hk⟩ : ∃ k, T - t = k+1 := ⟨T-t-1, by omega⟩
      rw [hk, Nat.succ_mul] at ih
      rw [show T-(t+1) = k by omega] at hi
      have c : cnt S x (t+1) G = cnt S x t G + inserted S (later S x t) G := rfl
      have m := inserted_mono S (later S x t) (show G ≤ G + k*(S+1) + cnt S x t G by omega)
      exact agree_step (n := G + k*(S+1) + cnt S x t G) (fun j hj => ih j (by omega)) i (by omega)
  have rounds (k : Nat) : ∀ i, i < G + T*(S+1) → later S x (k*T) i = later S z (k*T) i := by
    induction k with
    | zero => rw [Nat.zero_mul]; exact h
    | succ k ih =>
      intro i hi
      rw [Nat.succ_mul, later_add, later_add]
      refine within _ _ ih T (Nat.le_refl _) i ?_
      have := hG _ (hx.later (k*T))
      have := cnt_mono S (later S x (k*T)) T (show G0 ≤ G by omega)
      omega
  have always (t : Nat) : ∀ i, i < S+2 → later S x t i = later S z t i := by
    intro i hi
    have e : t = (t/T)*T + t%T := by rw [Nat.mul_comm]; exact (Nat.div_add_mod t T).symm
    rw [e, later_add, later_add]
    exact within _ _ (rounds (t/T)) (t%T) (Nat.le_of_lt (Nat.mod_lt _ hT)) i (by omega)
  exact ⟨hz, fun t => (hx.2 t).agree (always t) (always (t+1))⟩

/-- `C` wait steps in a row are always the beginning of an endless wait. -/
def Bound (S C : Nat) : Prop :=
  ∀ z, GoodRow z → (∀ t, t < C → Wait S (later S z t)) → Endless S z

/-- **Lemma 10.** -/
theorem long_wait (fast : Fast S) : ∃ C, Bound S C := by
  obtain ⟨G, hG⟩ := near_endless fast
  apply Classical.byContradiction; intro no
  have bad (C : Nat) : ∃ z, GoodRow z ∧ (∀ t, t < C → Wait S (later S z t)) ∧ ¬ Endless S z := by
    apply Classical.byContradiction; intro n
    exact no ⟨C, fun z hz w => Classical.byContradiction fun e => n ⟨z, hz, w, e⟩⟩
  let z := fun C => Classical.choose (bad C)
  have hz (C : Nat) := Classical.choose_spec (bad C)
  obtain ⟨y, hy⟩ := limit_exists z fun C => (hz C).1
  have ey : Endless S y := by
    refine ⟨GoodRow.closed fun L => ?_, fun t => ?_⟩
    · obtain ⟨i, _, e⟩ := hy L 0; exact ⟨_, (hz i).1, e⟩
    · obtain ⟨i, hi, e⟩ := hy.later (S := S) (t+1) (S+2) (t+1)
      exact ((hz i).2.1 t (by omega)).agree (e t (by omega)) (e (t+1) (Nat.le_refl _))
  obtain ⟨i, _, e⟩ := hy G 0
  exact (hz i).2.2 (hG y _ ey (hz i).1 fun j hj => (e j hj).symm)

/-- Whether a run waits for ever depends only on it and the `(C+1)*(S+1)` runs behind it. -/
theorem anchor_local {C : Nat} (b : Bound S C) {x z : Nat → Run} (hx : Endless S x)
    (hz : GoodRow z) (h : ∀ i, i < (C+1)*(S+1) + 1 → x i = z i) : Endless S z := by
  have e (t : Nat) (ht : t ≤ C) : ∀ i, i < S+2 → later S x t i = later S z t i := by
    refine later_agree fun i hi => h i ?_
    have := Nat.mul_le_mul_right (S+1) ht
    rw [Nat.succ_mul]; omega
  exact b z hz fun t ht => (hx.2 t).agree (e t (by omega)) (e (t+1) (by omega))
end

end Slipped
