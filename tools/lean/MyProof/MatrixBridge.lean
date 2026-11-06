import Mathlib
import MyProof.RowSpace
import MyProof.RowSpaceLayer

/-!
# (β) 桥：矩阵乘法与行空间（`rowSpace (L * M)`）

`RowSpace.lean` 提供 (α) 桥：$\operatorname{rank}A=\dim(\operatorname{rowSpace}A)$、
行堆叠的行空间 $=$ 两个行空间之并。缺的一条是**矩阵乘法**：

$$\operatorname{rowSpace}(L\cdot M)=\big(x\mapsto x\cdot M\big)(\operatorname{rowSpace}L).$$

有了它，形如 $[\lambda\mathcal L-\mathcal LA;CA;C]$ 的行空间就能写成
$(\lambda I-A)V\sqcup J$（$V=\operatorname{rowSpace}\mathcal L$、$J=\operatorname{rowSpace}[CA;C]$），
于是所有"子空间 + `finrank`"形式的 Lean 内核可以直接用于**字面的矩阵命题**。

* `rowMulLin B` —— $x\mapsto x\cdot B$ 的线性映射；
* `rowMulLin_add`、`rowMulLin_sub` —— 与矩阵加/减相容；
* `rowSpace_mul` —— 上面的桥（核心）。
-/

noncomputable section

variable {K : Type*} [Field K] {m n k : Type*} [Fintype k] [Fintype n] [Finite m]

/-- 行向量右乘 $B$：$x\mapsto (j\mapsto\sum_i x_i B_{ij})$。 -/
def rowMulLin (B : Matrix k n K) : (k → K) →ₗ[K] (n → K) where
  toFun x := fun j => ∑ i, x i * B i j
  map_add' x y := by
    funext j
    simp only [Pi.add_apply, add_mul, Finset.sum_add_distrib]
  map_smul' c x := by
    funext j
    simp only [Pi.smul_apply, smul_eq_mul, Finset.mul_sum, RingHom.id_apply, mul_assoc]

omit [Fintype n] [Finite m] in
@[simp]
theorem rowMulLin_apply (B : Matrix k n K) (x : k → K) (j : n) :
    rowMulLin B x j = ∑ i, x i * B i j := rfl

omit [Fintype n] [Finite m] in
/-- $x\mapsto x\cdot(B-C)=x\cdot B-x\cdot C$。 -/
theorem rowMulLin_sub (B C : Matrix k n K) :
    rowMulLin (B - C) = rowMulLin B - rowMulLin C := by
  ext x j
  simp only [rowMulLin_apply, LinearMap.sub_apply, Pi.sub_apply, Matrix.sub_apply,
    mul_sub, Finset.sum_sub_distrib]

omit [Fintype n] [Finite m] in
/-- $x\mapsto x\cdot(B+C)=(x\cdot B)+(x\cdot C)$。 -/
theorem rowMulLin_add (B C : Matrix k n K) :
    rowMulLin (B + C) = rowMulLin B + rowMulLin C := by
  ext x j
  simp only [rowMulLin_apply, LinearMap.add_apply, Pi.add_apply, Matrix.add_apply,
    mul_add, Finset.sum_add_distrib]

omit [Fintype n] [Finite m] in
/-- **桥的核心**：$\operatorname{rowSpace}(L\cdot M)$ 是 $\operatorname{rowSpace}L$
在 $x\mapsto x\cdot M$ 下的像。 -/
theorem rowSpace_mul (L : Matrix m k K) (M : Matrix k n K) :
    rowSpace (L * M) = Submodule.map (rowMulLin M) (rowSpace L) := by
  have hrow : ∀ i, (L * M).row i = rowMulLin M (L.row i) := by
    intro i
    funext j
    simp only [rowMulLin_apply, Matrix.mul_apply, Matrix.row]
  apply le_antisymm
  · intro x hx
    rw [rowSpace] at hx
    refine Submodule.span_le.mpr ?_ hx
    rintro _ ⟨i, rfl⟩
    rw [hrow i]
    exact Submodule.mem_map_of_mem (Submodule.subset_span ⟨i, rfl⟩)
  · rw [rowSpace, Submodule.map_le_iff_le_comap, Submodule.span_le]
    rintro _ ⟨i, rfl⟩
    exact Submodule.subset_span ⟨i, hrow i⟩

