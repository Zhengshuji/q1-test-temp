import Mathlib

/-!
# PRecursionSigmaRange

The last missing step of the `(≤)` half of the recursion's `σ`-existence:
the *range inclusion* `range φ ≤ range ψ`, which on paper comes from unwinding
level-1 feasibility (`π (Φ (s u)) ∈ U' + C'`) together with the definition
`C' = \barπ Φ(M)`.

Abstract content (this file): if `w ∈ U' ⊔ C'`, then the class of `w` modulo `U'`
equals the class of some element of `C'`.  Applied with `w = π (Φ (s u))`,
`ψ = (m ↦ class of π (Φ m))`, and `C' = range of ψ`, this gives the inclusion.

All results are machine-checked here (`lake build`), replacing the paper-only gap.
-/
namespace PRec

open Submodule

variable {K W : Type*} [Field K] [AddCommGroup W] [Module K W]

/-- **Class representative in `C'`.**  If `w ∈ U' ⊔ C'`, then `w` and some `c ∈ C'`
have the same class modulo `U'`. -/
theorem exists_mem_eq_mkQ_of_mem_sup (U' C' : Submodule K W) {w : W}
    (hw : w ∈ U' ⊔ C') : ∃ c ∈ C', U'.mkQ w = U'.mkQ c := by
  obtain ⟨u, hu, c, hc, rfl⟩ := Submodule.mem_sup.mp hw
  refine ⟨c, hc, ?_⟩
  have h0 : U'.mkQ u = 0 := by
    rw [← LinearMap.mem_ker, Submodule.ker_mkQ]
    exact hu
  rw [map_add, h0, zero_add]

/-- **Range inclusion for the `σ`-existence.**  Let `ψ : M →ₗ[K] (W ⧸ U')` be any map
whose range contains `C'`'s classes, and let `w` be a vector whose class modulo `U'`
is that of an element of `U' ⊔ C'`.  Then `w`'s class lies in the range of `ψ`. -/
theorem class_mem_range_of_mem_sup {M : Type*} [AddCommGroup M] [Module K M]
    (U' C' : Submodule K W) (ψ : M →ₗ[K] (W ⧸ U'))
    (hC : ∀ c ∈ C', ∃ m, ψ m = U'.mkQ c) {w : W} (hw : w ∈ U' ⊔ C') :
    ∃ m, ψ m = U'.mkQ w := by
  obtain ⟨c, hc, hwc⟩ := exists_mem_eq_mkQ_of_mem_sup U' C' hw
  obtain ⟨m, hm⟩ := hC c hc
  exact ⟨m, by rw [hm, hwc]⟩

/-- **Application form.**  With `φ : U' →ₗ[K] (W ⧸ U')` and the hypothesis that every
`φ u` comes from `U' ⊔ C'` (`hφ`), the range of `φ` is inside the range of `ψ`,
which is exactly the hypothesis of `exists_lift_of_range_le`. -/
theorem range_le_of_forall_mem_sup {M : Type*} [AddCommGroup M] [Module K M]
    (U' C' : Submodule K W) (ψ : M →ₗ[K] (W ⧸ U'))
    (hC : ∀ c ∈ C', ∃ m, ψ m = U'.mkQ c)
    (φ : U' →ₗ[K] (W ⧸ U')) (hφ : ∀ u : U', ∃ w ∈ U' ⊔ C', U'.mkQ w = φ u) :
    LinearMap.range φ ≤ LinearMap.range ψ := by
  rintro _ ⟨u, rfl⟩
  obtain ⟨w, hw, hwφ⟩ := hφ u
  obtain ⟨m, hm⟩ := class_mem_range_of_mem_sup U' C' ψ hC hw
  exact ⟨m, by rw [hm, hwφ]⟩

end PRec
