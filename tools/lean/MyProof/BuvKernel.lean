import Mathlib.LinearAlgebra.Quotient.Basic
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.FiniteDimensional.Basic

/-!
# Kernel of `U → E/U`, `x ↦ Ax + U`

For a linear map `A : E →ₗ[K] E` and a submodule `U`, the map
`φ : U → E ⧸ U`, `x ↦ A x + U`, has kernel `U ∩ A⁻¹U` (viewed as a submodule of `U`),
and its range has dimension `dim U - dim (U ∩ A⁻¹U)`.
-/

variable {K E : Type*} [Field K] [AddCommGroup E] [Module K E]

/-- The kernel of `U → E/U`, `x ↦ Ax + U`, is `U ∩ A⁻¹U`. -/
theorem ker_mkQ_comp_domRestrict (A : E →ₗ[K] E) (U : Submodule K E) :
    LinearMap.ker (U.mkQ.comp (A.domRestrict U)) =
      Submodule.comap U.subtype (U ⊓ Submodule.comap A U) := by
  ext x
  simp only [LinearMap.mem_ker, LinearMap.comp_apply, LinearMap.domRestrict_apply,
    Submodule.mem_comap, Submodule.mem_inf, Submodule.subtype_apply]
  constructor
  · intro h
    refine ⟨x.2, ?_⟩
    simpa using h
  · intro h
    simpa using h.2

/-- Rank identity: `dim (range φ) = dim U - dim (U ∩ A⁻¹U)`. -/
theorem finrank_range_mkQ_comp_domRestrict
    [FiniteDimensional K E] (A : E →ₗ[K] E) (U : Submodule K E) :
    Module.finrank K (LinearMap.range (U.mkQ.comp (A.domRestrict U))) =
      Module.finrank K U - Module.finrank K ↥(U ⊓ Submodule.comap A U) := by
  have h := LinearMap.finrank_range_add_finrank_ker (U.mkQ.comp (A.domRestrict U))
  rw [ker_mkQ_comp_domRestrict] at h
  have hle : (U ⊓ Submodule.comap A U : Submodule K E) ≤ U := inf_le_left
  have he : Module.finrank K (Submodule.comap U.subtype (U ⊓ Submodule.comap A U))
      = Module.finrank K ↥(U ⊓ Submodule.comap A U) :=
    (Submodule.comapSubtypeEquivOfLe hle).finrank_eq
  omega

#print axioms ker_mkQ_comp_domRestrict
#print axioms finrank_range_mkQ_comp_domRestrict
