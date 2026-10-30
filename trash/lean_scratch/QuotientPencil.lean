import Mathlib

/-!
# 商铅笔恒等式（Lean 化，第一步）

项目里的商铅笔恒等式：
$$\operatorname{rank}P_\Theta(\lambda)=d+\operatorname{rank}T_\lambda .$$
本文件机器验证它的**第一步**：铅笔 $[T \mid Z]$ 的像等于 $\operatorname{range}T\sqcup Z$。
（第二步——维数公式 $\operatorname{finrank}(\operatorname{range}T\sqcup Z)=\operatorname{finrank}Z+\operatorname{finrank}(\operatorname{range}(q_Z\circ T))$
——目前仍是纸面；见 [proof/h_bound/README.md]。）
-/

open Submodule

variable {K V W : Type*}

variable [Field K] [AddCommGroup V] [Module K V] [AddCommGroup W] [Module K W]

/-- 铅笔 $[T \mid Z]$（即 `LinearMap.coprod T Z.subtype`）的像 = `range T ⊔ Z`。 -/
theorem range_coprod_eq (T : V →ₗ[K] W) (Z : Submodule K W) :
    LinearMap.range (LinearMap.coprod T Z.subtype) = LinearMap.range T ⊔ Z := by
  ext w
  constructor
  · rintro ⟨⟨v, z⟩, rfl⟩
    exact Submodule.add_mem_sup (LinearMap.mem_range.mpr ⟨v, rfl⟩) z.2
  · intro hw
    rw [Submodule.mem_sup] at hw
    obtain ⟨y, hy, z, hz, rfl⟩ := hw
    obtain ⟨v, rfl⟩ := hy
    exact ⟨⟨v, ⟨z, hz⟩⟩, by simp⟩
