module

public import Mathlib
public import MyProof.Theorems.Pencil
public import MyProof.Theorems.Factor
public import MyProof.Theorems.ABridge

/-!
# The upper bound of (5b): the rank can only drop, never rise

## Reduced pencil form

If `F = Lam * H`, then `lam • H - F = (lam • 1 - Lam) * H`, hence
`rank (lam • H - F) <= rank H` for every `lam`.

## Original 4-block form

If `(5a)` holds in the decomposition form
`L.comp A = Lam.comp L + G0.comp C + G1.comp (C.comp A)`,
then `ker (tuple L C A) <= ker (tuple (lam • L - L.comp A) C A)`, hence
`rank (tuple (lam • L - L.comp A) C A) <= rank (tuple L C A)`.

Both are the "free half" of (5b); the lower bound is the substantive condition.
-/

namespace QProof

open Matrix LinearMap

/-! ## Reduced matrix form -/

/-- The pencil rank is at most `rank H`: `(lam • H - Lam * H).rank <= H.rank`. -/
public theorem pencil_upper_bound
    {K : Type*} [Field K] {m n : Type*} [Fintype m] [DecidableEq m] [Fintype n]
    (Lam : Matrix m m K) (H : Matrix m n K) (lam : K) :
    (lam • H - Lam * H).rank ≤ H.rank := by
  simpa [Matrix.sub_mul, Matrix.smul_mul, Matrix.one_mul] using
    (Matrix.rank_mul_le_right (lam • (1 : Matrix m m K) - Lam) H)

/-- Same, in the factored shape `((lam • 1 - Lam) * H).rank <= H.rank`. -/
public theorem pencil_upper_bound_mul
    {K : Type*} [Field K] {m n : Type*} [Fintype m] [DecidableEq m] [Fintype n]
    (Lam : Matrix m m K) (H : Matrix m n K) (lam : K) :
    ((lam • (1 : Matrix m m K) - Lam) * H).rank ≤ H.rank :=
  Matrix.rank_mul_le_right _ _

/-! ## Reduced linear-map form -/

/-- Linear-map version of the same upper bound. -/
public theorem pencil_upper_bound_linear
    {K V W : Type*} [Field K]
    [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    [AddCommGroup W] [Module K W] [FiniteDimensional K W]
    (H : V →ₗ[K] W) (Lam : W →ₗ[K] W) (lam : K) :
    Module.finrank K ↥(((lam • (1 : W →ₗ[K] W) - Lam).comp H).range)
      ≤ Module.finrank K ↥H.range := by
  rw [LinearMap.range_comp]
  exact Submodule.finrank_map_le _ _

/-! ## Original 4-block form -/

/-- **Original-form upper bound.**  If `(5a)` holds in decomposition form, then
adjoining the row block `lam • L - L.comp A` cannot increase the rank:
`rank (tuple (lam • L - L.comp A) C A) <= rank (tuple L C A)`.

The proof is by the kernel inclusion `ker (tuple L C A) <= ker (tuple ...)`:
on that kernel `L`, `C`, `C ∘ A` all vanish, hence so does `L ∘ A` (by the
decomposition), and therefore also `lam • L - L ∘ A`. -/
public theorem upper_bound_of_decomp
    {K V W G : Type*} [Field K]
    [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    [AddCommGroup W] [Module K W] [FiniteDimensional K W]
    [AddCommGroup G] [Module K G] [FiniteDimensional K G]
    (L : V →ₗ[K] W) (C : V →ₗ[K] G) (A : V →ₗ[K] V)
    (Lam : W →ₗ[K] W) (G0 G1 : G →ₗ[K] W)
    (hA : L.comp A = Lam.comp L + G0.comp C + G1.comp (C.comp A))
    (lam : K) :
    Module.finrank K ↥(QProofFactor.tuple (lam • L - L.comp A) C A).range
      ≤ Module.finrank K ↥(QProofFactor.tuple L C A).range := by
  have hker : (QProofFactor.tuple L C A).ker
      ≤ (QProofFactor.tuple (lam • L - L.comp A) C A).ker := by
    intro v hv
    have hL : L v = 0 := by
      have h := congrArg Prod.fst hv
      simpa [QProofFactor.tuple_apply] using h
    have hC : C v = 0 := by
      have h := congrArg (fun p : W × (G × G) => p.2.1) hv
      simpa [QProofFactor.tuple_apply] using h
    have hCA : C (A v) = 0 := by
      have h := congrArg (fun p : W × (G × G) => p.2.2) hv
      simpa [QProofFactor.tuple_apply] using h
    have hLA : L (A v) = 0 := by
      have h := congrArg (fun f : V →ₗ[K] W => f v) hA
      simp [LinearMap.comp_apply, hL, hC, hCA] at h
      exact h
    have hnew : (lam • L - L.comp A) v = 0 := by
      simp [LinearMap.comp_apply, hL, hLA]
    simp [QProofFactor.tuple_apply, hnew, hC, hCA]
  have h1 := LinearMap.finrank_range_add_finrank_ker (QProofFactor.tuple L C A)
  have h2 := LinearMap.finrank_range_add_finrank_ker
    (QProofFactor.tuple (lam • L - L.comp A) C A)
  have hk : Module.finrank K ↥(QProofFactor.tuple L C A).ker
      ≤ Module.finrank K ↥(QProofFactor.tuple (lam • L - L.comp A) C A).ker :=
    Submodule.finrank_mono hker
  omega

/-- **End-to-end upper bound from the abstract `(5a)` rank condition.**

Here `(5a)` is expressed as the rank equality
`finrank (range (big L C A)) = finrank (range (tuple L C A))`
(the linear-map form of `rank [LA;L;CA;C] = rank [L;CA;C]`).
The bridge `ABridge.decomp_iff_rank` turns it into the decomposition
`L.comp A = Lam.comp L + G0.comp C + G1.comp (C.comp A)`,
and then `upper_bound_of_decomp` gives the rank inequality. -/
public theorem upper_bound_of_rank_eq
    {K V W G : Type*} [Field K]
    [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    [AddCommGroup W] [Module K W] [FiniteDimensional K W]
    [AddCommGroup G] [Module K G] [FiniteDimensional K G]
    (L : V →ₗ[K] W) (C : V →ₗ[K] G) (A : V →ₗ[K] V)
    (h : Module.finrank K ↥(QProofFactor.big L C A).range
        = Module.finrank K ↥(QProofFactor.tuple L C A).range)
    (lam : K) :
    Module.finrank K ↥(QProofFactor.tuple (lam • L - L.comp A) C A).range
      ≤ Module.finrank K ↥(QProofFactor.tuple L C A).range := by
  obtain ⟨Lam, G0, G1, hA⟩ := (QProofFactor.decomp_iff_rank L C A).mp h
  exact upper_bound_of_decomp L C A Lam G0 G1 hA lam

end QProof
