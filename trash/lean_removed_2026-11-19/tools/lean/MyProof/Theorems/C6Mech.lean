module

public import Mathlib
public import MyProof.Theorems.C6
public import MyProof.Theorems.ABridge

/-!
# c6′：**完整机制**（(A) + $A$-不变 + 代数闭域）

## 推导链

1. $(A)$ ⟹ 分解 $\mathcal LA=\Lambda\mathcal L+G_0C+G_1CA$（`ABridge.decomp_iff_rank`）✓
2. 右乘 $N$（$N\hookrightarrow\ker C\sqcap\ker(CA)$）⟹ $F=\Lambda\circ H$（`F_eq_Lam_comp_H`）✓
3. **$A$-不变**（$A\circ N=N\circ A'$）⟹
   $$F=\mathcal LA N=\mathcal L(NA')=(\mathcal LN)A'=H\circ A'$$
4. 故 $\Lambda\circ H=H\circ A'$ ⟹ $\Lambda(Hx)=H(A'x)\in\operatorname{im}H$
   ⟹ $\Lambda$ **保持** $\operatorname{im}H$ ✓
5. $\Lambda$ 在 $\operatorname{im}H$ 上诱导自同态；**代数闭域**上必有特征值 $\mu$、非零特征向量 $v\in\operatorname{im}H$
6. $(\mu\cdot 1-\Lambda)v=0$ ⟹ 由 **T5**，条件 (S) 失败 ✓

$$\boxed{\ (A)\wedge A\text{-不变}\wedge H\ne0\ \Longrightarrow\ \exists\Lambda:\ F=\Lambda H\ \wedge\ \textbf{(S) 失败}\quad(\text{代数闭域})}$$
-/

namespace QProof

open Matrix LinearMap

/-- **特征向量 ⟹ (S) 失败**：若存在 $\mu$ 与 $0\ne v\in\operatorname{im}H$ 使
    $(\mu\cdot 1-\Lambda)v=0$，则 (S) 失败（由 T5）。 -/
public theorem S_fails_of_eigenvector
    {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W] [FiniteDimensional K V]
    (H : V →ₗ[K] W) (Lam : W →ₗ[K] W)
    (hex : ∃ (μ : K) (v : W), v ∈ H.range ∧ v ≠ 0 ∧
      (μ • (1 : W →ₗ[K] W) - Lam) v = 0) :
    ¬ (∀ lam : K,
        Module.finrank K ↥((lam • (1 : W →ₗ[K] W) - Lam).comp H).range
          = Module.finrank K ↥H.range) := by
  intro hS
  obtain ⟨μ, v, hv, hv0, hker⟩ := hex
  have h5 := (T5_spectral (K := K) H Lam).mp hS
  exact hv0 (h5 μ v hv hker)

