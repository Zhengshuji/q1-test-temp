import Mathlib

/-!
# PRecursion

Machine-checked part of the one-step recursion for
`P(A,B,S) = min { dim U | S ≤ U, A U ⊆ U + B }`.

Reduced form: `Φ : V →ₗ[K] V`, submodules `C, T ⊆ V`; `U` is **admissible** iff `T ≤ U` and
`Φ U ≤ U ⊔ C`.  With `M = T ⊔ C`, `π : V → V ⧸ M`, `T' = π (Φ T)`, `C' = π (Φ M)` and
`Φ' = induced Φ M`, the one-step recursion is

    P(T, C, Φ) = dim T + P(T', C', Φ').

Machine-checked here:
* `finrank_map_mkQ_add`   : `dim (π U) + dim M = dim (U ⊔ M)`
* `dim_lower_quotient`    : the `(≥)` half, `dim T + dim (π U) ≤ dim U`
* `induced`               : `Φ'` is well defined (it factors through `V ⧸ M`)
* `admissible_image`      : feasibility descends to the quotient instance
* `exists_section`        : every quotient of a vector space has a linear section
* `section_image`         : the lifted copy `s '' U'` maps onto `U'` and meets `M` trivially

Build: `cd ~/WorkSpace/lean4/MyProof && lake env lean MyProof/PRecursion.lean`
-/
namespace PRec

open Submodule

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V] [FiniteDimensional K V]

/-- The canonical linear equivalence `comap U.subtype M ≃ U ⊓ M`. -/
noncomputable def comapSubtypeEquiv (U M : Submodule K V) :
    ↥(Submodule.comap U.subtype M) ≃ₗ[K] ↥(U ⊓ M) where
  toFun x := ⟨x.1.1, x.1.2, x.2⟩
  invFun y := ⟨⟨y.1, y.2.1⟩, y.2.2⟩
  left_inv x := by ext; rfl
  right_inv y := by ext; rfl
  map_add' x y := by ext; rfl
  map_smul' a x := by ext; rfl

/-- `dim (π U) + dim M = dim (U ⊔ M)`. -/
theorem finrank_map_mkQ_add (U M : Submodule K V) :
    Module.finrank K ↥(Submodule.map M.mkQ U) + Module.finrank K ↥M
      = Module.finrank K ↥(U ⊔ M) := by
  have h := LinearMap.finrank_range_add_finrank_ker ((Submodule.mkQ M).domRestrict U)
  rw [LinearMap.range_domRestrict, LinearMap.ker_domRestrict, Submodule.ker_mkQ] at h
  have he : Module.finrank K ↥(Submodule.comap U.subtype M)
      = Module.finrank K ↥(U ⊓ M) :=
    LinearEquiv.finrank_eq (comapSubtypeEquiv U M)
  rw [he] at h
  have hs := Submodule.finrank_sup_add_finrank_inf_eq U M
  linarith [h, hs]

/-- **Dimension half of the recursion**: `T ≤ U`, `T ≤ M` imply `dim T + dim (π U) ≤ dim U`. -/
theorem dim_lower_quotient (T U M : Submodule K V) (hTU : T ≤ U) (hTM : T ≤ M) :
    Module.finrank K ↥T + Module.finrank K ↥(Submodule.map M.mkQ U)
      ≤ Module.finrank K ↥U := by
  have h1 := finrank_map_mkQ_add U M
  have h2 : Module.finrank K ↥T + Module.finrank K ↥(U ⊔ M)
      ≤ Module.finrank K ↥U + Module.finrank K ↥M := by
    have hsplit := Submodule.finrank_sup_add_finrank_inf_eq U M
    have hle : Module.finrank K ↥T ≤ Module.finrank K ↥(U ⊓ M) :=
      Submodule.finrank_mono (le_inf hTU hTM)
    linarith [hsplit, hle]
  linarith [h1, h2]

