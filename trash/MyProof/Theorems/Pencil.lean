module

public import Mathlib.LinearAlgebra.Matrix.Defs
public import Mathlib.LinearAlgebra.Matrix.Rank

/-!
# T5' and T2 (pencil form)

For `F = Lam * H`:
* **T5'**  the pencil factors:  `(lam • 1 - Lam) * H = lam • H - Lam * H`
* **T2 (helper only)**  the two matrices in the factored form are equal, hence
  their ranks coincide.  This is **only the algebraic identity**; it is *not*
  the full T2 (which relates the original 4-block rank to the pencil rank),
  and it contains no upper-bound inequality.

The substantive upper bound `rank (lam • H - Lam * H) <= rank H` is in
`Theorems/UpperBound.lean`.  These are the algebraic hearts of the project's
condition (S): `(S) <=> rank (lam • H - F) = rank H for all lam`.
-/

namespace QProof

open Matrix

variable {K : Type*} [Field K]
variable {m n : Type*}

/-- **T5'** : `(lam • 1 - Lam) * H = lam • H - Lam * H`. -/
public theorem T5'_pencil [Fintype m] [DecidableEq m]
    (Lam : Matrix m m K) (H : Matrix m n K) (lam : K) :
    (lam • (1 : Matrix m m K) - Lam) * H = lam • H - Lam * H := by
  rw [Matrix.sub_mul, Matrix.smul_mul, Matrix.one_mul]

/-- **T2 helper (only the pencil factorization identity)** :
when `F = Lam * H`, the two matrices `lam • H - Lam * H` and
`(lam • 1 - Lam) * H` are equal, hence their ranks are equal.

This is **not** the full T2, and it is **not** the upper-bound inequality
`rank (lam • H - Lam * H) <= rank H`; that inequality is
`UpperBound.pencil_upper_bound`. -/
public theorem T2_pencil_rank [Fintype m] [DecidableEq m] [Fintype n]
    (Lam : Matrix m m K) (H : Matrix m n K) (lam : K) :
    (lam • H - Lam * H).rank = ((lam • (1 : Matrix m m K) - Lam) * H).rank := by
  rw [T5'_pencil]

end QProof
