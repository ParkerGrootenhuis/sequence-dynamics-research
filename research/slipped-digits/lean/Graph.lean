import GraphData
/-!
# The graph of five quiet steps

A state is `(a₀b₀, a₁b₁, a₂b₂; u₀, u₁, u₂)`, six bits and three digits. `arrow_ok` checks
every arrow: the rank never rises, and if it stays equal then the group's label tells
which pair of bits is constant.
-/
namespace Slipped

def b2 (b : Bool) : Nat := if b then 1 else 0

/-- The condition on one of the three layers of an arrow. Digits are stored minus 1. -/
def loc (a b a' b' : Bool) (u v : Fin 3) : Bool :=
  let x := 2 + b2 a - b2 a'
  let y := 2 + b2 b - b2 b'
  u != v && (x == u.val+1 || x == v.val+1) && (y == u.val+1 || y == v.val+1)

/-- What the next layer must be: is each length equal to the digit `v`? -/
def nxt (a b a' b' : Bool) (v : Fin 3) (c d : Bool) : Bool :=
  c == (2 + b2 a - b2 a' == v.val+1) && d == (2 + b2 b - b2 b' == v.val+1)

def rank (a0 b0 a1 b1 a2 b2' : Bool) (u0 u1 u2 : Fin 3) : Nat :=
  let n := ((((((((b2 a0)*2 + b2 b0)*2 + b2 a1)*2 + b2 b1)*2 + b2 a2)*2 + b2 b2')*3
    + u0.val)*3 + u1.val)*3 + u2.val
  (rankTable >>> (11*n)) % 2048

def label (r : Nat) : Nat := (labelTable >>> (3*r)) % 8

/-- What a label says about a state. -/
def Says (l : Nat) (a0 b0 a1 b1 a2 b2' : Bool) : Bool :=
  match l with
  | 0 => a0 == b0
  | 1 => !a0 && b0
  | 2 => a0 && !b0
  | 3 => !a1 && b1
  | 4 => a1 && !b1
  | 5 => !a2 && b2'
  | 6 => a2 && !b2'
  | _ => false

set_option maxRecDepth 100000 in
theorem arrow_ok :
    ∀ a0 b0 a0' b0' : Bool, ∀ u0 v0 : Fin 3, loc a0 b0 a0' b0' u0 v0 = true →
    ∀ a1 b1 : Bool, nxt a0 b0 a0' b0' v0 a1 b1 = true →
    ∀ a1' b1' : Bool, ∀ u1 v1 : Fin 3, loc a1 b1 a1' b1' u1 v1 = true →
    ∀ a2 b2' : Bool, nxt a1 b1 a1' b1' v1 a2 b2' = true →
    ∀ a2' b2'' : Bool, ∀ u2 v2 : Fin 3, loc a2 b2' a2' b2'' u2 v2 = true →
      rank a0' b0' a1' b1' a2' b2'' v0 v1 v2 ≤ rank a0 b0 a1 b1 a2 b2' u0 u1 u2 ∧
      (rank a0' b0' a1' b1' a2' b2'' v0 v1 v2 = rank a0 b0 a1 b1 a2 b2' u0 u1 u2 →
        Says (label (rank a0 b0 a1 b1 a2 b2' u0 u1 u2)) a0 b0 a1 b1 a2 b2' = true) := by
  decide +kernel

end Slipped
