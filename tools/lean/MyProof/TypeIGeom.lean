import MyProof.Prelude

/-!
# B.11b：Type I 的几何形式

记 `C = row C`、`R = row L`、`W = row[C;CA]`、`π = mkQ C`（模 `C` 的商映射）。则
$$\mathcal Z^\perp = C \sqcup R,\qquad
\dim\bigl((C\sqcup R)\sqcap W\bigr)=\dim C+\dim(\pi R\sqcap\pi W),$$
从而
$$h=q+r_1-\dim(\pi R\sqcap\pi W),$$
即 **Type I（$h\ge q+r_1$）$\iff \pi R\sqcap\pi W=0$**（"$R$ 模 $C$ 避开 $W$"）。

核心引理是"模 `C` 后取交 = 交的像"：`π((C⊔R) ⊓ W) = πR ⊓ πW`（不需要附加假设；
`C ≤ W` 只在把维数读成 `dim C = p`、`C ⊓ W = C` 时用到）。
-/

variable {K E : Type*} [Field K] [AddCommGroup E] [Module K E] [FiniteDimensional K E]

omit [FiniteDimensional K E] in
/-- **核心**：`π((C ⊔ R) ⊓ W) = πR ⊓ πW`（`π = mkQ C`）。 -/
theorem mkQ_map_inf_eq (C R W : Submodule K E) :
    Submodule.map (Submodule.mkQ C) ((C ⊔ R) ⊓ W)
      = Submodule.map (Submodule.mkQ C) R ⊓ Submodule.map (Submodule.mkQ C) W := by
  apply le_antisymm
  · intro y hy
    obtain ⟨x, hx, rfl⟩ := Submodule.mem_map.mp hy
    obtain ⟨hx1, hx2⟩ := Submodule.mem_inf.mp hx
    obtain ⟨c, hc, r, hr, hcr⟩ := Submodule.mem_sup.mp hx1
    rw [← hcr] at hx2
    rw [Submodule.mem_inf]
    constructor
    · refine Submodule.mem_map.mpr ⟨r, hr, ?_⟩
      have hsplit : Submodule.mkQ C (c + r) = Submodule.mkQ C c + Submodule.mkQ C r :=
        map_add (Submodule.mkQ C) c r
      have hc0 : Submodule.mkQ C c = 0 := by
        rw [Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero]
        exact hc
      rw [← hcr, hsplit, hc0, zero_add]
    · exact Submodule.mem_map.mpr ⟨c + r, hx2, by rw [hcr]⟩
  · intro y hy
    rw [Submodule.mem_inf] at hy
    obtain ⟨hr', hw'⟩ := hy
    obtain ⟨r, hr, hry⟩ := Submodule.mem_map.mp hr'
    obtain ⟨w, hw, hwy⟩ := Submodule.mem_map.mp hw'
    have hsub : r - w ∈ C := by
      have heq : Submodule.mkQ C r = Submodule.mkQ C w := by rw [hry, hwy]
      rw [Submodule.mkQ_apply, Submodule.mkQ_apply, Submodule.Quotient.eq] at heq
      exact heq
    refine Submodule.mem_map.mpr ⟨w, ?_, hwy⟩
    rw [Submodule.mem_inf]
    refine ⟨?_, hw⟩
    have hwr : w = r - (r - w) := by abel
    rw [hwr]
    exact Submodule.sub_mem _ (Submodule.mem_sup_right hr) (Submodule.mem_sup_left hsub)

/-- **B.11b（维数形式）**：$\dim((C\sqcup R)\sqcap W)=\dim C+\dim(\pi R\sqcap\pi W)$。 -/
theorem typeI_dim (C R W : Submodule K E) (hC : C ≤ W) :
    Module.finrank K ↥((C ⊔ R) ⊓ W)
      = Module.finrank K ↥C
        + Module.finrank K ↥(Submodule.map (Submodule.mkQ C) R
            ⊓ Submodule.map (Submodule.mkQ C) W) := by
  have hCT : C ≤ (C ⊔ R) ⊓ W := le_inf le_sup_left hC
  have h1 := finrank_inter_add_finrank_map_mkQ ((C ⊔ R) ⊓ W) C
  rw [inf_eq_right.mpr hCT, mkQ_map_inf_eq C R W] at h1
  omega

/-- **B.11b（主形式）**：`C ⊓ R = ⊥`、`C ≤ W` 时
$$h+\dim(\pi R\sqcap\pi W)=q+r_1,\quad h=\dim((C\sqcup R)\sqcup W),$$
故 Type I（`h = q + r₁`）$\iff$ `πR ⊓ πW = ⊥`。 -/
theorem typeI_geometric (C R W : Submodule K E) (hC : C ≤ W) (hCR : C ⊓ R = ⊥) :
    Module.finrank K ↥((C ⊔ R) ⊔ W)
        + Module.finrank K ↥(Submodule.map (Submodule.mkQ C) R
            ⊓ Submodule.map (Submodule.mkQ C) W)
      = Module.finrank K ↥R + Module.finrank K ↥W := by
  have hdim := typeI_dim C R W hC
  have h2 : Module.finrank K ↥(C ⊔ R) = Module.finrank K ↥C + Module.finrank K ↥R := by
    have h := Submodule.finrank_sup_add_finrank_inf_eq C R
    rw [hCR] at h
    have hz : Module.finrank K ↥(⊥ : Submodule K E) = 0 := finrank_bot K E
    rw [hz, add_zero] at h
    omega
  have h3 := Submodule.finrank_sup_add_finrank_inf_eq (C ⊔ R) W
  omega

/-- **B.11（$h$ 的几何公式）**：`C ≤ W`、`C ⊓ R = ⊥` 时
$$h+\delta=\dim R+\dim W,\qquad h=\dim((C\sqcup R)\sqcup W),\quad
\delta=\dim((C\sqcup R)\sqcap W)-\dim C\ (\ge0).$$
即 $h=q+r_1-\delta$（$\delta\ge0$ 由 `C ≤ (C⊔R) ⊓ W` 保证）。 -/
theorem B11_dim (C R W : Submodule K E) (hC : C ≤ W) (hCR : C ⊓ R = ⊥) :
    Module.finrank K ↥((C ⊔ R) ⊔ W)
        + (Module.finrank K ↥((C ⊔ R) ⊓ W) - Module.finrank K ↥C)
      = Module.finrank K ↥R + Module.finrank K ↥W := by
  have hCT : C ≤ (C ⊔ R) ⊓ W := le_inf le_sup_left hC
  have hmono : Module.finrank K ↥C ≤ Module.finrank K ↥((C ⊔ R) ⊓ W) :=
    Submodule.finrank_mono hCT
  have h1 := Submodule.finrank_sup_add_finrank_inf_eq (C ⊔ R) W
  have h2 : Module.finrank K ↥(C ⊔ R) = Module.finrank K ↥C + Module.finrank K ↥R := by
    have h := Submodule.finrank_sup_add_finrank_inf_eq C R
    rw [hCR] at h
    have hz : Module.finrank K ↥(⊥ : Submodule K E) = 0 := finrank_bot K E
    rw [hz, add_zero] at h
    omega
  omega
