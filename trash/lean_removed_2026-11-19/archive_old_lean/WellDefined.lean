module

public import Mathlib

/-!
# 良定义性引理（T2 的 (i) 的抽象核心）

[proof/S](../../proof/S_维数下界定理_2026-10-21.md) §5.1d (i)：

若 $M x = M y$（$x,y$ 都在 $V_{\mathcal A}$ 里）且 $T(\ker M)\subseteq S$、$\mathcal A\cap S=0$，
则 $T x=T y$。

这正是"$\Lambda_{\mathcal A}$ 在 $\mathcal A$ 上单值"的那一步：这里
$M:\ell\mapsto\ell N$、$T:\ell\mapsto\ell AN$、$\mathcal A$ 与 $S=\operatorname{row}(R_0)$。
取 $\ell_1,\ell_2\in V_{\mathcal A}$ 使 $\ell_1N=\ell_2N$，则 $\ell_1AN=\ell_2AN$。
-/

namespace QProof

variable {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W]

/-- **良定义性引理**：`M x = M y`、`T` 在 `ker M` 上的像落在 `S`、`A ⊓ S = ⊥`
、且 `T x, T y ∈ A`，则 `T x = T y`。 -/
public theorem apply_eq_of_map_eq_of_disjoint
    (M T : V →ₗ[K] W) (A S : Submodule K W)
    (hdisj : A ⊓ S = ⊥)
    (hker : ∀ x : V, M x = 0 → T x ∈ S)
    {x y : V} (hxA : T x ∈ A) (hyA : T y ∈ A) (hxy : M x = M y) :
    T x = T y := by
  -- T x - T y = T (x - y) ∈ A
  have hA : T x - T y ∈ A := A.sub_mem hxA hyA
  -- M (x - y) = 0 ⟹ T (x - y) ∈ S
  have hM : M (x - y) = 0 := by
    rw [map_sub, hxy, sub_self]
  have hS : T x - T y ∈ S := by
    have := hker (x - y) hM
    simpa [map_sub] using this
  -- 于是 T x - T y ∈ A ⊓ S = ⊥
  have hbot : T x - T y ∈ (⊥ : Submodule K W) := by
    rw [← hdisj]
    exact ⟨hA, hS⟩
  exact sub_eq_zero.mp (by simpa using hbot)

end QProof
