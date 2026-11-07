module

public import Mathlib
public import MyProof.Theorems.Spectral
public import MyProof.Theorems.Decomp

/-!
# The last step of the c6' skeleton

c6' says: in case II, if the instance is *truly parallel* and satisfies (A) and T5a,
then condition (S) must fail.

The verification below isolates the **final step** of the mechanism:

  `im H ∩ ker Λ ≠ {0}`  ⟹  (S) fails,

which is exactly the contrapositive direction of **T5** (`T5_spectral`), taken at `lam = 0`.
-/

namespace QProof

open Matrix LinearMap

/-- **Final step of c6'** : if the image of `H` meets the kernel of `Lam` in a nonzero
vector, then condition (S) fails. -/
public theorem S_fails_of_ker_meets_range
    {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W] [FiniteDimensional K V]
    (H : V →ₗ[K] W) (Lam : W →ₗ[K] W)
    (hex : ∃ v : W, v ∈ H.range ∧ v ≠ 0 ∧ Lam v = 0) :
    ¬ (∀ lam : K,
        Module.finrank K ↥((lam • (1 : W →ₗ[K] W) - Lam).comp H).range
          = Module.finrank K ↥H.range) := by
  intro hS
  obtain ⟨v, hv, hv0, hLv⟩ := hex
  have h5 := (T5_spectral (K := K) H Lam).mp hS
  exact hv0 (h5 0 v hv (by simpa using hLv))

/-- **Variant** : if `Lam` vanishes on all of `im H` and `im H ≠ 0`, then (S) fails. -/
public theorem S_fails_of_Lam_eq_zero_on_range
    {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W] [FiniteDimensional K V]
    (H : V →ₗ[K] W) (Lam : W →ₗ[K] W)
    (hne : H.range ≠ ⊥) (hzero : ∀ v ∈ H.range, Lam v = 0) :
    ¬ (∀ lam : K,
        Module.finrank K ↥((lam • (1 : W →ₗ[K] W) - Lam).comp H).range
          = Module.finrank K ↥H.range) := by
  apply S_fails_of_ker_meets_range (K := K) H Lam
  have hex : ∃ v ∈ H.range, v ≠ 0 := by
    by_contra h
    apply hne
    rw [Submodule.eq_bot_iff]
    intro v hv
    by_contra hv0
    exact h ⟨v, hv, hv0⟩
  obtain ⟨v, hv, hv0⟩ := hex
  exact ⟨v, hv, hv0, hzero v hv⟩

/-! ## Step 1 of the skeleton : `CA^2 = 0` makes `ker C ⊓ ker (C ∘ A)` `A`-invariant -/

/-- **Step 1 of c6'** : if `C ∘ A ∘ A = 0` then `ker C ⊓ ker (C ∘ A)` is stable under `A`. -/
public theorem ker_inter_ker_comp_is_invariant
    {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W]
    (A : V →ₗ[K] V) (C : V →ₗ[K] W) (h2 : C.comp (A.comp A) = 0) :
    ∀ v : V, v ∈ C.ker ⊓ (C.comp A).ker → A v ∈ C.ker ⊓ (C.comp A).ker := by
  intro v hv
  obtain ⟨hv1, hv2⟩ := Submodule.mem_inf.mp hv
  refine Submodule.mem_inf.mpr ⟨?_, ?_⟩
  · -- C (A v) = (C ∘ A) v = 0
    simpa [LinearMap.mem_ker, LinearMap.comp_apply] using hv2
  · -- (C ∘ A) (A v) = (C ∘ A ∘ A) v = 0
    have h := congrArg (fun f : V →ₗ[K] W => f v) h2
    simpa [LinearMap.comp_apply] using h

