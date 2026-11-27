module

public import Mathlib

/-!
# (A) ⟹ 分解：**核心引理**

## 主定理

设 $L:V\to W$、$C:V\to G$、$A:V\to V$。则

$$\big(\exists\Lambda:W\to W,\ G_0,G_1:G\to W,\ \ \mathcal LA=\Lambda\mathcal L+G_0C+G_1CA\big)$$
$$\iff\ \ker L\sqcap\ker C\sqcap\ker(CA)\ \le\ \ker(\mathcal LA)$$

**(i) ⟹ (ii)**：在三重核上，$\Lambda(Lv)+G_0(Cv)+G_1(CAv)=0$

**(ii) ⟹ (i)**：令 $\Theta v:=(Lv,Cv,CAv)$。由 (ii) 有 $\ker\Theta\le\ker(\mathcal LA)$，
故 $\mathcal LA$ 过 $\Theta$ 分解：$\mathcal LA=\Phi\circ\Theta$。
再把 $\Phi$ 按分量拆开：$\Phi(w,g,h)=\Lambda w+G_0g+G_1h$

## 与 (A) 的关系

$(A)$（行空间条件）$\iff$ 三重核包含（取零化子）⟹ **$(A)$ ⟹ 分解** ✓
-/

namespace QProofFactor

open LinearMap

section Factor

variable {K V X Y : Type*} [Field K]
  [AddCommGroup V] [Module K V]
  [AddCommGroup X] [Module K X]
  [AddCommGroup Y] [Module K Y]

