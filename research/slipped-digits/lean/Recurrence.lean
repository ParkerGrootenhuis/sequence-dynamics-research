import Labels
/-!
# The recurrence (section 8 of PROOF.md)

`recurrence` is the Theorem of PROOF.md: if a slip `S ≥ 0` has no two rows A and B, one linear
recurrence with whole coefficients and leading coefficient 1 serves the word lengths of all
circles of this slip, from some step on.

There is no matrix and no characteristic polynomial. For each label write down the length of
all that comes from a run with this label after 0, 5, 10, … steps. This gives a sequence of
lists of whole numbers. `combination` says that in every such sequence some list is a sum of
whole multiples of the ones before it. That is the recurrence. One more entry, always 1, makes
it serve circles that never change.

Slip 0, look-and-say on a circle, has no such rows (`no_rows_zero`), and needs only section 8:
long waits and long frozen stretches do not occur.
-/
namespace Slipped

/-! ### Sums of whole numbers -/

def isum (g : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => isum g n + g n

theorem isum_congr {g h : Nat → Int} {n : Nat} (e : ∀ i, i < n → g i = h i) :
    isum g n = isum h n := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [isum]; rw [ih fun i hi => e i (by omega), e n (by omega)]

theorem isum_add (g h : Nat → Int) (n : Nat) :
    isum (fun i => g i + h i) n = isum g n + isum h n := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [isum]; rw [ih]; omega

theorem isum_mul (x : Int) (g : Nat → Int) (n : Nat) :
    isum (fun i => x * g i) n = x * isum g n := by
  induction n with
  | zero => simp [isum]
  | succ n ih => simp only [isum]; rw [ih, Int.mul_add]

theorem isum_zero (n : Nat) : isum (fun _ => 0) n = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [isum]; rw [ih]; rfl

theorem isum_split (g : Nat → Int) (a b : Nat) :
    isum g (a+b) = isum g a + isum (fun i => g (a+i)) b := by
  induction b with
  | zero => simp [isum]
  | succ b ih => rw [← Nat.add_assoc]; simp only [isum]; rw [ih]; omega

theorem isum_swap (g : Nat → Nat → Int) (m n : Nat) :
    isum (fun i => isum (g i) n) m = isum (fun j => isum (fun i => g i j) m) n := by
  induction m with
  | zero => simp only [isum]; rw [isum_zero]
  | succ m ih => simp only [isum]; rw [ih, isum_add]

/-! ### A combination of the ones before -/

/-- On the first `m` entries, `x` is a sum of whole multiples of `v 0` to `v (K-1)`. -/
def Comb (v : Nat → Nat → Int) (m K : Nat) (x : Nat → Int) : Prop :=
  ∃ a : Nat → Int, ∀ l, l < m → x l = isum (fun j => a j * v j l) K

section Comb
variable {v : Nat → Nat → Int} {m K : Nat} {x y : Nat → Int}

theorem Comb.more (h : Comb v m K x) (e : Nat) : Comb v m (K+e) x := by
  obtain ⟨a, ha⟩ := h
  refine ⟨fun j => if j < K then a j else 0, fun l hl => ?_⟩
  rw [isum_split, ha l hl]
  rw [isum_congr (g := fun j => (if j < K then a j else 0) * v j l) (h := fun j => a j * v j l)
    fun i hi => by rw [ite_eq_left hi]]
  rw [isum_congr (g := fun i => (if K+i < K then a (K+i) else 0) * v (K+i) l) (h := fun _ => 0)
    fun i _ => by rw [ite_eq_right (by omega), Int.zero_mul]]
  rw [isum_zero, Int.add_zero]

theorem Comb.add (h : Comb v m K x) (g : Comb v m K y) : Comb v m K fun l => x l + y l := by
  obtain ⟨a, ha⟩ := h; obtain ⟨b, hb⟩ := g
  refine ⟨fun j => a j + b j, fun l hl => ?_⟩
  show x l + y l = isum (fun j => (a j + b j) * v j l) K
  rw [ha l hl, hb l hl, ← isum_add]
  exact isum_congr fun i _ => (Int.add_mul _ _ _).symm

theorem Comb.mul (h : Comb v m K x) (c : Int) : Comb v m K fun l => c * x l := by
  obtain ⟨a, ha⟩ := h
  refine ⟨fun j => c * a j, fun l hl => ?_⟩
  show c * x l = isum (fun j => (c * a j) * v j l) K
  rw [ha l hl, ← isum_mul]
  exact isum_congr fun i _ => (Int.mul_assoc _ _ _).symm

theorem Comb.self {k : Nat} (hk : k < K) : Comb v m K (v k) := by
  have : Comb v m (k+1) (v k) := by
    refine ⟨fun j => if j = k then 1 else 0, fun l _ => ?_⟩
    simp only [isum]
    rw [isum_congr (h := fun _ => 0) fun i hi => by
      rw [ite_eq_right (by omega), Int.zero_mul], isum_zero]
    simp
  have := this.more (K-(k+1))
  rwa [show k+1+(K-(k+1)) = K by omega] at this

theorem Comb.zero : Comb v m K fun _ => 0 :=
  ⟨fun _ => 0, fun l _ => by
    rw [isum_congr (h := fun _ => 0) fun i _ => Int.zero_mul _, isum_zero]⟩

theorem Comb.sum (b : Nat → Int) (w : Nat → Nat → Int) (n : Nat)
    (h : ∀ j, j < n → Comb v m K (w j)) : Comb v m K fun l => isum (fun j => b j * w j l) n := by
  induction n with
  | zero => exact Comb.zero
  | succ n ih =>
    exact (ih fun j hj => h j (by omega)).add ((h n (by omega)).mul (b n))

theorem Comb.congr (h : Comb v m K x) (e : ∀ l, l < m → y l = x l) : Comb v m K y := by
  obtain ⟨a, ha⟩ := h; exact ⟨a, fun l hl => (e l hl).trans (ha l hl)⟩
end Comb

/-- In a sequence of lists of `m` whole numbers, all lists from some place on are combinations
of the ones before that place. -/
theorem combination (m : Nat) : ∀ v : Nat → Nat → Int, ∃ K, ∀ k, K ≤ k → Comb v m K (v k) := by
  induction m with
  | zero => intro v; exact ⟨0, fun k _ => ⟨fun _ => 0, fun l hl => by omega⟩⟩
  | succ m ih =>
    intro v
    by_cases z : ∀ k, v k m = 0
    · -- the last entry is always 0
      obtain ⟨K, hK⟩ := ih v
      refine ⟨K, fun k hk => ?_⟩
      obtain ⟨a, ha⟩ := hK k hk
      refine ⟨a, fun l hl => ?_⟩
      by_cases e : l = m
      · subst e
        rw [z k, isum_congr (h := fun _ => 0) fun i _ => by rw [z i, Int.mul_zero], isum_zero]
      · exact ha l (by omega)
    · -- the smallest positive last entry of any combination
      have ex : ∃ d : Nat, 0 < d ∧ ∃ K w, Comb v (m+1) K w ∧ w m = (d : Int) := by
        have : ∃ k, v k m ≠ 0 :=
          Classical.byContradiction fun n => z fun k => Classical.byContradiction fun x => n ⟨k, x⟩
        obtain ⟨k, hk⟩ := this
        rcases Int.lt_or_gt_of_ne hk with s | s
        · exact ⟨(-(v k m)).toNat, by omega, k+1, _, (Comb.self (Nat.lt_succ_self k)).mul (-1), by omega⟩
        · exact ⟨(v k m).toNat, by omega, k+1, _, Comb.self (Nat.lt_succ_self k), by omega⟩
      obtain ⟨d, ⟨dp, K0, w, cw, wm⟩, mn⟩ := least _ ex
      let q := fun k => v k m / (d : Int)
      have dv (k : Nat) : v k m = q k * w m := by
        have e := Int.emod_add_mul_ediv (v k m) d
        have r0 := Int.emod_nonneg (v k m) (by omega : (d:Int) ≠ 0)
        have r1 := Int.emod_lt_of_pos (v k m) (by omega : (0:Int) < d)
        have c : Comb v (m+1) (K0+(k+1)) fun l => v k l + (-(q k)) * w l :=
          (Comb.self (by omega)).add ((cw.more (k+1)).mul _)
        have val : v k m + (-(q k)) * w m = v k m % (d:Int) := by
          rw [wm, Int.neg_mul, Int.mul_comm (q k)]; simp only [q]; omega
        rw [Int.mul_comm, wm]
        by_cases r : v k m % (d:Int) = 0
        · simp only [q]; omega
        · exfalso
          exact mn (v k m % (d:Int)).toNat (by omega) ⟨by omega, _, _, c, by
            show v k m + (-(q k)) * w m = _
            rw [val]; omega⟩
      -- take it away from every list
      let v' := fun k l => v k l + (-(q k)) * w l
      obtain ⟨K1, h1⟩ := ih v'
      refine ⟨K0+K1, fun k hk => ?_⟩
      obtain ⟨b, hb⟩ := h1 k (by omega)
      have cw' := cw.more K1
      have c1 (j : Nat) (hj : j < K1) : Comb v (m+1) (K0+K1) (v' j) :=
        (Comb.self (by omega)).add (cw'.mul _)
      refine ((Comb.sum b v' K1 c1).add (cw'.mul (q k))).congr fun l hl => ?_
      have e : v' k l = isum (fun j => b j * v' j l) K1 := by
        by_cases x : l = m
        · subst x
          have zero (j : Nat) : v' j l = 0 := by
            simp only [v']; rw [dv j, Int.neg_mul]; omega
          rw [zero k, isum_congr (h := fun _ => 0) fun i _ => by rw [zero i, Int.mul_zero], isum_zero]
        · exact hb l (by omega)
      rw [← e]; simp only [v']; rw [Int.neg_mul]; omega

/-! ### What comes from a run -/

/-- The length of all that comes from run 0 in `5*k` steps, counted along the labels. -/
def weight (S : Nat) : Nat → (Nat → Run) → Int
  | 0, f => (f 0).len
  | k+1, f => isum (fun j => weight S k (drop j (later S f 5))) (place S f 5 1)

theorem weight_alike {S B C : Nat} (bd : Bound S C) (k : Nat) : ∀ f g, Calm S B f → Calm S B g →
    Alike S (reach S B C) f g → weight S k f = weight S k g := by
  induction k with
  | zero =>
    intro f g _ _ ⟨n, _, _, _, s⟩
    show ((f 0).len : Int) = (g 0).len
    rw [s.2 0 (by omega)]
  | succ k ih =>
    intro f g hf hg h
    obtain ⟨p, c⟩ := alike_children bd hf hg h
    simp only [weight]; rw [← p]
    exact isum_congr fun j hj => ih _ _ ((hf.later 5).drop j) ((hg.later 5).drop j) (c j hj)

/-- What comes from the runs `0` to `n-1` in `T` steps, run by run or all together. -/
theorem children_sum (S T : Nat) (f : Nat → Run) (w : (Nat → Run) → Int) (n : Nat) :
    isum (fun i => isum (fun j => w (drop j (later S (drop i f) T))) (place S (drop i f) T 1)) n =
      isum (fun j => w (drop j (later S f T))) (place S f T n) := by
  induction n with
  | zero =>
    have : ∀ t, place S f t 0 = 0 := by
      intro t
      induction t with
      | zero => rfl
      | succ t iht => simp only [place]; rw [iht]; rfl
    rw [this]; rfl
  | succ n ih =>
    rw [← place_drop n 1 T, isum_split _ (place S f T n), ← ih]
    simp only [isum]
    congr 1
    exact isum_congr fun j _ => by rw [later_drop', drop_drop]

/-- The runs `0` to `n-1` and what comes from them. -/
theorem weight_sum (S k : Nat) : ∀ f n, isum (fun i => weight S k (drop i f)) n =
    isum (fun i => ((later S f (5*k) i).len : Int)) (place S f (5*k) n) := by
  induction k with
  | zero => intro f n; rfl
  | succ k ih =>
    intro f n
    have five : isum (fun i => weight S (k+1) (drop i f)) n =
        isum (fun j => weight S k (drop j (later S f 5))) (place S f 5 n) :=
      children_sum S 5 f (weight S k) n
    rw [five, ih, show 5*(k+1) = 5+5*k by omega, place_add]
    simp only [later_add]

/-! ### Circles -/

theorem place_circle {S : Nat} {c : List Run} (h : Good c) (t : Nat) :
    place S (at' c) t c.length = (iter S t c).length := by
  induction t with
  | zero => rfl
  | succ t ih => simp only [place]; rw [ih, later_circle h]; rfl

theorem expand_length (c : List Run) :
    ((expand c).length : Int) = isum (fun i => ((at' c i).len : Int)) c.length := by
  have key : ∀ l : List Run, ((expand l).length : Int) =
      isum (fun i => ((l.getD i default).len : Int)) l.length := by
    intro l
    induction l with
    | nil => rfl
    | cons r l ih =>
      rw [show (r :: l).length = 1 + l.length by rw [List.length_cons]; omega, isum_split]
      have : isum (fun i => (((r :: l).getD (1+i) default).len : Int)) l.length =
          isum (fun i => ((l.getD i default).len : Int)) l.length :=
        isum_congr fun i _ => by rw [Nat.add_comm 1 i]; rfl
      rw [this, ← ih]
      simp [expand, isum]
  rw [key]
  exact isum_congr fun i hi => by unfold at'; rw [Nat.mod_eq_of_lt hi]

/-- The length of the word after `t` steps. -/
def wordLength (S : Nat) (c : List Run) (t : Nat) : Int := (expand (iter S t c)).length

theorem wordLength_weight {S : Nat} {c : List Run} (h : Good c) (t k : Nat) :
    wordLength S c (t+5*k) = isum (fun i => weight S k (drop i (at' (iter S t c)))) (iter S t c).length := by
  rw [weight_sum, place_circle (h.iter t), later_circle (h.iter t), ← iter_add]
  exact expand_length _

theorem spread (a x : Nat → Int) (K : Nat) :
    isum (fun i => (if i % 5 = 0 then a (i/5) else 0) * x i) (5*K) =
      isum (fun j => a j * x (5*j)) K := by
  induction K with
  | zero => rfl
  | succ K ih =>
    rw [Nat.mul_succ, isum_split, ih]
    have h (r : Nat) (h0 : 0 < r) (h5 : r < 5) : ¬ (5*K+r) % 5 = 0 := by omega
    simp only [isum]
    rw [ite_eq_right (h 1 (by omega) (by omega)), ite_eq_right (h 2 (by omega) (by omega)),
      ite_eq_right (h 3 (by omega) (by omega)), ite_eq_right (h 4 (by omega) (by omega)),
      ite_eq_left (by omega : (5*K+0) % 5 = 0), show (5*K+0)/5 = K by omega]
    simp

/-- The recurrence, from the two numbers `B` and `C`. It serves the circles with `P`, each one
from the time `T c` on from which `B` frozen runs in a row are permanent. -/
theorem recurrence_from {S B C : Nat} (bd : Bound S C) (P : List Run → Prop) (T : List Run → Nat)
    (settle : ∀ c, Good c → P c → step S c ≠ c → ∀ t, T c ≤ t → Settled S B (at' (iter S t c))) :
    ∃ (d : Nat) (a : Nat → Int), ∀ c, Good c → P c → ∀ t, T c ≤ t →
      wordLength S c (t+d) = isum (fun i => a i * wordLength S c (t+i)) d := by
  have hr : 1 ≤ reach S B C := by unfold reach; omega
  let L := label' (S := S) hr
  let n := (reach S B C + 16)^(reach S B C + S + 3)
  have Ln (f) : L f < n := code_lt (item_lt _ _ _ _) _
  -- one list for each number of rounds, with one entry for each label, and a 1
  have pick : ∃ v : Nat → Nat → Int, (∀ k f, Calm S B f → v k (L f) = weight S k f) ∧
      ∀ k, v k n = 1 := by
    have rep (l : Nat) : ∃ g : Nat → Run, (∃ f, Calm S B f ∧ L f = l) → Calm S B g ∧ L g = l := by
      by_cases x : ∃ f, Calm S B f ∧ L f = l
      · obtain ⟨f, hf⟩ := x; exact ⟨f, fun _ => hf⟩
      · exact ⟨fun _ => default, fun y => (x y).elim⟩
    let g := fun l => Classical.choose (rep l)
    have hg (l : Nat) := Classical.choose_spec (rep l)
    refine ⟨fun k l => if l = n then 1 else weight S k (g l), fun k f hf => ?_, fun k => ite_eq_left rfl⟩
    have := Ln f
    have G := hg (L f) ⟨f, hf, rfl⟩
    show (if L f = n then 1 else weight S k (g (L f))) = _
    rw [ite_eq_right (by omega)]
    exact weight_alike bd k _ _ G.1 hf (label_alike hr G.1.good hf.good G.2)
  obtain ⟨v, hv, v1⟩ := pick
  obtain ⟨K, hK⟩ := combination (n+1) v
  obtain ⟨a, ha⟩ := hK K (Nat.le_refl _)
  refine ⟨5*K, fun i => if i % 5 = 0 then a (i/5) else 0, fun c hc pc t h1 => ?_⟩
  by_cases fz : step S c = c
  · -- a circle that never changes
    have st (t : Nat) : iter S t c = c := by
      induction t with
      | zero => rfl
      | succ t ih => rw [iter, ih, fz]
    rw [spread a (fun i => wordLength S c (t+i))]
    have w (t : Nat) : wordLength S c t = wordLength S c 0 := by unfold wordLength; rw [st, st]
    have one := ha n (by omega)
    rw [v1, isum_congr (h := a) fun j _ => by rw [v1, Int.mul_one]] at one
    rw [w, isum_congr (h := fun j => wordLength S c 0 * a j) fun j _ => by rw [w, Int.mul_comm],
      isum_mul, ← one, Int.mul_one]
  · have ht := settle c hc pc fz
    rw [spread a (fun i => wordLength S c (t+i)), wordLength_weight hc]
    have calm (i : Nat) : Calm S B (drop i (at' (iter S t c))) := by
      refine Calm.drop ⟨(hc.iter t).row, fun s => ?_⟩ i
      rw [later_circle (hc.iter t), ← iter_add]; exact ht _ (by omega)
    rw [isum_congr (h := fun i => isum (fun j => a j * v j (L (drop i (at' (iter S t c))))) K)
      fun i _ => by rw [← hv K _ (calm i)]; exact ha _ (by have := Ln (drop i (at' (iter S t c))); omega)]
    rw [isum_swap]
    refine isum_congr fun j _ => ?_
    rw [isum_mul, wordLength_weight hc]
    congr 1
    exact isum_congr fun i _ => hv j _ (calm i)

/-- The same, if we only know that there is such a time for each circle. -/
theorem recurrence_of {S B C : Nat} (bd : Bound S C) (settle : ∀ c, Good c → step S c ≠ c →
      ∃ t1, ∀ t, t1 ≤ t → Settled S B (at' (iter S t c))) :
    ∃ (d : Nat) (a : Nat → Int), ∀ c, Good c → ∃ t1, ∀ t, t1 ≤ t →
      wordLength S c (t+d) = isum (fun i => a i * wordLength S c (t+i)) d := by
  have ex (c : List Run) : ∃ t1, Good c → step S c ≠ c → ∀ t, t1 ≤ t →
      Settled S B (at' (iter S t c)) := by
    by_cases h : Good c ∧ step S c ≠ c
    · obtain ⟨t1, ht⟩ := settle c h.1 h.2; exact ⟨t1, fun _ _ => ht⟩
    · exact ⟨0, fun x y => (h ⟨x, y⟩).elim⟩
  obtain ⟨d, a, h⟩ := recurrence_from bd (fun _ => True) (fun c => Classical.choose (ex c))
    fun c hc _ nf => Classical.choose_spec (ex c) hc nf
  exact ⟨d, a, fun c hc => ⟨_, h c hc trivial⟩⟩

/-! ### Slip 0 -/

/-- At slip 0 no run makes three wait steps in a row. -/
theorem bound_zero : Bound 0 3 := by
  intro z _ w
  exfalso
  have w0 := (w 0 (by omega)).1; have w1 := (w 1 (by omega)).1; have w2 := (w 2 (by omega)).1
  have e1 := next_ins 0 _ 0 w0
  have e2 := next_ins 0 _ 0 w1
  rw [pos_zero] at e1 e2
  have l : (later 0 z 2 1).len = 1 := congrArg Run.len e2
  have d : (later 0 z 2 1).digit = 1 := by
    refine (congrArg Run.digit e2).trans ?_
    exact congrArg Run.len e1
  exact w2.2 (l.trans d.symm)

/-- What slip 0 asks of a frozen run and the next one. -/
theorem frozen_zero {f : Nat → Run} {i : Nat} (z : Frozen 0 f i) :
    ((f i).len = (f i).digit ∧ (f (i+1)).len = (f i).digit ∧ (f i).len = 3 ∨
     (f i).len = (f i).digit ∧ (f (i+1)).len ≠ (f i).digit ∧ (f i).len = 2 ∨
     (f i).len ≠ (f i).digit ∧ (f (i+1)).len = (f i).digit ∧ (f i).len = 2 ∨
     (f i).len ≠ (f i).digit ∧ (f (i+1)).len ≠ (f i).digit ∧ (f i).len = 1) ∧
    ((f (i+1)).len = (f i).digit ∨ (f (i+1)).len = (f (i+1)).digit) := by
  constructor
  · have e : 1 + (if (f i).len = (f i).digit then 1 else 0) +
      (if (f (i+1)).len = (f i).digit then 1 else 0) = (f i).len := congrArg Run.len z.1
    split at e <;> split at e <;> omega
  · have := z.2
    change ¬ ((f (i+1)).len ≠ _ ∧ (f (i+1)).len ≠ _) at this
    omega

/-- At slip 0 five frozen runs never stand side by side. Four can: 11 3 22 333. -/
theorem five_frozen {f : Nat → Run} (h : GoodRow f) (a : Nat)
    (fz : ∀ i, a ≤ i → i < a+5 → Frozen 0 f i) : False := by
  have z0 := frozen_zero (fz a (by omega) (by omega))
  have z1 := frozen_zero (fz (a+1) (by omega) (by omega))
  have z2 := frozen_zero (fz (a+2) (by omega) (by omega))
  have z3 := frozen_zero (fz (a+3) (by omega) (by omega))
  have z4 := frozen_zero (fz (a+4) (by omega) (by omega))
  have d0 := h.ne a; have d1 := h.ne (a+1); have d2 := h.ne (a+2)
  have d3 := h.ne (a+3); have d4 := h.ne (a+4)
  have x0 := h.digit a; have x1 := h.digit (a+1); have x2 := h.digit (a+2)
  have x3 := h.digit (a+3); have x4 := h.digit (a+4)
  simp only [Nat.add_assoc, Nat.reduceAdd] at *
  omega

theorem settled_zero {f : Nat → Run} (h : GoodRow f) : Settled 0 5 f :=
  fun a fz => (five_frozen h a fz).elim

/-- Slip 0 has no two rows A and B. -/
theorem no_rows_zero : ¬ TwoRows 0 := by
  intro h
  obtain ⟨x, hx⟩ := h.endless
  have w0 := (hx.2 0).1; have w1 := (hx.2 1).1; have w2 := (hx.2 2).1
  have e1 := next_ins 0 _ 0 w0
  have e2 := next_ins 0 _ 0 w1
  rw [pos_zero] at e1 e2
  have l : (later 0 x 2 1).len = 1 := congrArg Run.len e2
  have d : (later 0 x 2 1).digit = 1 :=
    (congrArg Run.digit e2).trans (congrArg Run.len e1)
  exact w2.2 (l.trans d.symm)

/-- **The Theorem of PROOF.md.** Let `S ≥ 0` have no two rows A and B. Then there are a number
`d` and whole numbers `a 0` to `a (d-1)` such that for every circle, from some step on,

    length (t+d) = a 0 * length t + a 1 * length (t+1) + … + a (d-1) * length (t+d-1). -/
theorem recurrence {S : Nat} (no : ¬ TwoRows S) :
    ∃ (d : Nat) (a : Nat → Int), ∀ c, Good c → ∃ t1, ∀ t, t1 ≤ t →
      wordLength S c (t+d) = isum (fun i => a i * wordLength S c (t+i)) d := by
  by_cases z : S = 0
  · subst z
    exact recurrence_of bound_zero fun c h _ => ⟨0, fun t _ => settled_zero (h.iter t).row⟩
  · obtain ⟨B, C, bd, settle⟩ := without_two_rows (by omega : 1 ≤ S) no
    exact recurrence_of bd settle

end Slipped
