module

public import Mathlib
public import MyProof.Theorems.Factor

/-!
# (A) 的秩形式 ⟺ 分解 —— **桥接完成**

## (A) 的秩形式

$$\operatorname{rank}[\mathcal LA;\mathcal L;C;CA]=\operatorname{rank}[\mathcal L;C;CA]$$

用线性映射表述：令
$$\Theta v=(\mathcal Lv,Cv,CAv),\qquad \Xi v=(\mathcal LAv,\ \mathcal Lv,\ Cv,\ CAv)$$
则 $(A)\iff\operatorname{finrank}\operatorname{range}\Xi=\operatorname{finrank}\operatorname{range}\Theta$。

## 主定理

$$(A)\iff\exists\Lambda,G_0,G_1:\ \mathcal LA=\Lambda\mathcal L+G_0C+G_1CA$$

## 证明（**秩-零化度，无对偶理论**）

1. $\ker\Xi=\ker(\mathcal LA)\sqcap\ker\Theta$（由定义）⟹ $\ker\Xi\le\ker\Theta$
2. 秩-零化度两次：$\operatorname{finrank}\operatorname{range}=\dim V-\operatorname{finrank}\ker$
3. 故 $\operatorname{finrank}\operatorname{range}\Xi=\operatorname{finrank}\operatorname{range}\Theta
\iff\ker\Xi=\ker\Theta\iff\ker\Theta\le\ker(\mathcal LA)$
4. 而 $\ker\Theta\le\ker(\mathcal LA)\iff$ 分解（`Factor.lean` 的 `decomp_iff_ker`）✓
-/

namespace QProofFactor

open LinearMap

section RankForm

variable {K V W G : Type*} [Field K]
  [AddCommGroup V] [Module K V] [FiniteDimensional K V]
  [AddCommGroup W] [Module K W]
  [AddCommGroup G] [Module K G]

/-- 加了大块 $\mathcal LA$ 的打包映射：$\Xi v=(\mathcal LAv,\mathcal Lv,Cv,CAv)$。 -/
public def big (L : V →ₗ[K] W) (C : V →ₗ[K] G) (A : V →ₗ[K] V) :
    V →ₗ[K] W × (W × (G × G)) :=
  (L.comp A).prod (tuple L C A)

/-- $\ker\Xi=\ker(\mathcal LA)\sqcap\ker\Theta$。 -/
public theorem big_ker (L : V →ₗ[K] W) (C : V →ₗ[K] G) (A : V →ₗ[K] V) :
    (big L C A).ker = (L.comp A).ker ⊓ (tuple L C A).ker := by
  apply Submodule.ext
  intro v
  simp [big, Submodule.mem_inf, LinearMap.mem_ker]

/-- **(A) 的秩形式 ⟺ 核条件**（秩-零化度）。 -/
public theorem rank_eq_iff_ker_le
    (L : V →ₗ[K] W) (C : V →ₗ[K] G) (A : V →ₗ[K] V) :
    (Module.finrank K ↥(big L C A).range = Module.finrank K ↥(tuple L C A).range)
      ↔ ((tuple L C A).ker ≤ (L.comp A).ker) := by
  have h1 := LinearMap.finrank_range_add_finrank_ker (big L C A)
  have h2 := LinearMap.finrank_range_add_finrank_ker (tuple L C A)
  constructor
  · intro hr
    have hk : Module.finrank K ↥(big L C A).ker = Module.finrank K ↥(tuple L C A).ker := by
      omega
    have hle : (big L C A).ker ≤ (tuple L C A).ker := by
      rw [big_ker]; exact inf_le_right
    have heq : (big L C A).ker = (tuple L C A).ker :=
      Submodule.eq_of_le_of_finrank_eq hle hk
    rw [big_ker] at heq
    rw [← heq]
    exact inf_le_left
  · intro h
    have hbeq : (big L C A).ker = (tuple L C A).ker := by
      rw [big_ker]; exact le_antisymm inf_le_right (le_inf h le_rfl)
    have hk : Module.finrank K ↥(big L C A).ker = Module.finrank K ↥(tuple L C A).ker := by
      rw [hbeq]
    omega

/-- **桥接主定理**：$(A)$ 的秩形式 $\iff$ 分解形式。 -/
public theorem decomp_iff_rank
    (L : V →ₗ[K] W) (C : V →ₗ[K] G) (A : V →ₗ[K] V) :
    (Module.finrank K ↥(big L C A).range = Module.finrank K ↥(tuple L C A).range)
      ↔ (∃ (Λ : W →ₗ[K] W) (G0 G1 : G →ₗ[K] W),
          L.comp A = Λ.comp L + G0.comp C + G1.comp (C.comp A)) := by
  rw [rank_eq_iff_ker_le]
  exact (decomp_iff_ker L C A).symm

end RankForm

end QProofFactor
