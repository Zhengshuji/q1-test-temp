import Mathlib.Basic.Complex.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.LinearAlgebra.Quotient.Basic

open Module

variable {U W X : Type*} [AddCommGroup U] [Module Complex U]
  [AddCommGroup W] [Module Complex W] [AddCommGroup X] [Module Complex X]

/-- Coefficient uniqueness on the line `span {σ}`. -/
theorem coeff_unique (σ : W) (hσ : σ ≠ 0) {x : W}
    (hx : x ∈ Submodule.span Complex {σ}) :
    ∃! a : Complex, x = a • σ := by
  obtain ⟨a, ha⟩ := Submodule.mem_span_singleton.mp hx
  refine ⟨a, ha.symm, ?_⟩
  intro b hb
  have h : b • σ = a • σ := by rw [← hb, ha]
  have hzero : (b - a) • σ = 0 := by rw [sub_smul, h, sub_self]
  have hba : b - a = 0 := by
    rcases smul_eq_zero.mp hzero with h' | h'
    · exact h'
    · exact absurd h' hσ
  exact sub_eq_zero.mp hba

/-- The data of the hyperplane rank identity. -/
structure Setup (U W X : Type*) [AddCommGroup U] [Module Complex U]
    [AddCommGroup W] [Module Complex W] [AddCommGroup X] [Module Complex X] where
  N : W →ₗ[Complex] X
  A : X →ₗ[Complex] X
  Z1 : U →ₗ[Complex] W
  Z2 : U →ₗ[Complex] W
  σ : W
  hσ : σ ≠ 0

namespace Setup

variable {U W X : Type*} [AddCommGroup U] [Module Complex U]
  [AddCommGroup W] [Module Complex W] [AddCommGroup X] [Module Complex X]
variable (S : Setup U W X)

def q : W →ₗ[Complex] (W ⧸ Submodule.span Complex {S.σ}) := Submodule.mkQ _

def P : U →ₗ[Complex] (W ⧸ Submodule.span Complex {S.σ}) := (q S).comp S.Z1

def Q : U →ₗ[Complex] (W ⧸ Submodule.span Complex {S.σ}) := (q S).comp S.Z2

def K := LinearMap.ker (LinearMap.prod (P S) (Q S))

lemma mem_span_Z1 (u : K S) : S.Z1 u.1 ∈ Submodule.span Complex {S.σ} := by
  have hmem : S.Z1 u.1 ∈ LinearMap.ker (q S) := by
    rw [LinearMap.mem_ker]
    have h := congrArg Prod.fst u.2
    simpa [P, q, LinearMap.prod_apply] using h
  have hker : LinearMap.ker (q S) = Submodule.span Complex {S.σ} := Submodule.ker_mkQ _
  rwa [hker] at hmem

lemma mem_span_Z2 (u : K S) : S.Z2 u.1 ∈ Submodule.span Complex {S.σ} := by
  have hmem : S.Z2 u.1 ∈ LinearMap.ker (q S) := by
    rw [LinearMap.mem_ker]
    have h := congrArg Prod.snd u.2
    simpa [Q, q, LinearMap.prod_apply] using h
  have hker : LinearMap.ker (q S) = Submodule.span Complex {S.σ} := Submodule.ker_mkQ _
  rwa [hker] at hmem

noncomputable def a (u : K S) : Complex :=
  (coeff_unique S.σ S.hσ (mem_span_Z1 S u)).choose

lemma a_spec (u : K S) : S.Z1 u.1 = a S u • S.σ :=
  (coeff_unique S.σ S.hσ (mem_span_Z1 S u)).choose_spec.1

noncomputable def b (u : K S) : Complex :=
  (coeff_unique S.σ S.hσ (mem_span_Z2 S u)).choose

lemma b_spec (u : K S) : S.Z2 u.1 = b S u • S.σ :=
  (coeff_unique S.σ S.hσ (mem_span_Z2 S u)).choose_spec.1

noncomputable def aMap : K S →ₗ[Complex] Complex where
  toFun := a S
  map_add' u w := by
    have h : S.Z1 (u.1 + w.1) = (a S u + a S w) • S.σ := by
      rw [map_add, a_spec S u, a_spec S w, add_smul]
    exact ExistsUnique.unique (coeff_unique S.σ S.hσ (mem_span_Z1 S (u + w))) (a_spec S (u + w)) h
  map_smul' c u := by
    have h : S.Z1 (c • u.1) = (c * a S u) • S.σ := by
      rw [map_smul, a_spec S u, smul_smul]
    exact ExistsUnique.unique (coeff_unique S.σ S.hσ (mem_span_Z1 S (c • u))) (a_spec S (c • u)) h

noncomputable def bMap : K S →ₗ[Complex] Complex where
  toFun := b S
  map_add' u w := by
    have h : S.Z2 (u.1 + w.1) = (b S u + b S w) • S.σ := by
      rw [map_add, b_spec S u, b_spec S w, add_smul]
    exact ExistsUnique.unique (coeff_unique S.σ S.hσ (mem_span_Z2 S (u + w))) (b_spec S (u + w)) h
  map_smul' c u := by
    have h : S.Z2 (c • u.1) = (c * b S u) • S.σ := by
      rw [map_smul, b_spec S u, smul_smul]
    exact ExistsUnique.unique (coeff_unique S.σ S.hσ (mem_span_Z2 S (c • u))) (b_spec S (c • u)) h

noncomputable def psi : K S →ₗ[Complex] (Complex × Complex) :=
  LinearMap.prod (aMap S) (bMap S)

end Setup
