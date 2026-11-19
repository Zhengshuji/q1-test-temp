module

public import Mathlib

/-!
# $A'$-闭包 $V=\langle S\rangle_{A'}$

修正闭式 $q_{\min}=\min(d+1-p,\ \dim V)+1$ 里**唯一的结构量**：

$$V:=\big\langle S\big\rangle_{A'}=\sum_{n\ge0}(A')^n S\quad(\text{含 } S \text{ 的最小 } A'\text{-不变子空间})$$

本文件给出三条性质：包含 $S$、$A'$-不变、极小。
-/

open Module

namespace QProof

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- **$A'$-闭包**：$\sum_{n\ge0}(A')^n S$ 的张成。 -/
public def closure (f : V →ₗ[K] V) (S : Submodule K V) : Submodule K V :=
  Submodule.span K (⋃ n : ℕ, (S.map (f ^ n) : Set V))

/-- 闭包含 $S$。 -/
public theorem le_closure (f : V →ₗ[K] V) (S : Submodule K V) : S ≤ closure f S := by
  intro x hx
  apply Submodule.subset_span
  refine Set.mem_iUnion.mpr ⟨0, ?_⟩
  simpa using hx

/-- 闭包是 $A'$-不变的。 -/
public theorem closure_invariant (f : V →ₗ[K] V) (S : Submodule K V) :
    ∀ x ∈ closure f S, f x ∈ closure f S := by
  have hgen : ∀ x ∈ ⋃ n : ℕ, (S.map (f ^ n) : Set V), f x ∈ closure f S := by
    intro x hx
    obtain ⟨n, hn⟩ := Set.mem_iUnion.mp hx
    obtain ⟨s, hs, rfl⟩ := hn
    apply Submodule.subset_span
    refine Set.mem_iUnion.mpr ⟨n + 1, ?_⟩
    refine ⟨s, hs, ?_⟩
    rw [pow_succ']
    rfl
  have hmap : Submodule.map f (closure f S) ≤ closure f S := by
    rw [closure, Submodule.map_span]
    exact Submodule.span_le.mpr (by rintro y ⟨x, hx, rfl⟩; exact hgen x hx)
  intro x hx
  exact hmap ⟨x, hx, rfl⟩

/-- 闭包极小：任何含 $S$ 的 $A'$-不变子空间都包含闭包。 -/
public theorem closure_le_of_invariant (f : V →ₗ[K] V) (S : Submodule K V)
    (W : Submodule K V) (hSW : S ≤ W) (hW : ∀ x ∈ W, f x ∈ W) :
    closure f S ≤ W := by
  have hchain : ∀ n : ℕ, S.map (f ^ n) ≤ W := by
    intro n
    induction n with
    | zero =>
      have h : S.map (1 : V →ₗ[K] V) = S := by
        ext x
        constructor
        · rintro ⟨y, hy, rfl⟩
          simpa using hy
        · intro hx
          exact ⟨x, hx, by simp⟩
      show S.map (f ^ 0) ≤ W
      rw [pow_zero, h]
      exact hSW
    | succ k ih =>
      intro y hy
      obtain ⟨s, hs, rfl⟩ := hy
      have h1 : (f ^ (k + 1)) s = f ((f ^ k) s) := by
        rw [pow_succ']
        rfl
      rw [h1]
      exact hW _ (ih ⟨s, hs, rfl⟩)
  rw [closure]
  exact Submodule.span_le.mpr (by
    rintro y hy
    obtain ⟨n, hn⟩ := Set.mem_iUnion.mp hy
    exact hchain n hn)

end QProof
