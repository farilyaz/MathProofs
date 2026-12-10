import Init

namespace Searles

abbrev Mask := Nat
abbrev Pair := Mask × Mask

def weights : List Nat := [35, 73, 96, 143, 192, 402, 420, 804]
def masks : List Mask := List.range 256

def subsetSum : List Nat → Mask → Nat
  | [], _ => 0
  | value :: rest, mask =>
    (if mask % 2 == 1 then value else 0) + subsetSum rest (mask / 2)

def adjacent (order : List α) : List (α × α) :=
  order.zip (order.drop 1)

def representedBy (w : List Nat) (order : List Mask) : Bool :=
  (w.length == 8) && w.all (fun x => 0 < x) &&
  (order.length == 256) &&
  ((order.foldl (fun seen mask => seen ||| (1 <<< mask)) 0) == 2^256 - 1) &&
  (adjacent (order.map (subsetSum w))).all (fun (a, b) => a < b)

/-- All common translates by unused atoms, including the empty translate. -/
def translates (p : Pair) : List Pair :=
  let used := p.1 ||| p.2
  let common := (List.range 8).foldl (fun choices i =>
    if used.testBit i then choices
    else choices ++ choices.map (fun c => c ||| (1 <<< i))) [0]
  common.map fun c => (p.1 ||| c, p.2 ||| c)

def flippablePairs (order : List Mask) : List Pair :=
  let edges := adjacent order
  edges.filter (fun p => (p.1 &&& p.2 == 0) && (translates p).all edges.contains)

/-- The definition with explicit quantification over common translates. -/
def Flippable (order : List Mask) (p : Pair) : Prop :=
  p ∈ adjacent order ∧ p.1 &&& p.2 = 0 ∧
    ∀ t ∈ translates p, t ∈ adjacent order

theorem mem_flippablePairs (order : List Mask) (p : Pair) :
    p ∈ flippablePairs order ↔ Flippable order p := by
  simp [flippablePairs, Flippable, List.all_eq_true]

/-- Switch the side of a disjoint pair in every common translate. -/
def flipMask (p : Pair) (mask : Mask) : Mask :=
  let used := p.1 ||| p.2
  if mask &&& used == p.1 then (mask ^^^ p.1) ||| p.2
  else if mask &&& used == p.2 then (mask ^^^ p.2) ||| p.1
  else mask

def flippedOrder (order : List Mask) (p : Pair) : List Mask :=
  order.map (flipMask p)

/-- Subset masks in increasing order of the proposed weight sums. -/
def originalOrder : List Mask := [
  0, 1, 2, 4, 3, 5, 8, 6, 9, 16, 7, 10, 17, 12, 11, 18,
  13, 20, 19, 14, 21, 24, 15, 22, 25, 23, 32, 26, 64, 28, 33, 27,
  65, 29, 34, 66, 36, 30, 35, 68, 67, 37, 31, 40, 69, 72, 38, 41,
  70, 48, 73, 39, 80, 42, 71, 49, 74, 44, 81, 43, 76, 50, 75, 45,
  82, 52, 77, 51, 84, 46, 83, 53, 78, 56, 85, 47, 88, 54, 79, 57,
  86, 89, 55, 128, 58, 87, 96, 90, 60, 129, 59, 92, 97, 91, 61, 130,
  93, 98, 132, 62, 131, 100, 94, 99, 133, 63, 136, 101, 95, 104, 134, 137,
  102, 144, 105, 135, 112, 138, 103, 145, 106, 140, 113, 139, 108, 146, 107, 141,
  114, 148, 109, 147, 116, 142, 115, 149, 110, 152, 117, 143, 120, 150, 111, 153,
  118, 121, 151, 160, 154, 119, 192, 122, 156, 161, 155, 124, 193, 123, 157, 162,
  125, 194, 164, 158, 163, 196, 126, 195, 165, 159, 168, 197, 127, 200, 166, 169,
  198, 176, 201, 167, 208, 170, 199, 177, 202, 172, 209, 171, 204, 178, 203, 173,
  210, 180, 205, 179, 212, 174, 211, 181, 206, 184, 213, 175, 216, 182, 207, 185,
  214, 217, 183, 186, 215, 224, 218, 188, 187, 220, 225, 219, 189, 221, 226, 190,
  228, 222, 227, 191, 229, 223, 232, 230, 233, 240, 231, 234, 241, 236, 235, 242,
  237, 244, 243, 238, 245, 248, 239, 246, 249, 247, 250, 252, 251, 253, 254, 255
]

