/-
# Lemma A 的 Lean 内核：避免性引理（B.15 的关键一步）

背景：设 $V, K'$ 是同一个向量空间 $X$ 的子空间且 $V \cap K' = 0$；若线性映射
$\varphi : V \to K'$ 满射，则对每个非零子空间 $Z \le K'$ 存在"见证" $x \in V$，使
$\varphi x \in Z$ 而 $x \notin Z$（即在 $X$ 中的像落在 $Z$ 里，但本身不在 $Z$ 里）。

这正是 B.13e（单-λ 覆盖证书）在 $(\lambda_0 I - A)|_V : V \to K$ 为同构时的核心推理：
取 $z \in Z\setminus0$，其原像 $x$ 落在 $V$ 里，若 $x$ 也在 $Z$ 里则 $x \in V\cap K' = 0$，
与 $z \ne 0$ 矛盾。

差异：本文件只证**抽象的这一条**；B.15 的"分块直和把证书拼起来"（即
$(\lambda_0 I - A)(V_1 \oplus V_2) = K_1 \oplus K_2$ 与秩按块相加）仍是纸面论证。
-/

import Mathlib

namespace LemmaA

variable {K X : Type*} [Field K] [AddCommGroup X] [Module K X]

/-- **避免性引理**：$V \cap K' = 0$、$Z \le K'$ 非零、$\varphi : V \to K'$ 满射时，
存在 $x \in V$ 使 $\varphi x \in Z$ 且 $x \notin Z$。 -/
theorem exists_witness_not_mem {V K' Z : Submodule K X}
    (hVK : Disjoint V K') (hZ : Z ≤ K') (hZ0 : Z ≠ ⊥)
    (φ : V →ₗ[K] K') (hφ : φ.range = ⊤) :
    ∃ x : V, ((x : X) ∉ Z) ∧ ((φ x : K') : X) ∈ Z := by
  -- 取非零的 z ∈ Z
  obtain ⟨z, hzZ, hz0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hZ0
  have hzK' : z ∈ K' := hZ hzZ
  -- 由满射性取原像 x
  have hsurj : Function.Surjective φ := LinearMap.range_eq_top.mp hφ
  obtain ⟨x, hx⟩ := hsurj ⟨z, hzK'⟩
  refine ⟨x, ?_, ?_⟩
  · -- 若 x ∈ Z，则 x ∈ V ∩ K' = 0，从而 z = 0，矛盾
    intro hxZ
    have hxK' : (x : X) ∈ K' := hZ hxZ
    have hxinf : (x : X) ∈ V ⊓ K' := ⟨x.2, hxK'⟩
    have hxbot : (x : X) ∈ (⊥ : Submodule K X) := by
      rwa [hVK.eq_bot] at hxinf
    have hx0 : x = 0 := by
      refine Subtype.ext ?_
      simpa using hxbot
    have hphi0 : φ x = 0 := by rw [hx0]; simp
    have hzK'_eq : (⟨z, hzK'⟩ : K') = 0 := hx.symm.trans hphi0
    have hzero : ((⟨z, hzK'⟩ : K') : X) = 0 := by
      simpa using congrArg (fun w : K' => (w : X)) hzK'_eq
    exact hz0 (by simpa using hzero)
  · rw [hx]
    exact hzZ

/-- 引理的加强形式（含 $x \ne 0$），便于与 B.13e 的表述逐字对应。 -/
theorem exists_witness_not_mem' {V K' Z : Submodule K X}
    (hVK : Disjoint V K') (hZ : Z ≤ K') (hZ0 : Z ≠ ⊥)
    (φ : V →ₗ[K] K') (hφ : φ.range = ⊤) :
    ∃ x : V, x ≠ 0 ∧ ((φ x : K') : X) ∈ Z ∧ ((x : X) ∉ Z) := by
  obtain ⟨x, hxZ, hxmem⟩ := exists_witness_not_mem hVK hZ hZ0 φ hφ
  refine ⟨x, ?_, hxmem, hxZ⟩
  intro hx0
  subst hx0
  exact hxZ (Submodule.zero_mem Z)

end LemmaA
