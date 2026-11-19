import Mathlib

/-!
# ∃R 编码里的关键引理（Lean）

1. **左逆 ⟹ 单射**：$X\circ P=\mathrm{id}$ ⟹ $P$ 单射。用于"证书存在 ⟹ $(S)$ 成立"（充分性方向，
   对每个 $\lambda$ 实例化即可）。
2. **推论**：此时 $\operatorname{rank}P=\dim V$（秩-零化度）。
-/

variable {K V W : Type*}

variable [Field K] [AddCommGroup V] [Module K V] [AddCommGroup W] [Module K W]

/-- 1. 左逆 ⟹ 单射。 -/
theorem injective_of_left_inverse (P : V →ₗ[K] W) (X : W →ₗ[K] V)
    (h : X.comp P = LinearMap.id) : Function.Injective P := by
  intro a b hab
  have h2 : (X.comp P) a = (X.comp P) b := by
    simp only [LinearMap.comp_apply]
    rw [hab]
  rw [h] at h2
  simpa using h2

/-- 2. 推论：$\operatorname{rank}P=\dim V$，前提是 $V$ 有限维。 -/
theorem finrank_range_eq_of_left_inverse [FiniteDimensional K V]
    (P : V →ₗ[K] W) (X : W →ₗ[K] V) (h : X.comp P = LinearMap.id) :
    Module.finrank K (LinearMap.range P) = Module.finrank K V := by
  have hinj : Function.Injective P := injective_of_left_inverse P X h
  have hrn := LinearMap.finrank_range_add_finrank_ker P
  rw [LinearMap.ker_eq_bot.mpr hinj] at hrn
  simp at hrn
  omega
