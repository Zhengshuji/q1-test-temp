import Mathlib

/-!
# (α) 桥：矩阵的**行空间** ↔ 子空间语言

项目里 $(5a)/(5b)$ 用的是"堆叠矩阵的秩"（$\operatorname{rank}[\mathcal L;CA;C]$ 这类），
而全部 Lean 结果都写在**子空间 + `finrank`** 语言里。两者之间缺一座桥；本文件把它补上：

* `rowSpace A`：矩阵的行空间（行向量张成的子空间）；
* `rank_eq_finrank_rowSpace`：$\operatorname{rank}A=\dim(\text{rowSpace}A)$（用 Mathlib 的 `rank_eq_finrank_span_row`）；
* `rowSpace_fromRows`：**行堆叠的行空间 = 两个行空间之并**——这是桥的核心；
* `rank_le_rank_fromRows`：行堆叠不降秩，即 B.9 的矩阵级前提
  $r_1=\operatorname{rank}[CA;C]\le h=\operatorname{rank}[\mathcal L;CA;C]$。
-/

noncomputable section

variable {K : Type*} [Field K] {m n m' : Type*} [Fintype n] [Finite m] [Finite m']

/-- 矩阵的行空间：行向量张成的子空间。 -/
def rowSpace (A : Matrix m n K) : Submodule K (n → K) :=
  Submodule.span K (Set.range A.row)

/-- $\operatorname{rank}A=\dim(\text{rowSpace}A)$。 -/
theorem rank_eq_finrank_rowSpace (A : Matrix m n K) :
    A.rank = Module.finrank K ↥(rowSpace A) :=
  Matrix.rank_eq_finrank_span_row A

omit [Fintype n] [Finite m] [Finite m'] in
/-- **桥的核心**：行堆叠的行空间 = 两个行空间之并。 -/
theorem rowSpace_fromRows (A : Matrix m n K) (B : Matrix m' n K) :
    rowSpace (Matrix.fromRows A B) = rowSpace A ⊔ rowSpace B := by
  unfold rowSpace
  rw [← Submodule.span_union]
  congr 1
  ext x
  constructor
  · rintro ⟨s, rfl⟩
    cases s with
    | inl i => exact Or.inl ⟨i, rfl⟩
    | inr j => exact Or.inr ⟨j, rfl⟩
  · rintro (⟨i, rfl⟩ | ⟨j, rfl⟩)
    · exact ⟨Sum.inl i, rfl⟩
    · exact ⟨Sum.inr j, rfl⟩

/-- **B.9 的矩阵级前提**：行堆叠不降秩（$r_1\le h$）。 -/
theorem rank_le_rank_fromRows (A : Matrix m n K) (B : Matrix m' n K) :
    B.rank ≤ (Matrix.fromRows A B).rank := by
  rw [rank_eq_finrank_rowSpace, rank_eq_finrank_rowSpace, rowSpace_fromRows]
  exact Submodule.finrank_mono le_sup_right

/-- 三重重叠：$\operatorname{rank}[A;B;C]\ge\operatorname{rank}C$（$[\mathcal L;CA;C]$ 的用法）。 -/
theorem rank_le_rank_fromRows₂ (A : Matrix m n K) (B : Matrix m' n K) (C' : Matrix m'' n K)
    [Finite m''] :
    C'.rank ≤ (Matrix.fromRows (Matrix.fromRows A B) C').rank := by
  rw [rank_eq_finrank_rowSpace, rank_eq_finrank_rowSpace]
  have h : rowSpace C' ≤ rowSpace (Matrix.fromRows (Matrix.fromRows A B) C') := by
    rw [rowSpace_fromRows]
    exact le_sup_right
  exact Submodule.finrank_mono h
