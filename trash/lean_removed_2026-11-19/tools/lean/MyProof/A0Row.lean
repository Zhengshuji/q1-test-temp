import MyProof.RowSpace

/-!
# A.0 的**行空间形式**：$(5a)\iff\operatorname{row}(\mathcal LA)\subseteq\operatorname{row}[\mathcal L;CA;C]$

用 (α) 桥（`RowSpace.lean`）把 $(5a)$ 的"秩等式"翻译成**行空间包含**：
$$\operatorname{rank}[\mathcal LA;\mathcal L;CA;C]=\operatorname{rank}[\mathcal L;CA;C]
\iff \operatorname{row}(\mathcal LA)\le\operatorname{row}[\mathcal L;CA;C].$$

这是 $(5a)$ 的"定义域/参数化"性质里唯一需要 Lean 的那一步（本项目把 $(5a)$ 当工具，不作研究对象）。
-/

noncomputable section

variable {K : Type*} [Field K] {n m1 m2 m3 m4 : Type*} [Fintype n]
  [Finite m1] [Finite m2] [Finite m3] [Finite m4]

/-- **A.0（行空间形式）**：秩等式 $\iff$ 行空间包含。 -/
theorem five_a_row_iff (LA : Matrix m1 n K) (L' : Matrix m2 n K)
    (CA : Matrix m3 n K) (C' : Matrix m4 n K) :
    (Matrix.fromRows (Matrix.fromRows LA L') (Matrix.fromRows CA C')).rank
        = (Matrix.fromRows L' (Matrix.fromRows CA C')).rank
      ↔ rowSpace LA ≤ rowSpace (Matrix.fromRows L' (Matrix.fromRows CA C')) := by
  set Base : Matrix (Sum m2 (Sum m3 m4)) n K := Matrix.fromRows L' (Matrix.fromRows CA C')
    with hBase
  set Big : Matrix (Sum (Sum m1 m2) (Sum m3 m4)) n K :=
    Matrix.fromRows (Matrix.fromRows LA L') (Matrix.fromRows CA C') with hBig
  have hBigRow : rowSpace Big = rowSpace LA ⊔ rowSpace Base := by
    rw [hBig, hBase]
    simp only [rowSpace_fromRows]
    ac_rfl
  rw [rank_eq_finrank_rowSpace, rank_eq_finrank_rowSpace, hBigRow]
  constructor
  · intro h
    have hsup : rowSpace LA ⊔ rowSpace Base = rowSpace Base :=
      (Submodule.eq_of_le_of_finrank_eq le_sup_right h.symm).symm
    exact le_sup_left.trans (le_of_eq hsup)
  · intro h
    rw [sup_eq_right.mpr h]

/-- **推论（"自动 ⊇"的那一半）**：行空间包含 $\Rightarrow$ 秩等式（$(5a)$ 的常用检查方向）。 -/
theorem rank_eq_of_rowSpace_le (LA : Matrix m1 n K) (L' : Matrix m2 n K)
    (CA : Matrix m3 n K) (C' : Matrix m4 n K)
    (h : rowSpace LA ≤ rowSpace (Matrix.fromRows L' (Matrix.fromRows CA C'))) :
    (Matrix.fromRows (Matrix.fromRows LA L') (Matrix.fromRows CA C')).rank
      = (Matrix.fromRows L' (Matrix.fromRows CA C')).rank :=
  (five_a_row_iff LA L' CA C').mpr h
