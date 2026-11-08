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

/-- The pencil map `T(w1,w2) = N w1 + A (N w2)`. -/
def T : (W × W) →ₗ[Complex] X :=
  (S.N.comp (LinearMap.fst Complex W W)) + (S.A.comp (S.N.comp (LinearMap.snd Complex W W)))

/-- The quadratic map `(a,b) ↦ a • N σ + b • A (N σ)`. -/
def pairMap : (Complex × Complex) →ₗ[Complex] X :=
  (LinearMap.toSpanSingleton Complex X (S.N S.σ)).comp (LinearMap.fst Complex Complex Complex) +
  (LinearMap.toSpanSingleton Complex X (S.A (S.N S.σ))).comp (LinearMap.snd Complex Complex Complex)

/-- `ψ` lands in `ker (pairMap)`. -/
lemma psi_mem (hrel : S.N.comp S.Z1 + S.A.comp (S.N.comp S.Z2) = 0) (u : K S) :
    pairMap S (psi S u) = 0 := by
  have ha := a_spec S u
  have hb := b_spec S u
  have hru := LinearMap.congr_fun hrel u.1
  simp only [LinearMap.add_apply, LinearMap.comp_apply] at hru
  rw [ha, hb] at hru
  simp only [map_smul] at hru
  rw [show psi S u = (a S u, b S u) from rfl]
  simpa [pairMap] using hru

/-- `ψ` is injective when `Z2` is injective. -/
lemma psi_inj (hZ2 : Function.Injective S.Z2) : Function.Injective (psi S) := by
  intro u w h
  have h1 : a S u = a S w := by
    have := congrArg Prod.fst h
    simpa [psi, aMap, bMap, LinearMap.prod_apply] using this
  have h2 : b S u = b S w := by
    have := congrArg Prod.snd h
    simpa [psi, aMap, bMap, LinearMap.prod_apply] using this
  have hZ : S.Z2 u.1 = S.Z2 w.1 := by
    rw [b_spec S u, b_spec S w, h2]
  exact Subtype.ext (hZ2 hZ)

/-- `ψ` as a map into `ker (pairMap)`. -/
noncomputable def psiK (hrel : S.N.comp S.Z1 + S.A.comp (S.N.comp S.Z2) = 0) :
    K S →ₗ[Complex] LinearMap.ker (pairMap S) where
  toFun u := ⟨psi S u, psi_mem S hrel u⟩
  map_add' u w := by apply Subtype.ext; simp [psi]
  map_smul' c u := by apply Subtype.ext; simp [psi]

end Setup