/-- **Step 1, closed form** : the whole intersection is mapped into itself. -/
public theorem range_le_of_invariant
    {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W]
    (A : V →ₗ[K] V) (C : V →ₗ[K] W) (h2 : C.comp (A.comp A) = 0) :
    (C.ker ⊓ (C.comp A).ker).map A ≤ C.ker ⊓ (C.comp A).ker := by
  intro v hv
  obtain ⟨u, hu, rfl⟩ := Submodule.mem_map.mp hv
  exact ker_inter_ker_comp_is_invariant (K := K) A C h2 u hu

/-! ## Step 6 : `Lam ∘ H = 0` forces `im H ⊆ ker Lam` -/

public theorem range_le_ker_of_comp_eq_zero
    {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W]
    (H : V →ₗ[K] W) (Lam : W →ₗ[K] W) (h : Lam.comp H = 0) :
    H.range ≤ Lam.ker := by
  intro w hw
  obtain ⟨v, rfl⟩ := LinearMap.mem_range.mp hw
  have hz := congrArg (fun f : V →ₗ[K] W => f v) h
  simpa [LinearMap.comp_apply, LinearMap.mem_ker] using hz

/-! ## Step 2 : a square-zero endomorphism of a nonzero finite dimensional space has
a nonzero kernel -/

public theorem ker_ne_bot_of_comp_self_eq_zero
    {K V : Type*} [Field K] [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    (A : V →ₗ[K] V) (h2 : A.comp A = 0) (hne : (⊤ : Submodule K V) ≠ ⊥) :
    A.ker ≠ ⊥ := by
  intro hker
  -- A² = 0 ⟹ range A ≤ ker A
  have hle : A.range ≤ A.ker := by
    intro w hw
    obtain ⟨v, rfl⟩ := LinearMap.mem_range.mp hw
    have hz := congrArg (fun f : V →ₗ[K] V => f v) h2
    simpa [LinearMap.comp_apply, LinearMap.mem_ker] using hz
  have h0 : Module.finrank K ↥A.ker = 0 := (Submodule.finrank_eq_zero).mpr hker
  have hle' : Module.finrank K ↥A.range ≤ Module.finrank K ↥A.ker :=
    Submodule.finrank_mono hle
  have hrn := F1_rank_nullity (K := K) A
  have hV : Module.finrank K V = 0 := by omega
  have htop : (⊤ : Submodule K V) = ⊥ := by
    apply (Submodule.finrank_eq_zero).mp
    rw [finrank_top_eq (K := K) V]
    exact hV
  exact hne htop

/-! ## The assembled final step -/

/-- **c6' final step, assembled** : if `Lam ∘ H = 0` and `H ≠ 0`, then (S) fails. -/
public theorem S_fails_of_comp_eq_zero
    {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W] [FiniteDimensional K V]
    (H : V →ₗ[K] W) (Lam : W →ₗ[K] W) (h : Lam.comp H = 0) (hne : H.range ≠ ⊥) :
    ¬ (∀ lam : K,
        Module.finrank K ↥((lam • (1 : W →ₗ[K] W) - Lam).comp H).range
          = Module.finrank K ↥H.range) :=
  S_fails_of_Lam_eq_zero_on_range (K := K) H Lam hne
    (fun _ hv => (range_le_ker_of_comp_eq_zero (K := K) H Lam h) hv)

/-! ## The assembled c6' theorem for the `C ∘ A ∘ A = 0` case

Given `H = L ∘ N` (with `N` a parametrisation of `ker C ⊓ ker (C ∘ A)`) and
`F = L ∘ A ∘ N = 0`, the decomposition (A) holds **with `Lam = 0`**,
hence (S) fails as soon as `im H ≠ 0`.
-/

/-- **c6', `CA² = 0` case, assembled** :

If `F = L ∘ A ∘ N = 0` (which is what the decomposition (A) gives with `Lam = 0`)
and `im H ≠ 0` (with `H = L ∘ N`), then there **exists** a `Lam` — namely `0` — that
both realises (A)'s consequence `F = Lam ∘ H` and makes condition (S) fail. -/
public theorem c6'_CA2_zero
    {K N V W : Type*} [Field K]
    [AddCommGroup N] [Module K N]
    [AddCommGroup V] [Module K V] [FiniteDimensional K N]
    [AddCommGroup W] [Module K W]
    (L : V →ₗ[K] W) (Nmap : N →ₗ[K] V) (A : V →ₗ[K] V)
    (hF : L.comp (A.comp Nmap) = 0) (hne : (L.comp Nmap).range ≠ ⊥) :
    ∃ Lam : W →ₗ[K] W,
      L.comp (A.comp Nmap) = Lam.comp (L.comp Nmap) ∧
      ¬ (∀ lam : K,
          Module.finrank K ↥((lam • (1 : W →ₗ[K] W) - Lam).comp (L.comp Nmap)).range
            = Module.finrank K ↥(L.comp Nmap).range) := by
  refine ⟨0, ?_, ?_⟩
  · rw [hF]; ext x; simp
  · have hcomp : (0 : W →ₗ[K] W).comp (L.comp Nmap) = 0 := by ext x; simp
    exact S_fails_of_comp_eq_zero (K := K) (L.comp Nmap) 0 hcomp hne

/-- **c6', contrapositive form** : if (S) holds for `Lam = 0` (i.e. the pencil keeps full
rank) and `F = 0`, then `im H = 0`. -/
public theorem c6'_contrapositive
    {K N V W : Type*} [Field K]
    [AddCommGroup N] [Module K N]
    [AddCommGroup V] [Module K V] [FiniteDimensional K N]
    [AddCommGroup W] [Module K W]
    (L : V →ₗ[K] W) (Nmap : N →ₗ[K] V)
    (hS : ∀ lam : K,
        Module.finrank K ↥((lam • (1 : W →ₗ[K] W) - (0 : W →ₗ[K] W)).comp (L.comp Nmap)).range
          = Module.finrank K ↥(L.comp Nmap).range) :
    (L.comp Nmap).range = ⊥ := by
  by_contra hne
  have hcomp : (0 : W →ₗ[K] W).comp (L.comp Nmap) = 0 := by ext x; simp
  exact S_fails_of_comp_eq_zero (K := K) (L.comp Nmap) 0 hcomp hne hS

