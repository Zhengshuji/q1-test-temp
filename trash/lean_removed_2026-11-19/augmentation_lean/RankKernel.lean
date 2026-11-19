import Mathlib.Basic.Complex.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Finrank

open Module

variable {K Q : Type*} [AddCommGroup K] [Module Complex K] [FiniteDimensional Complex K]
  [AddCommGroup Q] [Module Complex Q]

/-- If a subspace `U` of `K` is contained in the kernel of `f` and
`dim K - ω < dim U`, then `rank f < ω`.  This is the abstract core of the
eigenspace obstruction: `U = K ∩ ker A` and `f = H_A`.

Compiled standalone in the WSL Lean tree (2026-11-08):
`lake env lean MyProof/RankKernel.lean` exit 0;
`#print axioms rank_lt_of_large_kernel` = [propext, Classical.choice, Quot.sound].
Not yet added to the `lake build MyProof` aggregation graph. -/
theorem rank_lt_of_large_kernel (f : K →ₗ[Complex] Q) (U : Submodule Complex K)
    (hU : U ≤ LinearMap.ker f) (ω : ℕ)
    (h : finrank Complex K - ω < finrank Complex U) :
    finrank Complex (LinearMap.range f) < ω := by
  have hker : finrank Complex U ≤ finrank Complex (LinearMap.ker f) := Submodule.finrank_mono hU
  have hsum : finrank Complex (LinearMap.range f) + finrank Complex (LinearMap.ker f) = finrank Complex K :=
    LinearMap.finrank_range_add_finrank_ker f
  have hsub : finrank Complex K - finrank Complex (LinearMap.ker f) ≤ finrank Complex K - finrank Complex U :=
    Nat.sub_le_sub_left hker _
  have hlt : finrank Complex K - finrank Complex U < ω := by omega
  omega
