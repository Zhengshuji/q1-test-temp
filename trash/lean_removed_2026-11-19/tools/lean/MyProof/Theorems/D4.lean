module

public import Mathlib

/-!
# D4：(A) 的分解 —— 纯线性代数核心（**已机器验证** ✓）

## 陈述

$$T,S_1,S_2,S_3:P\to V\ \text{线性},\quad
\operatorname{range}T\subseteq\operatorname{range}S_1+\operatorname{range}S_2+\operatorname{range}S_3$$
$$\Longrightarrow\ \exists\,\Lambda,G_0,G_1:P\to P,\quad T=S_1\circ\Lambda+S_2\circ G_0+S_3\circ G_1$$

## 与 (A) 的关系

取 $S_1=L^*$, $S_2=C^*$, $S_3=(C\circ A)^*$, $T=(L\circ A)^*$, $P=W^*$：
$$(A)\iff\operatorname{range}T\subseteq\textstyle\sum\operatorname{range}S_i$$
$$\Longrightarrow(L\circ A)^*=L^*\Lambda+C^*G_0+(C\circ A)^*G_1
\ \xrightarrow{\ \text{双对偶转置}\ }\ \mathcal LA=\Lambda\mathcal L+G_0C+G_1(CA)\ \checkmark$$

## 证明策略（分裂 / 右逆）

1. $\Omega:P\times(P\times P)\to V$，$\Omega(p_1,p_2,p_3)=S_1p_1+S_2p_2+S_3p_3$
2. $\operatorname{range}\Omega=S_1.\mathrm{range}\sqcup S_2.\mathrm{range}\sqcup S_3.\mathrm{range}$
3. 取 $\ker\Omega$ 的补 $q$；**消去 $\ker$ 分量**得 $q$ 上的原像
4. $\Omega|_q$ 单射 ⟹ 有线性逆 $q\simeq\operatorname{range}\Omega$
5. 沿 $\operatorname{range}\Omega$ 的补扩张到 $V$ 得 $h$
6. $\Lambda:=\pi_1\circ h\circ T$ 等 ⟹ 分解 ✓

> ⚠️ **注意**：不能取"$\Omega$ 在整个 $P\times P\times P$ 上的右逆"——那要求 $\ker\Omega=0$，
> 而此处 $\ker\Omega\ne0$ ✗。正确做法是**只在 $\operatorname{range}\Omega$ 上取逆**（恒可构造）✓
-/

namespace QProofDecomp

section Core

variable {K P V : Type*} [Field K]
  [AddCommGroup P] [Module K P]
  [AddCommGroup V] [Module K V]

/-- 三个坐标投影。 -/
def pi1 : P × (P × P) →ₗ[K] P :=
  { toFun := fun p => p.1, map_add' := fun _ _ => rfl, map_smul' := fun _ _ => rfl }
def pi2 : P × (P × P) →ₗ[K] P :=
  { toFun := fun p => p.2.1, map_add' := fun _ _ => rfl, map_smul' := fun _ _ => rfl }
def pi3 : P × (P × P) →ₗ[K] P :=
  { toFun := fun p => p.2.2, map_add' := fun _ _ => rfl, map_smul' := fun _ _ => rfl }

/-- $\Omega(p_1,p_2,p_3)=S_1p_1+S_2p_2+S_3p_3$。 -/
def Omega (S1 S2 S3 : P →ₗ[K] V) : P × (P × P) →ₗ[K] V :=
  { toFun := fun p => S1 p.1 + S2 p.2.1 + S3 p.2.2
    map_add' := by
      intro a b
      show S1 (a + b).1 + S2 (a + b).2.1 + S3 (a + b).2.2
        = (S1 a.1 + S2 a.2.1 + S3 a.2.2) + (S1 b.1 + S2 b.2.1 + S3 b.2.2)
      simp only [Prod.fst_add, Prod.snd_add, map_add]
      abel
    map_smul' := by
      intro c a
      show S1 (c • a).1 + S2 (c • a).2.1 + S3 (c • a).2.2
        = c • (S1 a.1 + S2 a.2.1 + S3 a.2.2)
      simp only [Prod.smul_fst, Prod.smul_snd, map_smul, smul_add] }

