import Mathlib
import MyProof.Prelude

/-!
# $E=W\oplus J$ 的投影与压缩（B.2 / B.5 共用的工具，2026-11-01）

B.2（顶层可观测性）与 B.5（循环向量判据）都缺同一块东西：把 $E$ 按 $W\oplus J$ 拆开，
并用"沿 $J$ 的压缩"$T_W$ 重写 $\psi\circ A$。本文件给出：

1. `projW` / `projJ`：沿 $J$（resp. 沿 $W$）的投影，满足 $x=\pi_Wx+\pi_Jx$；
2. `compression`：$T_W=(A\text{ 沿 }J\text{ 的压缩})=W\to W$；
3. **桥梁**：若 $\psi\in J^{\perp}$，则 $\psi x=\psi(\pi_Wx)$ 且 $\psi(Ax)=\psi(T_Wx)$。

这三条正是 B.5 的"$\psi(j_0A)=0$ 且 $\psi|_W$ 是 $T_W$ 的左特征向量"与
B.2 的"$Q_{\mathcal V}(\lambda)$ 只用 $D_W,T_W$ 表达"所需要的全部。
-/

variable {K E : Type*} [Field K] [AddCommGroup E] [Module K E] [FiniteDimensional K E]

/-- 沿 $J$ 到 $W$ 的投影（$E=W\oplus J$）。 -/
noncomputable def projW (W J : Submodule K E) (h : IsCompl W J) : E →ₗ[K] W :=
  (LinearMap.fst K W J).comp (Submodule.prodEquivOfIsCompl (p := W) (q := J) h).symm.toLinearMap

/-- 沿 $W$ 到 $J$ 的投影。 -/
noncomputable def projJ (W J : Submodule K E) (h : IsCompl W J) : E →ₗ[K] J :=
  (LinearMap.snd K W J).comp (Submodule.prodEquivOfIsCompl (p := W) (q := J) h).symm.toLinearMap

/-- **分解**：$x=\pi_Wx+\pi_Jx$。 -/
theorem projW_add_projJ (W J : Submodule K E) (h : IsCompl W J) (x : E) :
    (projW W J h x : E) + (projJ W J h x : E) = x := by
  have h1 := (Submodule.prodEquivOfIsCompl (p := W) (q := J) h).apply_symm_apply x
  rw [Submodule.coe_prodEquivOfIsCompl'] at h1
  simpa [projW, projJ] using h1

/-- **桥梁 1**：$\psi\in J^{\perp}$ 时 $\psi$ 只看 $W$ 分量。 -/
theorem dualAnnihilator_apply_eq_projW (W J : Submodule K E) (h : IsCompl W J)
    (ψ : Module.Dual K E) (hψ : ψ ∈ Submodule.dualAnnihilator J) (x : E) :
    ψ x = ψ (projW W J h x : E) := by
  have hdec := projW_add_projJ W J h x
  have hJ : ψ (projJ W J h x : E) = 0 :=
    (Submodule.mem_dualAnnihilator ψ).mp hψ _ (projJ W J h x).2
  calc ψ x = ψ ((projW W J h x : E) + (projJ W J h x : E)) := by rw [hdec]
    _ = ψ (projW W J h x : E) + ψ (projJ W J h x : E) := by rw [map_add]
    _ = ψ (projW W J h x : E) := by rw [hJ, add_zero]

/-- $A$ 沿 $J$ 到 $W$ 的**压缩** $T_W$。 -/
noncomputable def compression (A : E →ₗ[K] E) (W J : Submodule K E) (h : IsCompl W J) :
    W →ₗ[K] W :=
  (projW W J h).comp (A.comp W.subtype)

/-- 压缩与 $A$ 只差一个 $J$ 的元素。 -/
theorem compression_sub_mem (A : E →ₗ[K] E) (W J : Submodule K E) (h : IsCompl W J)
    (x : W) : A (x : E) - (compression A W J h x : E) ∈ J := by
  have h2 := projW_add_projJ W J h (A (x : E))
  have h1 : A (x : E) = (compression A W J h x : E) + (projJ W J h (A (x : E)) : E) := by
    calc A (x : E) = (projW W J h (A (x : E)) : E) + (projJ W J h (A (x : E)) : E) := h2.symm
      _ = (compression A W J h x : E) + (projJ W J h (A (x : E)) : E) := by simp [compression]
  rw [h1, add_sub_cancel_left]
  exact (projJ W J h (A (x : E))).2

/-- **桥梁 2**：$\psi\in J^{\perp}$ 时 $\psi(Ax)=\psi(T_Wx)$（$x\in W$）。 -/
theorem dualAnnihilator_compression (A : E →ₗ[K] E) (W J : Submodule K E) (h : IsCompl W J)
    (ψ : Module.Dual K E) (hψ : ψ ∈ Submodule.dualAnnihilator J) (x : W) :
    ψ (A (x : E)) = ψ (compression A W J h x : E) := by
  have hmem := compression_sub_mem A W J h x
  have h0 : ψ (A (x : E) - (compression A W J h x : E)) = 0 :=
    (Submodule.mem_dualAnnihilator ψ).mp hψ _ hmem
  rw [map_sub, sub_eq_zero] at h0
  exact h0

/-- x ∈ W 时投影不动。 -/
theorem projW_of_mem_W (W J : Submodule K E) (h : IsCompl W J) {x : E} (hx : x ∈ W) :
    (projW W J h x : E) = x := by
  have h1 : (Submodule.prodEquivOfIsCompl (p := W) (q := J) h).symm x = (⟨x, hx⟩, 0) :=
    Submodule.prodEquivOfIsCompl_symm_apply_left (p := W) (q := J) h ⟨x, hx⟩
  have h2 : (projW W J h x : E)
      = (((Submodule.prodEquivOfIsCompl (p := W) (q := J) h).symm x).1 : E) := rfl
  rw [h2, h1]

/-- x ∈ J 时投影为零。 -/
theorem projW_of_mem_J (W J : Submodule K E) (h : IsCompl W J) {x : E} (hx : x ∈ J) :
    (projW W J h x : E) = 0 := by
  have h1 : (Submodule.prodEquivOfIsCompl (p := W) (q := J) h).symm x = (0, ⟨x, hx⟩) :=
    Submodule.prodEquivOfIsCompl_symm_apply_right (p := W) (q := J) h ⟨x, hx⟩
  have h2 : (projW W J h x : E)
      = (((Submodule.prodEquivOfIsCompl (p := W) (q := J) h).symm x).1 : E) := rfl
  rw [h2, h1]
  rfl