/-- The trivial subspace is admissible when `T = ⊥` (base case). -/
theorem bot_admissible (C : Submodule K V) (Φ : V →ₗ[K] V) :
    (⊥ : Submodule K V) ≤ ⊥ ∧
      Submodule.map Φ (⊥ : Submodule K V) ≤ (⊥ : Submodule K V) ⊔ C := by
  constructor
  · exact le_rfl
  · simp

/-- The map induced by `Φ` on `V ⧸ M`, with values in `(V ⧸ M) ⧸ C'`, `C' = π (Φ M)`.
Well defined because `Φ` maps `M` into the preimage of `C'`. -/
noncomputable def induced (Φ : V →ₗ[K] V) (M : Submodule K V) :
    V ⧸ M →ₗ[K] (V ⧸ M) ⧸ Submodule.map M.mkQ (Submodule.map Φ M) :=
  Submodule.liftQ M
    ((Submodule.map M.mkQ (Submodule.map Φ M)).mkQ.comp (M.mkQ.comp Φ))
    (by
      intro m hm
      rw [LinearMap.mem_ker, LinearMap.comp_apply, LinearMap.comp_apply]
      have hmem : (Submodule.mkQ M) (Φ m) ∈ Submodule.map M.mkQ (Submodule.map Φ M) :=
        Submodule.mem_map_of_mem (Submodule.mem_map_of_mem hm)
      have hker : (Submodule.mkQ M) (Φ m) ∈
          (Submodule.mkQ (Submodule.map M.mkQ (Submodule.map Φ M))).ker := by
        rw [Submodule.ker_mkQ]
        exact hmem
      exact LinearMap.mem_ker.mp hker)

/-- **Feasibility descends to the quotient instance.** -/
theorem admissible_image (Φ : V →ₗ[K] V) (C T U : Submodule K V) (hTU : T ≤ U)
    (hU : Submodule.map Φ U ≤ U ⊔ C) :
    Submodule.map (T ⊔ C).mkQ (Submodule.map Φ T) ≤ Submodule.map (T ⊔ C).mkQ U ∧
    Submodule.map (induced Φ (T ⊔ C)) (Submodule.map (T ⊔ C).mkQ U) ≤
      Submodule.map (Submodule.map (T ⊔ C).mkQ (Submodule.map Φ (T ⊔ C))).mkQ
        (Submodule.map (T ⊔ C).mkQ U ⊔ Submodule.map (T ⊔ C).mkQ (Submodule.map Φ (T ⊔ C))) := by
  have hC : Submodule.map (T ⊔ C).mkQ C = ⊥ := by
    rw [eq_bot_iff]
    intro x hx
    rw [Submodule.mem_bot]
    obtain ⟨c, hc, rfl⟩ := Submodule.mem_map.mp hx
    have hmem : c ∈ (T ⊔ C).mkQ.ker := by
      rw [Submodule.ker_mkQ]
      exact (le_sup_right : C ≤ T ⊔ C) hc
    exact LinearMap.mem_ker.mp hmem
  constructor
  · have h1 : Submodule.map (T ⊔ C).mkQ (Submodule.map Φ T) ≤ Submodule.map (T ⊔ C).mkQ (U ⊔ C) :=
      Submodule.map_mono (le_trans (Submodule.map_mono hTU) hU)
    rw [Submodule.map_sup, hC, sup_bot_eq] at h1
    exact h1
  · have hmap : Submodule.map (induced Φ (T ⊔ C)) (Submodule.map (T ⊔ C).mkQ U)
        = Submodule.map (Submodule.map (T ⊔ C).mkQ (Submodule.map Φ (T ⊔ C))).mkQ
            (Submodule.map (T ⊔ C).mkQ (Submodule.map Φ U)) := by
      ext x
      constructor
      · intro hx
        obtain ⟨y, hy, rfl⟩ := Submodule.mem_map.mp hx
        obtain ⟨u, hu, rfl⟩ := Submodule.mem_map.mp hy
        exact Submodule.mem_map.mpr
          ⟨(Submodule.mkQ (T ⊔ C)) (Φ u),
           Submodule.mem_map.mpr ⟨Φ u, Submodule.mem_map.mpr ⟨u, hu, rfl⟩, rfl⟩, rfl⟩
      · intro hx
        obtain ⟨y, hy, rfl⟩ := Submodule.mem_map.mp hx
        obtain ⟨u, hu, rfl⟩ := Submodule.mem_map.mp hy
        obtain ⟨w, hw, rfl⟩ := Submodule.mem_map.mp hu
        exact Submodule.mem_map.mpr
          ⟨(Submodule.mkQ (T ⊔ C)) w, Submodule.mem_map.mpr ⟨w, hw, rfl⟩, rfl⟩
    rw [hmap]
    have hstep : Submodule.map (T ⊔ C).mkQ (Submodule.map Φ U) ≤
        Submodule.map (T ⊔ C).mkQ U ⊔ Submodule.map (T ⊔ C).mkQ (Submodule.map Φ (T ⊔ C)) := by
      have h1 : Submodule.map (T ⊔ C).mkQ (Submodule.map Φ U) ≤ Submodule.map (T ⊔ C).mkQ (U ⊔ C) :=
        Submodule.map_mono hU
      rw [Submodule.map_sup, hC, sup_bot_eq] at h1
      exact le_trans h1 (le_sup_left : _ ≤ _ ⊔ Submodule.map (T ⊔ C).mkQ (Submodule.map Φ (T ⊔ C)))
    exact Submodule.map_mono hstep

