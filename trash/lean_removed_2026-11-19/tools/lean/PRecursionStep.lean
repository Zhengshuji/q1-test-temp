import MyProof.PRecursionLift
import MyProof.PRecursionLin

/-!
# PRecursionStep

**One step of the recursion, `(≤)` direction, unconditional.**

Combining
* `exists_sigma` (`PRecursionLin`): level-1 feasibility gives a *linear* correction `σ`, and
* `lift_admissible` (`PRecursionLift`): given `σ`, the lift `U = T ⊔ (s + σ) '' U'` is admissible
  with `dim U = dim T + dim U'`,

we obtain: **if `U'` is level-1 admissible (with `T' ⊆ U'` and `π(Φ(su)) ∈ U' ⊔ C'`), then there is a
level-0 admissible `U` with `T ≤ U` and `dim U = dim T + dim U'`.**

This is the `(≤)` half of the one-step recursion `𝒫(Y,C,Φ,T) = dim T + 𝒫(Y',C',Φ')`, with no
`σ` appearing in the statement.
-/
namespace PRec

open Submodule

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V] [FiniteDimensional K V]

/-- **One recursion step, `(≤)` direction, with no `σ` in the statement.** -/
theorem step_le
    (Φ : V →ₗ[K] V) (C T : Submodule K V)
    (s : V ⧸ (T ⊔ C) →ₗ[K] V) (hs : (T ⊔ C).mkQ.comp s = LinearMap.id)
    (U' : Submodule K (V ⧸ (T ⊔ C))) (Cq : Submodule K (V ⧸ (T ⊔ C)))
    (hCq : Cq ≤ Submodule.map ((T ⊔ C).mkQ.comp (Φ.comp (T ⊔ C).subtype)) ⊤)
    (hT' : Submodule.map (T ⊔ C).mkQ (Submodule.map Φ T) ≤ U')
    (hU' : ∀ u : U', (T ⊔ C).mkQ (Φ (s (u : V ⧸ (T ⊔ C)))) ∈ U' ⊔ Cq) :
    ∃ U : Submodule K V,
      T ≤ U ∧ Submodule.map Φ U ≤ U ⊔ C ∧
        Module.finrank K ↥U = Module.finrank K ↥T + Module.finrank K ↥U' := by
  classical
  obtain ⟨σ, hσ⟩ := exists_sigma Φ (T ⊔ C) s hs U' Cq hCq hU'
  exact lift_admissible Φ C T s hs U' σ hT' hσ

end PRec
