import MyProof.PRecursion

/-!
# PVal

Formal definition and basic interface of

  `𝒫(Φ, C, S) = min { dim U | S ≤ U, Φ U ⊆ U ⊔ C }`,

the arithmetic quantity of the MIN-ROWS problem (`P(A,B,S)` in the paper).

We define it as `Nat.find` of the set of admissible dimensions (nonempty because `V` itself is
admissible), and record

* `Pval_spec` : an admissible `U` of dimension `Pval` exists (attainment),
* `Pval_min`  : `Pval` is a lower bound for every admissible dimension,
* `Pval_le`   : any admissible `U` gives `Pval ≤ dim U`.

These are the interface needed to state the one-step recursion in Lean.
-/
namespace PRec

open Submodule

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V] [FiniteDimensional K V]

/-- The set of admissible dimensions is nonempty: `V` is always admissible. -/
omit [FiniteDimensional K V] in
theorem Pval_exists (Φ : V →ₗ[K] V) (C S : Submodule K V) :
    ∃ n : ℕ, ∃ U : Submodule K V,
      S ≤ U ∧ Submodule.map Φ U ≤ U ⊔ C ∧ Module.finrank K ↥U = n := by
  refine ⟨Module.finrank K ↥(⊤ : Submodule K V), ⊤, le_top, ?_, rfl⟩
  simp

/-- `𝒫(Φ, C, S) = min { dim U | S ≤ U, Φ U ⊆ U ⊔ C }`. -/
noncomputable def Pval (Φ : V →ₗ[K] V) (C S : Submodule K V) : ℕ := by
  classical
  exact Nat.find (Pval_exists Φ C S)

/-- **Attainment**: there is an admissible `U` of dimension exactly `Pval`. -/
theorem Pval_spec (Φ : V →ₗ[K] V) (C S : Submodule K V) :
    ∃ U : Submodule K V,
      S ≤ U ∧ Submodule.map Φ U ≤ U ⊔ C ∧ Module.finrank K ↥U = Pval Φ C S := by
  classical
  exact Nat.find_spec (Pval_exists Φ C S)

/-- **Lower bound**: every admissible dimension is `≥ Pval`. -/
theorem Pval_min (Φ : V →ₗ[K] V) (C S : Submodule K V) {n : ℕ}
    (h : ∃ U : Submodule K V,
      S ≤ U ∧ Submodule.map Φ U ≤ U ⊔ C ∧ Module.finrank K ↥U = n) :
    Pval Φ C S ≤ n := by
  classical
  exact Nat.find_min' (Pval_exists Φ C S) h

/-- Any admissible `U` gives `Pval ≤ dim U`. -/
theorem Pval_le (Φ : V →ₗ[K] V) (C S : Submodule K V) {U : Submodule K V}
    (hS : S ≤ U) (hU : Submodule.map Φ U ≤ U ⊔ C) :
    Pval Φ C S ≤ Module.finrank K ↥U :=
  Pval_min Φ C S ⟨U, hS, hU, rfl⟩

end PRec
