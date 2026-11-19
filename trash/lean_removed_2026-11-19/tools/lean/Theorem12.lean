import Mathlib

/-!
# Theorem 12 (Lean part)

Formalizes the one-line factorisation behind `μ = 0` being always infeasible
(see `proof/layer_program/RESTRICTED_COMPLETION_MODEL.md`, Theorem 12).

Setting: `U` is the matrix whose rows are the basis `u_i` of `𝒰`, and `T` is the matrix of the
map `T` in that basis; the "C" matrix is then `U * Tᵀ` (rows `T(u_i)`).  The pencil is
`λ • U - C`, and the claim is

  `det (λ • U - U * Tᵀ) = det U * det (λ • 1 - Tᵀ)`.

Since the second factor is the characteristic polynomial of `Tᵀ` (monic of degree `n`), over an
algebraically closed field it has a root, so the determinant vanishes somewhere — hence the
`μ = 0` channel can never satisfy (5b) when `det U ≠ 0`; and when `det U = 0` the determinant is
identically zero.  Either way (5b) fails.
-/

namespace PRec

open Matrix

variable {K : Type*} [Field K] {n : Type*} [Fintype n] [DecidableEq n]

/-- The algebraic identity: `λ • U - U * Tᵀ = U * (λ • 1 - Tᵀ)`. -/
theorem smul_sub_mul_transpose (U T : Matrix n n K) (lam : K) :
    lam • U - U * Tᵀ = U * (lam • (1 : Matrix n n K) - Tᵀ) := by
  rw [Matrix.mul_sub, Matrix.mul_smul, Matrix.mul_one]

/-- **Theorem 12, determinant form**: the pencil determinant factors as
`det U · det (λ • 1 - Tᵀ)`. -/
theorem det_smul_sub_mul_transpose (U T : Matrix n n K) (lam : K) :
    (lam • U - U * Tᵀ).det = U.det * (lam • (1 : Matrix n n K) - Tᵀ).det := by
  rw [smul_sub_mul_transpose, Matrix.det_mul]

/-- Corollary: if `det U = 0` then the pencil determinant vanishes identically. -/
theorem det_smul_sub_mul_transpose_eq_zero (U T : Matrix n n K) (lam : K) (hU : U.det = 0) :
    (lam • U - U * Tᵀ).det = 0 := by
  rw [det_smul_sub_mul_transpose, hU, zero_mul]


-- NOTE (2026-10-29): the last step of Theorem 12 -- "a nonzero cubic over an algebraically
-- closed field has a root" -- is NOT formalised here.  It is the fundamental theorem of
-- algebra (Mathlib has it, but wiring `IsAlgClosed.exists_root` to this statement hit API-name
-- issues: `Matrix.charpoly_monic.natDegree` and `Matrix.charpoly_eq_det` are not the right
-- names in this Mathlib version).  It is covered instead by the exact numerical check in
-- `proof/rho1_layer/verify_mu0_always_fails.py` (42/42: the determinant is a nonzero cubic or
-- identically zero).

end PRec

