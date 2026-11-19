module

public import Mathlib
public import MyProof.RankDrop

/-!
# 特征值 ⟹ 降秩（T2 的 (iii)+(iv) 组装）

[proof/S](../../proof/S_维数下界定理_2026-10-21.md) §5.1d 的完整抽象形式：

若 `f` 保持非零子空间 `A`，且底域**代数闭**，则存在 `μ` 使 `(μ • 1 - f)` 在 `A` 上的像
维数**严格小于** `dim A`。

取 `f = Λ_{\mathcal A}`、`A` = 铅笔行空间，即得「存在 λ₀ 使铅笔降秩 ⟹ (b) 必败」。
-/

namespace QProof

variable {K V : Type*} [Field K] [IsAlgClosed K]
  [AddCommGroup V] [Module K V] [FiniteDimensional K V]

/-- **特征值 ⟹ 降秩**（T2 的 (iii)+(iv)）。 -/
public theorem exists_smul_sub_finrank_lt
    (f : V →ₗ[K] V) (A : Submodule K V)
    (hA : ∀ x ∈ A, f x ∈ A) (hne : A ≠ ⊥) :
    ∃ μ : K,
      Module.finrank K (LinearMap.range ((μ • (1 : V →ₗ[K] V) - f).comp A.subtype))
        < Module.finrank K A := by
  classical
  -- f 在 A 上的限制
  set T : A →ₗ[K] A := (f.comp A.subtype).codRestrict A (fun x => hA x x.2) with hT
  haveI : Nontrivial A := Submodule.nontrivial_iff_ne_bot.mpr hne
  -- 代数闭 ⟹ 有特征值
  obtain ⟨μ, hμ⟩ := Module.End.exists_eigenvalue T
  rw [Module.End.hasEigenvalue_iff] at hμ
  haveI : Nontrivial (Module.End.eigenspace T μ) := Submodule.nontrivial_iff_ne_bot.mpr hμ
  obtain ⟨x, hx0⟩ := exists_ne (0 : Module.End.eigenspace T μ)
  have hx0' : (x : A) ≠ 0 := by
    intro h
    exact hx0 (Subtype.ext h)
  have hxne : (((x : A) : V)) ≠ 0 := by
    intro h
    exact hx0' (Subtype.ext h)
  -- f x = μ • x（x 在 eigenspace 里，定义即 ker (T - μ•1)）
  have h1 : T (x : A) = μ • (x : A) := by
    have h := (x : Module.End.eigenspace T μ).2
    simpa only [Module.End.mem_eigenspace_iff] using h
  -- 转移到 V 上
  have heigen : f (((x : A) : V)) = μ • (((x : A) : V)) := by
    have h2 : ((T (x : A) : A) : V) = f (((x : A) : V)) := rfl
    have h3 : ((μ • (x : A) : A) : V) = μ • (((x : A) : V)) := rfl
    rw [← h2, h1, h3]
  refine ⟨μ, ?_⟩
  apply finrank_range_comp_lt (f := μ • (1 : V →ₗ[K] V) - f) (A := A)
  · intro y hy
    simp
    exact A.sub_mem (A.smul_mem μ hy) (hA y hy)
  · exact ⟨(((x : A) : V)), (x : A).2, hxne, by simp [heigen]⟩

end QProof
