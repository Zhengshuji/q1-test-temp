import Mathlib.Basic.Complex.Basic
import Mathlib.Data.Fin.VecNotation
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.Span.Basic

open Module

noncomputable section

/-- The nilpotent Jordan block `J_3(0)` on `Fin 3 → ℂ`: `e₀ ↦ 0`, `e₁ ↦ e₀`, `e₂ ↦ e₁`. -/
def A3 : (Fin 3 → ℂ) →ₗ[ℂ] (Fin 3 → ℂ) where
  toFun v := ![v 1, v 2, 0]
  map_add' v w := by ext i; fin_cases i <;> simp
  map_smul' c v := by ext i; fin_cases i <;> simp

/-- `V = span {e₁, e₂} = ker (proj 0)`. -/
def V3 : Submodule ℂ (Fin 3 → ℂ) := LinearMap.ker (LinearMap.proj (0 : Fin 3))

lemma mem_V3 (v : Fin 3 → ℂ) : v ∈ V3 ↔ v 0 = 0 := by
  simp [V3, LinearMap.mem_ker]

@[simp] lemma A3_apply_0 (v : Fin 3 → ℂ) : A3 v 0 = v 1 := by simp [A3]
@[simp] lemma A3_apply_1 (v : Fin 3 → ℂ) : A3 v 1 = v 2 := by simp [A3]
@[simp] lemma A3_apply_2 (v : Fin 3 → ℂ) : A3 v 2 = 0 := by simp [A3]

/-- The counterexample: `V ∩ A⁻¹V` is one-dimensional.

Compiled standalone in the WSL Lean tree (2026-11-08):
`lake env lean MyProof/CounterKernelCheck.lean` — no errors;
`#print axioms counterexample_t1` = [propext, Classical.choice, Quot.sound].
Not yet added to the `lake build MyProof` aggregation graph. -/
theorem counterexample_t1 :
    finrank ℂ (V3 ⊓ Submodule.comap A3 V3 : Submodule ℂ (Fin 3 → ℂ)) = 1 := by
  have hspan : (V3 ⊓ Submodule.comap A3 V3 : Submodule ℂ (Fin 3 → ℂ)) =
      Submodule.span ℂ {Pi.single (2 : Fin 3) 1} := by
    ext v
    rw [Submodule.mem_inf, mem_V3, Submodule.mem_comap, mem_V3, A3_apply_0]
    constructor
    · rintro ⟨h0, h1⟩
      rw [Submodule.mem_span_singleton]
      exact ⟨v 2, by ext i; fin_cases i <;> simp [h0, h1]⟩
    · intro hv
      rw [Submodule.mem_span_singleton] at hv
      obtain ⟨c, rfl⟩ := hv
      constructor <;> simp
  rw [hspan]
  rw [finrank_span_singleton]
  simp

/-- The counterexample: `V` contains no invariant line. -/
theorem counterexample_no_invariant_line (v : Fin 3 → ℂ) (hv : v ∈ V3)
    (c : ℂ) (h : A3 v = c • v) : v = 0 := by
  have hv0 : v 0 = 0 := (mem_V3 v).mp hv
  have h0 : v 1 = 0 := by
    have := congr_fun h 0
    simpa [A3, hv0] using this
  have h1 : v 2 = 0 := by
    have := congr_fun h 1
    simpa [A3, h0] using this
  ext i
  fin_cases i <;> simp [hv0, h0, h1]