/-- $\operatorname{range}\Omega=S_1.\mathrm{range}\sqcup S_2.\mathrm{range}\sqcup S_3.\mathrm{range}$。 -/
theorem Omega_range (S1 S2 S3 : P →ₗ[K] V) :
    (Omega S1 S2 S3).range = S1.range ⊔ (S2.range ⊔ S3.range) := by
  apply le_antisymm
  · rintro _ ⟨p, rfl⟩
    show S1 p.1 + S2 p.2.1 + S3 p.2.2 ∈ S1.range ⊔ (S2.range ⊔ S3.range)
    exact Submodule.add_mem _
      (Submodule.add_mem _ (Submodule.mem_sup_left ⟨p.1, rfl⟩)
        (Submodule.mem_sup_right (Submodule.mem_sup_left ⟨p.2.1, rfl⟩)))
      (Submodule.mem_sup_right (Submodule.mem_sup_right ⟨p.2.2, rfl⟩))
  · apply sup_le
    · rintro _ ⟨x, rfl⟩
      exact ⟨(x, (0, 0)), by simp [Omega]⟩
    · apply sup_le
      · rintro _ ⟨x, rfl⟩
        exact ⟨(0, (x, 0)), by simp [Omega]⟩
      · rintro _ ⟨x, rfl⟩
        exact ⟨(0, (0, x)), by simp [Omega]⟩

