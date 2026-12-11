import SearlesCertificate

namespace Searles.Seven

def weights : List Nat := [2, 4, 8, 16, 21, 32, 64]

def order : List Mask := [
  0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 16, 11, 17, 12, 18,
  13, 19, 14, 20, 15, 21, 32, 22, 33, 23, 34, 24, 35, 25, 36, 26,
  37, 27, 38, 28, 39, 29, 40, 30, 41, 31, 42, 48, 43, 49, 44, 50,
  45, 51, 46, 52, 47, 53, 64, 54, 65, 55, 66, 56, 67, 57, 68, 58,
  69, 59, 70, 60, 71, 61, 72, 62, 73, 63, 74, 80, 75, 81, 76, 82,
  77, 83, 78, 84, 79, 85, 96, 86, 97, 87, 98, 88, 99, 89, 100, 90,
  101, 91, 102, 92, 103, 93, 104, 94, 105, 95, 106, 112, 107, 113, 108, 114,
  109, 115, 110, 116, 111, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127
]

def witnesses : List (Pair × List Nat) := [
  ((10, 16), [4, 8, 14, 29, 36, 56, 112]),
  ((12, 18), [4, 6, 14, 28, 35, 54, 108]),
  ((16, 11), [4, 8, 18, 34, 47, 70, 140]),
  ((17, 12), [4, 6, 12, 24, 33, 50, 100]),
  ((18, 13), [4, 10, 18, 36, 49, 74, 148]),
  ((21, 32), [6, 10, 22, 42, 57, 84, 170]),
  ((22, 33), [4, 10, 20, 38, 49, 74, 150]),
  ((24, 35), [4, 8, 18, 36, 47, 70, 142]),
  ((25, 36), [6, 10, 18, 38, 49, 74, 150]),
  ((26, 37), [4, 10, 18, 38, 49, 74, 150]),
  ((32, 22), [4, 8, 16, 34, 45, 70, 138]),
  ((34, 24), [4, 8, 14, 28, 37, 58, 114]),
  ((36, 26), [6, 10, 22, 42, 57, 88, 174]),
  ((53, 64), [6, 10, 20, 38, 51, 78, 154]),
  ((54, 65), [4, 10, 20, 38, 51, 78, 154]),
  ((56, 67), [4, 8, 18, 36, 47, 72, 142]),
  ((57, 68), [6, 10, 18, 38, 49, 76, 150]),
  ((58, 69), [4, 10, 18, 38, 49, 76, 150]),
  ((64, 54), [4, 8, 16, 34, 43, 66, 134]),
  ((66, 56), [4, 8, 14, 28, 37, 56, 114]),
  ((68, 58), [4, 8, 18, 34, 45, 68, 138])
]

def represented (w : List Nat) (masks : List Mask) : Bool :=
  (w.length == 7) && w.all (fun x => 0 < x) && (masks.length == 128) &&
  ((masks.foldl (fun seen mask => seen ||| (1 <<< mask)) 0) == 2^128 - 1) &&
  (adjacent (masks.map (subsetSum w))).all (fun (a, b) => a < b)

/-- Filter common translates to the seven atoms in the smaller universe. -/
def translatesSeven (p : Pair) : List Pair :=
  (Searles.translates p).filter fun (a, b) => a < 128 && b < 128

def flippable (masks : List Mask) : List Pair :=
  let edges := adjacent masks
  edges.filter (fun p => (p.1 &&& p.2 == 0) && (translatesSeven p).all edges.contains)

def wallVerified (p : Pair) (w : List Nat) : Bool :=
  let wall := wallWeightsFor weights p w
  wall.all (fun x => 0 < x) &&
  (adjacent (order.map fun mask => (mask, subsetSum wall mask))).all
    (fun ((a, left), (b, right)) =>
      if (a &&& (127 ^^^ b), b &&& (127 ^^^ a)) == p
      then left == right
      else left < right)

set_option maxRecDepth 8192
set_option maxHeartbeats 0

theorem order_verified : represented weights order = true := by
  decide +kernel

theorem exact_flippable_count : (flippable order).length = 21 := by
  decide +kernel

theorem complete_witness_table :
    (flippable order).all (witnesses.map Prod.fst).contains = true ∧
    (witnesses.map Prod.fst).Nodup ∧ witnesses.length = 21 := by
  decide +kernel

theorem every_flip_represented :
    witnesses.all (fun (pair, w) => represented w (flippedOrder order pair)) = true := by
  decide +kernel

theorem every_wall_verified :
    witnesses.all (fun (pair, w) => wallVerified pair w) = true := by
  decide +kernel

theorem distinct_flipped_orders :
    (witnesses.map fun row => flippedOrder order row.1).Nodup := by
  decide +kernel

theorem no_boundary_pair : (0, 1) ∉ flippable order := by
  decide +kernel

theorem each_flippable_pair_has_wall {pair : Pair} (member : pair ∈ flippable order) :
    ∃ w : List Nat, represented w (flippedOrder order pair) = true ∧
      wallVerified pair w = true := by
  have inKeys : pair ∈ witnesses.map Prod.fst := by
    simpa only [List.contains_iff_mem] using
      (List.all_eq_true.mp complete_witness_table.1) pair member
  obtain ⟨⟨key, witness⟩, rowMember, rfl⟩ := List.mem_map.mp inKeys
  exact ⟨witness, (List.all_eq_true.mp every_flip_represented) _ rowMember,
    (List.all_eq_true.mp every_wall_verified) _ rowMember⟩

end Searles.Seven

#print axioms Searles.Seven.order_verified
#print axioms Searles.Seven.exact_flippable_count
#print axioms Searles.Seven.complete_witness_table
#print axioms Searles.Seven.every_flip_represented
#print axioms Searles.Seven.every_wall_verified
#print axioms Searles.Seven.distinct_flipped_orders
#print axioms Searles.Seven.no_boundary_pair
#print axioms Searles.Seven.each_flippable_pair_has_wall
