import Mathlib

/-!
# 压缩恒等式：矩阵形式

论文用矩阵语言写

  `rank [J; M] = rank J + rank (M N_J)`，$N_J$ 是 $\ker J$ 的基矩阵，

本文件给出 Lean 形式：

* `sumElimEquiv`：$(m\to K)\times(q\to K)\simeq(m\oplus q\to K)$，即 `Sum.elim`；
* `mrank`：矩阵的秩 = 列映射的像的维数；
* `mrank_fromRows`：**压缩恒等式**的矩阵形式，条件 `J * N = 0` 与
  `range (mulVecLin N) = ker (mulVecLin J)`。

抽象形式见 `finrank_range_prod`。
-/

namespace Q1Subspace

open Module

variable {K E F G : Type*}
  [Field K]
  [AddCommGroup E] [Module K E]
  [AddCommGroup F] [Module K F]
  [AddCommGroup G] [Module K G]

/-- The restriction of `g` to `ker f`. -/
def restrictToKer (f : E →ₗ[K] F) (g : E →ₗ[K] G) : (LinearMap.ker f) →ₗ[K] G :=
  g.comp (LinearMap.ker f).subtype

/-- Its range is the image of `ker f` under `g`. -/
theorem range_restrictToKer (f : E →ₗ[K] F) (g : E →ₗ[K] G) :
    LinearMap.range (restrictToKer f g) = Submodule.map g (LinearMap.ker f) := by
  ext y
  constructor
  · rintro ⟨x, rfl⟩
    exact ⟨(x : E), x.2, rfl⟩
  · rintro ⟨x, hx, rfl⟩
    exact ⟨⟨x, hx⟩, rfl⟩

/-- The kernel of the restriction is the intersection of the two kernels. -/
def kerRestrictEquiv (f : E →ₗ[K] F) (g : E →ₗ[K] G) :
    ↥(LinearMap.ker (restrictToKer f g)) ≃ₗ[K]
      ↥(LinearMap.ker f ⊓ LinearMap.ker g) where
  toFun x :=
    ⟨(x : E),
      ⟨(x : ↥(LinearMap.ker f)).2, by
        have hx : restrictToKer f g x = 0 := x.2
        simpa [restrictToKer] using hx⟩⟩
  invFun y :=
    ⟨⟨(y : E), y.2.1⟩, by
      have hy : g (y : E) = 0 := y.2.2
      simpa [restrictToKer] using hy⟩
  map_add' a b := by ext; rfl
  map_smul' c a := by ext; rfl
  left_inv x := by ext; rfl
  right_inv y := by ext; rfl

/-- **The compression identity**, abstract form. -/
theorem finrank_range_prod [FiniteDimensional K E]
    (f : E →ₗ[K] F) (g : E →ₗ[K] G) :
    finrank K ↥(LinearMap.range (f.prod g)) =
      finrank K ↥(LinearMap.range f) +
        finrank K ↥(Submodule.map g (LinearMap.ker f)) := by
  have hker : LinearMap.ker (f.prod g) = LinearMap.ker f ⊓ LinearMap.ker g := by
    ext x
    simp [LinearMap.mem_ker, LinearMap.prod_apply, Submodule.mem_inf]
  have h1 : finrank K E =
      finrank K ↥(LinearMap.range (f.prod g)) +
        finrank K ↥(LinearMap.ker f ⊓ LinearMap.ker g) := by
    rw [← hker]
    exact (LinearMap.finrank_range_add_finrank_ker (f := f.prod g)).symm
  have h2 : finrank K E =
      finrank K ↥(LinearMap.range f) + finrank K ↥(LinearMap.ker f) :=
    (LinearMap.finrank_range_add_finrank_ker (f := f)).symm
  have h3 : finrank K ↥(LinearMap.ker f) =
      finrank K ↥(Submodule.map g (LinearMap.ker f)) +
        finrank K ↥(LinearMap.ker f ⊓ LinearMap.ker g) := by
    rw [← range_restrictToKer f g, ← (kerRestrictEquiv f g).finrank_eq]
    exact (LinearMap.finrank_range_add_finrank_ker (f := restrictToKer f g)).symm
  omega

/-! ## Matrix form -/

variable {m n q k : Type*} [Fintype m] [Fintype n] [Fintype q] [Fintype k]
  [DecidableEq m] [DecidableEq q]

/-- `(m → K) × (q → K) ≃ (m ⊕ q → K)`, by `Sum.elim`. -/
def sumElimEquiv : ((m → K) × (q → K)) ≃ₗ[K] (m ⊕ q → K) where
  toFun p := Sum.elim p.1 p.2
  invFun v := (fun i => v (Sum.inl i), fun j => v (Sum.inr j))
  map_add' a b := by funext s; cases s <;> rfl
  map_smul' c a := by funext s; cases s <;> rfl
  left_inv p := by obtain ⟨a, b⟩ := p; rfl
  right_inv v := by funext s; cases s <;> rfl

/-- The rank of a matrix, as the dimension of the range of its column map. -/
noncomputable def mrank (M : Matrix m n K) : ℕ :=
  finrank K ↥(LinearMap.range (Matrix.mulVecLin M))

/-- **The compression identity**, matrix form. -/
theorem mrank_fromRows (J : Matrix m n K) (Q : Matrix q n K) (N : Matrix n k K)
    (hker : LinearMap.range (Matrix.mulVecLin N) = LinearMap.ker (Matrix.mulVecLin J)) :
    mrank (Matrix.fromRows J Q) = mrank J + mrank (Q * N) := by
  have hprod : finrank K ↥(LinearMap.range ((Matrix.mulVecLin J).prod (Matrix.mulVecLin Q)))
      = mrank (Matrix.fromRows J Q) := by
    unfold mrank
    rw [← LinearEquiv.finrank_map_eq (sumElimEquiv (K := K) (m := m) (q := q))]
    congr 1
    ext x
    constructor
    · rintro ⟨y, hy, rfl⟩
      obtain ⟨z, rfl⟩ := hy
      exact ⟨z, by
        simp [sumElimEquiv, LinearMap.prod_apply, Matrix.mulVecLin_apply,
          Matrix.fromRows_mulVec]⟩
    · rintro ⟨z, rfl⟩
      exact ⟨(Matrix.mulVec J z, Matrix.mulVec Q z), ⟨z, rfl⟩, by
        simp [sumElimEquiv, LinearMap.prod_apply, Matrix.mulVecLin_apply,
          Matrix.fromRows_mulVec]⟩
  rw [← hprod, finrank_range_prod]
  unfold mrank
  congr 1
  rw [hker, ← LinearMap.range_comp, ← Matrix.mulVecLin_mul]

end Q1Subspace
