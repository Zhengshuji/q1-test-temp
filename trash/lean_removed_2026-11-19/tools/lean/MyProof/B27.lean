import Mathlib

/-!
# B.27 的 Lean 内核：情形 B 的矛盾

Class I（$p=r=1$）的 $q_{\\min}=n-1$ 证明里，**情形 B**（$cA\\in\\mathcal V$）的论证是：
$(5a)$ ⟹ 行空间 $\\mathcal V$ 对"右乘 $A$"封闭 ⟹ 由 $c\\in\\mathcal V$ 归纳得 $cA^k\\in\\mathcal V$ 对一切 $k$
⟹ 由 $(c,A)$ 可观测（Krylov 行张满对偶）得 $\\mathcal V=\\top$ ⟹ $n=\\dim\\mathcal V=q+1$，与 $q\\le n-2$ 矛盾。

本文件机器验证这条链的**两个代数内核**：
1. `B27.eq_top_of_krylov` —— 含 $c$ 且对右乘 $A$ 封闭的子空间，必包含整个 Krylov 张成；
2. `B27.no_caseB` —— 由 $\\dim\\mathcal V=q+1$、$\\mathcal V=\\top$、$q+2\\le n$ 得矛盾。

差在哪里：行空间/对偶的实例化（$\\mathcal V=\\mathcal Z^\\perp=\\operatorname{row}[\\mathcal L;c]$）、
"$(5a)\\Rightarrow\\mathcal V$ 右乘 $A$ 封闭"这一步，以及 $(c,A)$ 可观测与 Krylov 张满的等价，
仍是纸面（由 B.26 的 2954/2954 与 B.27 的 2454/2454 精确验证覆盖）。
-/

open LinearMap

namespace B27

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- **Krylov 包含**：若 $c\\in S$ 且 $S$ 对"右乘 $A$"封闭，则每个 $cA^k$ 都在 $S$ 里，
从而 $\\operatorname{span}\\{cA^k\\}\\le S$。 -/
theorem krylov_le {A : V →ₗ[K] V} {c : V →ₗ[K] K} {S : Submodule K (V →ₗ[K] K)}
    (hc : c ∈ S) (hA : ∀ y ∈ S, y.comp A ∈ S) :
    Submodule.span K (Set.range (fun k : ℕ => c.comp (A ^ k))) ≤ S := by
  rw [Submodule.span_le]
  rintro _ ⟨k, rfl⟩
  induction k with
  | zero =>
      show c.comp (A ^ 0) ∈ S
      have h0 : c.comp (A ^ 0) = c := by
        ext v
        simp
      rw [h0]
      exact hc
  | succ k ih =>
      show c.comp (A ^ (k + 1)) ∈ S
      have h1 : c.comp (A ^ (k + 1)) = (c.comp (A ^ k)).comp A := by
        ext v
        simp [pow_succ, Module.End.mul_apply, LinearMap.comp_apply]
      rw [h1]
      exact hA _ ih

/-- **情形 B 的核心**：若 Krylov 张成是整个对偶（可观测性），则 $S=\\top$。 -/
theorem eq_top_of_krylov {A : V →ₗ[K] V} {c : V →ₗ[K] K} {S : Submodule K (V →ₗ[K] K)}
    (hc : c ∈ S) (hA : ∀ y ∈ S, y.comp A ∈ S)
    (hobs : Submodule.span K (Set.range (fun k : ℕ => c.comp (A ^ k))) = ⊤) :
    S = ⊤ := by
  have h := krylov_le hc hA
  rw [hobs] at h
  exact top_le_iff.mp h

/-- **情形 B 与维数矛盾**：$\dim\mathcal V=q+1$、$q+2\le n$、$\dim\mathcal V=n$ 不能同时成立。 -/
theorem no_caseB {n q d : ℕ} (hdim : d = q + 1) (htop : d = n) (hq : q + 2 ≤ n) : False := by
  omega

end B27