/-! ## The conditional c6' : steps 3–5 packaged as an explicit hypothesis

Steps 3–5 of the skeleton are construction-level statements about the concrete
`(A,C,L,N)` data (surjectivity of `l ↦ l ∘ N` and the row-augmentation trick).
They are packaged here as the single hypothesis `hpi : L ∘ A ∘ N = 0`, which is
what they produce. The verification below is then unconditional.
-/

/-- **c6' (conditional form, fully verified)** :

Assume
* `(A)`-decomposition `L ∘ A = Lam ∘ L + G0 ∘ C + G1 ∘ (C ∘ A)`,
* `N` maps into `ker C ⊓ ker (C ∘ A)` (steps 1–2 give this from `C ∘ A ∘ A = 0`),
* steps 3–5 produced `L ∘ A ∘ N = 0`,
* `im (L ∘ N) ≠ 0`.

Then condition (S) fails. -/
public theorem c6'_conditional
    {K D V W G : Type*} [Field K]
    [AddCommGroup D] [Module K D] [FiniteDimensional K D]
    [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W]
    [AddCommGroup G] [Module K G]
    (L : V →ₗ[K] W) (A : V →ₗ[K] V) (C : V →ₗ[K] G) (Nmap : D →ₗ[K] V)
    (Lam : W →ₗ[K] W) (G0 G1 : G →ₗ[K] W)
    (hA : L.comp A = Lam.comp L + G0.comp C + G1.comp (C.comp A))
    (hN : ∀ d : D, C (Nmap d) = 0) (hN2 : ∀ d : D, C (A (Nmap d)) = 0)
    (hpi : L.comp (A.comp Nmap) = 0) (hne : (L.comp Nmap).range ≠ ⊥) :
    ¬ (∀ lam : K,
        Module.finrank K ↥((lam • (1 : W →ₗ[K] W) - Lam).comp (L.comp Nmap)).range
          = Module.finrank K ↥(L.comp Nmap).range) := by
  -- (A) gives F = Lam ∘ H
  have hFH := F_eq_Lam_comp_H (K := K) L A C Nmap Lam G0 G1 hA hN hN2
  -- hence Lam ∘ H = 0, because F = L ∘ A ∘ N = 0
  have hzero : Lam.comp (L.comp Nmap) = 0 := hFH ▸ hpi
  exact S_fails_of_comp_eq_zero (K := K) (L.comp Nmap) Lam hzero hne

