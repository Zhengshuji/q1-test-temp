import Mathlib

/-!
# Constant rank of a linear pencil

Interface for the spectral condition of the paper.  With `H` the compressed row
block and `A` the system matrix, the pencil is `z • H - H * A` (`H_A = H * A`
because `H_A = L A N = (L N) A = H A`).

Two equivalent ways of saying that its rank does not depend on `z`:

* `HasConstantRank A H`  : `∃ r, ∀ z, rank (z • H - H * A) = r`;
* `RankIndependentOfScalar A H` : `∀ z w, rank (z • H - H * A) = rank (w • H - H * A)`.

The second form avoids introducing the constant, and is the one to use in proofs.
The paper's condition fixes the value, `rank (z • H - H * A) = rank H`; that is
`SpectralCondition` below, and it implies constant rank with `r = rank H`.

Note the quantifier order in any minor-based reformulation: `∀ z, ∃ I J, det ≠ 0`
is what rank `ω` means; `∃ I J, ∀ z, det ≠ 0` is strictly stronger.
-/

namespace Q1Subspace

open Module

variable {K : Type*} [Field K]
  {m n : Type*} [Fintype m] [Fintype n]

/-- The rank of a matrix, as the dimension of the range of its column map. -/
noncomputable def matrixRank (M : Matrix m n K) : ℕ :=
  finrank K ↥(LinearMap.range (Matrix.mulVecLin M))

/-- The rank of the pencil `z • H - H * A` is independent of `z`. -/
def HasConstantRank (A : Matrix n n K) (H : Matrix m n K) : Prop :=
  ∃ r : ℕ, ∀ z : K, matrixRank (z • H - H * A) = r

/-- Pointwise form: any two values of the pencil have the same rank. -/
def RankIndependentOfScalar (A : Matrix n n K) (H : Matrix m n K) : Prop :=
  ∀ z w : K, matrixRank (z • H - H * A) = matrixRank (w • H - H * A)

/-- The spectral condition of the paper: the rank is constantly `rank H`. -/
def SpectralCondition (A : Matrix n n K) (H : Matrix m n K) : Prop :=
  ∀ z : K, matrixRank (z • H - H * A) = matrixRank H

/-- The two forms of constant rank are equivalent. -/
theorem hasConstantRank_iff_rankIndependent (A : Matrix n n K) (H : Matrix m n K) :
    HasConstantRank A H ↔ RankIndependentOfScalar A H := by
  constructor
  · rintro ⟨r, hr⟩ z w
    rw [hr z, hr w]
  · intro h
    exact ⟨matrixRank ((0 : K) • H - H * A), fun z => h z 0⟩

/-- The paper's condition is the special case `r = rank H`. -/
theorem spectralCondition_hasConstantRank (A : Matrix n n K) (H : Matrix m n K)
    (h : SpectralCondition A H) : HasConstantRank A H :=
  ⟨matrixRank H, h⟩

/-- At `z = 0` the pencil is `-H * A`, so the spectral condition gives
`rank (H * A) = rank H`.  This is the step that turns the algebraic inclusion
`row H_A ⊆ row H` into the equality `row H_A = row H`. -/
theorem spectralCondition_zero (A : Matrix n n K) (H : Matrix m n K)
    (h : SpectralCondition A H) : matrixRank ((0 : K) • H - H * A) = matrixRank H :=
  h 0

/-- Negated zero of the pencil: `z • H = H * A` for the special value `z = 0`
reads `H * A = 0`. -/
theorem spectralCondition_zero_eq_zero (A : Matrix n n K) (H : Matrix m n K) :
    ((0 : K) • H - H * A) = -H * A := by
  simp

end Q1Subspace
