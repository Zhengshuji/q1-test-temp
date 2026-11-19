module

public import Mathlib
public import MyProof.Foundations.Basic

/-!
# T6 : in case II the good set is empty when `rank H = q0`

If `H` is surjective (`rank H = q0 = dim W`) then its image is all of `W`,
so it contains every eigenvector of `Lam`; hence the pencil `(lam • 1 - Lam) * H`
loses rank at each eigenvalue, i.e. condition (S) fails.
-/

namespace QProof

open Matrix LinearMap

/-- **T6** : if `H` is surjective and `M` has a nonzero kernel vector,
then `rank (M ∘ H) < rank H`. -/
public theorem T6_rank_comp_lt
    {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W] [FiniteDimensional K W]
    (H : V →ₗ[K] W) (hh : H.range = ⊤) (M : W →ₗ[K] W)
    (hv : ∃ v : W, v ≠ 0 ∧ M v = 0) :
    Module.finrank K ↥(M.comp H).range < Module.finrank K ↥H.range := by
  have hH : Module.finrank K ↥H.range = Module.finrank K W :=
    (F5_range_eq_top_iff (K := K) H).mp hh
  have hcomp : (M.comp H).range = M.range := by
    rw [LinearMap.range_comp, hh, Submodule.map_top]
  obtain ⟨v, hv0, hMv⟩ := hv
  have hker : M.ker ≠ ⊥ := by
    intro h
    have hmem : v ∈ M.ker := hMv
    rw [h] at hmem
    exact hv0 (by simpa using hmem)
  have hpos : 0 < Module.finrank K ↥M.ker := by
    by_contra h
    have hz : Module.finrank K ↥M.ker = 0 := Nat.eq_zero_of_not_pos h
    exact hker ((Submodule.finrank_eq_zero).mp hz)
  have hrn : Module.finrank K ↥M.range + Module.finrank K ↥M.ker = Module.finrank K W :=
    F1_rank_nullity (K := K) M
  calc Module.finrank K ↥(M.comp H).range
      = Module.finrank K ↥M.range := by rw [hcomp]
    _ < Module.finrank K W := by omega
    _ = Module.finrank K ↥H.range := hH.symm

end QProof
