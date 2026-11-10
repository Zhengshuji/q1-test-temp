/-
Q1Paper/G3LeftInverse.lean

The rectangular polynomial left inverse of the paper, assembled from the single-block
identity `adjRowInverse_mul` (G3Adjugate) and the degree-bounded Bezout lemma
(G2Assembly).

Given `Q : Matrix (Fin q) (Fin ω) K[X]`, index the minors by row embeddings
`e : Fin ω ↪ Fin q`, put `f_e = det (Q.submatrix e id)` and
`S_e = adj (Q.submatrix e id) * E_e`.  Bezout coefficients `g_e` with
`Σ g_e f_e = 1` give `S = Σ g_e • S_e` with `S * Q = 1`.
-/

import Q1Paper.G3Adjugate
import Q1Paper.G2Assembly

open Matrix Polynomial

namespace Q1Paper

variable {K : Type*} [Field K] {q ω : ℕ}

/-- The family of minors indexed by row embeddings. -/
noncomputable def minors (Q : Matrix (Fin q) (Fin ω) K[X]) (e : Fin ω ↪ Fin q) : K[X] :=
  Matrix.det (Q.submatrix (e : Fin ω → Fin q) id)

/-- Assembly of the rectangular left inverse from Bezout coefficients. -/
theorem leftInverse_of_bezout {Q : Matrix (Fin q) (Fin ω) K[X]}
    {g : (Fin ω ↪ Fin q) → K[X]}
    (hbez : (∑ e, g e * minors Q e) = 1) :
    (∑ e, g e • adjRowInverse (e : Fin ω → Fin q) Q) * Q = 1 := by
  classical
  calc (∑ e, g e • adjRowInverse (e : Fin ω → Fin q) Q) * Q
      = ∑ e, (g e • adjRowInverse (e : Fin ω → Fin q) Q) * Q := by
        rw [Matrix.sum_mul]
    _ = ∑ e, g e • (adjRowInverse (e : Fin ω → Fin q) Q * Q) := by
        refine Finset.sum_congr rfl ?_
        intro e _
        rw [smul_mul]
    _ = ∑ e, g e • (minors Q e • (1 : Matrix (Fin ω) (Fin ω) K[X])) := by
        refine Finset.sum_congr rfl ?_
        intro e _
        rw [adjRowInverse_mul, minors]
    _ = ∑ e, (g e * minors Q e) • (1 : Matrix (Fin ω) (Fin ω) K[X]) := by
        refine Finset.sum_congr rfl ?_
        intro e _
        rw [smul_smul]
    _ = ((∑ e, g e * minors Q e) • (1 : Matrix (Fin ω) (Fin ω) K[X])) := by
        rw [Finset.sum_smul]
    _ = 1 := by rw [hbez, one_smul]

variable [IsAlgClosed K]

/-- If no maximal minor vanishes identically on a point, the rectangular left inverse
exists (degree hypotheses are those of the Bezout lemma). -/
theorem exists_leftInverse {Q : Matrix (Fin q) (Fin ω) K[X]}
    (hω : 1 ≤ ω)
    (hdeg : ∀ e : Fin ω ↪ Fin q, (minors Q e).natDegree ≤ ω)
    (hminor : ∀ α : K, ∃ e : Fin ω ↪ Fin q, (minors Q e).eval α ≠ 0) :
    ∃ S : Matrix (Fin ω) (Fin q) K[X], S * Q = 1 := by
  classical
  obtain ⟨g, hbez, -⟩ :=
    exists_bezout_family (f := fun e : Fin ω ↪ Fin q => minors Q e) hω hdeg hminor
  exact ⟨_, leftInverse_of_bezout (Q := Q) hbez⟩

end Q1Paper
