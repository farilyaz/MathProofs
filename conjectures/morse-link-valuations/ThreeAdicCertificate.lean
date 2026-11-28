import Lean

/- The finite table in THREE_ADIC.md, computed with the symmetric transfer on
   heights 0 through 7. The proof of the interpolation is in the report. -/

namespace MorseLink

def modulus : Nat := 3 ^ 7

def matrixIndices : List Nat := List.range 8

def transfer : List (List Nat) :=
  matrixIndices.map fun i => matrixIndices.map fun j =>
    if i + 1 == j then 2 * i + 1 else if j + 1 == i then 2 * j + 1 else 0

def matrixProduct (a b : List (List Nat)) : List (List Nat) :=
  a.map fun row =>
    matrixIndices.map fun j =>
      ((matrixIndices.map fun i => row[i]! * b[i]![j]!).sum) % modulus

def timesVector (a : List (List Nat)) (v : List Nat) : List Nat :=
  a.map fun row => (((row.zip v).map fun ij => ij.1 * ij.2).sum) % modulus

def powerOn (a : List (List Nat)) (v : List Nat) : List Bool → List Nat
  | [] => v
  | bit :: rest =>
    let next := if bit then timesVector a v else v
    powerOn (matrixProduct a a) next rest

def bits (n : Nat) : Nat → List Bool
  | 0 => []
  | fuel + 1 => if n == 0 then [] else (n % 2 == 1) :: bits (n / 2) fuel

def stableMinusOne (n : Nat) : Nat :=
  let v := powerOn transfer [1, 0, 0, 0, 0, 0, 0, 0] (bits (4 * modulus + 2 * n) 16)
  (v[0]! + modulus - 1) % modulus

def differences : Nat → List Nat → List Nat
  | 0, _ => []
  | _ + 1, [] => []
  | fuel + 1, x :: xs =>
    x :: differences fuel (((x :: xs).zip xs).map fun ab => (ab.2 + modulus - ab.1) % modulus)

def stableDifferenceRow (a : Nat) : List Nat :=
  differences 4 ((List.range 4).map fun k => stableMinusOne (a + 6 * k))

set_option maxHeartbeats 0 in
set_option maxRecDepth 100000 in
theorem finiteDifferenceTable :
    stableDifferenceRow 3 = [324, 972, 729, 0] ∧
    stableDifferenceRow 5 = [1215, 486, 729, 0] ∧
    stableDifferenceRow 7 = [729, 729, 729, 0] := by
  decide

#print axioms finiteDifferenceTable

end MorseLink
