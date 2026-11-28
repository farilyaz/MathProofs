import Lean

/- Sparse vector replay of the transient cycle in THREE_ADIC.md. -/
namespace MorseLink.Transient

def weights : List (Nat × Nat) :=
  (List.range 41).map fun h => (2 * h - 1, 2 * h + 1)

/-- One symmetric transfer step, reduced modulo 81. -/
def transfer (v : List Nat) : List Nat :=
  (weights.zip ((0 :: v).zip (v.tail ++ [0]))).map fun (w, x) =>
    (w.1 * x.1 + w.2 * x.2) % 81

def repeatedTransfer : Nat → List Nat → List Nat
  | 0, v => v
  | k + 1, v => repeatedTransfer k (transfer v)

/-- Applying the complement of the projection modulo 81. -/
def complement (v : List Nat) : List Nat :=
  (v.zip (repeatedTransfer 324 v)).map fun (x, y) => (81 + x - y) % 81

def initial : List Nat := (complement (1 :: List.replicate 40 0)).map (· / 3)

def scaledStep (v : List Nat) : List Nat :=
  (transfer (complement v)).map (· / 3)

def dot (u v : List Nat) : Nat :=
  (((u.zip v).map fun (x, y) => x * y).sum) % 27

def checkCycle : Bool := Id.run do
  let mut state := initial
  let mut evenStates := []
  for _ in List.range 9 do
    evenStates := evenStates ++ [state]
    state := scaledStep (scaledStep state)
  return evenStates[8]! == evenStates[2]! &&
    ((List.range 8).map fun i => dot initial evenStates[i]!) ==
      [11, 18, 18, 9, 18, 9, 18, 9]

theorem finiteTransientCycle : checkCycle = true := by
  native_decide

#print axioms finiteTransientCycle

end MorseLink.Transient
