import Mathlib
import MyProof.Prelude

/-!
# C.1：$S=\mathcal J$ 闭包族 —— 唯一可行解是全空间（Lean 化，2026-11-01）

纸面（`docs/02` C.1）：若 $\operatorname{row}(L_0)=\mathcal J$ 且 $\langle\mathcal J\rangle_A=\mathbb C^n$，
则唯一可行解是 $\mathbb C^n$，故 $q_{\min}=n$。

子空间语言（$V=\operatorname{row}\mathcal L$、$J=\operatorname{row}[C;CA]$）：

- $\operatorname{row}(L_0)=J$ 且 $L_0\subseteq\mathcal L$ ⟹ $J\le V$；
- $(5a)$ 即 $AV\le V\sqcup J$，配合 $J\le V$ 得 $AV\le V$（$V$ 是 $A$-不变的）；
- $\langle J\rangle_A=\mathbb C^n$ 即 $J$ 的 $A$-不变闭包为 $\top$。

于是 $V$ 是"含 $J$ 的 $A$-不变子空间"，故包含闭包 $=\top$，即 $V=\top$，$q=n$。

本文件把"$A$-不变闭包"定义成**所有含 $J$ 的 $A$-不变子空间的交**（不需要迭代/极限）。
-/

variable {K E : Type*} [Field K] [AddCommGroup E] [Module K E] [FiniteDimensional K E]

/-- $J$ 的 $A$-不变闭包：包含 $J$ 的最小 $A$-不变子空间（所有此类子空间的交）。 -/
noncomputable def aClosure (A : E →ₗ[K] E) (J : Submodule K E) : Submodule K E :=
  ⨅ (V : {W : Submodule K E // J ≤ W ∧ Submodule.map A W ≤ W}), (V.1)

/-- 闭包含 $J$。 -/
lemma le_aClosure (A : E →ₗ[K] E) (J : Submodule K E) : J ≤ aClosure A J :=
  le_iInf fun V => V.2.1

/-- 闭包是最小的：任何含 $J$ 的 $A$-不变子空间都包含它。 -/
lemma aClosure_le (A : E →ₗ[K] E) (J : Submodule K E) {V : Submodule K E}
    (h1 : J ≤ V) (h2 : Submodule.map A V ≤ V) : aClosure A J ≤ V :=
  iInf_le _ (⟨V, h1, h2⟩ : {W : Submodule K E // J ≤ W ∧ Submodule.map A W ≤ W})

/-- **C.1**：$J\le V$、$(5a)$（$AV\le V\sqcup J$）、闭包 $=\top$ ⟹ $V=\top$。
即"唯一可行解是 $\mathbb C^n$"。 -/
theorem c1_of_closure_top (A : E →ₗ[K] E) (J V : Submodule K E)
    (hJV : J ≤ V) (hA : Submodule.map A V ≤ V ⊔ J) (hgen : aClosure A J = ⊤) :
    V = ⊤ := by
  have hVJ : V ⊔ J = V := by
    rw [sup_comm]
    exact sup_eq_right.mpr hJV
  have hinv : Submodule.map A V ≤ V := by
    rwa [hVJ] at hA
  have hle : aClosure A J ≤ V := aClosure_le A J hJV hinv
  rw [hgen] at hle
  exact top_le_iff.mp hle

/-- **C.1（维数形式）**：$q=n$。 -/
theorem c1_finrank (A : E →ₗ[K] E) (J V : Submodule K E)
    (hJV : J ≤ V) (hA : Submodule.map A V ≤ V ⊔ J) (hgen : aClosure A J = ⊤) :
    Module.finrank K ↥V = Module.finrank K E := by
  rw [c1_of_closure_top A J V hJV hA hgen]
  simp
