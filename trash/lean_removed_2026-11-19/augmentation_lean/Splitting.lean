import Mathlib.Basic.Complex.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.Prod

open Module

variable {W W' Q : Type*} [AddCommGroup W] [Module Complex W] [FiniteDimensional Complex W]
  [AddCommGroup W'] [Module Complex W']
  [AddCommGroup Q] [Module Complex Q]

/-- Splitting step of the block criterion: if `e : Q ≃ W × W'` sends `U w ↦ (w,0)` and
`G w ↦ (A_W w, B w)`, then the pencil `λU - G` has the same rank as the block map
`(λI - A_W, -B)`. Combined with `block_rank_eq`, this gives
`rank (λU - G) = ω - dim (ker (λI - A_W) ∩ ker B)`.

Compiled standalone in the WSL Lean tree (2026-11-08);
`#print axioms splitting_rank` = [propext, Classical.choice, Quot.sound].
Not yet added to the `lake build MyProof` aggregation graph. -/
theorem splitting_rank (U : W →ₗ[Complex] Q) (G : W →ₗ[Complex] Q)
    (e : Q ≃ₗ[Complex] (W × W'))
    (hU : ∀ w, e (U w) = (w, 0))
    (A_W : W →ₗ[Complex] W) (B : W →ₗ[Complex] W')
    (hG : ∀ w, e (G w) = (A_W w, B w)) (lam : Complex) :
    finrank Complex (LinearMap.range (lam • U - G)) =
      finrank Complex (LinearMap.range
        (LinearMap.prod (lam • (1 : W →ₗ[Complex] W) - A_W) (-B))) := by
  have hcomp_point : ∀ w, e ((lam • U - G) w) =
      (LinearMap.prod (lam • (1 : W →ₗ[Complex] W) - A_W) (-B)) w := by
    intro w
    have h1 : e ((lam • U - G) w) = lam • e (U w) - e (G w) := by
      simp [map_sub, map_smul]
    rw [h1, hU, hG]
    ext <;> simp [LinearMap.prod_apply]
  have hcomp : (e : Q →ₗ[Complex] (W × W')).comp (lam • U - G) =
      LinearMap.prod (lam • (1 : W →ₗ[Complex] W) - A_W) (-B) := by
    apply LinearMap.ext
    intro w
    exact hcomp_point w
  have hrange : LinearMap.range ((e : Q →ₗ[Complex] (W × W')).comp (lam • U - G)) =
      Submodule.map (e : Q →ₗ[Complex] (W × W')) (LinearMap.range (lam • U - G)) := by
    ext x
    constructor
    · rintro ⟨w, rfl⟩
      exact ⟨(lam • U - G) w, ⟨w, rfl⟩, rfl⟩
    · rintro ⟨y, ⟨w, rfl⟩, rfl⟩
      exact ⟨w, rfl⟩
  have hrank := LinearEquiv.finrank_map_eq e (LinearMap.range (lam • U - G))
  rw [← hrange] at hrank
  rw [hcomp] at hrank
  exact hrank.symm
