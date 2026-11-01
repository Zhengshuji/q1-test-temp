import Mathlib

/-!
# B.1：商铅笔等价（Lean 化，2026-11-01）

纸面（`docs/02` B.1、`proof/pencil_equivalence/`）：

$$(5b)\iff\operatorname{rank}Q_{\mathcal V}(\lambda)=\rho\quad\forall\lambda,
\qquad Q_{\mathcal V}(\lambda)=\lambda\pi(\mathcal L)-\pi(\mathcal LA).$$

子空间语言（$V=\operatorname{row}\mathcal L$、$J=\operatorname{row}[C;CA]$、$\pi=\pi_J$、$\rho=\dim\pi_J(V)$）：

- 行的像 $\{\lambda\ell-\ell A:\ell\in V\}$ 张成 $(\lambda I-A)V$（记 $W_\lambda$），所以
  "堆叠矩阵 $[\lambda L-LA;CA;C]$ 的秩" $=\dim(W_\lambda\sqcup J)$，
  "$[L;CA;C]$ 的秩" $=\dim(V\sqcup J)$；
- 商铅笔的行是 $\pi(\lambda\ell-\ell A)$，其张成是 $\pi(W_\lambda)$，秩 $=\dim\pi(W_\lambda)$，而 $\rho=\dim\pi(V)$。

于是 B.1 的全部内容是这条**加性恒等式**（对任意 $W$）：
$$\dim(W\sqcup J)=\dim J+\dim\pi_J(W).$$
1. `pencil_rank_eq`：逐 $\lambda$ 的等价；
2. `pencil_rank_forall`：$\forall\lambda$ 的版本（即 B.1 本句）。

"$\operatorname{rank}$ 矩阵 $=\dim$ 行空间"由 `AlphaBridge.alpha_matrix_rank_row` 提供，本文件不重复。
本文件自包含（逐文件编译、无 `.olean`）。
-/

variable {K E : Type*} [Field K] [AddCommGroup E] [Module K E] [FiniteDimensional K E]

/-- 局部引理：$\dim(T\sqcap B)+\dim(T/B)=\dim T$（自包含复制）。 -/
lemma pe_finrank_inter_add (T B : Submodule K E) :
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

/-- **加性恒等式**（B.1 的全部内容）：$\dim(W\sqcup J)=\dim J+\dim\pi_J(W)$。 -/
theorem finrank_sup_eq_add_quotient (W J : Submodule K E) :
    Module.finrank K ↥(W ⊔ J)
      = Module.finrank K ↥J
        + Module.finrank K ↥(Submodule.map (Submodule.mkQ J) W) := by
  have h1 := pe_finrank_inter_add W J
  have h2 := Submodule.finrank_sup_add_finrank_inf_eq W J
  omega

/-- **B.1（逐 $\lambda$）**：$(5b)$ 在 $\lambda$ 处 $\iff$ 商铅笔在 $\lambda$ 处的秩 $=\rho$。
（左边 $\dim(W_\lambda\sqcup J)=\dim(V\sqcup J)$ 是 $(5b)$；右边 $\dim\pi(W_\lambda)=\dim\pi(V)=\rho$ 是商铅笔的秩。） -/
theorem pencil_rank_eq (A : E →ₗ[K] E) (V J : Submodule K E) (lam : K) :
    Module.finrank K ↥(Submodule.map (lam • 1 - A) V ⊔ J) = Module.finrank K ↥(V ⊔ J)
      ↔ Module.finrank K ↥(Submodule.map (Submodule.mkQ J) (Submodule.map (lam • 1 - A) V))
        = Module.finrank K ↥(Submodule.map (Submodule.mkQ J) V) := by
  have hW := finrank_sup_eq_add_quotient (Submodule.map (lam • 1 - A) V) J
  have hV := finrank_sup_eq_add_quotient V J
  omega

/-- **B.1（$\forall\lambda$）**：这就是纸面那句
$(5b)\iff\operatorname{rank}Q_{\mathcal V}(\lambda)=\rho\ \forall\lambda$。 -/
theorem pencil_rank_forall (A : E →ₗ[K] E) (V J : Submodule K E) :
    (∀ lam : K, Module.finrank K ↥(Submodule.map (lam • 1 - A) V ⊔ J)
        = Module.finrank K ↥(V ⊔ J))
      ↔ ∀ lam : K,
          Module.finrank K ↥(Submodule.map (Submodule.mkQ J) (Submodule.map (lam • 1 - A) V))
            = Module.finrank K ↥(Submodule.map (Submodule.mkQ J) V) := by
  simp only [pencil_rank_eq]
