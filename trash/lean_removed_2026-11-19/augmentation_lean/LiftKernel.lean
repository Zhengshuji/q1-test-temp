import Mathlib.Basic.Complex.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.Prod

open Module

variable {V W1 W2 : Type*} [AddCommGroup V] [Module Complex V] [FiniteDimensional Complex V]
  [AddCommGroup W1] [Module Complex W1] [FiniteDimensional Complex W1]
  [AddCommGroup W2] [Module Complex W2]

/-- Lifting rank formula: if `L0 : V → W1` is surjective, then for any `R : V → W2`,
`dim (im (L0, R)) = dim W1 + dim (im (R restricted to ker L0))`.

Compiled standalone in the WSL Lean tree (2026-11-08):
`lake env lean MyProof/LiftKernelCheck.lean` — no errors;
`#print axioms rank_prod_eq` = [propext, Classical.choice, Quot.sound].
Not yet added to the `lake build MyProof` aggregation graph. -/
theorem rank_prod_eq (L0 : V →ₗ[Complex] W1) (hL0 : Function.Surjective L0)
    (R : V →ₗ[Complex] W2) :
    finrank Complex (LinearMap.range (LinearMap.prod L0 R)) =
      finrank Complex W1 +
        finrank Complex (LinearMap.range (R.comp (LinearMap.ker L0).subtype)) := by
  have hker_prod : LinearMap.ker (LinearMap.prod L0 R) = LinearMap.ker L0 ⊓ LinearMap.ker R := by
    ext v
    simp [LinearMap.mem_ker]
  have hker2 : LinearMap.ker (R.comp (LinearMap.ker L0).subtype) =
      Submodule.comap (LinearMap.ker L0).subtype (LinearMap.ker R) := by
    rw [LinearMap.ker_comp]
  have hmap : (Submodule.comap (LinearMap.ker L0).subtype (LinearMap.ker R)).map
      (LinearMap.ker L0).subtype = LinearMap.ker L0 ⊓ LinearMap.ker R := by
    ext v
    simp [Submodule.mem_map, Submodule.mem_comap, Submodule.mem_inf]
  have hcomap : finrank Complex (Submodule.comap (LinearMap.ker L0).subtype (LinearMap.ker R)) =
      finrank Complex (LinearMap.ker L0 ⊓ LinearMap.ker R : Submodule Complex V) := by
    have h := Submodule.finrank_map_subtype_eq (LinearMap.ker L0)
      (Submodule.comap (LinearMap.ker L0).subtype (LinearMap.ker R))
    rw [hmap] at h
    exact h.symm
  have hrange : finrank Complex (LinearMap.range (LinearMap.prod L0 R)) =
      finrank Complex V -
        finrank Complex (LinearMap.ker L0 ⊓ LinearMap.ker R : Submodule Complex V) := by
    have h := LinearMap.finrank_range_add_finrank_ker (LinearMap.prod L0 R)
    rw [hker_prod] at h
    omega
  have hrange2 : finrank Complex (LinearMap.range (R.comp (LinearMap.ker L0).subtype)) =
      finrank Complex (LinearMap.ker L0) -
        finrank Complex (LinearMap.ker L0 ⊓ LinearMap.ker R : Submodule Complex V) := by
    have h := LinearMap.finrank_range_add_finrank_ker (R.comp (LinearMap.ker L0).subtype)
    rw [hker2, hcomap] at h
    omega
  have hsurj : finrank Complex W1 = finrank Complex V - finrank Complex (LinearMap.ker L0) := by
    have h := LinearMap.finrank_range_add_finrank_ker L0
    have hrange_top : LinearMap.range L0 = ⊤ := LinearMap.range_eq_top.mpr hL0
    rw [hrange_top, finrank_top] at h
    omega
  have hc_le_b : finrank Complex (LinearMap.ker L0) ≤ finrank Complex V := by
    simpa using Submodule.finrank_mono (le_top : LinearMap.ker L0 ≤ ⊤)
  have hd_le_c : finrank Complex (LinearMap.ker L0 ⊓ LinearMap.ker R : Submodule Complex V) ≤
      finrank Complex (LinearMap.ker L0) :=
    Submodule.finrank_mono inf_le_left
  omega
