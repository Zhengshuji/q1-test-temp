import Mathlib

/-!
# A.3：下界 $q_{\min}\ge\max(r+\varepsilon,\ \rho+\max(c_0,1))$ —— 维数部分（Lean 化，2026-11-01）

纸面（`docs/02` A.3）：$q\ge r$；$L_0$ 非解时 $q\ge r+1$；再由 A.1（$q=\rho+c$）与 A.2（$c\ge1$）得
$q\ge\rho+1$。

本文件机器化其中**不依赖 $c_0$ 定义**的部分：

1. `a3_rows`：$V_0\le V\Rightarrow\dim V_0\le\dim V$（即 $q\ge r$）；
2. `a3_epsilon`：$V_0\le V$ 且 $V_0\ne V$ ⟹ $\dim V_0+1\le\dim V$（即 $q\ge r+1$，当 $q=r$ 时 $L$ 与 $L_0$ 行空间相同）；
3. `a3_rho`：$(5b)$ 成立、$AV\le V\sqcup J$、$V\ne0$ ⟹ $\rho+1=\dim\pi_J(V)+1\le\dim V=q$（用 A.1 + A.2）；
4. `a3_lower_bound`：1 与 3 的合取。

**未覆盖**：$\max(c_0,1)$ 里的 $c_0$（需要 $S$ 的 $A$-侧最小维数，属 A.4/$P$ 的语言）；
$\varepsilon$ 的"$L_0$ 非解"前提（本文件用空间严格包含 $V_0\ne V$ 表述）。

自包含（逐文件编译、无 `.olean`）；维数引理与其它文件重复，属刻意（根治办法见 `proof/lean_coverage.md`）。
-/

variable {K E : Type*} [Field K] [AddCommGroup E] [Module K E] [FiniteDimensional K E]

/-- 局部引理：$\dim(T\sqcap B)+\dim(T/B)=\dim T$（自包含复制）。 -/
lemma a3_finrank_inter_add (T B : Submodule K E) :
    Module.finrank K ↥(T ⊓ B) + Module.finrank K ↥(Submodule.map (Submodule.mkQ B) T)
      = Module.finrank K ↥T := by
  have h := LinearMap.finrank_range_add_finrank_ker (Submodule.mkQ B ∘ₗ T.subtype)
  have hr : LinearMap.range (Submodule.mkQ B ∘ₗ T.subtype) = Submodule.map (Submodule.mkQ B) T := by
    ext x
    constructor
    · rintro ⟨y, rfl⟩
      exact ⟨(y : E), y.2, rfl⟩
    · rintro ⟨y, hy, rfl⟩
      exact ⟨⟨y, hy⟩, rfl⟩
  have hk : LinearMap.ker (Submodule.mkQ B ∘ₗ T.subtype) = Submodule.comap T.subtype B := by
    rw [LinearMap.ker_comp, Submodule.ker_mkQ]
  have hf : Module.finrank K ↥(Submodule.comap T.subtype B) = Module.finrank K ↥(T ⊓ B) := by
    have e : ↥(Submodule.comap (Submodule.subtype T) B) ≃ₗ[K] ↥(T ⊓ B) :=
      { toFun := fun x => ⟨(x.1 : E), ⟨x.1.2, x.2⟩⟩
        invFun := fun y => ⟨⟨(y : E), y.2.1⟩, y.2.2⟩
        map_add' := by intro x y; ext; rfl
        map_smul' := by intro a x; ext; rfl
        left_inv := by intro x; ext; rfl
        right_inv := by intro y; ext; rfl }
    exact LinearEquiv.finrank_eq e
  rw [hr, hk, hf] at h
  omega

/-- **$q\ge r$**：$V_0\le V\Rightarrow\dim V_0\le\dim V$。 -/
theorem a3_rows (V₀ V : Submodule K E) (h : V₀ ≤ V) :
    Module.finrank K ↥V₀ ≤ Module.finrank K ↥V :=
  Submodule.finrank_mono h

/-- **$q\ge r+1$**：$V_0\le V$ 且 $V_0\ne V$ ⟹ $\dim V_0+1\le\dim V$。
（$q=r$ 时行空间相同，故"$L_0$ 非解"蕴含空间严格包含。） -/
theorem a3_epsilon (V₀ V : Submodule K E) (h : V₀ ≤ V) (hne : V₀ ≠ V) :
    Module.finrank K ↥V₀ + 1 ≤ Module.finrank K ↥V := by
  have hlt : V₀ < V := lt_of_le_of_ne h hne
  have := Submodule.finrank_lt_finrank_of_lt hlt
  omega

/-- **$q\ge\rho+1$**：若 $c=\dim(V\cap J)\ge1$（即 $V\cap J\ne\bot$），则 $\dim\pi_J(V)+1\le\dim V$。
（$q=\rho+c$（A.1）；$c\ge1$ 由 `Eigen.c_pos_of_five_b` 从 $(5b)$ 得到，本定理把它当**假设**。） -/
theorem a3_rho (V J : Submodule K E) (hne : V ⊓ J ≠ ⊥) :
    Module.finrank K ↥(Submodule.map (Submodule.mkQ J) V) + 1 ≤ Module.finrank K ↥V := by
  have hcpos : 0 < Module.finrank K ↥(V ⊓ J) := by
    rcases Nat.eq_zero_or_pos (Module.finrank K ↥(V ⊓ J)) with h0 | h0
    · exact absurd (Submodule.finrank_eq_zero.mp h0) hne
    · exact h0
  have hrn := a3_finrank_inter_add V J
  omega

/-- **A.3（维数部分）**：$q\ge r$ 且 $q\ge\rho+1$（在 $c\ge1$ 的前提下）。 -/
theorem a3_lower_bound (V₀ V J : Submodule K E) (hV0 : V₀ ≤ V) (hne : V ⊓ J ≠ ⊥) :
    Module.finrank K ↥V₀ ≤ Module.finrank K ↥V
      ∧ Module.finrank K ↥(Submodule.map (Submodule.mkQ J) V) + 1 ≤ Module.finrank K ↥V :=
  ⟨a3_rows V₀ V hV0, a3_rho V J hne⟩
