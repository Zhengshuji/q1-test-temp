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


/-- 模律（$S\le G$ 时）：$(P\sqcup S)\sqcap G=(P\sqcap G)\sqcup S$. -/
lemma inf_sup_of_le (P S G : Submodule K W) (h : S ≤ G) :
    (P ⊔ S) ⊓ G = (P ⊓ G) ⊔ S := by
  apply le_antisymm
  · intro x hx
    rw [Submodule.mem_inf] at hx
    obtain ⟨hxPS, hxG⟩ := hx
    obtain ⟨a, haP, b, hbS, rfl⟩ := Submodule.mem_sup.mp hxPS
    have haG : a ∈ G := by
      have h1 : a = (a + b) - b := by abel
      rw [h1]
      exact G.sub_mem hxG (h hbS)
    exact Submodule.mem_sup.mpr ⟨a, ⟨haP, haG⟩, b, hbS, rfl⟩
  · intro x hx
    obtain ⟨a, ha, b, hb, rfl⟩ := Submodule.mem_sup.mp hx
    rw [Submodule.mem_inf]
    exact ⟨Submodule.mem_sup.mpr ⟨a, ha.1, b, hb, rfl⟩, add_mem ha.2 (h hb)⟩

/-- **A3 语义恒等式**（加性形式）：
$$\dim(T_S\cap B_S)+\dim\phi(S)=\dim T_S,$$
其中 $T_S=(A(S)+S)/S$（作为 $W/S$ 的子模）、$B_S=G/S$、$\phi(S)=(A(S)+G)/G$.
由 $T_S$ 与 $B_S$ 上应用 `finrank_inter_add_finrank_map_mkQ` 得到。 -/
theorem dim_TS_inter_BS_add (A : W →ₗ[K] W) (S G : Submodule K W) (hSG : S ≤ G) :
    Module.finrank K ↥(Submodule.map (Submodule.mkQ S) (Submodule.map A S)
        ⊓ Submodule.map (Submodule.mkQ S) G)
      + Module.finrank K ↥(Submodule.map (Submodule.mkQ (Submodule.map (Submodule.mkQ S) G))
          (Submodule.map (Submodule.mkQ S) (Submodule.map A S)))
      = Module.finrank K ↥(Submodule.map (Submodule.mkQ S) (Submodule.map A S)) :=
  finrank_inter_add_finrank_map_mkQ _ _


/-- **语义恒等式的减法形式**：
$$\dim(T_S\cap B_S)=\dim T_S-\dim\bigl((T_S+B_S)/B_S\bigr).$$
即把加性形式中"像"的维数移到右边。由 `finrank_map_mkQ` 直接得到。

**语义注记（纸面）**：第二项是 $T_S$ 在 $(H/S)/B_S$ 中的像，纸面上它同构于 $\phi(S)=(A(S)+G)/G$，
其维数就是 $\ell$。把这个识别 Lean 化需要"商之商"的 LinearEquiv（未找到现成 API）。 -/
theorem dim_TS_inter_BS_sub (T B : Submodule K W) :
    Module.finrank K ↥(T ⊓ B)
      = Module.finrank K ↥T - Module.finrank K ↥(Submodule.map (Submodule.mkQ B) T) := by
  have h := finrank_map_mkQ T B
  have hle : Module.finrank K ↥(T ⊓ B) ≤ Module.finrank K ↥T :=
    Submodule.finrank_mono inf_le_left
  omega


/-- **商之商的维数**：$\dim((M/S)/(G/S))=\dim(M/G)$（$S\le G$）。
这是 A3 语义恒等式 $\dim(T_S\cap B_S)=k-\ell$ 的语义桥梁（不需构造 `LinearEquiv`）。 -/
theorem finrank_quotQuot (S G : Submodule K W) (h : S ≤ G) :
    Module.finrank K ((W ⧸ S) ⧸ Submodule.map (Submodule.mkQ S) G)
      = Module.finrank K (W ⧸ G) := by
  have h1 : Module.finrank K ((W ⧸ S) ⧸ Submodule.map (Submodule.mkQ S) G)
      + Module.finrank K ↥(Submodule.map (Submodule.mkQ S) G) = Module.finrank K (W ⧸ S) :=
    Submodule.finrank_quotient_add_finrank (Submodule.map (Submodule.mkQ S) G)
  have h2 : Module.finrank K (W ⧸ S) + Module.finrank K ↥S = Module.finrank K W :=
    Submodule.finrank_quotient_add_finrank S
  have h3 : Module.finrank K (W ⧸ G) + Module.finrank K ↥G = Module.finrank K W :=
    Submodule.finrank_quotient_add_finrank G
  have h4 : Module.finrank K ↥(Submodule.map (Submodule.mkQ S) G)
      = Module.finrank K ↥G - Module.finrank K ↥S := by
    have hh := finrank_map_mkQ G S
    have hSG : Module.finrank K ↥(G ⊓ S) = Module.finrank K ↥S := by
      rw [inf_eq_right.mpr h]
    rw [hSG] at hh
    omega
  have h5 : Module.finrank K ↥S ≤ Module.finrank K ↥G := Submodule.finrank_mono h
  omega


/-- **$\ell$ 的语义形式**（D-5）：
$$\dim\phi(S)=\dim\operatorname{map}(\mathrm{mkQ}\,G)(A(S))
=\dim(A(S)+G)-\dim G .$$
即 $\ell$ 等于商 $(A(S)+\mathrm{G})/\mathrm{G}$ 的维数——把纸面的"第二同构"落成**维数恒等式**。 -/
theorem finrank_map_mkQ_add (A : W →ₗ[K] W) (S G : Submodule K W) :
    Module.finrank K ↥(Submodule.map (Submodule.mkQ G) (Submodule.map A S))
        + Module.finrank K ↥G
      = Module.finrank K ↥(Submodule.map A S ⊔ G) := by
  have h1 := finrank_map_mkQ (Submodule.map A S) G
  have h3 := Submodule.finrank_sup_add_finrank_inf_eq (Submodule.map A S) G
  have hle : Module.finrank K ↥(Submodule.map A S ⊓ G)
      ≤ Module.finrank K ↥(Submodule.map A S) :=
    Submodule.finrank_mono inf_le_left
  have hle2 : Module.finrank K ↥(Submodule.map A S ⊓ G) ≤ Module.finrank K ↥G :=
    Submodule.finrank_mono inf_le_right
  omega
