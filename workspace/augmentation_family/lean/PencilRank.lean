import Mathlib.Basic.Complex.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Finrank

open Module

variable {U W Q : Type*} [AddCommGroup U] [Module Complex U]
  [AddCommGroup W] [Module Complex W] [FiniteDimensional Complex W]
  [AddCommGroup Q] [Module Complex Q]

/-- `rank (f ∘ g) = rank f` when `g` is surjective. This is the step from the pencil
`λH - H_A = (λU - G) V` to `rank (λU - G)`: the factorisation `H = U V` has `V` surjective.

Compiled standalone in the WSL Lean tree (2026-11-08);
`#print axioms rank_comp_of_surjective` = [propext, Classical.choice, Quot.sound].
Not yet added to the `lake build MyProof` aggregation graph. -/
theorem rank_comp_of_surjective (f : W →ₗ[Complex] Q) (g : U →ₗ[Complex] W)
    (hg : Function.Surjective g) :
    finrank Complex (LinearMap.range (f.comp g)) = finrank Complex (LinearMap.range f) := by
  have hrange : LinearMap.range (f.comp g) = LinearMap.range f := by
    ext x
    constructor
    · rintro ⟨u, rfl⟩
      exact ⟨g u, rfl⟩
    · rintro ⟨w, rfl⟩
      obtain ⟨u, rfl⟩ := hg w
      exact ⟨u, rfl⟩
  rw [hrange]
