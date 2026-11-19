module

public import Mathlib
public import MyProof.Foundations.Basic

/-!
# T5 : the spectral characterisation of condition (S)

`(S)  <=>  rank (lam • H - F) = rank H  for all lam`.
With `F = Lam * H` (T5') this becomes `rank ((lam • 1 - Lam) * H) = rank H`.

**T5** says this holds iff the image of `H` contains no eigenvector of `Lam`
(equivalently `im H  ∩  ker (lam • 1 - Lam) = 0` for every `lam`).
-/

namespace QProof

open Matrix LinearMap

/-- **Key lemma behind T5** : for linear maps `H : V →ₗ W`, `M : W →ₗ W` with `V` finite
dimensional,
`rank (M ∘ H) = rank H  ⟺  im H ∩ ker M = 0`. -/
public theorem rank_comp_eq_iff
    {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W] [FiniteDimensional K V]
    (H : V →ₗ[K] W) (M : W →ₗ[K] W) :
    Module.finrank K ↥(M.comp H).range = Module.finrank K ↥H.range ↔
      ∀ v : W, v ∈ H.range → M v = 0 → v = 0 := by
  have h1 := F1_rank_nullity (K := K) H
  have h2 := F1_rank_nullity (K := K) (M.comp H)
  have hle : H.ker ≤ (M.comp H).ker := by
    intro x hx
    simp only [LinearMap.mem_ker, LinearMap.comp_apply]
    rw [hx, map_zero]
  constructor
  · intro heq v hv hMv
    obtain ⟨x, rfl⟩ := LinearMap.mem_range.mp hv
    have hfin : Module.finrank K ↥H.ker = Module.finrank K ↥(M.comp H).ker := by omega
    have hkeq : (M.comp H).ker = H.ker :=
      (Submodule.eq_of_le_of_finrank_eq hle hfin).symm
    have hx : x ∈ (M.comp H).ker := by
      simp only [LinearMap.mem_ker, LinearMap.comp_apply]
      exact hMv
    rw [hkeq] at hx
    exact hx
  · intro htriv
    have hsub : (M.comp H).ker ≤ H.ker := by
      intro x hx
      simp only [LinearMap.mem_ker, LinearMap.comp_apply] at hx
      exact htriv (H x) (LinearMap.mem_range.mpr ⟨x, rfl⟩) hx
    have hkeq : (M.comp H).ker = H.ker := le_antisymm hsub hle
    have hfin : Module.finrank K ↥(M.comp H).ker = Module.finrank K ↥H.ker := by rw [hkeq]
    omega

/-- **T5** : with `F = Lam * H` (so the pencil is `(lam • 1 - Lam) * H`),
condition (S) holds for all `lam` iff `im H` contains no eigenvector of `Lam`. -/
public theorem T5_spectral
    {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W] [FiniteDimensional K V]
    (H : V →ₗ[K] W) (Lam : W →ₗ[K] W) :
    (∀ lam : K, Module.finrank K ↥((lam • (1 : W →ₗ[K] W) - Lam).comp H).range
        = Module.finrank K ↥H.range) ↔
      (∀ lam : K, ∀ v : W, v ∈ H.range → (lam • (1 : W →ₗ[K] W) - Lam) v = 0 → v = 0) := by
  constructor
  · intro h lam
    exact (rank_comp_eq_iff (K := K) H (lam • (1 : W →ₗ[K] W) - Lam)).mp (h lam)
  · intro h lam
    exact (rank_comp_eq_iff (K := K) H (lam • (1 : W →ₗ[K] W) - Lam)).mpr (h lam)

end QProof
