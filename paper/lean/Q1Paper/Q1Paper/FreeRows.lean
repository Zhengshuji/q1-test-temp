/-
Q1Paper/FreeRows.lean

Lemma B, algebraic core: the space of free compressed row pairs is the
range of the pair map, and its dimension is the rank of [N; AN].
-/

import Q1Paper.Legacy.KappaObs

set_option linter.unusedSectionVars false

open Module LinearMap

namespace Q1Paper

variable {K E F : Type*}
  [Field K]
  [AddCommGroup E] [Module K E] [FiniteDimensional K E]
  [AddCommGroup F] [Module K F] [FiniteDimensional K F]

/-- The space of possible compressed free-row pairs `(H_i, H_A_i)`. -/
def freePairSpace (f g : E →ₗ[K] F) : Submodule K (F × F) :=
  LinearMap.range (KappaObs.pairMap f g)

/-- Membership in the free-pair space is exactly being a pair image. -/
theorem mem_freePairSpace_iff (f g : E →ₗ[K] F) (y : F × F) :
    y ∈ freePairSpace f g ↔ ∃ x : E, (f x, g x) = y := by
  constructor
  · rintro ⟨x, hx⟩
    exact ⟨x, by simpa [KappaObs.pairMap] using hx⟩
  · rintro ⟨x, rfl⟩
    exact ⟨x, rfl⟩

/-- The dimension of the free-pair space plus the common-kernel dimension is
the state dimension. -/
theorem finrank_freePairSpace_add_ker (f g : E →ₗ[K] F) :
    finrank K (freePairSpace f g)
        + finrank K ↥(LinearMap.ker f ⊓ LinearMap.ker g) = finrank K E := by
  rw [freePairSpace]
  have h := KappaObs.finrank_ker_inf_add_finrank_range_pairMap f g
  omega

/-- The effective dimension `kappa_obs = r * dim freePairSpace`. -/
theorem kappaObs_eq_mul_freePairSpace (r : ℕ) (f g : E →ₗ[K] F) :
    KappaObs.kappaObs r f g = r * finrank K (freePairSpace f g) :=
  rfl

end Q1Paper