/-- **$A$-不变 ⟹ $F=H\circ A'$**。 -/
public theorem F_eq_comp_of_fact
    {K D V W : Type*} [Field K]
    [AddCommGroup D] [Module K D]
    [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W]
    (L : V →ₗ[K] W) (A : V →ₗ[K] V) (Nmap : D →ₗ[K] V) (A' : D →ₗ[K] D)
    (hfact : A.comp Nmap = Nmap.comp A') :
    L.comp (A.comp Nmap) = (L.comp Nmap).comp A' := by
  rw [hfact, LinearMap.comp_assoc]

/-- **$\Lambda$ 保持 $\operatorname{im}H$**（当 $\Lambda\circ H=H\circ A'$）。 -/
public theorem maps_range_of_comp_eq
    {K D W : Type*} [Field K]
    [AddCommGroup D] [Module K D]
    [AddCommGroup W] [Module K W]
    (H : D →ₗ[K] W) (Lam : W →ₗ[K] W) (A' : D →ₗ[K] D)
    (h : Lam.comp H = H.comp A') :
    ∀ y ∈ H.range, Lam y ∈ H.range := by
  rintro y ⟨x, rfl⟩
  have hx : Lam (H x) = H (A' x) := congrFun (congrArg DFunLike.coe h) x
  exact ⟨A' x, hx.symm⟩

/-- **$A$-不变 ⟹ 存在诱导映射 $A'$**。

  若 `Nmap` 单射且 `A` 把 `range Nmap` 映到自身，则存在 `A'` 使 `A ∘ Nmap = Nmap ∘ A'`。 -/
public theorem exists_comp_of_maps_range
    {K D V : Type*} [Field K]
    [AddCommGroup D] [Module K D]
    [AddCommGroup V] [Module K V]
    (A : V →ₗ[K] V) (Nmap : D →ₗ[K] V) (hinj : Function.Injective Nmap)
    (hinv : ∀ d : D, A (Nmap d) ∈ Nmap.range) :
    ∃ A' : D →ₗ[K] D, A.comp Nmap = Nmap.comp A' := by
  classical
  let e : D ≃ₗ[K] ↥Nmap.range := LinearEquiv.ofInjective Nmap hinj
  let A' : D →ₗ[K] D :=
    e.symm.toLinearMap.comp ((A.comp Nmap).codRestrict Nmap.range hinv)
  refine ⟨A', ?_⟩
  ext d
  show A (Nmap d) = Nmap (A' d)
  have h1 : A' d = e.symm ⟨A (Nmap d), hinv d⟩ := rfl
  rw [h1]
  have h2 : e (e.symm ⟨A (Nmap d), hinv d⟩) = ⟨A (Nmap d), hinv d⟩ :=
    LinearEquiv.apply_symm_apply _ _
  exact (congrArg Subtype.val h2).symm

/-- **c6′：完整机制**（(A) + $A$-不变 + 代数闭域）。 -/
public theorem c6'_of_fact_algclosed
    {K D V W G : Type*} [Field K] [IsAlgClosed K]
    [AddCommGroup D] [Module K D] [FiniteDimensional K D]
    [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    [AddCommGroup W] [Module K W] [FiniteDimensional K W]
    [AddCommGroup G] [Module K G]
    (L : V →ₗ[K] W) (A : V →ₗ[K] V) (C : V →ₗ[K] G) (Nmap : D →ₗ[K] V)
    (A' : D →ₗ[K] D)
    (hA : Module.finrank K ↥(QProofFactor.big L C A).range
        = Module.finrank K ↥(QProofFactor.tuple L C A).range)
    (hN : ∀ d : D, C (Nmap d) = 0) (hN2 : ∀ d : D, C (A (Nmap d)) = 0)
    (hfact : A.comp Nmap = Nmap.comp A')
    (hne : (L.comp Nmap).range ≠ ⊥) :
    ∃ Lam : W →ₗ[K] W,
      L.comp (A.comp Nmap) = Lam.comp (L.comp Nmap) ∧
      ¬ (∀ lam : K,
          Module.finrank K ↥((lam • (1 : W →ₗ[K] W) - Lam).comp (L.comp Nmap)).range
            = Module.finrank K ↥(L.comp Nmap).range) := by
  set H := L.comp Nmap with hH
  -- (1)(2) (A) ⟹ F = Lam ∘ H
  obtain ⟨Lam, G0, G1, hdecomp⟩ := (QProofFactor.decomp_iff_rank L C A).mp hA
  have hFH := F_eq_Lam_comp_H (K := K) L A C Nmap Lam G0 G1 hdecomp hN hN2
  -- (3) F = H ∘ A'
  have hF2 := F_eq_comp_of_fact (K := K) (D := D) L A Nmap A' hfact
  -- (4) Lam ∘ H = H ∘ A'
  have hLamH : Lam.comp H = H.comp A' := by rw [← hFH, hF2]
  have hmap : ∀ y ∈ H.range, Lam y ∈ H.range := maps_range_of_comp_eq H Lam A' hLamH
  -- (5) 代数闭域：Lam 在 im H 上的诱导自同态有特征值
  haveI : Nontrivial ↥H.range := Submodule.nontrivial_iff_ne_bot.mpr hne
  haveI : FiniteDimensional K ↥H.range := inferInstance
  let Lam1 : Module.End K ↥H.range :=
    (Lam.comp H.range.subtype).codRestrict H.range (fun y => hmap y y.2)
  obtain ⟨μ, hμ⟩ := Module.End.exists_eigenvalue Lam1
  rw [Module.End.hasEigenvalue_iff] at hμ
  have hex : ∃ y : ↥H.range, y ∈ Lam1.eigenspace μ ∧ y ≠ 0 := by
    by_contra h
    apply hμ
    rw [Submodule.eq_bot_iff]
    intro y hy
    by_contra hy0
    exact h ⟨y, hy, hy0⟩
  obtain ⟨y, hy_mem, hy_ne⟩ := hex
  have hyeig : Lam1 y = μ • y := Module.End.mem_eigenspace_iff.mp hy_mem
  -- 转到 W
  have heig : Lam (y : W) = μ • (y : W) := by
    have hv := congrArg Subtype.val hyeig
    have hcoe : ((Lam1 y : ↥H.range) : W) = Lam (y : W) := rfl
    rw [hcoe] at hv
    exact hv
  have hyW : (y : W) ∈ H.range := y.2
  have hyne : (y : W) ≠ 0 := fun h0 => hy_ne (Subtype.ext h0)
  refine ⟨Lam, hFH, S_fails_of_eigenvector H Lam ⟨μ, (y : W), hyW, hyne, ?_⟩⟩
  simp [heig]

/-- **$A(K)\subseteq\ker C$ 自动成立**（$K=\ker C\sqcap\ker(CA)$）：$CA$ 杀掉 $K$，
    故 $A(K)\subseteq\ker C$ ✓（无需任何额外假设）。 -/
public theorem maps_inter_ker_into_ker
    {K V G : Type*} [Field K]
    [AddCommGroup V] [Module K V]
    [AddCommGroup G] [Module K G]
    (C : V →ₗ[K] G) (A : V →ₗ[K] V) :
    ∀ v ∈ C.ker ⊓ (C.comp A).ker, A v ∈ C.ker := by
  intro v hv
  rw [Submodule.mem_inf] at hv
  rw [LinearMap.mem_ker]
  have h2 : (C.comp A) v = 0 := LinearMap.mem_ker.mp hv.2
  simpa [LinearMap.comp_apply] using h2

/-- **c6′：最弱的可证条件**（$K\subseteq\ker(CA^2)$，而非全局 $CA^2=0$）。

  机制只需 $A(\operatorname{range}N)\subseteq\operatorname{range}N$，即
  $$K:=\ker C\sqcap\ker(CA)\ \subseteq\ \ker(CA^2)$$
  —— 这比 $C\circ A\circ A=0$ **弱得多** ✓

  （$A(K)\subseteq\ker C$ 自动成立；只差 $A(K)\subseteq\ker(CA)$。） -/
public theorem c6'_of_K_le_ker_CA2
    {K D V W G : Type*} [Field K] [IsAlgClosed K]
    [AddCommGroup D] [Module K D] [FiniteDimensional K D]
    [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    [AddCommGroup W] [Module K W] [FiniteDimensional K W]
    [AddCommGroup G] [Module K G]
    (L : V →ₗ[K] W) (A : V →ₗ[K] V) (C : V →ₗ[K] G) (Nmap : D →ₗ[K] V)
    (hA : Module.finrank K ↥(QProofFactor.big L C A).range
        = Module.finrank K ↥(QProofFactor.tuple L C A).range)
    (hinj : Function.Injective Nmap)
    (hN : ∀ d : D, C (Nmap d) = 0) (hN2 : ∀ d : D, C (A (Nmap d)) = 0)
    (hsurj : ∀ v : V, C v = 0 → C (A v) = 0 → ∃ d : D, Nmap d = v)
    (hK : ∀ d : D, C (A (A (Nmap d))) = 0)
    (hne : (L.comp Nmap).range ≠ ⊥) :
    ∃ Lam : W →ₗ[K] W,
      L.comp (A.comp Nmap) = Lam.comp (L.comp Nmap) ∧
      ¬ (∀ lam : K,
          Module.finrank K ↥((lam • (1 : W →ₗ[K] W) - Lam).comp (L.comp Nmap)).range
            = Module.finrank K ↥(L.comp Nmap).range) := by
  have hinv : ∀ d : D, A (Nmap d) ∈ Nmap.range := by
    intro d
    exact hsurj _ (hN2 d) (hK d)
  obtain ⟨A', hfact⟩ := exists_comp_of_maps_range A Nmap hinj hinv
  exact c6'_of_fact_algclosed L A C Nmap A' hA hN hN2 hfact hne

/-- **c6′：端到端形式（$CA^2=0$ + 代数闭域）**。

  若
  * $(A)$（秩形式），
  * $C\circ A\circ A=0$（保证 $\ker C\sqcap\ker(CA)$ 是 $A$-不变的），
  * `Nmap` 单射且**参数化**了 $\ker C\sqcap\ker(CA)$（满射到该子空间），
  * $H=\mathcal LN\ne0$，
  则在代数闭域上 $F=\Lambda H$ 且条件 (S) 失败 ✓

  **统一链**：$CA^2=0$ ⟹ $A$-不变 ⟹ $F=H\circ A'$ ⟹ $\Lambda$ 保持 $\operatorname{im}H$
  ⟹ 特征值 ⟹ (S) 失败。 -/
public theorem c6'_CA2_algclosed
    {K D V W G : Type*} [Field K] [IsAlgClosed K]
    [AddCommGroup D] [Module K D] [FiniteDimensional K D]
    [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    [AddCommGroup W] [Module K W] [FiniteDimensional K W]
    [AddCommGroup G] [Module K G]
    (L : V →ₗ[K] W) (A : V →ₗ[K] V) (C : V →ₗ[K] G) (Nmap : D →ₗ[K] V)
    (hA : Module.finrank K ↥(QProofFactor.big L C A).range
        = Module.finrank K ↥(QProofFactor.tuple L C A).range)
    (hinj : Function.Injective Nmap)
    (hN : ∀ d : D, C (Nmap d) = 0) (hN2 : ∀ d : D, C (A (Nmap d)) = 0)
    (hsurj : ∀ v : V, C v = 0 → C (A v) = 0 → ∃ d : D, Nmap d = v)
    (hCA2 : C.comp (A.comp A) = 0)
    (hne : (L.comp Nmap).range ≠ ⊥) :
    ∃ Lam : W →ₗ[K] W,
      L.comp (A.comp Nmap) = Lam.comp (L.comp Nmap) ∧
      ¬ (∀ lam : K,
          Module.finrank K ↥((lam • (1 : W →ₗ[K] W) - Lam).comp (L.comp Nmap)).range
            = Module.finrank K ↥(L.comp Nmap).range) := by
  -- $CA^2=0$ ⟹ $A$-不变
  have hinv : ∀ d : D, A (Nmap d) ∈ Nmap.range := by
    intro d
    have h1 : C (A (Nmap d)) = 0 := hN2 d
    have h2 : C (A (A (Nmap d))) = 0 := by
      have := congrFun (congrArg DFunLike.coe hCA2) (Nmap d)
      simpa [LinearMap.comp_apply] using this
    exact hsurj _ h1 h2
  obtain ⟨A', hfact⟩ := exists_comp_of_maps_range A Nmap hinj hinv
  exact c6'_of_fact_algclosed L A C Nmap A' hA hN hN2 hfact hne

end QProof
