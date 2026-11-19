import Mathlib

/-!
# PRecursionSigma

An abstract lifting lemma used by the `(≤)` half of the recursion.

If `g : X →ₗ W` has its range inside the range of `ψ : M →ₗ W`, then `g` lifts to a
linear map into `M`.  This is the reusable core of the existence proof for the
correction map `σ : U' → T ⊔ C` (see `q1_true/P_THEOREM.md` §3):
applied to `ψ : M → (V ⧸ M) ⧸ U'`, `m ↦ π (Φ m)` and `φ : U' → (V ⧸ M) ⧸ U'`,
`u ↦ π (Φ (s u))`, it produces `σ` with `ψ ∘ σ = -φ`, i.e. `π (Φ (s u + σ u)) ∈ U'`.

The remaining step — the range inclusion `φ.range ≤ ψ.range` — is proved on paper
(unwinding the level-1 feasibility of `U'`) but is **not** formalised here.
-/
namespace PRec

open Submodule

variable {K : Type*}

/-- **Lifting lemma.**  If `g : X →ₗ W` has its range inside the range of `ψ : M →ₗ W`,
then `g` lifts to a linear map into `M`. -/
theorem exists_lift_of_range_le {X M W : Type*} [Field K] [AddCommGroup X] [Module K X]
    [AddCommGroup M] [Module K M] [AddCommGroup W] [Module K W]
    (ψ : M →ₗ[K] W) (g : X →ₗ[K] W) (h : LinearMap.range g ≤ LinearMap.range ψ) :
    ∃ σ : X →ₗ[K] M, ψ.comp σ = g := by
  classical
  haveI : Module.Projective K ↥(LinearMap.range ψ) := Module.Projective.of_free
  have hsurj :
      (ψ.codRestrict (LinearMap.range ψ) (fun x => LinearMap.mem_range_self ψ x)).range = ⊤ := by
    rw [LinearMap.range_eq_top]
    intro y
    obtain ⟨m, hm⟩ := LinearMap.mem_range.mp y.2
    exact ⟨m, Subtype.ext hm⟩
  obtain ⟨r, hr⟩ :=
    LinearMap.exists_rightInverse_of_surjective
      (ψ.codRestrict (LinearMap.range ψ) (fun x => LinearMap.mem_range_self ψ x)) hsurj
  refine ⟨r.comp (g.codRestrict (LinearMap.range ψ)
    (fun x => h (LinearMap.mem_range_self g x))), ?_⟩
  ext x
  have hx := congrArg (fun f => f (g.codRestrict (LinearMap.range ψ)
    (fun x => h (LinearMap.mem_range_self g x)) x)) hr
  simp only [LinearMap.comp_apply, LinearMap.id_apply] at hx
  simpa [LinearMap.comp_apply, LinearMap.codRestrict_apply] using congrArg Subtype.val hx

end PRec
