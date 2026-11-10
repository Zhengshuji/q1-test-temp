/-
Q1Paper/G3Coeff.lean

The coefficient encoding of the polynomial left inverse (G3c, Lemma 6 (iv) ⟺ (v)).

The pencil `Q(λ) = λX − G` is encoded as the matrix `pencil X G` over `K[X]`, and a
polynomial matrix `S(λ) = Σ_{j≤d} S_j λ^j` as `spoly S`.  The coefficient system (R0) is

  `-S_0 G = 1`,   `S_{j-1} X − S_j G = 0`,   `S_d X = 0`,

and the content of Lemma 6 is that `spoly S * pencil X G = 1` is equivalent to it.
-/

import Q1Paper.G3LeftInverse

open Matrix Polynomial
open scoped BigOperators

namespace Q1Paper

variable {K : Type*} [Field K] {q ω : ℕ}

/-- The pencil `λX − G` as a matrix over `K[X]`. -/
noncomputable def pencil (X G : Matrix (Fin q) (Fin ω) K) : Matrix (Fin q) (Fin ω) K[X] :=
  (Polynomial.X : K[X]) • (X.map (C : K →+* K[X])) - (G.map (C : K →+* K[X]))

/-- The polynomial matrix `Σ_{j≤d} S_j λ^j`. -/
noncomputable def spoly {d : ℕ} (S : Fin (d + 1) → Matrix (Fin ω) (Fin q) K) :
    Matrix (Fin ω) (Fin q) K[X] :=
  ∑ j : Fin (d + 1), (Polynomial.X ^ (j : ℕ) : K[X]) • ((S j).map (C : K →+* K[X]))

/-- Entrywise form of the pencil. -/
theorem pencil_apply (X G : Matrix (Fin q) (Fin ω) K) (i : Fin q) (j : Fin ω) :
    pencil X G i j = C (X i j) * Polynomial.X - C (G i j) := by
  simp [pencil, Matrix.smul_apply, Matrix.sub_apply, Matrix.map_apply, smul_eq_mul]

end Q1Paper
