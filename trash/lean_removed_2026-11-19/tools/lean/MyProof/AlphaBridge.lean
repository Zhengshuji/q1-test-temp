import Mathlib

/-!
# α 桥：矩阵/秩语言 ↔ 子空间/维数语言（2026-11-01）

论文写 $\operatorname{rank}[L;CA;C]$、$\operatorname{rank}[\lambda L-LA;CA;C]$；Lean 里用子空间 + `finrank`。
在 2026-11-01 之前，这个翻译是**约定**（写在 `STATEMENT_MAP.md` §0 里）；本文件把能做成定理的部分做成定理：

| 论文 | 定理 |
|---|---|
| $[T\mid Z]$ 的列空间 | `alpha_colspace`：$\operatorname{range}[T\mid Z]=\operatorname{range}T\sqcup Z$ |
| 行秩 = 列秩（转置不改变秩）| `alpha_rank_dual`：$\dim\operatorname{range}M^{\mathsf T}=\dim\operatorname{range}M$ |
| 行向量乘 $A$ 就是 $A^{\mathsf T}$ | `alpha_row_mul`：$A^{\mathsf T}\ell=\ell\circ A$ |
| $(5a)$ 的秩形式 | `alpha_five_a`：$\dim(AV+V+J)=\dim(V+J)\iff AV\le V+J$ |

**还没有建模的**：把"矩阵"当数据（`Matrix m n K` → 行空间）。上面四条只保证
"一旦你把 $V$、$J$ 认成行空间，秩的语言与维数的语言一致"；矩阵本身仍是参数化的子空间
（见 `tools/lean/STATEMENT_MAP.md` §0 与 `proof/lean_coverage.md` §3）。

本文件**自包含**（`check_lean.sh` 逐文件编译、不产生 `.olean`），所以 `alpha_colspace` /
`alpha_five_a` 与 `QuotientPencil.range_coprod_eq` / `RankBarrier.five_a_iff` 的证明**重复**——
这是刻意的（与项目其它自包含文件同一约定），不是遗漏。
-/

variable {K E F : Type*} [Field K]
  [AddCommGroup E] [Module K E] [FiniteDimensional K E]
  [AddCommGroup F] [Module K F] [FiniteDimensional K F]

/-- **列拼接**：铅笔 $[T\mid Z]$（`LinearMap.coprod T Z.subtype`）的列空间 $=\operatorname{range}T\sqcup Z$。
这是论文里"$\operatorname{rank}[L;CA;C]$ 是行/列空间维数"的列版本。 -/
theorem alpha_colspace (T : E →ₗ[K] F) (Z : Submodule K F) :
    LinearMap.range (LinearMap.coprod T Z.subtype) = LinearMap.range T ⊔ Z := by
  ext w
  constructor
  · rintro ⟨⟨v, z⟩, rfl⟩
    exact Submodule.add_mem_sup (LinearMap.mem_range.mpr ⟨v, rfl⟩) z.2
  · intro hw
    rw [Submodule.mem_sup] at hw
    obtain ⟨y, hy, z, hz, rfl⟩ := hw
    obtain ⟨v, rfl⟩ := hy
    exact ⟨⟨v, ⟨z, hz⟩⟩, by simp⟩

/-- **行秩 = 列秩**：$\dim\operatorname{range}M^{\mathsf T}=\dim\operatorname{range}M$。
有了它，论文里"堆叠矩阵的秩"可以等价地读成"行空间维数"或"列空间维数"。 -/
theorem alpha_rank_dual (M : E →ₗ[K] F) :
    Module.finrank K ↥(LinearMap.range M.dualMap) = Module.finrank K ↥(LinearMap.range M) :=
  LinearMap.finrank_range_dualMap_eq_finrank_range M

/-- **行向量乘 $A$ 就是转置作用**：$A^{\mathsf T}\ell=\ell\circ A$（定义展开）。 -/
theorem alpha_row_mul (A : E →ₗ[K] E) (l : Module.Dual K E) :
    A.dualMap l = l.comp A :=
  rfl

/-- **$(5a)$ 的秩形式**：$\dim(AV+V+J)=\dim(V+J)\iff AV\le V+J$。
左边就是"堆叠 $[LA;L;CA;C]$ 的秩"，右边是"$[L;CA;C]$ 的秩"。 -/
theorem alpha_five_a (A : E →ₗ[K] E) (V J : Submodule K E) :
    Module.finrank K ↥(Submodule.map A V ⊔ (V ⊔ J)) = Module.finrank K ↥(V ⊔ J)
      ↔ Submodule.map A V ≤ V ⊔ J := by
  constructor
  · intro h
    have hsup : Submodule.map A V ⊔ (V ⊔ J) = V ⊔ J :=
      (Submodule.eq_of_le_of_finrank_eq le_sup_right h.symm).symm
    calc Submodule.map A V ≤ Submodule.map A V ⊔ (V ⊔ J) := le_sup_left
      _ = V ⊔ J := hsup
  · intro h
    rw [sup_eq_right.mpr h]

/-! ## 真正把"矩阵当数据"接上

上面四条是"一旦 $V,J$ 被认成行空间"的语言桥。下面两条把**真正的矩阵**接进来：
$\operatorname{rank}A$（Mathlib 的 `Matrix.rank`）= 行空间维数 = 列空间维数。
这就是论文里 $\operatorname{rank}[\cdots]$ 可以直接搬进 Lean 的依据。 -/

variable {m n : Type*} [Fintype m] [Fintype n]

/-- **矩阵的秩 = 行空间维数**。 -/
theorem alpha_matrix_rank_row (A : Matrix m n K) :
    A.rank = Module.finrank K ↥(Submodule.span K (Set.range A.row)) :=
  Matrix.rank_eq_finrank_span_row A

/-- **矩阵的秩 = 列空间维数**（转置的行空间）。 -/
theorem alpha_matrix_rank_col (A : Matrix m n K) :
    A.rank = Module.finrank K ↥(Submodule.span K (Set.range A.col)) := by
  rw [← Matrix.rank_transpose A, Matrix.rank_eq_finrank_span_row (Matrix.transpose A)]
  rfl
