import Mathlib

/-!
# γ 桥：特征值 / 特征向量（为 A.2 与 B.2/B.4 铺路，2026-11-01）

纸面（`docs/02` A.2）：$c\ge1$。反证：若 $c=0$（即 $V\cap J=0$），则 $A$ 在 $V$ 上诱导一个端同态；
代数闭域上它有特征向量 $v$，于是 $(\lambda I-A)v\in J$，导致 $(5b)$ 在 $\lambda$ 处维数掉 1——矛盾。

本文件机器化其中**可复用的两块**：

1. `exists_eigenvector`：代数闭域上端同态有特征向量（$\exists\lambda,v\ne0,\ Bv=\lambda v$）；
2. `finrank_lt_of_eigenvector_mod`：**A.2 的核心**——若 $V\cap J=0$、$AV\le V+J$，且存在
   $0\ne v\in V$ 使 $(\lambda I-A)v\in J$，则 $(5b)$ 在 $\lambda$ 处**严格失败**。

**尚未做**：把"$A$ 在 $V$ 上的诱导映射"构造出来（需要 $(V\sqcup J)/J\simeq V$ 的线性等价），
以及 A.2/A.3 的陈述级版本——见 `proof/lean_coverage.md` §3。

自包含（逐文件编译、无 `.olean`）；这里的维数引理与 A3sem/QuotientEquivalence/RankBarrier/
D0Boundary/PencilEquivalence 里的同名结论重复，属刻意。
-/

variable {K E : Type*} [Field K] [AddCommGroup E] [Module K E] [FiniteDimensional K E]

/-- 局部引理：$\dim(T\sqcap B)+\dim(T/B)=\dim T$（自包含复制）。 -/
lemma eig_finrank_inter_add (T B : Submodule K E) :
    Module.finrank K ↥(T ⊓ B) + Module.finrank K ↥(Submodule.map (Submodule.mkQ B) T)
      = Module.finrank K ↥T := by
  have h := LinearMap.finrank_range_add_finrank_ker (Submodule.mkQ B ∘ₗ T.subtype)
  have hr : LinearMap.range (Submodule.mkQ B ∘ₗ T.subtype) = Submodule.map (Submodule.mkQ B) T := by
    ext x
    constructor
    · rintro ⟨y, rfl⟩
      exact ⟨(y : E), y.2, rfl⟩
    · rintro ⟨y, hy, rfl⟩
      exact ⟨⟨y, hy⟩, rfl⟩
  have hk : LinearMap.ker (Submodule.mkQ B ∘ₗ T.subtype) = Submodule.comap T.subtype B := by
    rw [LinearMap.ker_comp, Submodule.ker_mkQ]
  have hf : Module.finrank K ↥(Submodule.comap T.subtype B) = Module.finrank K ↥(T ⊓ B) := by
    have e : ↥(Submodule.comap (Submodule.subtype T) B) ≃ₗ[K] ↥(T ⊓ B) :=
      { toFun := fun x => ⟨(x.1 : E), ⟨x.1.2, x.2⟩⟩
        invFun := fun y => ⟨⟨(y : E), y.2.1⟩, y.2.2⟩
        map_add' := by intro x y; ext; rfl
        map_smul' := by intro a x; ext; rfl
        left_inv := by intro x; ext; rfl
        right_inv := by intro y; ext; rfl }
    exact LinearEquiv.finrank_eq e
  rw [hr, hk, hf] at h
  omega

