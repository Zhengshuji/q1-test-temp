import Mathlib
import MyProof.Prelude
import MyProof.MatrixBridge
import MyProof.RankBarrier

/-!
# F.1 的字面矩阵形式（秩屏障）

$$\operatorname{rank}[\lambda_0 L-LA;CA;C]=\operatorname{rank}[L;CA;C]
\ \Longrightarrow\
\operatorname{rank}[L;CA;C]\le\operatorname{rank}[\lambda_0\cdot1-A;CA;C]$$

路线：`MatrixBridge` 的行空间桥把两端翻成子空间语言 → F.1 的陈述级内核 `rank_barrier_full`
→ 用 $\dim(W\sqcup J)=\dim J+\dim\pi_J(W)$ 换回矩阵秩。

辅助事实：$\operatorname{rowSpace}M=\operatorname{range}(x\mapsto x\cdot M)$（故 $\operatorname{rowSpace}1=\top$）。
-/

noncomputable section

open Module

namespace F1Matrix

variable {K : Type*} [Field K] {m n k : Type*} [Fintype n] [Fintype k] [Finite m] [DecidableEq n]

omit [Finite m] in
/-- 铅笔的矩阵恒等式：$L\cdot(\lambda\cdot1-A)=\lambda\cdot L-L\cdot A$。 -/
theorem mul_pencil (L : Matrix m n K) (A : Matrix n n K) (lam : K) :
    L * (lam • 1 - A) = lam • L - L * A := by
  rw [Matrix.mul_sub, Matrix.mul_smul, Matrix.mul_one]

/-- 单位矩阵的行空间是全空间。 -/
theorem rowSpace_one : rowSpace (1 : Matrix n n K) = ⊤ := by
  rw [rowSpace, eq_top_iff]
  intro y _
  have hy : y = ∑ i, y i • (1 : Matrix n n K).row i := by
    funext j
    simp only [Finset.sum_apply, Pi.smul_apply, Matrix.row, Matrix.one_apply, smul_eq_mul]
    rw [Finset.sum_eq_single j]
    · simp
    · intro b _ hb
      simp [hb]
    · intro hj
      exact absurd (Finset.mem_univ j) hj
  rw [hy]
  exact Submodule.sum_mem _ (fun i _ => Submodule.smul_mem _ _ (Submodule.subset_span ⟨i, rfl⟩))

/-- $\operatorname{rowSpace}M$ 就是 $x\mapsto x\cdot M$ 的像。 -/
theorem rowSpace_eq_range (M : Matrix n n K) :
    rowSpace M = LinearMap.range (rowMulLin M) := by
  have h : rowSpace (1 * M) = Submodule.map (rowMulLin M) (rowSpace (1 : Matrix n n K)) :=
    rowSpace_mul 1 M
  rw [Matrix.one_mul, rowSpace_one, Submodule.map_top] at h
  exact h

/-- $\dim(W\sqcup J)=\dim J+\dim\pi_J(W)$。 -/
theorem finrank_sup_eq_add_quotient {E : Type*} [AddCommGroup E] [Module K E]
    [FiniteDimensional K E] (W J : Submodule K E) :
    Module.finrank K ↥(W ⊔ J)
      = Module.finrank K ↥J + Module.finrank K ↥(Submodule.map (Submodule.mkQ J) W) := by
  have h1 : Module.finrank K ↥(W ⊓ J)
      + Module.finrank K ↥(Submodule.map (Submodule.mkQ J) W)
      = Module.finrank K ↥W := finrank_inter_add_finrank_map_mkQ W J
  have h2 := Submodule.finrank_sup_add_finrank_inf_eq W J
  omega

/-! ## TODO：F.1 的字面矩阵形式

rank [lambda_0 L - LA; CA; C] = rank [L; CA; C]
  ==> rank [L; CA; C] <= rank [lambda_0 * 1 - A; CA; C]

前置四条已在本文件（mul_pencil / rowSpace_one / rowSpace_eq_range / finrank_sup_eq_add_quotient），
主体还需把三段改写（e1、e2、hrowM）拼起来；F.1 的陈述级内核见 RankBarrier.rank_barrier_full。
-/

end F1Matrix

end