/-- **B.9 的字面矩阵形式**：若 $\operatorname{rowSpace}\mathcal L$ 与
$\operatorname{rowSpace}[CA;C]$ 的交非零，则
$$\operatorname{rank}[\mathcal L;CA;C]<\operatorname{rank}\mathcal L+\operatorname{rank}[CA;C].$$
（正是"$h<q+r_1$"的矩阵说法；`L₀≠0` 时 $L_0\in$ 该交，故条件自动满足。） -/
theorem rank_fromRows_lt_of_inf_ne_bot (L : Matrix m n K) (CA C : Matrix k n K)
    (hne : rowSpace L ⊓ rowSpace (Matrix.fromRows CA C) ≠ ⊥) :
    (Matrix.fromRows L (Matrix.fromRows CA C)).rank
      < L.rank + (Matrix.fromRows CA C).rank := by
  rw [rank_eq_finrank_rowSpace, rank_eq_finrank_rowSpace, rank_eq_finrank_rowSpace,
    rowSpace_fromRows]
  exact RowLayer.finrank_sup_lt_of_inf_ne_bot hne

/-- **B.20 的字面矩阵形式**：若 $\operatorname{rank}[\mathcal L;CA;C]=\operatorname{rank}\mathcal L+\operatorname{rank}[CA;C]$
（等号），则 $\operatorname{rowSpace}\mathcal L\cap\operatorname{rowSpace}[CA;C]=\bot$。 -/
theorem inf_bot_of_rank_fromRows_eq (L : Matrix m n K) (CA C : Matrix k n K)
    (h : (Matrix.fromRows L (Matrix.fromRows CA C)).rank
          = L.rank + (Matrix.fromRows CA C).rank) :
    rowSpace L ⊓ rowSpace (Matrix.fromRows CA C) = ⊥ := by
  rw [rank_eq_finrank_rowSpace, rank_eq_finrank_rowSpace, rank_eq_finrank_rowSpace,
    rowSpace_fromRows] at h
  exact RowLayer.inf_bot_of_finrank_sup_eq h

/-! ### 5. 与数乘、单位矩阵的相容（铅笔升级用） -/

section ScalarOne

variable {K : Type*} [Field K] {n k : Type*} [Fintype k] [Fintype n] [DecidableEq n]

omit [Fintype n] [DecidableEq n] in
/-- 行向量右乘与数乘相容：$x\mapsto x\cdot(cB)=c\,(x\cdot B)$。 -/
theorem rowMulLin_smul (c : K) (B : Matrix k n K) :
    rowMulLin (c • B) = c • rowMulLin B := by
  apply LinearMap.ext
  intro x
  funext j
  simp only [rowMulLin_apply, LinearMap.smul_apply, Pi.smul_apply, Matrix.smul_apply,
    smul_eq_mul, Finset.mul_sum]
  exact Finset.sum_congr rfl (fun i _ => by ring)

/-- 行向量右乘单位矩阵是恒等。 -/
theorem rowMulLin_one : rowMulLin (1 : Matrix n n K) = LinearMap.id := by
  apply LinearMap.ext
  intro x
  funext j
  show (∑ i, x i * (1 : Matrix n n K) i j) = x j
  rw [Finset.sum_eq_single j]
  · rw [Matrix.one_apply_eq]
    exact mul_one (x j)
  · intro b _ hb
    rw [Matrix.one_apply_ne hb]
    exact mul_zero (x b)
  · intro hj
    exact absurd (Finset.mem_univ j) hj

end ScalarOne

end
