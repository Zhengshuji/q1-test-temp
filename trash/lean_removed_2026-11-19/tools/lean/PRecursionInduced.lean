import Mathlib

/-!
# PRecursionInduced

The well-definedness step of the one-step recursion for
`P(A,B,S) = min { dim U | S ≤ U, A U ⊆ U + B }`:

for `M = T ⊔ C` and `C' = π̄ Φ(M)` (the image of `M` in `Y ⧸ M` — here encoded as a subspace
`C'` of `Y` with `Φ M ≤ C'`), the map

  `Φ' : Y ⧸ M →ₗ[K] Y ⧸ C'`,   `x + M ↦ Φ x + C'`

is well defined.  This is the "level-1 map" `Φ'` of the recursion; the paper proof uses it
without showing the well-definedness in Lean, so we record it here.

We state it in the generic form: if `Φ M ≤ C'`, then `x ↦ Φ x` descends to `Y ⧸ M → Y ⧸ C'`.
-/
namespace PRec

open Submodule

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- **Descent of `Φ` modulo `M` into the quotient by `C'`**, assuming `Φ M ≤ C'`. -/
def inducedQuotient (Φ : V →ₗ[K] V) (M C' : Submodule K V) (h : Submodule.map Φ M ≤ C') :
    V ⧸ M →ₗ[K] V ⧸ C' :=
  Submodule.liftQ M
    (C'.mkQ.comp Φ)
    (by
      intro x hx
      have hx' : Φ x ∈ C' := h (Submodule.mem_map.mpr ⟨x, hx, rfl⟩)
      have : C'.mkQ (Φ x) = 0 := by
        rw [← LinearMap.mem_ker, Submodule.ker_mkQ]
        exact hx'
      simpa [LinearMap.comp_apply] using this)

/-- The defining property: `inducedQuotient Φ M C' h (x + M) = Φ x + C'`. -/
theorem inducedQuotient_mkQ (Φ : V →ₗ[K] V) (M C' : Submodule K V)
    (h : Submodule.map Φ M ≤ C') (x : V) :
    inducedQuotient Φ M C' h (M.mkQ x) = C'.mkQ (Φ x) := by
  simp [inducedQuotient, Submodule.liftQ_apply, LinearMap.comp_apply]

/-- **Level-1 form.**  If `Cq : Submodule K (V ⧸ M)` contains the image of `Φ M`,
then the image of `Φ T` in `V ⧸ M` lies in `Cq`.  This is the `T' ⊆ C'` part of the recursion. -/
theorem inducedQuotient_map_T_le (Φ : V →ₗ[K] V) (M : Submodule K V)
    (Cq : Submodule K (V ⧸ M))
    (h : Submodule.map (M.mkQ.comp Φ) M ≤ Cq) (T : Submodule K V) (hT : T ≤ M) :
    Submodule.map (M.mkQ.comp Φ) T ≤ Cq := by
  intro y hy
  obtain ⟨t, ht, rfl⟩ := Submodule.mem_map.mp hy
  exact h (Submodule.mem_map.mpr ⟨t, hT ht, rfl⟩)

end PRec
