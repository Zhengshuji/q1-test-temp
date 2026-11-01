import Mathlib

/-!
# 命题 D0（$d=0$ 边界）—— Lean 化（2026-11-01）

纸面（`proof/quotient_equivalence/README.md` §4）：$d=0$（即 $q=w$、$Z=0$、$S=0$）时

- $(A)$ 自动成立；
- $(S)\iff\operatorname{rank}\big[(\lambda I-A)V\big]=\dim V\ \ \forall\lambda$
  $\iff V\cap\ker(\lambda I-A)=0\ \ \forall\lambda$。

本文件机器化的是"$\iff$"的**核心**：

```text
finrank (T.map V) + finrank (V ⊓ ker T) = finrank V          （秩-零化度）
finrank (T.map V) = finrank V  ↔  V ⊓ ker T = ⊥
```

取 $T=\lambda I-A$ 即得 $(S)$ 在 $d=0$ 时的逐 $\lambda$ 判据。
"$\forall\lambda$" 与"$A$ 在 $V$ 里没有特征向量"的等价属纸面（需要特征值理论，见 README §4）。
-/

variable {K E : Type*} [Field K] [AddCommGroup E] [Module K E] [FiniteDimensional K E]

/-- 限制的秩-零化度：$\dim T(V)+\dim(V\cap\ker T)=\dim V$。 -/
theorem d0_rank_nullity (T : E →ₗ[K] E) (V : Submodule K E) :
    Module.finrank K ↥(Submodule.map T V) + Module.finrank K ↥(V ⊓ LinearMap.ker T)
      = Module.finrank K ↥V := by
  have h := LinearMap.finrank_range_add_finrank_ker (T.comp V.subtype)
  have hr : LinearMap.range (T.comp V.subtype) = Submodule.map T V := by
    ext x
    constructor
    · rintro ⟨y, rfl⟩
      exact ⟨(y : E), y.2, rfl⟩
    · rintro ⟨y, hy, rfl⟩
      exact ⟨⟨y, hy⟩, rfl⟩
  have hk : LinearMap.ker (T.comp V.subtype) = Submodule.comap V.subtype (LinearMap.ker T) := by
    rw [LinearMap.ker_comp]
  have hf : Module.finrank K ↥(Submodule.comap V.subtype (LinearMap.ker T))
      = Module.finrank K ↥(V ⊓ LinearMap.ker T) := by
    have e : ↥(Submodule.comap V.subtype (LinearMap.ker T)) ≃ₗ[K] ↥(V ⊓ LinearMap.ker T) :=
      { toFun := fun x => ⟨(x.1 : E), ⟨x.1.2, x.2⟩⟩
        invFun := fun y => ⟨⟨(y : E), y.2.1⟩, y.2.2⟩
        map_add' := by intro a b; ext; rfl
        map_smul' := by intro a x; ext; rfl
        left_inv := by intro x; ext; rfl
        right_inv := by intro y; ext; rfl }
    exact LinearEquiv.finrank_eq e
  rw [hr, hk, hf] at h
  omega

/-- **D0 核心**：$\dim T(V)=\dim V\iff V\cap\ker T=\bot$。取 $T=\lambda I-A$ 即 $d=0$ 时的 $(S)$ 判据。 -/
theorem d0_rank_iff (T : E →ₗ[K] E) (V : Submodule K E) :
    Module.finrank K ↥(Submodule.map T V) = Module.finrank K ↥V
      ↔ V ⊓ LinearMap.ker T = ⊥ := by
  have h := d0_rank_nullity T V
  constructor
  · intro hfin
    have h0 : Module.finrank K ↥(V ⊓ LinearMap.ker T) = 0 := by omega
    exact Submodule.finrank_eq_zero.mp h0
  · intro hbot
    rw [hbot] at h
    simp at h
    omega

/-- **D0（陈述级）**：$(S)$ 在 $d=0$ 时是"$\forall\lambda$：$\dim T_\lambda(V)=\dim V$"，等价于
"$\forall\lambda$：$V\cap\ker T_\lambda=\bot$"。取 $T_\lambda=\lambda I-A$ 即题面。 -/
theorem d0_forall (A : E →ₗ[K] E) (V : Submodule K E) :
    (∀ lam : K, Module.finrank K ↥(Submodule.map (lam • 1 - A) V) = Module.finrank K ↥V)
      ↔ (∀ lam : K, V ⊓ LinearMap.ker (lam • 1 - A) = ⊥) := by
  constructor
  · intro h lam
    exact (d0_rank_iff (lam • 1 - A) V).mp (h lam)
  · intro h lam
    exact (d0_rank_iff (lam • 1 - A) V).mpr (h lam)
