import Mathlib

/-!
# A3 语义层：$k=\dim T_S$ 与 $\ell=\dim\phi(S)$ 的维数公式

由 `A3id.finrank_inter_add_finrank_map_mkQ` 直接得到：商掉 $q$ 之后，$p$ 的像的维数是
$\dim p-\dim(p\cap q)$。取 $p=A(S)$、$q=S$ 得 $k$；取 $q=G$ 得 $\ell$。
-/

variable {K W : Type*} [Field K] [AddCommGroup W] [Module K W] [FiniteDimensional K W]

lemma finrank_inter_add_finrank_map_mkQ (T B : Submodule K W) :
    Module.finrank K ↥(T ⊓ B) + Module.finrank K ↥(Submodule.map (Submodule.mkQ B) T)
      = Module.finrank K ↥T := by
  have h := LinearMap.finrank_range_add_finrank_ker (Submodule.mkQ B ∘ₗ T.subtype)
  have hr : LinearMap.range (Submodule.mkQ B ∘ₗ T.subtype) = Submodule.map (Submodule.mkQ B) T := by
    ext x
    constructor
    · rintro ⟨y, rfl⟩
      exact ⟨(y : W), y.2, rfl⟩
    · rintro ⟨y, hy, rfl⟩
      exact ⟨⟨y, hy⟩, rfl⟩
  have hk : LinearMap.ker (Submodule.mkQ B ∘ₗ T.subtype) = Submodule.comap T.subtype B := by
    rw [LinearMap.ker_comp, Submodule.ker_mkQ]
  have hf : Module.finrank K ↥(Submodule.comap (Submodule.subtype T) B) = Module.finrank K ↥(T ⊓ B) := by
    have e : ↥(Submodule.comap (Submodule.subtype T) B) ≃ₗ[K] ↥(T ⊓ B) :=
      { toFun := fun x => ⟨(x.1 : W), ⟨x.1.2, x.2⟩⟩
        invFun := fun y => ⟨⟨(y : W), y.2.1⟩, y.2.2⟩
        map_add' := by intro x y; ext; rfl
        map_smul' := by intro a x; ext; rfl
        left_inv := by intro x; ext; rfl
        right_inv := by intro y; ext; rfl }
    exact LinearEquiv.finrank_eq e
  rw [hr, hk, hf] at h
  omega

/-- **$k$ 与 $\ell$ 的统一公式**：$\dim(p \text{ 在 } W/q \text{ 中的像}) = \dim p - \dim(p\cap q)$. -/
theorem finrank_map_mkQ (p q : Submodule K W) :
    Module.finrank K ↥(Submodule.map (Submodule.mkQ q) p)
      = Module.finrank K ↥p - Module.finrank K ↥(p ⊓ q) := by
  have h := finrank_inter_add_finrank_map_mkQ p q
  omega

/-- **语义层**：取 $p=A(S)$。$k=\dim T_S$ 与 $\ell=\dim\phi(S)$ 由同一公式给出——
$$k=\dim A(S)-\dim(A(S)\cap S),\qquad \ell=\dim A(S)-\dim(A(S)\cap G).$$
要求 $S\le G$（从而 $G/S$ 有意义）。 -/
theorem finrank_TS_and_phi (A : W →ₗ[K] W) (S G : Submodule K W) (hSG : S ≤ G) :
    Module.finrank K ↥(Submodule.map (Submodule.mkQ S) (Submodule.map A S))
        = Module.finrank K ↥(Submodule.map A S) - Module.finrank K ↥(Submodule.map A S ⊓ S)
      ∧ Module.finrank K ↥(Submodule.map (Submodule.mkQ G) (Submodule.map A S))
        = Module.finrank K ↥(Submodule.map A S) - Module.finrank K ↥(Submodule.map A S ⊓ G) :=
  ⟨finrank_map_mkQ _ _, finrank_map_mkQ _ _⟩
