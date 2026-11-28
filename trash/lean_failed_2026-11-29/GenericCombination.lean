import Mathlib
import Q1Paper.PaperV.UnionZeros

/-!
Q1Paper/PaperV/GenericCombination.lean

The linear-algebra kernel of the generic-combination lemma (attempt 809):
finitely many nonzero linear forms on `ℂ^m` have a common point at which none of them
vanishes.

The proof multiplies the linear forms into one nonzero polynomial and uses
`eq_zero_of_forall_eval_eq_zero` (a nonzero polynomial over an infinite field does not vanish
everywhere).  The root-set step of 809 (gcd 1 ⇒ each root misses some `g_i`) is paper-side.

No `sorry`, no custom axiom.
-/

open MvPolynomial

namespace Q1Paper.PaperV

/-- The linear polynomial `∑ j, a j * X j`. -/
noncomputable def linPoly {m : ℕ} (a : Fin m → ℂ) : MvPolynomial (Fin m) ℂ :=
  ∑ j, MvPolynomial.C (a j) * MvPolynomial.X j

theorem linPoly_ne_zero {m : ℕ} {a : Fin m → ℂ} (ha : a ≠ 0) : linPoly a ≠ 0 := by
  intro h
  apply ha
  funext j
  have hc := congrArg (MvPolynomial.coeff (Finsupp.single j 1)) h
  simpa [linPoly] using hc

theorem eval_linPoly {m : ℕ} (c a : Fin m → ℂ) :
    MvPolynomial.eval c (linPoly a) = ∑ j, c j * a j := by
  simp [linPoly, mul_comm]

/-- **Linear-form kernel of 809.**  Finitely many nonzero linear forms on `ℂ^m` admit a
common point where none vanishes. -/
theorem exists_forall_linearMap_ne_zero {m : ℕ} {ι : Type*} [Fintype ι]
    (ℓ : ι → (Fin m → ℂ) →ₗ[ℂ] ℂ) (hℓ : ∀ i, ℓ i ≠ 0) :
    ∃ c : Fin m → ℂ, ∀ i, ℓ i c ≠ 0 := by
  classical
  let a : ι → Fin m → ℂ := fun i j => ℓ i (Pi.single j 1)
  have ha : ∀ i, a i ≠ 0 := by
    intro i hzero
    apply hℓ i
    ext c
    have hdecomp : c = ∑ j, c j • (Pi.single j 1 : Fin m → ℂ) := by
      simpa using (Pi.basisFun ℂ (Fin m)).sum_repr c
    calc ℓ i c = ℓ i (∑ j, c j • (Pi.single j 1 : Fin m → ℂ)) := by rw [hdecomp]
      _ = ∑ j, c j • ℓ i (Pi.single j 1) := by rw [map_sum]; simp
      _ = 0 := by simp [hzero]
  let P : MvPolynomial (Fin m) ℂ := ∏ i, linPoly (a i)
  have hP : P ≠ 0 := by
    apply Finset.prod_ne_zero_iff.mpr
    intro i _
    exact linPoly_ne_zero (ha i)
  have hex : ∃ c : Fin m → ℂ, MvPolynomial.eval c P ≠ 0 := by
    by_contra h
    push_neg at h
    exact hP (eq_zero_of_forall_eval_eq_zero P (fun c => by simpa using h c))
  obtain ⟨c, hc⟩ := hex
  refine ⟨c, ?_⟩
  intro i
  have hprod : (∏ i, MvPolynomial.eval c (linPoly (a i))) ≠ 0 := by
    simpa [P, map_prod] using hc
  have hfac : MvPolynomial.eval c (linPoly (a i)) ≠ 0 :=
    (Finset.prod_ne_zero_iff.mp hprod) i (Finset.mem_univ i)
  have hdecomp : c = ∑ j, c j • (Pi.single j 1 : Fin m → ℂ) := by
    simpa using (Pi.basisFun ℂ (Fin m)).sum_repr c
  calc ℓ i c = ℓ i (∑ j, c j • (Pi.single j 1 : Fin m → ℂ)) := by rw [hdecomp]
    _ = ∑ j, c j • ℓ i (Pi.single j 1) := by rw [map_sum]; simp
    _ = ∑ j, c j * a i j := by simp [a]
    _ = MvPolynomial.eval c (linPoly (a i)) := by rw [eval_linPoly]

end Q1Paper.PaperV

#print axioms Q1Paper.PaperV.exists_forall_linearMap_ne_zero