/-- **因子化引理**：`ker f ≤ ker g` ⟹ `g` 过 `f` 分解。 -/
public theorem exists_comp_eq_of_ker_le (f : V →ₗ[K] X) (g : V →ₗ[K] Y)
    (h : f.ker ≤ g.ker) : ∃ h' : X →ₗ[K] Y, g = h'.comp f := by
  classical
  set g' : V ⧸ f.ker →ₗ[K] Y := Submodule.liftQ f.ker g h with hg'
  have hg'mk : g'.comp f.ker.mkQ = g := Submodule.liftQ_mkQ f.ker g h
  set e := LinearMap.quotKerEquivRange f with he
  set hsub : f.range →ₗ[K] Y := g'.comp e.symm.toLinearMap with hhsub
  obtain ⟨q, hq⟩ := Submodule.exists_isCompl f.range
  refine ⟨(LinearMap.coprod hsub (0 : ↥q →ₗ[K] Y)).comp
    ((Submodule.prodEquivOfIsCompl f.range q hq).symm : X →ₗ[K] ↥f.range × ↥q), ?_⟩
  ext v
  have hmem := LinearMap.mem_range_self f v
  have key : g v = hsub ⟨f v, hmem⟩ := by
    show g v = g' (e.symm ⟨f v, hmem⟩)
    have e1 : e.symm ⟨f v, hmem⟩ = f.ker.mkQ v := by
      rw [LinearEquiv.symm_apply_eq]
      exact Subtype.ext (LinearMap.quotKerEquivRange_apply_mk f v).symm
    rw [e1, ← hg'mk]
    rfl
  have hy : ((Submodule.prodEquivOfIsCompl f.range q hq).symm :
      X →ₗ[K] ↥f.range × ↥q) (f v) = (⟨f v, hmem⟩, 0) :=
    Submodule.prodEquivOfIsCompl_symm_apply_left f.range q hq ⟨f v, hmem⟩
  simp only [LinearMap.comp_apply]
  rw [hy, LinearMap.coprod_apply, LinearMap.zero_apply, add_zero]
  exact key

end Factor

section Decomp

variable {K V W G : Type*} [Field K]
  [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W]
  [AddCommGroup G] [Module K G]

/-- 打包映射 $\Theta v=(Lv,Cv,CAv)$。 -/
@[expose] public def tuple (L : V →ₗ[K] W) (C : V →ₗ[K] G) (A : V →ₗ[K] V) : V →ₗ[K] W × (G × G) where
  toFun v := (L v, (C v, C (A v)))
  map_add' a b := by simp
  map_smul' c a := by simp

/-- 展开 `tuple`：`tuple L C A v = (L v, (C v, C (A v)))`。 -/
@[simp] public theorem tuple_apply (L : V →ₗ[K] W) (C : V →ₗ[K] G)
    (A : V →ₗ[K] V) (v : V) :
    tuple L C A v = (L v, (C v, C (A v))) := rfl

/-- 第一分量包含。 -/
public def inj1 {W G : Type*} [AddCommGroup W] [Module K W]
    [AddCommGroup G] [Module K G] : W →ₗ[K] W × (G × G) where
  toFun w := (w, (0, 0))
  map_add' a b := by simp
  map_smul' c a := by simp

/-- 第二分量包含。 -/
public def inj2 {W G : Type*} [AddCommGroup W] [Module K W]
    [AddCommGroup G] [Module K G] : G →ₗ[K] W × (G × G) where
  toFun g := (0, (g, 0))
  map_add' a b := by simp
  map_smul' c a := by simp

/-- 第三分量包含。 -/
public def inj3 {W G : Type*} [AddCommGroup W] [Module K W]
    [AddCommGroup G] [Module K G] : G →ₗ[K] W × (G × G) where
  toFun g := (0, (0, g))
  map_add' a b := by simp
  map_smul' c a := by simp

/-- **拆分**：$\Theta=\iota_1L+\iota_2C+\iota_3(CA)$。 -/
public theorem tuple_eq (L : V →ₗ[K] W) (C : V →ₗ[K] G) (A : V →ₗ[K] V) :
    tuple L C A = inj1.comp L + inj2.comp C + inj3.comp (C.comp A) := by
  apply LinearMap.ext
  intro v
  apply Prod.ext
  · simp [tuple, inj1, inj2, inj3]
  · apply Prod.ext <;> simp [tuple, inj1, inj2, inj3]

/-- **(i) ⟹ (ii)**：分解 ⟹ 三重核包含。 -/
public theorem ker_tuple_le_of_decomp
    (L : V →ₗ[K] W) (C : V →ₗ[K] G) (A : V →ₗ[K] V)
    (Λ : W →ₗ[K] W) (G0 G1 : G →ₗ[K] W)
    (hd : L.comp A = Λ.comp L + G0.comp C + G1.comp (C.comp A)) :
    (tuple L C A).ker ≤ (L.comp A).ker := by
  intro v hv
  rw [LinearMap.mem_ker] at hv ⊢
  have hL : L v = 0 := by
    have h1 := congrArg Prod.fst hv
    simpa [tuple] using h1
  have hC : C v = 0 := by
    have h1 := congrArg (fun p : W × (G × G) => p.2.1) hv
    simpa [tuple] using h1
  have hCA : C (A v) = 0 := by
    have h1 := congrArg (fun p : W × (G × G) => p.2.2) hv
    simpa [tuple] using h1
  rw [hd]
  simp only [LinearMap.add_apply, LinearMap.comp_apply]
  rw [hL, hC, hCA]
  simp

/-- **(ii) ⟹ (i)**：三重核包含 ⟹ 分解。 -/
public theorem decomp_of_ker_tuple_le
    (L : V →ₗ[K] W) (C : V →ₗ[K] G) (A : V →ₗ[K] V)
    (h : (tuple L C A).ker ≤ (L.comp A).ker) :
    ∃ (Λ : W →ₗ[K] W) (G0 G1 : G →ₗ[K] W),
      L.comp A = Λ.comp L + G0.comp C + G1.comp (C.comp A) := by
  obtain ⟨Φ, hΦ⟩ := exists_comp_eq_of_ker_le (tuple L C A) (L.comp A) h
  refine ⟨Φ.comp inj1, Φ.comp inj2, Φ.comp inj3, ?_⟩
  rw [hΦ, tuple_eq]
  simp only [LinearMap.comp_add, LinearMap.comp_assoc]

/-- **主定理**：分解 ⟺ 三重核包含。 -/
public theorem decomp_iff_ker
    (L : V →ₗ[K] W) (C : V →ₗ[K] G) (A : V →ₗ[K] V) :
    (∃ (Λ : W →ₗ[K] W) (G0 G1 : G →ₗ[K] W),
        L.comp A = Λ.comp L + G0.comp C + G1.comp (C.comp A))
      ↔ ((tuple L C A).ker ≤ (L.comp A).ker) :=
  ⟨fun ⟨Λ, G0, G1, hd⟩ => ker_tuple_le_of_decomp L C A Λ G0 G1 hd,
   fun h => decomp_of_ker_tuple_le L C A h⟩

end Decomp

end QProofFactor