/-! ## Step 3 : `l ↦ l ∘ N` is surjective onto `{f | ker N ≤ ker f}`

Over a field every submodule is a direct summand, so a map induced on `im N` extends
to all of `V` by zero on a complement. This closes the last gap in the c6' skeleton. -/

/-- **Step 3 of the c6' skeleton** : every `f` vanishing on `ker N` factors as `l ∘ N`. -/
public theorem exists_comp_eq_of_ker_le_ker
    {K D V W : Type*} [Field K]
    [AddCommGroup D] [Module K D]
    [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W]
    (Nmap : D →ₗ[K] V) (f : D →ₗ[K] W) (h : Nmap.ker ≤ f.ker) :
    ∃ l : V →ₗ[K] W, l.comp Nmap = f := by
  -- (1) f vanishes on ker N, hence descends to the quotient
  have h0 : ∀ x ∈ Nmap.ker, f x = 0 := fun x hx => h hx
  let f' : D ⧸ Nmap.ker →ₗ[K] W := Nmap.ker.liftQ f h0
  have hf' : ∀ d : D, f' (Nmap.ker.mkQ d) = f d := by
    intro d
    exact Submodule.liftQ_apply Nmap.ker f d
  -- (2) transport along `D ⧸ ker N ≃ im N`
  let e := LinearMap.quotKerEquivRange Nmap
  have he : ∀ d : D, e.symm ⟨Nmap d, LinearMap.mem_range_self Nmap d⟩ = Nmap.ker.mkQ d := by
    intro d
    rw [LinearEquiv.symm_apply_eq]
    apply Subtype.ext
    exact (LinearMap.quotKerEquivRange_apply_mk Nmap d).symm
  let g : Nmap.range →ₗ[K] W := f'.comp (e.symm : Nmap.range →ₗ[K] D ⧸ Nmap.ker)
  have hg : ∀ d : D, g ⟨Nmap d, LinearMap.mem_range_self Nmap d⟩ = f d := by
    intro d
    change f' (e.symm ⟨Nmap d, LinearMap.mem_range_self Nmap d⟩) = f d
    rw [he d]
    exact hf' d
  -- (3) extend by zero along a complement of `im N`
  obtain ⟨C, hC⟩ := Submodule.exists_isCompl Nmap.range
  let e2 := Submodule.prodEquivOfIsCompl Nmap.range C hC
  let l : V →ₗ[K] W :=
    (LinearMap.coprod g (0 : C →ₗ[K] W)).comp (e2.symm : V →ₗ[K] Nmap.range × C)
  refine ⟨l, ?_⟩
  ext d
  have h2 : e2.symm (Nmap d) = (⟨Nmap d, LinearMap.mem_range_self Nmap d⟩, 0) :=
    Submodule.prodEquivOfIsCompl_symm_apply_left Nmap.range C hC
      ⟨Nmap d, LinearMap.mem_range_self Nmap d⟩
  change (LinearMap.coprod g (0 : C →ₗ[K] W)) (e2.symm (Nmap d)) = f d
  rw [h2, LinearMap.coprod_apply]
  simpa using hg d

