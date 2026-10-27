module

public import Mathlib

/-!
# 项目 q 的形式化基础（第一、二批）

**机器验证**（`lake env lean`）：

| 编号 | 内容 |
|---|---|
| **F1** | 秩-零化度 |
| **F3** | 维数公式 |
| **F4** | 交非平凡 ⟺ 维数 ≠ 0 |
| **F4'** | 交非平凡 ⟹ 维度计数严格 |
| **finrank_top_eq** | `finrank ⊤ = finrank V` |
| **F5** | 满射 ⟺ 秩 = 目标维数 |
| **T5a-core** | `rank f < dim W ⟺ (range f)° ≠ ⊥` |
-/

namespace QProof

open Matrix LinearMap

variable {K V W U : Type*}
variable [Field K]
variable [AddCommGroup V] [Module K V]
variable [AddCommGroup W] [Module K W]
variable [AddCommGroup U] [Module K U]

/-! ## F1 秩-零化度 -/

public theorem F1_rank_nullity [FiniteDimensional K V] (f : V →ₗ[K] W) :
    Module.finrank K f.range + Module.finrank K f.ker = Module.finrank K V :=
  LinearMap.finrank_range_add_finrank_ker f

/-! ## F3 维数公式 -/

public theorem F3_dim_sup_inf (P Q : Submodule K V)
    [FiniteDimensional K ↥P] [FiniteDimensional K ↥Q] :
    Module.finrank K ↥(P ⊔ Q) + Module.finrank K ↥(P ⊓ Q)
      = Module.finrank K ↥P + Module.finrank K ↥Q :=
  Submodule.finrank_sup_add_finrank_inf_eq P Q

/-! ## F4 交非平凡 ⟺ 维数 ≠ 0 -/

public theorem F4_inf_ne_bot_iff [FiniteDimensional K V] (P Q : Submodule K V) :
    P ⊓ Q ≠ ⊥ ↔ Module.finrank K ↥(P ⊓ Q) ≠ 0 := by
  constructor
  · intro h hf
    exact h (Submodule.finrank_eq_zero.mp hf)
  · intro h hbot
    exact h (Submodule.finrank_eq_zero.mpr hbot)

/-! ## F4' 交非平凡 ⟹ 计数严格 -/

public theorem F4'_sup_lt_of_inf_ne_bot [FiniteDimensional K V] (P Q : Submodule K V)
    (h : P ⊓ Q ≠ ⊥) :
    Module.finrank K ↥(P ⊔ Q) < Module.finrank K ↥P + Module.finrank K ↥Q := by
  have h3 := F3_dim_sup_inf (K := K) P Q
  have h4 : Module.finrank K ↥(P ⊓ Q) ≠ 0 := by
    intro hf
    exact h (Submodule.finrank_eq_zero.mp hf)
  omega

/-! ## finrank ⊤ = finrank V -/

public theorem finrank_top_eq (V : Type*) [AddCommGroup V] [Module K V] :
    Module.finrank K ↥(⊤ : Submodule K V) = Module.finrank K V :=
  LinearEquiv.finrank_eq (Submodule.topEquiv : (⊤ : Submodule K V) ≃ₗ[K] V)

/-! ## F5 满射 ⟺ 秩 = 目标维数 -/

public theorem F5_range_eq_top_iff [FiniteDimensional K W] (f : V →ₗ[K] W) :
    f.range = ⊤ ↔ Module.finrank K ↥f.range = Module.finrank K W := by
  have htop := finrank_top_eq (K := K) W
  constructor
  · intro h
    rw [h, htop]
  · intro h
    exact Submodule.eq_top_of_finrank_eq (S := f.range) h

/-! ## T5a 的对偶核心 -/

/-- **T5a-core**：`dim(range f) < dim W ⟺ (range f)° ≠ ⊥`。

