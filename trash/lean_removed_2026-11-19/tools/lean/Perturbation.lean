import MyProof.PVal

/-!
# Perturbation

Formalizes the one-line lemma behind the `μ = 1` criterion for the `(3,1)` layer
(see `proof/rho1_layer/rho3c1_spectral.md`, Lemma 3 / Theorem 5).

Setting: `T : V →ₗ[K] V` is the "fixed part" (`T` in the layer coordinates), `a : V` and
`φ : V →ₗ[K] K` (playing the role of `aᵀ`) give the **rank-one perturbation**

  `P s := T + φ.smulRight s`,   i.e.   `x ↦ T x + φ x • s`.

(Careful with the direction: the perturbation is `s aᵀ`, i.e. `x ↦ φ(x) • s`, *not* `a sᵀ`.)

**Lemma 3.** If `φ v = 0` then `P s v = T v` for every `s`; hence if `T v = λ • v` then
`P s v = λ • v`.  This is what makes "`T` has an eigenvector in `ker φ`" block every choice
of `s`.
-/

namespace PRec

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- The rank-one perturbation `P s = T + φ.smulRight s`, `x ↦ T x + φ x • s`. -/
def perturb (T : V →ₗ[K] V) (φ : V →ₗ[K] K) (s : V) : V →ₗ[K] V :=
  T + φ.smulRight s

/-- **Lemma 3**: on `ker φ` the perturbation does nothing. -/
theorem perturb_eq_of_mem_ker (T : V →ₗ[K] V) (φ : V →ₗ[K] K) (s v : V) (hv : φ v = 0) :
    perturb T φ s v = T v := by
  simp [perturb, LinearMap.add_apply, LinearMap.smulRight_apply, hv]

/-- **Lemma 3 (eigenvector form)**: a `T`-eigenvector in `ker φ` stays an eigenvector of
every `P s`, with the *same* eigenvalue. -/
theorem perturb_eigen_of_mem_ker (T : V →ₗ[K] V) (φ : V →ₗ[K] K) (s v : V) (lam : K)
    (hv : φ v = 0) (hT : T v = lam • v) :
    perturb T φ s v = lam • v := by
  rw [perturb_eq_of_mem_ker T φ s v hv, hT]

/-- Consequently: if `T` has a nonzero eigenvector in `ker φ` with eigenvalue `lam`, then for
**every** `s` the map `P s` has that same nonzero eigenvector.  (In the application, `φ = aᵀ` and
the eigenvector is orthogonal to `a`, which is exactly the hypothesis of Theorem 5.) -/
theorem exists_eigenvector_forall_s (T : V →ₗ[K] V) (φ : V →ₗ[K] K) (v : V) (lam : K)
    (hv : φ v = 0) (hT : T v = lam • v) :
    ∀ s : V, perturb T φ s v = lam • v :=
  fun s => perturb_eigen_of_mem_ker T φ s v lam hv hT


-- (Auxiliary dimension count used in Theorem 5's `⟹` direction:
-- in a 3-dimensional space, a 2-dimensional subspace meets the hyperplane `ker φ`
-- (`φ ≠ 0`) nontrivially, since `dim (U ⊓ ker φ) ≥ 2 + 2 - 3 = 1`.
-- Lean formalization attempted but not completed: the API names
-- `Submodule.eq_bot_or_top` / `Submodule.finrank_inf_add_finrank_sup` used were wrong,
-- and the workaround via the restricted map `φ.comp U.subtype` needs the kernel as a
-- submodule of `↥U`, a different type from `U ⊓ ker φ`. Left for later.)



-- (The `2`-dim-meets-hyperplane step of Theorem 5's `⟹` direction is a standard
-- dimension count `dim(U ∩ ker φ) ≥ 2 + 2 - 3 = 1`; it is not formalized here.)


/-- **Rank-two version** (the `μ = 2` case): if both functionals vanish on `v`, the rank-two
perturbation `T + φ₁.smulRight s₁ + φ₂.smulRight s₂` also fixes `v`. -/
theorem perturb2_eigen_of_mem_ker (T : V →ₗ[K] V) (φ₁ φ₂ : V →ₗ[K] K) (s₁ s₂ v : V) (lam : K)
    (h₁ : φ₁ v = 0) (h₂ : φ₂ v = 0) (hT : T v = lam • v) :
    (T + φ₁.smulRight s₁ + φ₂.smulRight s₂) v = lam • v := by
  simp [LinearMap.add_apply, LinearMap.smulRight_apply, h₁, h₂, hT]

end PRec