/-- **D4 核心（已机器验证）**：(A) 的分解存在性。 -/
public theorem decomp_of_range_le
    (T S1 S2 S3 : P →ₗ[K] V)
    (hsub : T.range ≤ S1.range ⊔ (S2.range ⊔ S3.range)) :
    ∃ (Λ G0 G1 : P →ₗ[K] P),
      T = S1.comp Λ + S2.comp G0 + S3.comp G1 := by
  classical
  set Ω := Omega S1 S2 S3 with hΩ
  obtain ⟨q, hq⟩ := Submodule.exists_isCompl Ω.ker
  -- 消去 ker 分量
  have hcancel : ∀ p : P × (P × P), ∃ b ∈ q, Ω b = Ω p := by
    intro p
    have hp : p ∈ Ω.ker ⊔ q := by rw [hq.sup_eq_top]; exact Submodule.mem_top
    obtain ⟨a, ha, b, hb, hab⟩ := Submodule.mem_sup.mp hp
    exact ⟨b, hb, by
      rw [← hab, map_add]
      have haz : Ω a = 0 := LinearMap.mem_ker.mp ha
      rw [haz, zero_add]⟩
  -- range(Ω|_q) = range Ω
  have hre : (Ω.domRestrict q).range = Ω.range := by
    apply le_antisymm
    · rintro _ ⟨z, rfl⟩
      exact ⟨(z : P × (P × P)), rfl⟩
    · rintro _ ⟨p, rfl⟩
      obtain ⟨b, hb, hΩb⟩ := hcancel p
      exact ⟨⟨b, hb⟩, by
        show Ω ((⟨b, hb⟩ : q) : P × (P × P)) = Ω p
        rw [show ((⟨b, hb⟩ : q) : P × (P × P)) = b from rfl, hΩb]⟩
  have hmem : ∀ y : ↥Ω.range, (y : V) ∈ (Ω.domRestrict q).range := by
    intro y
    have : (y : V) ∈ ((Ω.domRestrict q).range : Submodule K V) := by
      rw [hre]; exact y.2
    exact this
  let e₂ : ↥(Ω.domRestrict q).range ≃ₗ[K] ↥Ω.range :=
    { toFun := fun y => ⟨(y : V), by rw [← hre]; exact y.2⟩
      invFun := fun y => ⟨(y : V), hmem y⟩
      left_inv := fun y => Subtype.ext rfl
      right_inv := fun y => Subtype.ext rfl
      map_add' := fun a b => Subtype.ext rfl
      map_smul' := fun c a => Subtype.ext rfl }
  have hinj : Function.Injective (Ω.domRestrict q) := by
    rw [← LinearMap.ker_eq_bot]
    exact le_antisymm (fun z hz => by
      have hzk : (z : P × (P × P)) ∈ Ω.ker := by
        rw [LinearMap.mem_ker]; exact LinearMap.mem_ker.mp hz
      have hmem2 : (z : P × (P × P)) ∈ Ω.ker ⊓ q := ⟨hzk, z.2⟩
      rw [hq.inf_eq_bot] at hmem2
      exact Subtype.ext (by simpa using hmem2)) bot_le
  let e₁ : ↥q ≃ₗ[K] ↥(Ω.domRestrict q).range := LinearEquiv.ofInjective _ hinj
  let ψfun : ↥Ω.range → ↥q := fun y => e₁.symm (e₂.symm y)
  have hψadd : ∀ y z : ↥Ω.range, ψfun (y + z) = ψfun y + ψfun z := by
    intro y z
    show e₁.symm (e₂.symm (y + z)) = e₁.symm (e₂.symm y) + e₁.symm (e₂.symm z)
    rw [map_add, map_add]
  have hψsmul : ∀ (c : K) (y : ↥Ω.range), ψfun (c • y) = c • ψfun y := by
    intro c y
    show e₁.symm (e₂.symm (c • y)) = c • e₁.symm (e₂.symm y)
    rw [map_smul, map_smul]
  let ψ : ↥Ω.range →ₗ[K] P × (P × P) :=
    { toFun := fun y => ((ψfun y : ↥q) : P × (P × P))
      map_add' := fun y z => by
        show (((ψfun (y + z)) : ↥q) : P × (P × P)) = _
        rw [hψadd]
        rfl
      map_smul' := fun c y => by
        show (((ψfun (c • y)) : ↥q) : P × (P × P)) = _
        rw [hψsmul]
        rfl }
  have hφ : ∀ y : ↥Ω.range, Ω (ψ y) = (y : V) := by
    intro y
    have h1 : (e₁ (ψfun y) : V) = (y : V) := by
      show (e₁ (e₁.symm (e₂.symm y)) : V) = (y : V)
      rw [LinearEquiv.apply_symm_apply]
      rfl
    have h2 : Ω ((ψfun y : ↥q) : P × (P × P)) = (e₁ (ψfun y) : V) := rfl
    rw [show ψ y = ((ψfun y : ↥q) : P × (P × P)) from rfl, h2, h1]
  -- 沿 range Ω 的补把 ψ 扩张到 V
  obtain ⟨q', hq'⟩ := Submodule.exists_isCompl Ω.range
  obtain ⟨h, hh⟩ : ∃ h : V →ₗ[K] P × (P × P), ∀ y : ↥Ω.range, h (y : V) = ψ y := by
    refine ⟨(LinearMap.coprod ψ (0 : ↥q' →ₗ[K] P × (P × P))).comp
      ((Submodule.prodEquivOfIsCompl Ω.range q' hq').symm :
        V →ₗ[K] ↥Ω.range × ↥q'), ?_⟩
    intro y
    have hy : ((Submodule.prodEquivOfIsCompl Ω.range q' hq').symm :
        V →ₗ[K] ↥Ω.range × ↥q') (y : V) = (y, (0 : ↥q')) :=
      Submodule.prodEquivOfIsCompl_symm_apply_left Ω.range q' hq' y
    rw [LinearMap.comp_apply, hy, LinearMap.coprod_apply, LinearMap.zero_apply, add_zero]
  -- 组装
  refine ⟨pi1.comp (h.comp T), pi2.comp (h.comp T), pi3.comp (h.comp T), ?_⟩
  ext y
  have hy : T y ∈ Ω.range := by
    rw [hΩ, Omega_range]
    exact hsub (LinearMap.mem_range_self T y)
  have h2 : Ω (h (T y)) = T y := by
    rw [hh ⟨T y, hy⟩]
    exact hφ ⟨T y, hy⟩
  have h3 : (S1.comp (pi1.comp (h.comp T)) + S2.comp (pi2.comp (h.comp T))
      + S3.comp (pi3.comp (h.comp T))) y = T y := by
    rw [← h2]
    rfl
  simpa only [LinearMap.add_apply, LinearMap.comp_apply] using h3.symm

end Core

end QProofDecomp