这是 **T5a** 的核心步骤：把"秩下降"翻译为"零化子非平凡"。
再接 `LinearMap.ker_dualMap_eq_dualAnnihilator_range`
（`f.dualMap.ker = f.range.dualAnnihilator`）即得行空间形式。 -/
public theorem T5a_core [FiniteDimensional K W] (f : V →ₗ[K] W)
    [Module.Projective K (W ⧸ f.range)] :
    Module.finrank K ↥f.range < Module.finrank K W ↔ f.range.dualAnnihilator ≠ ⊥ := by
  have htop := finrank_top_eq (K := K) W
  have h5 := F5_range_eq_top_iff (K := K) f
  constructor
  · intro hlt hbot
    have htop_range : f.range = ⊤ := (Submodule.dualAnnihilator_eq_bot_iff).mp hbot
    have : Module.finrank K ↥f.range = Module.finrank K W := h5.mp htop_range
    omega
  · intro hne
    have hne_top : f.range ≠ ⊤ :=
      fun h => hne ((Submodule.dualAnnihilator_eq_bot_iff).mpr h)
    have hlt_range : f.range < ⊤ := lt_top_iff_ne_top.mpr hne_top
    have hfin := Submodule.finrank_lt_finrank_of_lt hlt_range
    rwa [htop] at hfin

/-! ## T5a：秩下降 ⟺ 行空间交非平凡 -/

/-- **T5a**（线性映射形式）：

设 `X : V →ₗ W`、`B : V →ₗ G`，`N : D →ₗ V` 且 `range N = ker B`（即 `N` 是 `B` 的核的一组基）。
则
`dim(range (X ∘ N)) < dim W  ⟺  ∃ 0 ≠ y : W →ₗ K,  X.dualMap y ∈ (ker B)°`。

即 **"秩下降" ⟺ "存在非零行向量落在 row(B) 中"** —— T5a 的内容。
关键是右端用 **`B.ker`** 表达（从而真正用到假设 `hN`），
再经 `LinearMap.dualMap_apply` 化为"`y` 在 `X(ker B)` 上消失"。 -/
public theorem T5a {D G : Type*} [AddCommGroup D] [Module K D]
    [AddCommGroup G] [Module K G]
    (X : V →ₗ[K] W) (B : V →ₗ[K] G) (N : D →ₗ[K] V) (hN : N.range = B.ker)
    [FiniteDimensional K W] [Module.Projective K (W ⧸ (X.comp N).range)] :
    Module.finrank K ↥(X.comp N).range < Module.finrank K W ↔
      ∃ y : Module.Dual K W, y ≠ 0 ∧ X.dualMap y ∈ B.ker.dualAnnihilator := by
  -- 把 `B.ker` 换成 `N.range`（这一步用到 `hN`）
  rw [← hN]
  have hcore := T5a_core (K := K) (X.comp N)
  -- 关键转换：`X^*y` 在 `range N` 上消失 ⟺ `y` 在 `X(range N)` 上消失
  have key : ∀ y : Module.Dual K W,
      (X.dualMap y ∈ N.range.dualAnnihilator ↔ ∀ d : D, y (X (N d)) = 0) := by
    intro y
    rw [Submodule.mem_dualAnnihilator]
    constructor
    · intro h d
      exact h (N d) (LinearMap.mem_range.mpr ⟨d, rfl⟩)
    · intro h v hv
      obtain ⟨d, rfl⟩ := LinearMap.mem_range.mp hv
      rw [LinearMap.dualMap_apply]
      exact h d
  constructor
  · intro hlt
    have hann : (X.comp N).range.dualAnnihilator ≠ ⊥ := hcore.mp hlt
    have hex : ∃ y ∈ (X.comp N).range.dualAnnihilator, y ≠ 0 := by
      by_contra h
      apply hann
      rw [Submodule.eq_bot_iff]
      intro y hy
      by_contra hy0
      exact h ⟨y, hy, hy0⟩
    obtain ⟨y, hy, hy0⟩ := hex
    refine ⟨y, hy0, (key y).mpr ?_⟩
    intro d
    exact (Submodule.mem_dualAnnihilator y).mp hy (X (N d))
      (LinearMap.mem_range.mpr ⟨d, rfl⟩)
  · rintro ⟨y, hy0, hy⟩
    apply hcore.mpr
    intro hbot
    refine hy0 ?_
    have hyann : y ∈ (X.comp N).range.dualAnnihilator := by
      rw [Submodule.mem_dualAnnihilator]
      rintro w ⟨d, rfl⟩
      exact (key y).mp hy d
    rw [hbot] at hyann
    simpa using hyann

end QProof