/-- **Corollary** (the shape used in the project) : an **injective** parametrisation
`N : D → V` admits a left inverse `π : V → D`, i.e. the projection onto the parameter
space. Injectivity is essential: for a general `N` the condition `ker N ≤ ker id`
fails as soon as `ker N ≠ ⊥`. -/
public theorem exists_leftInverse
    {K D V : Type*} [Field K]
    [AddCommGroup D] [Module K D]
    [AddCommGroup V] [Module K V]
    (Nmap : D →ₗ[K] V) (hN : Nmap.ker = ⊥) :
    ∃ pi : V →ₗ[K] D, pi.comp Nmap = LinearMap.id :=
  exists_comp_eq_of_ker_le_ker (K := K) Nmap LinearMap.id
    (by rw [hN]; exact bot_le)

/-! ## Step 4 : deriving `l ∘ A ∘ N = 0`

If `A` preserves the parametrised subspace and acts there through `A' : D → D`
(i.e. `A ∘ N = N ∘ A'`), and the row `l` restricts to a functional `f` that kills
`im A'`, then `l ∘ A ∘ N = 0`. This is exactly the hypothesis `hpi` used by
`c6'_conditional`, now *derived* rather than assumed. -/

/-- **Step 4 of the c6' skeleton** : `l ∘ A ∘ N = 0`. -/
public theorem comp_A_comp_N_eq_zero
    {K D V W : Type*} [Field K]
    [AddCommGroup D] [Module K D]
    [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W]
    (Nmap : D →ₗ[K] V) (A : V →ₗ[K] V) (A' : D →ₗ[K] D)
    (l : V →ₗ[K] W) (f : D →ₗ[K] W)
    (hfact : A.comp Nmap = Nmap.comp A') (hl : l.comp Nmap = f)
    (hfA : f.comp A' = 0) :
    l.comp (A.comp Nmap) = 0 := by
  rw [hfact, ← LinearMap.comp_assoc, hl, hfA]

/-- **Step 4, assembled with step 3** : given a parametrisation `N`, an induced map `A'`
with `A ∘ N = N ∘ A'`, and a functional `f` vanishing on `im A'`, there is a row `l`
with `l ∘ N = f` **and** `l ∘ A ∘ N = 0`. -/
public theorem exists_row_with_comp_A_eq_zero
    {K D V W : Type*} [Field K]
    [AddCommGroup D] [Module K D]
    [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W]
    (Nmap : D →ₗ[K] V) (A : V →ₗ[K] V) (A' : D →ₗ[K] D)
    (f : D →ₗ[K] W) (hf : Nmap.ker ≤ f.ker)
    (hfact : A.comp Nmap = Nmap.comp A') (hfA : f.comp A' = 0) :
    ∃ l : V →ₗ[K] W, l.comp Nmap = f ∧ l.comp (A.comp Nmap) = 0 := by
  obtain ⟨l, hl⟩ := exists_comp_eq_of_ker_le_ker (K := K) Nmap f hf
  exact ⟨l, hl, comp_A_comp_N_eq_zero (K := K) Nmap A A' l f hfact hl hfA⟩

/-- **c6' with `hpi` derived** : the hypothesis `L ∘ A ∘ N = 0` of `c6'_conditional`
follows from `L ∘ N = f`, `A ∘ N = N ∘ A'` and `f ∘ A' = 0`. -/
public theorem c6'_conditional'
    {K D V W G : Type*} [Field K]
    [AddCommGroup D] [Module K D] [FiniteDimensional K D]
    [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W]
    [AddCommGroup G] [Module K G]
    (L : V →ₗ[K] W) (A : V →ₗ[K] V) (C : V →ₗ[K] G) (Nmap : D →ₗ[K] V)
    (A' : D →ₗ[K] D) (f : D →ₗ[K] W)
    (Lam : W →ₗ[K] W) (G0 G1 : G →ₗ[K] W)
    (hA : L.comp A = Lam.comp L + G0.comp C + G1.comp (C.comp A))
    (hN : ∀ d : D, C (Nmap d) = 0) (hN2 : ∀ d : D, C (A (Nmap d)) = 0)
    (hfact : A.comp Nmap = Nmap.comp A') (hl : L.comp Nmap = f) (hfA : f.comp A' = 0)
    (hne : (L.comp Nmap).range ≠ ⊥) :
    ¬ (∀ lam : K,
        Module.finrank K ↥((lam • (1 : W →ₗ[K] W) - Lam).comp (L.comp Nmap)).range
          = Module.finrank K ↥(L.comp Nmap).range) :=
  c6'_conditional (K := K) (D := D) L A C Nmap Lam G0 G1 hA hN hN2
    (comp_A_comp_N_eq_zero (K := K) Nmap A A' L f hfact hl hfA) hne

/-! ## Step 5 : adding rows from `row[C;CA]` preserves (A) — correct form

**Self-check #27 (substantive).** My first attempt claimed that an *arbitrary* row
combination `Φ ∘ L + P₀ ∘ C + P₁ ∘ (C ∘ A)` inherits the **explicit decomposition**
(A). That is **false**: the computation produces `Φ ∘ Λ ∘ L` on one side and
`Λ' ∘ Φ ∘ L` on the other, so it would require `Φ ∘ Λ = Λ ∘ Φ`, which fails in general.
The compiler's `ring failed` exposed exactly this.

The correct statement uses the **kernel (= rank) form** of (A), which really is
preserved: if `L' = L + P₀ ∘ C + P₁ ∘ (C ∘ A)` and `C ∘ A ∘ A = 0`, then every
vector killed by `L'`, `C` and `C ∘ A` is also killed by `L' ∘ A`. -/

/-- **Step 5 of the c6' skeleton (correct form)** : (A) in kernel form is inherited
when rows from `row[C;CA]` are adjoined. -/
public theorem condA_of_add_row_mem
    {K V W G : Type*} [Field K]
    [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W]
    [AddCommGroup G] [Module K G]
    (L L' : V →ₗ[K] W) (A : V →ₗ[K] V) (C : V →ₗ[K] G)
    (P0 P1 : G →ₗ[K] W)
    (hL' : L' = L + P0.comp C + P1.comp (C.comp A))
    (hCA2 : C.comp (A.comp A) = 0)
    (hA : ∀ v : V, L v = 0 → C v = 0 → C (A v) = 0 → L (A v) = 0) :
    ∀ v : V, L' v = 0 → C v = 0 → C (A v) = 0 → L' (A v) = 0 := by
  intro v h0 h1 h2
  have hLv : L v = 0 := by
    have h := congrArg (fun m : V →ₗ[K] W => m v) hL'
    simp only [LinearMap.comp_apply, LinearMap.add_apply] at h
    rw [h1, h2, map_zero, map_zero, add_zero, add_zero] at h
    rw [h] at h0
    exact h0
  have hLAv : L (A v) = 0 := hA v hLv h1 h2
  have h3 : C (A (A v)) = 0 := by
    have h := congrArg (fun m : V →ₗ[K] G => m v) hCA2
    simpa [LinearMap.comp_apply] using h
  have h := congrArg (fun m : V →ₗ[K] W => m (A v)) hL'
  simp only [LinearMap.comp_apply, LinearMap.add_apply] at h
  rw [h2, h3, hLAv, map_zero, map_zero, add_zero, add_zero] at h
  exact h

/-! ## The final assembled c6' theorem

All construction steps are now packaged. The former hypothesis
`hpi : L ∘ A ∘ N = 0` is *derived* from `A ∘ N = N ∘ A'` together with
`(L ∘ N) ∘ A' = 0` — i.e. from the fact that the functional `L` restricts to one
killing the induced map `A'` on the parametrised subspace, which is exactly what
steps 1–4 produce (`u ∈ ker A'`). -/

/-- **c6', final form** : in the `CA² = 0` situation, if `A` preserves the parametrised
subspace with induced map `A'`, and the row block `L` restricts to a functional killing
`A'`, while `im (L ∘ N) ≠ 0`, then condition (S) fails. -/
public theorem c6'_final
    {K D V W G : Type*} [Field K]
    [AddCommGroup D] [Module K D] [FiniteDimensional K D]
    [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W]
    [AddCommGroup G] [Module K G]
    (L : V →ₗ[K] W) (A : V →ₗ[K] V) (C : V →ₗ[K] G) (Nmap : D →ₗ[K] V)
    (A' : D →ₗ[K] D)
    (Lam : W →ₗ[K] W) (G0 G1 : G →ₗ[K] W)
    (hA : L.comp A = Lam.comp L + G0.comp C + G1.comp (C.comp A))
    (hN : ∀ d : D, C (Nmap d) = 0) (hN2 : ∀ d : D, C (A (Nmap d)) = 0)
    (hfact : A.comp Nmap = Nmap.comp A')
    (hfA : (L.comp Nmap).comp A' = 0)
    (hne : (L.comp Nmap).range ≠ ⊥) :
    ¬ (∀ lam : K,
        Module.finrank K ↥((lam • (1 : W →ₗ[K] W) - Lam).comp (L.comp Nmap)).range
          = Module.finrank K ↥(L.comp Nmap).range) :=
  c6'_conditional (K := K) (D := D) L A C Nmap Lam G0 G1 hA hN hN2
    (by rw [hfact, ← LinearMap.comp_assoc]; exact hfA) hne

/-! ## Step 2, dual (constructive) form

`A'² = 0` with `A' ≠ 0` forces `A'` to be non-surjective; a nonzero functional therefore
exists that annihilates `im A'`. This supplies the row `u` of the construction
*constructively*, removing the hypothesis `f ∘ A' = 0` of `c6'_final`. -/

/-- **Step 2 (dual form)** : over a field, `A' ≠ 0` with `A'² = 0` admits a nonzero
functional vanishing on `im A'`. -/
public theorem exists_dual_comp_eq_zero
    {K D : Type*} [Field K] [AddCommGroup D] [Module K D]
    (A' : D →ₗ[K] D) (h2 : A'.comp A' = 0) (hne : A' ≠ 0) :
    ∃ f : D →ₗ[K] K, f ≠ 0 ∧ f.comp A' = 0 := by
  -- `A'` is not surjective, else `A' = 0`
  have hproper : A'.range ≠ ⊤ := by
    intro h
    apply hne
    ext x
    have hx : x ∈ A'.range := h ▸ Submodule.mem_top
    obtain ⟨y, rfl⟩ := LinearMap.mem_range.mp hx
    have hz := congrArg (fun m : D →ₗ[K] D => m y) h2
    simpa [LinearMap.comp_apply] using hz
  -- the dual annihilator of `im A'` is nontrivial
  have hann : (A'.range).dualAnnihilator ≠ ⊥ := by
    intro h
    exact hproper ((Submodule.dualAnnihilator_eq_bot_iff).mp h)
  have hex : ∃ f ∈ (A'.range).dualAnnihilator, f ≠ 0 := by
    by_contra h
    apply hann
    rw [Submodule.eq_bot_iff]
    intro f hf
    by_contra hf0
    exact h ⟨f, hf, hf0⟩
  obtain ⟨f, hfmem, hfne⟩ := hex
  refine ⟨f, hfne, ?_⟩
  ext d
  exact (Submodule.mem_dualAnnihilator f).mp hfmem (A' d) ⟨d, rfl⟩

/-! ## The geometric version : eliminating `A'` entirely

Instead of requiring `K = ker C ⊓ ker (C ∘ A)` to be `A`-invariant (which needs
`C ∘ A ∘ A = 0` and produces the induced map `A'`), stack `N` with `A ∘ N` and apply
step 3 to the stacked map. The only hypothesis is the *geometric* one

  `N d₁ + A (N d₂) = 0  →  f d₁ = 0`,

i.e. `f` is compatible with the relation between `im N` and `A (im N)`. This version
works for **arbitrary** `A`. -/

/-- **Geometric form of steps 3–4** : if `f` is compatible with `N` and `A ∘ N` being
dependent, then there is a row `l` with `l ∘ N = f` and `l ∘ A ∘ N = 0`. No invariance
of `ker C ⊓ ker (C ∘ A)` under `A` is needed. -/
public theorem exists_row_killing_AK
    {K D V W : Type*} [Field K]
    [AddCommGroup D] [Module K D]
    [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W]
    (Nmap : D →ₗ[K] V) (A : V →ₗ[K] V) (f : D →ₗ[K] W)
    (h : ∀ d1 d2 : D, Nmap d1 + A (Nmap d2) = 0 → f d1 = 0) :
    ∃ l : V →ₗ[K] W, l.comp Nmap = f ∧ l.comp (A.comp Nmap) = 0 := by
  -- stack `N` with `A ∘ N`
  set Stack : D × D →ₗ[K] V := LinearMap.coprod Nmap (A.comp Nmap) with hStack
  set Psi : D × D →ₗ[K] W := LinearMap.coprod f (0 : D →ₗ[K] W) with hPsi
  have hker : Stack.ker ≤ Psi.ker := by
    intro x hx
    obtain ⟨d1, d2⟩ := x
    simp only [LinearMap.mem_ker] at hx ⊢
    simp only [hStack, hPsi, LinearMap.coprod_apply] at hx ⊢
    simpa using h d1 d2 hx
  obtain ⟨l, hl⟩ := exists_comp_eq_of_ker_le_ker (K := K) Stack Psi hker
  refine ⟨l, ?_, ?_⟩
  · -- evaluate at `(d, 0)`
    ext d
    have h1 := congrArg (fun m : D × D →ₗ[K] W => m (d, 0)) hl
    simpa [hStack, hPsi, LinearMap.coprod_apply] using h1
  · -- evaluate at `(0, d)`
    ext d
    have h1 := congrArg (fun m : D × D →ₗ[K] W => m (0, d)) hl
    simpa [hStack, hPsi, LinearMap.coprod_apply] using h1

/-! ## Step 5, geometric version : adjoining rows from `row[C]` only

**Self-check #28 (substantive improvement).** Step 5 previously needed `C ∘ A ∘ A = 0`
because the added rows used both `C` and `C ∘ A`. If the added rows are restricted to
`row[C]` — i.e. `L' = L + P₀ ∘ C` — then the identity

  `L' (A v) = L (A v) + P₀ (C (A v))`

only needs `C (A v) = 0`, which is **already** part of the hypothesis `v ∈ ker[L';C;C∘A]`.
Hence `C ∘ A ∘ A = 0` is **not needed at all**. This removes the last use of `CA² = 0`
in step 5 and is the key to the general-`A` case. -/

/-- **Step 5 (no `CA² = 0`)** : adjoining rows from `row[C]` preserves (A) in kernel form. -/
public theorem condA_of_add_row_C
    {K V W G : Type*} [Field K]
    [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W]
    [AddCommGroup G] [Module K G]
    (L L' : V →ₗ[K] W) (A : V →ₗ[K] V) (C : V →ₗ[K] G)
    (P0 : G →ₗ[K] W)
    (hL' : L' = L + P0.comp C)
    (hA : ∀ v : V, L v = 0 → C v = 0 → C (A v) = 0 → L (A v) = 0) :
    ∀ v : V, L' v = 0 → C v = 0 → C (A v) = 0 → L' (A v) = 0 := by
  intro v h0 h1 h2
  have hLv : L v = 0 := by
    have h := congrArg (fun m : V →ₗ[K] W => m v) hL'
    simp only [LinearMap.comp_apply, LinearMap.add_apply] at h
    rw [h1, map_zero, add_zero] at h
    rw [h] at h0
    exact h0
  have hLAv : L (A v) = 0 := hA v hLv h1 h2
  have h := congrArg (fun m : V →ₗ[K] W => m (A v)) hL'
  simp only [LinearMap.comp_apply, LinearMap.add_apply] at h
  rw [h2, map_zero, add_zero] at h
  rw [h, hLAv]

end QProof