/-- Positive integer weights for the orders across the corresponding walls. -/
def witnesses : List (Pair × List Nat) := [
  ((23, 32), [16, 32, 42, 62, 84, 173, 182, 348]),
  ((28, 33), [14, 30, 40, 60, 80, 165, 174, 332]),
  ((29, 34), [20, 38, 52, 78, 104, 215, 226, 432]),
  ((32, 26), [12, 24, 32, 48, 64, 137, 142, 272]),
  ((35, 68), [18, 36, 46, 70, 94, 199, 206, 396]),
  ((39, 80), [18, 36, 48, 70, 94, 199, 206, 396]),
  ((40, 69), [16, 34, 44, 68, 90, 189, 196, 376]),
  ((41, 70), [22, 42, 56, 86, 114, 239, 248, 476]),
  ((44, 81), [16, 34, 46, 68, 90, 191, 198, 380]),
  ((45, 82), [22, 42, 58, 86, 114, 241, 250, 480]),
  ((48, 73), [12, 26, 34, 50, 68, 143, 148, 284]),
  ((49, 74), [18, 34, 46, 68, 92, 193, 200, 384]),
  ((55, 128), [16, 32, 42, 62, 84, 175, 182, 348]),
  ((60, 129), [14, 30, 40, 60, 80, 167, 174, 332]),
  ((61, 130), [20, 38, 52, 78, 104, 217, 226, 432]),
  ((66, 36), [14, 30, 38, 58, 78, 161, 170, 324]),
  ((70, 48), [14, 30, 40, 58, 78, 163, 172, 328]),
  ((72, 38), [18, 36, 48, 74, 98, 205, 216, 412]),
  ((76, 50), [18, 36, 50, 74, 98, 205, 216, 412]),
  ((80, 42), [14, 28, 38, 56, 76, 157, 166, 316]),
  ((98, 132), [14, 30, 38, 58, 78, 165, 172, 328]),
  ((102, 144), [14, 30, 40, 58, 78, 165, 172, 328]),
  ((104, 134), [18, 36, 48, 74, 98, 207, 216, 412]),
  ((108, 146), [18, 36, 50, 74, 98, 207, 216, 412]),
  ((112, 138), [14, 28, 38, 56, 76, 159, 166, 316]),
  ((128, 58), [12, 24, 32, 48, 64, 135, 142, 272]),
  ((130, 93), [12, 27, 34, 51, 68, 145, 151, 290]),
  ((131, 100), [18, 36, 46, 70, 94, 195, 204, 392]),
  ((135, 112), [18, 36, 48, 70, 94, 197, 206, 396]),
  ((136, 101), [16, 34, 44, 68, 90, 187, 196, 376]),
  ((137, 102), [22, 42, 56, 86, 114, 237, 248, 476]),
  ((140, 113), [16, 34, 46, 68, 90, 189, 198, 380]),
  ((141, 114), [22, 42, 58, 86, 114, 239, 250, 480]),
  ((144, 105), [12, 26, 34, 50, 68, 141, 148, 284]),
  ((145, 106), [18, 34, 46, 68, 92, 191, 200, 384])
]

/-- A positive integer multiple of the point on the segment where the gap vanishes. -/
def wallWeightsFor (base : List Nat) (p : Pair) (w : List Nat) : List Nat :=
  let originalGap := subsetSum base p.2 - subsetSum base p.1
  let reversedGap := subsetSum w p.1 - subsetSum w p.2
  base.zipWith (fun old new => reversedGap * old + originalGap * new) w

def wallVerifiedFor (base : List Nat) (order : List Mask) (p : Pair) (w : List Nat) : Bool :=
  let wall := wallWeightsFor base p w
  wall.all (fun x => 0 < x) &&
  (adjacent (order.map fun mask => (mask, subsetSum wall mask))).all
    (fun ((a, left), (b, right)) =>
    if (a &&& (255 ^^^ b), b &&& (255 ^^^ a)) == p
    then left == right
    else left < right)

abbrev wallWeights := wallWeightsFor weights

abbrev wallVerified := wallVerifiedFor weights originalOrder

set_option maxRecDepth 8192
set_option maxHeartbeats 0

theorem original_order_verified : representedBy weights originalOrder = true := by
  decide +kernel

theorem exact_flippable_count : (flippablePairs originalOrder).length = 35 := by
  decide +kernel

theorem all_pairs_have_witnesses :
    (flippablePairs originalOrder).all (witnesses.map Prod.fst).contains = true ∧
    (witnesses.map Prod.fst).Nodup ∧ witnesses.length = 35 := by
  decide +kernel

