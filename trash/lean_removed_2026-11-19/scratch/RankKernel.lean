import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.FiniteDimensional

open Module

variable {K Q : Type*} [AddCommGroup K] [Module ℂ K] [FiniteDimensional ℂ K]
  [AddCommGroup Q] [Module ℂ Q]

/-- If a subspace `U` of `K` is contained in the kernel of `f` and
`dim K - ω < dim U`, then `rank f < ω`.  This is the abstract core of the
eigenspace obstruction: `U = K ∩ ker A` and `f = H_A`. -/
theorem rank_lt_of_large_kernel (f : K →ₗ[ℂ] Q) (U : Submodule ℂ K)
    (hU : U ≤ LinearMap.ker f) (ω : ℕ)
    (h : finrank ℂ K - ω < finrank ℂ U) :
    finrank ℂ (LinearMap.range f) < ω := by
  have hker : finrank ℂ U ≤ finrank ℂ (LinearMap.ker f) := Submodule.finrank_mono hU
  have hsum : finrank ℂ (LinearMap.range f) + finrank ℂ (LinearMap.ker f) = finrank ℂ K :=
    LinearMap.finrank_range_add_finrank_ker f
  have hsub : finrank ℂ K - finrank ℂ (LinearMap.ker f) ≤ finrank ℂ K - finrank ℂ U :=
    Nat.sub_le_sub_left hker _
  have hlt : finrank ℂ K - finrank ℂ U < ω := by omega
  omega