/-- 限制的秩-零化度：$\dim(TV)+\dim(V\cap\ker T)=\dim V$（自包含复制）。 -/
lemma eig_rank_nullity (T : E →ₗ[K] E) (V : Submodule K E) :
    Module.finrank K ↥(Submodule.map T V) + Module.finrank K ↥(V ⊓ LinearMap.ker T)
      = Module.finrank K ↥V := by
  have h := LinearMap.finrank_range_add_finrank_ker (T.comp V.subtype)
  have hr : LinearMap.range (T.comp V.subtype) = Submodule.map T V := by
    ext x
    constructor
    · rintro ⟨y, rfl⟩
      exact ⟨(y : E), y.2, rfl⟩
    · rintro ⟨y, hy, rfl⟩
      exact ⟨⟨y, hy⟩, rfl⟩
  have hk : LinearMap.ker (T.comp V.subtype) = Submodule.comap V.subtype (LinearMap.ker T) := by
    rw [LinearMap.ker_comp]
  have hf : Module.finrank K ↥(Submodule.comap V.subtype (LinearMap.ker T))
      = Module.finrank K ↥(V ⊓ LinearMap.ker T) := by
    have e : ↥(Submodule.comap V.subtype (LinearMap.ker T)) ≃ₗ[K] ↥(V ⊓ LinearMap.ker T) :=
      { toFun := fun x => ⟨(x.1 : E), ⟨x.1.2, x.2⟩⟩
        invFun := fun y => ⟨⟨(y : E), y.2.1⟩, y.2.2⟩
        map_add' := by intro a b; ext; rfl
        map_smul' := by intro a x; ext; rfl
        left_inv := by intro x; ext; rfl
        right_inv := by intro y; ext; rfl }
    exact LinearEquiv.finrank_eq e
  rw [hr, hk, hf] at h
  omega

/-- 子模块非零 ⟹ 维数 $>0$。 -/
lemma finrank_pos_of_ne_bot {p : Submodule K E} (h : p ≠ ⊥) :
    0 < Module.finrank K ↥p := by
  rcases Nat.eq_zero_or_pos (Module.finrank K ↥p) with h0 | h0
  · exact absurd (Submodule.finrank_eq_zero.mp h0) h
  · exact h0

/-- **γ1**：代数闭域上端同态有特征向量。 -/
theorem exists_eigenvector [IsAlgClosed K] [Nontrivial E] (B : E →ₗ[K] E) :
    ∃ (lam : K) (v : E), v ≠ 0 ∧ B v = lam • v := by
  obtain ⟨mu, hmu⟩ := Module.End.exists_eigenvalue B
  obtain ⟨v, hv⟩ := hmu.exists_hasEigenvector
  exact ⟨mu, v, hv.2, Module.End.mem_eigenspace_iff.mp hv.1⟩

