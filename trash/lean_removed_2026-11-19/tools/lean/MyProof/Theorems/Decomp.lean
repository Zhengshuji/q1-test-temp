module

public import Mathlib
public import MyProof.Foundations.Basic

/-!
# From the decomposition (A) to `F = Lam ∘ H`

Condition (A) provides linear maps `Lam`, `G0`, `G1` with

  `L ∘ A = Lam ∘ L + G0 ∘ C + G1 ∘ (C ∘ A)`.

Right-composing with a parametrisation `N` of `ker C ⊓ ker (C ∘ A)` kills the last two
terms and yields the pencil relation `F = Lam ∘ H` used throughout the project.
-/

namespace QProof

open Matrix LinearMap

/-- **From (A) to `F = Lam ∘ H`** : if `N` maps into `ker C ⊓ ker (C ∘ A)` and
`L ∘ A = Lam ∘ L + G0 ∘ C + G1 ∘ (C ∘ A)`, then `L ∘ A ∘ N = Lam ∘ (L ∘ N)`. -/
public theorem F_eq_Lam_comp_H
    {K D V W G : Type*} [Field K]
    [AddCommGroup D] [Module K D]
    [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W]
    [AddCommGroup G] [Module K G]
    (L : V →ₗ[K] W) (A : V →ₗ[K] V) (C : V →ₗ[K] G) (Nmap : D →ₗ[K] V)
    (Lam : W →ₗ[K] W) (G0 G1 : G →ₗ[K] W)
    (hA : L.comp A = Lam.comp L + G0.comp C + G1.comp (C.comp A))
    (hN : ∀ d : D, C (Nmap d) = 0) (hN2 : ∀ d : D, C (A (Nmap d)) = 0) :
    L.comp (A.comp Nmap) = Lam.comp (L.comp Nmap) := by
  ext d
  have h := congrArg (fun f : V →ₗ[K] W => f (Nmap d)) hA
  simp only [LinearMap.comp_apply, LinearMap.add_apply] at h
  simp only [LinearMap.comp_apply]
  rw [h, hN d, hN2 d]
  simp

/-- **Corollary** : the same identity in the `range` form, i.e. `im F ⊆ im Lam` for the
map version, and `F.range = (Lam ∘ H).range`. -/
public theorem F_range_eq
    {K D V W G : Type*} [Field K]
    [AddCommGroup D] [Module K D]
    [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W]
    [AddCommGroup G] [Module K G]
    (L : V →ₗ[K] W) (A : V →ₗ[K] V) (C : V →ₗ[K] G) (Nmap : D →ₗ[K] V)
    (Lam : W →ₗ[K] W) (G0 G1 : G →ₗ[K] W)
    (hA : L.comp A = Lam.comp L + G0.comp C + G1.comp (C.comp A))
    (hN : ∀ d : D, C (Nmap d) = 0) (hN2 : ∀ d : D, C (A (Nmap d)) = 0) :
    (L.comp (A.comp Nmap)).range = (Lam.comp (L.comp Nmap)).range := by
  rw [F_eq_Lam_comp_H (K := K) L A C Nmap Lam G0 G1 hA hN hN2]

end QProof