theorem every_flip_represented :
    witnesses.all (fun (pair, w) => representedBy w (flippedOrder originalOrder pair)) = true := by
  decide +kernel

theorem every_wall_verified :
    witnesses.all (fun (pair, w) => wallVerified pair w) = true := by
  decide +kernel

theorem distinct_flipped_orders :
    (witnesses.map fun row => flippedOrder originalOrder row.1).Nodup := by
  decide +kernel

theorem no_boundary_pair : ¬ Flippable originalOrder (0, 1) := by
  rw [← mem_flippablePairs]
  decide +kernel

theorem every_flippable_pair_has_verified_wall {pair : Pair}
    (flips : Flippable originalOrder pair) :
    ∃ w : List Nat,
      representedBy w (flippedOrder originalOrder pair) = true ∧
      wallVerified pair w = true := by
  have member := (mem_flippablePairs originalOrder pair).mpr flips
  have inKeys : pair ∈ witnesses.map Prod.fst := by
    simpa only [List.contains_iff_mem] using
      (List.all_eq_true.mp all_pairs_have_witnesses.1) pair member
  obtain ⟨⟨key, witness⟩, rowMember, rfl⟩ := List.mem_map.mp inKeys
  exact ⟨witness, (List.all_eq_true.mp every_flip_represented) _ rowMember,
    (List.all_eq_true.mp every_wall_verified) _ rowMember⟩

namespace Weight100

def weights : List Nat := [6, 12, 24, 33, 48, 96, 98, 100]

def order : List Mask := [
  0, 1, 2, 3, 4, 5, 8, 6, 9, 7, 10, 16, 11, 17, 12, 18,
  13, 19, 14, 20, 15, 21, 24, 22, 25, 23, 26, 32, 64, 27, 128, 33,
  65, 28, 129, 34, 66, 29, 130, 35, 67, 30, 131, 36, 68, 31, 132, 37,
  69, 40, 133, 72, 38, 136, 70, 41, 134, 73, 39, 137, 71, 42, 135, 74,
  48, 138, 80, 43, 144, 75, 49, 139, 81, 44, 145, 76, 50, 140, 82, 45,
  146, 77, 51, 141, 83, 46, 147, 78, 52, 142, 84, 47, 148, 79, 53, 143,
  85, 56, 149, 88, 54, 152, 86, 57, 150, 89, 55, 153, 87, 58, 151, 90,
  154, 96, 59, 160, 91, 192, 155, 97, 60, 161, 92, 193, 156, 98, 61, 162,
  93, 194, 157, 99, 62, 163, 94, 195, 158, 100, 63, 164, 95, 196, 159, 101,
  165, 104, 197, 168, 102, 200, 166, 105, 198, 169, 103, 201, 167, 106, 199, 170,
  112, 202, 176, 107, 208, 171, 113, 203, 177, 108, 209, 172, 114, 204, 178, 109,
  210, 173, 115, 205, 179, 110, 211, 174, 116, 206, 180, 111, 212, 175, 117, 207,
  181, 120, 213, 184, 118, 216, 182, 121, 214, 185, 119, 217, 183, 122, 215, 186,
  218, 123, 224, 187, 219, 124, 225, 188, 220, 125, 226, 189, 221, 126, 227, 190,
  222, 127, 228, 191, 223, 229, 232, 230, 233, 231, 234, 240, 235, 241, 236, 242,
  237, 243, 238, 244, 239, 245, 248, 246, 249, 247, 250, 251, 252, 253, 254, 255
]