/-- **γ2（A.2 的核心）**：$V\cap J=0$、$AV\le V+J$，且 $0\ne v\in V$ 满足 $(\lambda I-A)v\in J$，
则 $(5b)$ 在 $\lambda$ 处**严格失败**（维数至少掉 1）。 -/
theorem finrank_lt_of_eigenvector_mod (A : E →ₗ[K] E) (V J : Submodule K E)
    (hdisj : V ⊓ J = ⊥) (hA : Submodule.map A V ≤ V ⊔ J)
    (lam : K) (v : E) (hv : v ∈ V) (hv0 : v ≠ 0)
    (hvJ : (lam • (1 : E →ₗ[K] E) - A) v ∈ J) :
    Module.finrank K ↥(Submodule.map (lam • (1 : E →ₗ[K] E) - A) V ⊔ J)
      < Module.finrank K ↥(V ⊔ J) := by
  set M : E →ₗ[K] E := lam • (1 : E →ₗ[K] E) - A with hM
  have hMV : Submodule.map M V ≤ V ⊔ J := by
    rintro y ⟨x, hx, rfl⟩
    have h1 : x ∈ V := hx
    have h2 : A x ∈ V ⊔ J := hA ⟨x, hx, rfl⟩
    have hMx : M x = lam • x - A x := by simp [hM]
    rw [hMx]
    have hx' : x ∈ V ⊔ J := Submodule.mem_sup.mpr ⟨x, h1, 0, Submodule.zero_mem J, by simp⟩
    exact (V ⊔ J).sub_mem ((V ⊔ J).smul_mem lam hx') h2
  have hdim : Module.finrank K ↥(V ⊔ J)
      = Module.finrank K ↥V + Module.finrank K ↥J := by
    have h := Submodule.finrank_sup_add_finrank_inf_eq V J
    rw [hdisj] at h
    simpa using h
  have hsup : Module.finrank K ↥(Submodule.map M V ⊔ J)
      + Module.finrank K ↥(Submodule.map M V ⊓ J)
      = Module.finrank K ↥(Submodule.map M V) + Module.finrank K ↥J :=
    Submodule.finrank_sup_add_finrank_inf_eq (Submodule.map M V) J
  have hW : Module.finrank K ↥(Submodule.map M V) ≤ Module.finrank K ↥V :=
    Submodule.finrank_map_le M V
  rcases eq_or_ne (M v) 0 with hzero | hne
  · -- 核非平凡：像的维数掉 1
    have hmem : v ∈ V ⊓ LinearMap.ker M := ⟨hv, hzero⟩
    have hnebot : V ⊓ LinearMap.ker M ≠ ⊥ := by
      intro hbot
      rw [hbot] at hmem
      exact hv0 (by simpa using hmem)
    have hpos : 0 < Module.finrank K ↥(V ⊓ LinearMap.ker M) := finrank_pos_of_ne_bot hnebot
    have hrn := eig_rank_nullity M V
    omega
  · -- 像与 J 交非平凡：维数掉 1
    have hmem : M v ∈ Submodule.map M V ⊓ J := by
      refine ⟨⟨v, hv, rfl⟩, ?_⟩
      rw [hM]
      exact hvJ
    have hnebot : Submodule.map M V ⊓ J ≠ ⊥ := by
      intro hbot
      rw [hbot] at hmem
      exact hne (by simpa using hmem)
    have hpos : 0 < Module.finrank K ↥(Submodule.map M V ⊓ J) := finrank_pos_of_ne_bot hnebot
    omega

/-! ## A.2（陈述级）：$c\ge1$

反证：$c=0$（$V\cap J=\bot$）时，$A$ 在 $V$ 上诱导端同态 $\varphi$；代数闭域上 $\varphi$ 有特征向量，
把它代进 `finrank_lt_of_eigenvector_mod` 即得 $(5b)$ 在某个 $\lambda$ 处失败——与假设矛盾。

诱导映射的构造：$(V\sqcup J)/J\simeq V$（$V\cap J=\bot$），$\varphi=e^{-1}\circ(\pi\circ A|_V)$。 -/

/-- **A.2（陈述级）**：若 $V\ne0$、$V\cap J=\bot$、$AV\le V\sqcup J$，则 $(5b)$ **不可能**对所有 $\lambda$ 成立。
这正是"$c=\dim(V\cap J)\ge1$"。 -/
theorem c_pos_of_five_b (A : E →ₗ[K] E) (V J : Submodule K E) [IsAlgClosed K]
    (hV : V ≠ ⊥) (hdisj : V ⊓ J = ⊥) (hA : Submodule.map A V ≤ V ⊔ J)
    (h5b : ∀ lam : K,
      Module.finrank K ↥(Submodule.map (lam • (1 : E →ₗ[K] E) - A) V ⊔ J)
        = Module.finrank K ↥(V ⊔ J)) : False := by
  have hposV : 0 < Module.finrank K ↥V := finrank_pos_of_ne_bot hV
  haveI : Nontrivial ↥V := Module.nontrivial_of_finrank_pos hposV
  -- 目标：T = π(V ⊔ J) ⊆ E ⧸ J
  let T : Submodule K (E ⧸ J) := Submodule.map (Submodule.mkQ J) (V ⊔ J)
  -- f : v ↦ [v]
  let f : ↥V →ₗ[K] ↥T :=
    ((Submodule.mkQ J).comp V.subtype).codRestrict T (fun v =>
      Submodule.mem_map.mpr ⟨(v : E),
        Submodule.mem_sup.mpr ⟨(v : E), v.2, 0, Submodule.zero_mem J, by simp⟩, rfl⟩)
  have hf_inj : Function.Injective f := by
    intro a b hab
    have h1 : Submodule.mkQ J (a : E) = Submodule.mkQ J (b : E) := by
      have := congrArg Subtype.val hab
      simpa [f] using this
    have h2 : (a : E) - (b : E) ∈ J := by
      have h3 : Submodule.mkQ J ((a : E) - (b : E)) = 0 := by
        rw [map_sub, h1, sub_self]
      have hker : ((a : E) - (b : E)) ∈ LinearMap.ker (Submodule.mkQ J) := h3
      rwa [Submodule.ker_mkQ] at hker
    have h4 : (a : E) - (b : E) ∈ V := V.sub_mem a.2 b.2
    have h5 : (a : E) - (b : E) ∈ V ⊓ J := ⟨h4, h2⟩
    rw [hdisj] at h5
    have h6 : (a : E) - (b : E) = 0 := by simpa using h5
    exact Subtype.ext (sub_eq_zero.mp h6)
  have hf_surj : Function.Surjective f := by
    intro y
    obtain ⟨x, hx, hxy⟩ := Submodule.mem_map.mp y.2
    obtain ⟨a, ha, b, hb, rfl⟩ := Submodule.mem_sup.mp hx
    refine ⟨⟨a, ha⟩, ?_⟩
    ext
    have hb0 : Submodule.mkQ J b = 0 := by
      have hker : b ∈ LinearMap.ker (Submodule.mkQ J) := by rwa [Submodule.ker_mkQ]
      exact hker
    show ((f ⟨a, ha⟩ : ↥T) : E ⧸ J) = ((y : ↥T) : E ⧸ J)
    have hfa : ((f ⟨a, ha⟩ : ↥T) : E ⧸ J) = Submodule.mkQ J a := rfl
    rw [hfa, ← hxy, map_add, hb0, add_zero]
  let e : ↥V ≃ₗ[K] ↥T := LinearEquiv.ofBijective f ⟨hf_inj, hf_surj⟩
  -- ρ : v ↦ [A v]
  let ρ : ↥V →ₗ[K] ↥T :=
    ((Submodule.mkQ J).comp (A.comp V.subtype)).codRestrict T (fun v =>
      Submodule.mem_map.mpr ⟨A (v : E), hA ⟨(v : E), v.2, rfl⟩, rfl⟩)
  let φ : ↥V →ₗ[K] ↥V := e.symm.toLinearMap.comp ρ
  obtain ⟨lam, v, hv0, hφv⟩ := exists_eigenvector φ
  -- 由 φ v = λ v 推出 (λI−A)v ∈ J
  have h3 : ρ v = lam • e v := by
    have h1 : e (φ v) = ρ v := by
      simp [φ]
    have h2 : e (φ v) = lam • e v := by
      rw [hφv]
      exact map_smul e lam v
    rw [← h1, h2]
  have h4 : Submodule.mkQ J (A (v : E)) = lam • Submodule.mkQ J ((v : E)) := by
    have h := congrArg (fun w : ↥T => (w : E ⧸ J)) h3
    have hsmul : ((lam • e v : ↥T) : E ⧸ J) = lam • ((e v : ↥T) : E ⧸ J) := rfl
    have hev : ((e v : ↥T) : E ⧸ J) = Submodule.mkQ J ((v : E)) := rfl
    rw [hsmul, hev] at h
    simpa [ρ] using h
  have h5 : Submodule.mkQ J ((lam • (1 : E →ₗ[K] E) - A) (v : E)) = 0 := by
    have hval : (lam • (1 : E →ₗ[K] E) - A) (v : E) = lam • (v : E) - A (v : E) := by
      simp
    rw [hval, map_sub, map_smul, h4, sub_self]
  have h6 : (lam • (1 : E →ₗ[K] E) - A) (v : E) ∈ J := by
    have hker : (lam • (1 : E →ₗ[K] E) - A) (v : E) ∈ LinearMap.ker (Submodule.mkQ J) := h5
    rwa [Submodule.ker_mkQ] at hker
  have hlt := finrank_lt_of_eigenvector_mod A V J hdisj hA lam (v : E) v.2
    (fun h => hv0 (Subtype.ext h)) h6
  have heq := h5b lam
  omega
