import Mathlib
import MyProof.Prelude

/-!
# D.1 的证明核心（Lean 化，2026-11-01）

纸面（`proof/p_is_polynomial/theorem.md`）：$P(A,B,S)\ge\dim S+\dim\frac{AS+S+B}{S+B}$。

证明的关键一步是**包含关系**：若 $S\le W$（$S\subseteq\mathcal V$）且 $AW\le W+B$（可行性），则

$$AS+(S+B)\ \le\ W+(S+B).$$

于是两边维数单调，而右边 $\dim\frac{W+S+B}{S+B}=\dim\frac{W}{S}$（因 $S\le W$）。
本文件只机器化这一步；$P$ 的 $\min$ 定义与其接口（"对所有可行 $W$ 取下确界"）仍是纸面，
见 [workspace/questions_for_expert_2026-11-01.md](../../../workspace/questions_for_expert_2026-11-01.md) §4。
-/

variable {K E : Type*} [Field K] [AddCommGroup E] [Module K E] [FiniteDimensional K E]

/-- **D.1 的包含关系**：$S\le W$、$AW\le W\sqcup B$ ⟹ $AS\sqcup(S\sqcup B)\le W\sqcup(S\sqcup B)$。 -/
theorem d1_core (A : E →ₗ[K] E) (S B W : Submodule K E) (hS : S ≤ W)
    (hA : Submodule.map A W ≤ W ⊔ B) :
    Submodule.map A S ⊔ (S ⊔ B) ≤ W ⊔ (S ⊔ B) := by
  refine sup_le ?_ ?_
  · calc Submodule.map A S ≤ Submodule.map A W := Submodule.map_mono hS
      _ ≤ W ⊔ B := hA
      _ ≤ W ⊔ (S ⊔ B) := sup_le le_sup_left (le_sup_right.trans le_sup_right)
  · exact le_sup_right

/-- **D.1 的维数形式**：$\dim(AS\sqcup(S\sqcup B))\le\dim(W\sqcup(S\sqcup B))$。 -/
theorem d1_dim (A : E →ₗ[K] E) (S B W : Submodule K E) (hS : S ≤ W)
    (hA : Submodule.map A W ≤ W ⊔ B) :
    Module.finrank K ↥(Submodule.map A S ⊔ (S ⊔ B))
      ≤ Module.finrank K ↥(W ⊔ (S ⊔ B)) :=
  Submodule.finrank_mono (d1_core A S B W hS hA)

/-- **D.1 的逐 $W$ 下界**：若 $S\le W$ 且 $AW\le W\sqcup B$，则
$$\dim S+\dim(AS\sqcup S\sqcup B)\le\dim W+\dim(S\sqcup B),$$
即 $\dim W\ge\dim S+\dim\frac{AS+S+B}{S+B}$。 -/
theorem d1_lower_bound (A : E →ₗ[K] E) (S B W : Submodule K E) (hS : S ≤ W)
    (hA : Submodule.map A W ≤ W ⊔ B) :
    Module.finrank K ↥S + Module.finrank K ↥(Submodule.map A S ⊔ (S ⊔ B))
      ≤ Module.finrank K ↥W + Module.finrank K ↥(S ⊔ B) := by
  have h1 : Module.finrank K ↥(Submodule.map A S ⊔ (S ⊔ B))
      ≤ Module.finrank K ↥(W ⊔ (S ⊔ B)) := d1_dim A S B W hS hA
  have h2 : Module.finrank K ↥(W ⊔ (S ⊔ B)) + Module.finrank K ↥(W ⊓ (S ⊔ B))
      = Module.finrank K ↥W + Module.finrank K ↥(S ⊔ B) :=
    Submodule.finrank_sup_add_finrank_inf_eq W (S ⊔ B)
  have h3 : Module.finrank K ↥S ≤ Module.finrank K ↥(W ⊓ (S ⊔ B)) :=
    Submodule.finrank_mono (le_inf hS le_sup_left)
  omega

/-- 可行子空间：$S\le W$ 且 $AW\le W\sqcup B$。 -/
def Feasible (A : E →ₗ[K] E) (S B : Submodule K E) (W : Submodule K E) : Prop :=
  S ≤ W ∧ Submodule.map A W ≤ W ⊔ B

/-- $P(A,B,S)$：可行子空间的最小维数（可行集为空时 $=0$，故用到它时要假设非空）。 -/
noncomputable def P (A : E →ₗ[K] E) (S B : Submodule K E) : ℕ :=
  sInf {n : ℕ | ∃ W : Submodule K E, Feasible A S B W ∧ Module.finrank K ↥W = n}

/-- **D.1**：若可行集非空，则 $\dim S+\dim(AS\sqcup S\sqcup B)\le P+\dim(S\sqcup B)$，
即 $P\ge\dim S+\dim\frac{AS+S+B}{S+B}$。 -/
theorem d1_P_lower_bound (A : E →ₗ[K] E) (S B : Submodule K E)
    (hne : ∃ W : Submodule K E, Feasible A S B W) :
    Module.finrank K ↥S + Module.finrank K ↥(Submodule.map A S ⊔ (S ⊔ B))
      ≤ P A S B + Module.finrank K ↥(S ⊔ B) := by
  have h1 : (Module.finrank K ↥S + Module.finrank K ↥(Submodule.map A S ⊔ (S ⊔ B))
      - Module.finrank K ↥(S ⊔ B)) ≤ P A S B := by
    refine le_csInf ?_ ?_
    · obtain ⟨W, hW⟩ := hne
      exact ⟨_, W, hW, rfl⟩
    · rintro n ⟨W, hW, rfl⟩
      have hb := d1_lower_bound A S B W hW.1 hW.2
      omega
  omega
