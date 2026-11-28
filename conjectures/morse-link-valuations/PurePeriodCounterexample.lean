import Lean

namespace MorseLink.Literal

/-- Weighted nonnegative walk prefixes of the indicated length and final height. -/
def prefixes : Nat → Nat → Nat
  | 0, h => if h = 0 then 1 else 0
  | s + 1, 0 => prefixes s 1
  | s + 1, h + 1 => prefixes s (h + 2) + (2 * h + 1)^2 * prefixes s h

def L (n : Nat) : Nat := prefixes (2 * n) 0

def entry (a : List Nat) (i : Nat) : Nat := a[i]?.getD 0

def row (m w : Nat) : Nat → List Nat
  | 0 => (List.range (w + 1)).map fun h => (if h = 0 then 1 else 0) % m
  | s + 1 =>
    let previous := row m w s
    (List.range (w + 1)).map fun h =>
      match h with
      | 0 => entry previous 1 % m
      | h + 1 => (entry previous (h + 2) + (2 * h + 1)^2 * entry previous h) % m

private theorem rangeEntry (f : Nat → Nat) {w h : Nat} (bound : h ≤ w) :
    entry ((List.range (w + 1)).map f) h = f h := by
  have valid : h < ((List.range (w + 1)).map f).length := by simpa using Nat.lt_succ_of_le bound
  simp [entry, List.getElem?_eq_getElem valid]

def heightWeight : Nat → Nat
  | 0 => 1
  | h + 1 => heightWeight h * (2 * h + 1)^2

private theorem heightWeightDvd (s h : Nat) : heightWeight h ∣ prefixes s h := by
  induction s generalizing h with
  | zero =>
    cases h with
    | zero => simp [heightWeight]
    | succ h => simp [prefixes]
  | succ s ih =>
    cases h with
    | zero => simp [heightWeight]
    | succ h =>
      simp only [prefixes]
      apply Nat.dvd_add
      · exact Nat.dvd_trans (Nat.dvd_mul_right _ _) (ih (h + 2))
      · simpa only [heightWeight, Nat.mul_comm] using
          Nat.mul_dvd_mul_left ((2 * h + 1)^2) (ih h)

private theorem beyondCut (s : Nat) : prefixes s 8 % 2187 = 0 :=
  Nat.mod_eq_zero_of_dvd (Nat.dvd_trans (by decide : 2187 ∣ heightWeight 8) (heightWeightDvd s 8))

private theorem pastRow (m w s : Nat) : entry (row m w s) (w + 1) = 0 := by
  cases s <;> simp [entry, row, List.getElem?_eq_none]

theorem rowCorrect (s h : Nat) (bound : h ≤ 7) :
    entry (row 2187 7 s) h = prefixes s h % 2187 := by
  induction s generalizing h with
  | zero =>
    rw [row, rangeEntry _ bound]
    rfl
  | succ s ih =>
    have up (a : Nat) (ha : a ≤ 8) :
        entry (row 2187 7 s) a = prefixes s a % 2187 := by
      by_cases small : a ≤ 7
      · exact ih a small
      · have eq : a = 8 := by omega
        rw [eq, beyondCut]
        exact pastRow 2187 7 s
    rw [row, rangeEntry _ bound]
    cases h with
    | zero => simp [prefixes, ih 1 (by decide)]
    | succ h =>
      change (entry (row 2187 7 s) (h + 2) + (2 * h + 1)^2 * entry (row 2187 7 s) h) % 2187 =
        (prefixes s (h + 2) + (2 * h + 1)^2 * prefixes s h) % 2187
      rw [up (h + 2) (by omega), ih h (by omega)]
      simp [prefixes, Nat.add_mod, Nat.mul_mod]

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem lResidues : L 1 % 2187 = 1 ∧ L 163 % 2187 = 730 := by
  change prefixes 2 0 % 2187 = 1 ∧ prefixes 326 0 % 2187 = 730
  rw [← rowCorrect 2 0 (by decide), ← rowCorrect 326 0 (by decide)]
  decide

theorem notPurePeriod :
    ¬ ∀ n : Nat, 1 ≤ n → L (n + 2 * 3^4) % 3^7 = L n % 3^7 := by
  intro h
  have atOne := h 1 (by decide)
  have index : 1 + 2 * 3^4 = 163 := by decide
  have modulus : 3^7 = 2187 := by decide
  rw [index, modulus, lResidues.1, lResidues.2] at atOne
  contradiction

#print axioms notPurePeriod

end MorseLink.Literal
