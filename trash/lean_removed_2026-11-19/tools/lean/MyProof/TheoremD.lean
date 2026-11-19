import Mathlib

/-!
# Theorem D 的两个分支（Lean 化）

设 `T_lam = lam • ι - A : V →ₗ[K] W`。

- **D1**（`q < t`，即 `finrank W < finrank V`）：`T_lam` 不可能单射。
- **D2**（`q = t`、`ι` 单射、`K` 代数闭）：存在 `lam` 使 `T_lam` 不单射。

对应项目里的维数障碍：`(S)` 成立 ⟹ `q > t`。
-/

variable {K V W : Type*}

section

variable [Field K] [AddCommGroup V] [Module K V] [AddCommGroup W] [Module K W]

section

variable [FiniteDimensional K V] [FiniteDimensional K W]

/-- D1：`dim W < dim V` ⟹ 任何 `V →ₗ[K] W` 都不单射。 -/
theorem theoremD_dim_lt (h : Module.finrank K W < Module.finrank K V) (f : V →ₗ[K] W) :
    ¬ Function.Injective f := by
  intro hf
  have hle := LinearMap.finrank_le_finrank_of_injective hf
  omega

/-- D2：`dim V = dim W`、`ι` 单射、`K` 代数闭 ⟹ 存在 `lam` 使 `lam • ι - A` 不单射。 -/
theorem theoremD_dim_eq [IsAlgClosed K] [Nontrivial V]
    (hdim : Module.finrank K V = Module.finrank K W)
    (ι : V →ₗ[K] W) (hι : Function.Injective ι) (A : V →ₗ[K] W) :
    ∃ lam : K, ¬ Function.Injective ((lam • ι : V →ₗ[K] W) - A) := by
  have hsurj : Function.Surjective ι :=
    (LinearMap.injective_iff_surjective_of_finrank_eq_finrank hdim).mp hι
  let e : V ≃ₗ[K] W := LinearEquiv.ofBijective ι ⟨hι, hsurj⟩
  -- `B = ι⁻¹ ∘ A : V →ₗ[K] V` 有特征值 `mu`
  let B : V →ₗ[K] V := e.symm.toLinearMap.comp A
  obtain ⟨mu, hmu⟩ := Module.End.exists_eigenvalue B
  obtain ⟨v, hv⟩ := hmu.exists_hasEigenvector
  have hv_ne : v ≠ 0 := hv.2
  have hBv : B v = mu • v := Module.End.mem_eigenspace_iff.mp hv.1
  refine ⟨mu, ?_⟩
  intro hinj
  have hA : A v = ι (B v) := by
    simp only [B, LinearMap.comp_apply]
    exact (e.apply_symm_apply (A v)).symm
  have hzero : ((mu • ι : V →ₗ[K] W) - A) v = 0 := by
    rw [LinearMap.sub_apply, LinearMap.smul_apply, sub_eq_zero, hA, hBv, LinearMap.map_smul]
  exact hv_ne (hinj (by rw [hzero, LinearMap.map_zero]))

end

end
