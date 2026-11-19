import Mathlib

/-!
# PRecursionSigmaPoint

The **pointwise** core of the `σ`-existence step of the recursion for
`P(A,B,S) = min { dim U | S ≤ U, A U ⊆ U + B }`.

Setting: `M = T ⊔ C`, `π := M.mkQ`, `s` a linear section of `π`, `U' ≤ V ⧸ M` a level-1
feasible subspace, and `Cq := π(Φ M) = range (π ∘ Φ|_M)` the level-1 "input" subspace.

Level-1 feasibility says `π (Φ (s u)) ∈ U' ⊔ Cq` for every `u ∈ U'`.  Since `Cq` is exactly the
range of `π ∘ Φ|_M`, taking the class modulo `U'` gives a correction `m ∈ M` with

  `π (Φ (s u)) - π (Φ m) ∈ U'`,

which is what the correction map `σ` has to achieve pointwise.  (Assembling these pointwise
corrections into a *linear* `σ` needs a linear section of `π` on `U' + Cq` and is not done here.)
-/
namespace PRec

open Submodule

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- **Pointwise correction.**  If `π (Φ (s u))` lies in `U' ⊔ Cq` and `Cq` is inside the range of
`π ∘ Φ|_M`, then there is `m ∈ M` whose image cancels the `Cq`-part modulo `U'`. -/
theorem exists_correction_pointwise (Φ : V →ₗ[K] V) (M : Submodule K V)
    (s : V ⧸ M →ₗ[K] V) (U' Cq : Submodule K (V ⧸ M))
    (hCq : Cq ≤ Submodule.map (M.mkQ.comp (Φ.comp M.subtype)) ⊤)
    (u : V ⧸ M) (hu : M.mkQ (Φ (s u)) ∈ U' ⊔ Cq) :
    ∃ m : M, M.mkQ (Φ (s u)) - M.mkQ (Φ (m : V)) ∈ U' := by
  classical
  -- write the class as `a + c` with `a ∈ U'`, `c ∈ Cq`
  obtain ⟨a, ha, c, hc, hsum⟩ := Submodule.mem_sup.mp hu
  -- `c` comes from some `m ∈ M`
  obtain ⟨m, -, hm⟩ := Submodule.mem_map.mp (hCq hc)
  refine ⟨m, ?_⟩
  have hm' : M.mkQ (Φ (m : V)) = c := hm
  rw [hm']
  -- `M.mkQ (Φ (s u)) - c = a ∈ U'`
  have : M.mkQ (Φ (s u)) - c = a := by
    rw [← hsum]; abel
  rw [this]
  exact ha

end PRec
