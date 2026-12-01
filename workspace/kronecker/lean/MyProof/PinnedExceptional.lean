import Mathlib

/-!
# Exceptional-point interface: independence survives quotienting by `S(B)`

If the union of a family `u` spanning `U` and a family `s` is linearly
independent, then the images of `s` in `V / U` are linearly independent.  In the
fixed-type sufficiency proof this encodes: the B-part and the pointwise
representatives are independent, both B-parts span the same `S(B)`, hence the
remaining representatives stay independent modulo `S(B)`.
-/

namespace PinnedExceptional

open Module

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- Independence modulo `U` from independence of `u ∪ s`, where `u` spans `U`. -/
theorem linearIndependent_map_mkQ {ι κ : Type*} [Fintype ι] [Fintype κ]
    {u : ι → V} {s : κ → V} {U : Submodule K V}
    (hU : U = Submodule.span K (Set.range u))
    (h : LinearIndependent K (Sum.elim u s)) :
    LinearIndependent K (fun j => U.mkQ (s j)) := by
  have hsum := linearIndependent_sum.mp h
  have hs : LinearIndependent K s := by
    simpa [Sum.elim] using hsum.2.1
  have hd : Disjoint (Submodule.span K (Set.range u)) (Submodule.span K (Set.range s)) := by
    simpa [Sum.elim] using hsum.2.2
  have hsd : Disjoint (Submodule.span K (Set.range s)) (LinearMap.ker U.mkQ) := by
    rw [Submodule.ker_mkQ, hU]
    exact hd.symm
  exact hs.map (f := U.mkQ) hsd

end PinnedExceptional

#print axioms PinnedExceptional.linearIndependent_map_mkQ
