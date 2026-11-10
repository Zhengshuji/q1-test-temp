/-
Q1Paper/G3Coeff.lean

The coefficient encoding of the polynomial left inverse (G3c, Lemma 6 (iv) ⟺ (v)).

The pencil `Q(λ) = λX − G` is encoded as the matrix `pencil Xm Gm` over `K[X]`, and a
polynomial matrix `S(λ) = Σ_{j≤d} S_j λ^j` as `spoly S`.  The coefficient system (R0) is

  `-S_0 G = 1`,   `S_{j-1} X − S_j G = 0`,   `S_d X = 0`,

and the content of Lemma 6 is that `spoly S * pencil Xm Gm = 1` is equivalent to it.
-/

import Q1Paper.G3LeftInverse

open Matrix Polynomial
open scoped BigOperators

namespace Q1Paper

variable {K : Type*} [Field K] {q ω : ℕ}

/-- The pencil `λX − G` as a matrix over `K[X]`. -/
noncomputable def pencil (Xm Gm : Matrix (Fin q) (Fin ω) K) : Matrix (Fin q) (Fin ω) K[X] :=
  (Polynomial.X : K[X]) • (Xm.map (C : K →+* K[X])) - (Gm.map (C : K →+* K[X]))

/-- The polynomial matrix `Σ_{j≤d} S_j λ^j`. -/
noncomputable def spoly {d : ℕ} (S : Fin (d + 1) → Matrix (Fin ω) (Fin q) K) :
    Matrix (Fin ω) (Fin q) K[X] :=
  ∑ j : Fin (d + 1), (Polynomial.X ^ (j : ℕ) : K[X]) • ((S j).map (C : K →+* K[X]))

/-- Entrywise form of the pencil. -/
theorem pencil_apply (Xm Gm : Matrix (Fin q) (Fin ω) K) (i : Fin q) (j : Fin ω) :
    pencil Xm Gm i j = C (Xm i j) * Polynomial.X - C (Gm i j) := by
  simp [pencil, Matrix.smul_apply, Matrix.sub_apply, Matrix.map_apply, smul_eq_mul]

/-- Product expansion: multiplying the coefficient polynomial matrix by the pencil
gives one power more on the `X` part. -/
theorem spoly_mul_pencil {d : ℕ} (S : Fin (d + 1) → Matrix (Fin ω) (Fin q) K)
    (Xm Gm : Matrix (Fin q) (Fin ω) K) :
    spoly S * pencil Xm Gm
      = (∑ j : Fin (d + 1),
            (Polynomial.X ^ ((j : ℕ) + 1) : K[X]) • ((S j * Xm).map (C : K →+* K[X])))
        - (∑ j : Fin (d + 1),
            (Polynomial.X ^ (j : ℕ) : K[X]) • ((S j * Gm).map (C : K →+* K[X]))) := by
  simp only [spoly, pencil, Matrix.sum_mul, Matrix.mul_sub, Finset.sum_sub_distrib]
  congr 1
  · refine Finset.sum_congr rfl ?_
    intro j _
    rw [smul_mul, Matrix.mul_smul, smul_smul, ← pow_succ, ← Matrix.map_mul]
  · refine Finset.sum_congr rfl ?_
    intro j _
    rw [smul_mul, ← Matrix.map_mul]

end Q1Paper
