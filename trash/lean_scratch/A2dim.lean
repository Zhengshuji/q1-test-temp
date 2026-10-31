import Mathlib

/-!
# A2 的维数引理：$\\dim U+\\dim I>\\dim W\\Longrightarrow U\\cap I\\ne0$

这是命题 2（以及"秩足够大时每个 $U$ 都坏"）背后的线性代数事实。
用秩-零化度型的子空间公式 `Submodule.finrank_sup_add_finrank_inf_eq`。
-/

variable {K W : Type*} [Field K] [AddCommGroup W] [Module K W] [FiniteDimensional K W]

/-- 若两个子空间的维数之和超过环境维数，则交非零。 -/
theorem inf_ne_bot_of_finrank_add (U I : Submodule K W) [FiniteDimensional K ↥U] [FiniteDimensional K ↥I]
    (h : Module.finrank K W < Module.finrank K U + Module.finrank K I) :
    U ⊓ I ≠ ⊥ := by
  intro hbot
  have hsum := Submodule.finrank_sup_add_finrank_inf_eq U I
  rw [hbot] at hsum
  have hbot0 : Module.finrank K (⊥ : Submodule K W) = 0 := by simp
  rw [hbot0] at hsum
  have hle : Module.finrank K (U ⊔ I) ≤ Module.finrank K W := Submodule.finrank_le _
  omega
