import Mathlib

/-!
# Pair-lift and invariance kernels (attempts 201, 203, 205)

* `pairLift_annihilator`: the annihilator of `V ⊔ A(V)` is the intersection of the
  annihilators of `V` and `A(V)`, i.e. `L_V = (V + AV)^⊥`.
* `invariant_subspace_has_eigenvector`: a nonzero invariant subspace of an endomorphism
  of a finite-dimensional vector space over an algebraically closed field contains an
  eigenvector of the endomorphism (the key step of the impossibility theorem 205).
-/

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- `(V + A V)^⊥ = V^⊥ ∩ (A V)^⊥`, i.e. `L_V = (V + A V)^⊥`. -/
theorem pairLift_annihilator (A : V →ₗ[K] V) (V₀ : Submodule K V) :
    (V₀ ⊔ V₀.map A).dualAnnihilator =
      V₀.dualAnnihilator ⊓ (V₀.map A).dualAnnihilator := by
  rw [Submodule.dualAnnihilator_sup_eq]

/-- A nonzero invariant subspace of an endomorphism contains an eigenvector. -/
theorem invariant_subspace_has_eigenvector
    [IsAlgClosed K] [FiniteDimensional K V]
    (A : Module.End K V) (W : Submodule K V) (hW : W ≠ ⊥)
    (hA : ∀ x ∈ W, A x ∈ W) :
    ∃ μ : K, ∃ x : V, x ∈ W ∧ x ≠ 0 ∧ A x = μ • x := by
  haveI : Nontrivial W := Submodule.nontrivial_iff_ne_bot.mpr hW
  let f : Module.End K W := (A.comp W.subtype).codRestrict W (fun x => hA x.1 x.2)
  obtain ⟨μ, hμ⟩ := Module.End.exists_eigenvalue f
  have hne : f.eigenspace μ ≠ ⊥ := hμ
  obtain ⟨x, hx, hx0⟩ := Submodule.exists_mem_ne_zero_of_ne_bot hne
  refine ⟨μ, x.1, x.2, ?_, ?_⟩
  · intro h
    apply hx0
    exact Subtype.ext h
  · have hfx : f x = μ • x := Module.End.mem_eigenspace_iff.mp hx
    have : (f x : V) = A x.1 := rfl
    rw [← this, hfx]
    rfl

#print axioms pairLift_annihilator
#print axioms invariant_subspace_has_eigenvector