/-! ## Section machinery for the `(≤)` half -/

/-- Every quotient of a vector space admits a linear section. -/
theorem exists_section (M : Submodule K V) :
    ∃ s : V ⧸ M →ₗ[K] V, (Submodule.mkQ M).comp s = LinearMap.id := by
  have hsurj : (Submodule.mkQ M).range = ⊤ :=
    LinearMap.range_eq_top.mpr (Submodule.mkQ_surjective M)
  exact LinearMap.exists_rightInverse_of_surjective (Submodule.mkQ M) hsurj

/-- The lifted copy `E = s '' U'` maps onto `U'` and meets `M` trivially:
the two facts needed to build the lift `U = T ⊔ E`. -/
theorem section_image (M : Submodule K V) (s : V ⧸ M →ₗ[K] V)
    (hs : (Submodule.mkQ M).comp s = LinearMap.id) (U' : Submodule K (V ⧸ M)) :
    Submodule.map (Submodule.mkQ M) (Submodule.map s U') = U' ∧
      Submodule.map s U' ⊓ M = ⊥ := by
  have hval : ∀ u : V ⧸ M, (Submodule.mkQ M) (s u) = u := by
    intro u
    rw [← LinearMap.comp_apply, hs, LinearMap.id_apply]
  constructor
  · ext x
    constructor
    · intro hx
      obtain ⟨y, hy, rfl⟩ := Submodule.mem_map.mp hx
      obtain ⟨u, hu, rfl⟩ := Submodule.mem_map.mp hy
      rw [hval u]
      exact hu
    · intro hx
      exact Submodule.mem_map.mpr ⟨s x, Submodule.mem_map.mpr ⟨x, hx, rfl⟩, hval x⟩
  · rw [eq_bot_iff]
    intro x hx
    rw [Submodule.mem_inf] at hx
    obtain ⟨hx1, hx2⟩ := hx
    obtain ⟨u, hu, rfl⟩ := Submodule.mem_map.mp hx1
    rw [Submodule.mem_bot]
    have h0 : (Submodule.mkQ M) (s u) = 0 := by
      have hmem : s u ∈ (Submodule.mkQ M).ker := by
        rw [Submodule.ker_mkQ]
        exact hx2
      exact LinearMap.mem_ker.mp hmem
    rw [hval u] at h0
    rw [h0]
    simp

end PRec
