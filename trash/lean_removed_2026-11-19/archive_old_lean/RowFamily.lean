module

public import Mathlib
public import MyProof.EigenRankDrop

/-!
# T2 的行族形式（消掉矩阵翻译）

[proof/S](../../proof/S_维数下界定理_2026-10-21.md) §5.1d 的**行族**表述：

给定有限个"行" $v_i\in V$（矩阵的每一行），令 $\mathcal A=\operatorname{span}\{v_i\}$。
若 $f$ 保持 $\mathcal A$ 且 $\mathcal A\ne0$，则存在 $\mu$ 使
$\operatorname{span}\{(\mu\mathbf 1-f)v_i\}$ 的维数**严格小于** $\dim\mathcal A$。

这正是"存在 $\lambda_0$ 使 $\operatorname{rank}(\lambda_0 M-F)<\operatorname{rank}M$"的
无矩阵表述：行族 $\leftrightarrow$ 矩阵的行，span $\leftrightarrow$ 行空间，
维数 $\leftrightarrow$ 秩。
-/

namespace QProof

variable {K V ι : Type*} [Field K] [IsAlgClosed K]
  [AddCommGroup V] [Module K V] [FiniteDimensional K V]

/-- **T2 的行族形式**。 -/
public theorem exists_smul_sub_finrank_span_lt
    (v : ι → V) (f : V →ₗ[K] V)
    (hA : ∀ x ∈ Submodule.span K (Set.range v), f x ∈ Submodule.span K (Set.range v))
    (hne : Submodule.span K (Set.range v) ≠ ⊥) :
    ∃ μ : K,
      Module.finrank K
          (Submodule.span K (Set.range (fun i => (μ • (1 : V →ₗ[K] V) - f) (v i))))
        < Module.finrank K (Submodule.span K (Set.range v)) := by
  classical
  obtain ⟨μ, hμ⟩ :=
    exists_smul_sub_finrank_lt (f := f) (A := Submodule.span K (Set.range v)) hA hne
  refine ⟨μ, ?_⟩
  -- span((μ•1-f) '' range v) = map (μ•1-f) (span (range v))
  have hmap : Submodule.span K (Set.range (fun i => (μ • (1 : V →ₗ[K] V) - f) (v i)))
      = Submodule.map (μ • (1 : V →ₗ[K] V) - f) (Submodule.span K (Set.range v)) := by
    rw [Submodule.map_span]
    congr 1
    ext y
    constructor
    · rintro ⟨i, rfl⟩
      exact ⟨v i, ⟨i, rfl⟩, rfl⟩
    · rintro ⟨x, ⟨i, rfl⟩, rfl⟩
      exact ⟨i, rfl⟩
  have hrange : Submodule.map (μ • (1 : V →ₗ[K] V) - f) (Submodule.span K (Set.range v))
      = LinearMap.range ((μ • (1 : V →ₗ[K] V) - f).comp (Submodule.span K (Set.range v)).subtype) := by
    ext y
    constructor
    · rintro ⟨x, hx, rfl⟩
      exact ⟨⟨x, hx⟩, rfl⟩
    · rintro ⟨x, rfl⟩
      exact ⟨x.1, x.2, rfl⟩
  rw [hmap, hrange]
  exact hμ

end QProof