def witnesses : List (Pair × List Nat) := [
  ((27, 128), [20, 38, 74, 103, 150, 298, 304, 310]),
  ((28, 129), [12, 26, 52, 71, 104, 206, 210, 214]),
  ((29, 130), [20, 36, 74, 101, 148, 294, 300, 306]),
  ((38, 136), [14, 28, 56, 75, 110, 220, 224, 228]),
  ((40, 133), [12, 26, 50, 71, 102, 204, 208, 212]),
  ((41, 134), [14, 26, 52, 73, 106, 212, 216, 220]),
  ((43, 144), [14, 28, 54, 75, 108, 218, 222, 226]),
  ((44, 145), [12, 26, 52, 71, 102, 206, 210, 214]),
  ((45, 146), [14, 26, 54, 73, 106, 214, 218, 222]),
  ((48, 138), [14, 26, 54, 73, 108, 216, 220, 224]),
  ((50, 140), [14, 28, 54, 75, 110, 220, 224, 228]),
  ((64, 27), [16, 32, 66, 89, 130, 262, 268, 272]),
  ((65, 28), [16, 30, 60, 83, 120, 242, 248, 252]),
  ((66, 29), [16, 34, 66, 91, 132, 266, 272, 276]),
  ((69, 40), [16, 30, 60, 81, 118, 236, 242, 246]),
  ((70, 41), [20, 42, 82, 111, 162, 322, 330, 336]),
  ((72, 38), [14, 28, 56, 79, 114, 226, 232, 236]),
  ((74, 48), [14, 28, 54, 75, 108, 216, 222, 226]),
  ((76, 50), [14, 28, 58, 79, 114, 228, 234, 238]),
  ((80, 43), [14, 28, 58, 79, 116, 230, 236, 240]),
  ((81, 44), [16, 30, 60, 83, 122, 242, 248, 252]),
  ((82, 45), [14, 30, 58, 81, 118, 234, 240, 244]),
  ((133, 72), [16, 30, 62, 83, 122, 244, 248, 254]),
  ((134, 73), [14, 30, 60, 81, 118, 236, 240, 246]),
  ((136, 70), [14, 28, 56, 79, 114, 228, 232, 238]),
  ((138, 80), [20, 40, 78, 107, 154, 310, 316, 324]),
  ((140, 82), [20, 38, 78, 107, 154, 310, 316, 324]),
  ((144, 75), [20, 40, 82, 111, 164, 326, 332, 340]),
  ((145, 76), [16, 30, 60, 83, 122, 242, 246, 252]),
  ((146, 77), [20, 42, 82, 113, 166, 330, 336, 344]),
  ((154, 96), [16, 32, 62, 85, 124, 246, 252, 258]),
  ((156, 98), [16, 32, 66, 89, 130, 258, 264, 270]),
  ((160, 91), [16, 32, 66, 89, 130, 262, 266, 272]),
  ((161, 92), [16, 30, 60, 83, 120, 242, 246, 252]),
  ((162, 93), [16, 34, 66, 91, 132, 266, 270, 276])
]

theorem order_verified : representedBy weights order = true := by
  decide +kernel

theorem exact_flippable_count : (flippablePairs order).length = 35 := by
  decide +kernel

theorem all_pairs_have_witnesses :
    (flippablePairs order).all (witnesses.map Prod.fst).contains = true ∧
    (witnesses.map Prod.fst).Nodup ∧ witnesses.length = 35 := by
  decide +kernel

theorem every_flip_represented :
    witnesses.all (fun (pair, w) => representedBy w (flippedOrder order pair)) = true := by
  decide +kernel

theorem every_wall_verified :
    witnesses.all (fun (pair, w) => wallVerifiedFor weights order pair w) = true := by
  decide +kernel

theorem distinct_flipped_orders :
    (witnesses.map fun row => flippedOrder order row.1).Nodup := by
  decide +kernel

theorem no_boundary_pair : ¬ Flippable order (0, 1) := by
  rw [← mem_flippablePairs]
  decide +kernel

theorem every_flippable_pair_has_verified_wall {pair : Pair} (flips : Flippable order pair) :
    ∃ w : List Nat,
      representedBy w (flippedOrder order pair) = true ∧
      wallVerifiedFor weights order pair w = true := by
  have member := (mem_flippablePairs order pair).mpr flips
  have inKeys : pair ∈ witnesses.map Prod.fst := by
    simpa only [List.contains_iff_mem] using
      (List.all_eq_true.mp all_pairs_have_witnesses.1) pair member
  obtain ⟨⟨key, witness⟩, rowMember, rfl⟩ := List.mem_map.mp inKeys
  exact ⟨witness, (List.all_eq_true.mp every_flip_represented) _ rowMember,
    (List.all_eq_true.mp every_wall_verified) _ rowMember⟩

end Weight100

end Searles

#print axioms Searles.original_order_verified
#print axioms Searles.exact_flippable_count
#print axioms Searles.all_pairs_have_witnesses
#print axioms Searles.every_flip_represented
#print axioms Searles.every_wall_verified
#print axioms Searles.distinct_flipped_orders
#print axioms Searles.no_boundary_pair
#print axioms Searles.every_flippable_pair_has_verified_wall
#print axioms Searles.Weight100.order_verified
#print axioms Searles.Weight100.exact_flippable_count
#print axioms Searles.Weight100.all_pairs_have_witnesses
#print axioms Searles.Weight100.every_flip_represented
#print axioms Searles.Weight100.every_wall_verified
#print axioms Searles.Weight100.distinct_flipped_orders
#print axioms Searles.Weight100.no_boundary_pair
#print axioms Searles.Weight100.every_flippable_pair_has_verified_wall
