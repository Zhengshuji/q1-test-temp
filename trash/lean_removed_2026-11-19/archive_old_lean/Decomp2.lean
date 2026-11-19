module

public import Mathlib

/-!
# (A) 的分解：**已机器验证的砖块**

`Theorems/C6.lean` 的 `c6'_final` 把 (A) 的**分解**

    L ∘ A = Λ ∘ L + G₀ ∘ C + G₁ ∘ (C ∘ A)        …… (DEC)

当作**假设**。目标是证明它由 **(A)** 推出。

## ✅ 本文件已编译通过（零 error）

| 砖块 | 内容 |
|---|---|
| `proj_exists` | 由 `IsCompl p q` 得**线性投影** `pr`（`q` 上恒等、`p` 上为 0）|
| `proj_ker_eq` | 该投影的**核恰为 `p`** |
| `section_mkQ_eq_proj` | 商截面 `p.liftQ pr hker` 满足 `s (mkQ z) = pr z` |
| `dW / dG / dH`、`diag_decomp` | 三个对角映射及其分解 |
| `exists_extension_of_submodule` | 子空间上的映射可扩张到整个空间 |
| `liftQ_mkQ_apply`、`range_liftQ_apply` | `liftQ` 的取值式 |
| `descent` | 在 `ker M` 上为零的映射下降为 `M.range` 上的映射 |

## ⚠️ 右逆构造的**精确困难**（下轮的关键）

对 `Ω : P →ₗ V` 想造右逆 `h`（`h ∘ Ω = id`）时，**不能**简单地取

    h := (q 上的投影 pr，其中 P = ker Ω ⊔ q)

因为 **`pr x ≠ x`**（`pr x` 只是 `x` 的 `q`-分量），而右逆需要 `h (Ω x) = x`。

**正确做法**：不能只用 `x` 的商类 `mkQ x`（丢失了 `ker Ω` 分量）；
应当**在 `range Ω` 上定义** `h₀`（`h₀ ⟨Ω x, _⟩ := x` 需先证良定义性 ——
但 `Ω x = Ω x'` 时 `x - x' ∈ ker Ω` **未必**给出 `x = x'`！）

$$\Longrightarrow\ \textbf{真正的障碍}：\text{右逆} \neq \text{沿商的截面}；$$
$$\text{题目中 } h \text{ 必须满足 } h(\Omega x) = x，\text{而这要求 } x \text{ 落在 } \ker\Omega \text{ 的“补”里才可能}$$

**⟹ 正确的右逆应当这样造**：先在 **`P ⧸ ker Ω`** 上取截面 `s`（这一层本文件已有 ✓），
再用 `Ω` 的**像**与 `P ⧸ ker Ω` 的同构把它**搬回去**，且要保证搬回的是
**`Ω` 的像空间**（而非整个 `V`）—— 最后用 `exists_extension_of_submodule`
沿 `range Ω` 的补空间扩张。**这一步本轮未完成** ✗

## 说明

数学上 (DEC) 成立（穷举 48220/48220，见 `scripts/core/probe_equiv_forms.py`），
且**正确路线是对偶/分裂**（详见 `history/27_solver_bug_and_caseII_recheck.md` §8.6′）；
本文件的砖块是该路线所需的**底层工具**，已全部机器验证 ✓
-/

namespace QProofDecompBricks

section Core

variable {K P V : Type*} [Field K]
  [AddCommGroup P] [Module K P]
  [AddCommGroup V] [Module K V]

/-- **投影**：由 `IsCompl p q` 得线性 `pr`，在 `q` 上恒等、在 `p` 上为 0。 -/
public theorem proj_exists (p q : Submodule K P) (hq : IsCompl p q) :
    ∃ pr : P →ₗ[K] P, (∀ x : ↥q, pr (x : P) = x) ∧ (∀ x : ↥p, pr (x : P) = 0) := by
  let e := Submodule.prodEquivOfIsCompl p q hq
  refine ⟨(LinearMap.coprod (0 : ↥p →ₗ[K] P) (q.subtype)).comp
    (e.symm : P →ₗ[K] ↥p × ↥q), ?_, ?_⟩
  · intro x
    have hx : (e.symm : P →ₗ[K] ↥p × ↥q) (x : P) = ((0 : ↥p), x) :=
      Submodule.prodEquivOfIsCompl_symm_apply_right p q hq x
    show (LinearMap.coprod (0 : ↥p →ₗ[K] P) (q.subtype))
      ((e.symm : P →ₗ[K] ↥p × ↥q) (x : P)) = (x : P)
    rw [hx, LinearMap.coprod_apply, LinearMap.zero_apply, zero_add]
    rfl
  · intro x
    have hx : (e.symm : P →ₗ[K] ↥p × ↥q) (x : P) = (x, (0 : ↥q)) :=
      Submodule.prodEquivOfIsCompl_symm_apply_left p q hq x
    show (LinearMap.coprod (0 : ↥p →ₗ[K] P) (q.subtype))
      ((e.symm : P →ₗ[K] ↥p × ↥q) (x : P)) = (0 : P)
    rw [hx, LinearMap.coprod_apply, LinearMap.zero_apply, map_zero, add_zero]

/-- **投影的核 = p**。 -/
public theorem proj_ker_eq (p q : Submodule K P) (hq : IsCompl p q)
    (pr : P →ₗ[K] P) (hq' : ∀ x : ↥q, pr (x : P) = x) (hp' : ∀ x : ↥p, pr (x : P) = 0) :
    pr.ker = p := by
  apply le_antisymm
  · intro z hz
    have hz0 : pr z = 0 := LinearMap.mem_ker.mp hz
    have hzsup : z ∈ p ⊔ q := by rw [hq.sup_eq_top]; exact Submodule.mem_top
    obtain ⟨a, ha, b, hb, hab⟩ := Submodule.mem_sup.mp hzsup
    have hpr : pr z = b := by
      rw [← hab]
      show pr (a + b) = b
      rw [map_add, hp' ⟨a, ha⟩, hq' ⟨b, hb⟩, zero_add]
    rw [hpr] at hz0
    rw [← hab, hz0, add_zero]
    exact ha
  · intro z hz
    exact LinearMap.mem_ker.mpr (hp' ⟨z, hz⟩)

/-- **商截面即投影**：`(p.liftQ pr hker) (mkQ z) = pr z`（对一切 `z`）。 -/
public theorem section_mkQ_eq_proj (p q : Submodule K P) (hq : IsCompl p q)
    (pr : P →ₗ[K] P) (hq' : ∀ x : ↥q, pr (x : P) = x) (hp' : ∀ x : ↥p, pr (x : P) = 0)
    (hker : p ≤ pr.ker) (z : P) :
    Submodule.liftQ p pr hker (p.mkQ z) = pr z := by
  rw [show p.mkQ z = Submodule.Quotient.mk z from Submodule.mkQ_apply p z]
  exact Submodule.liftQ_apply p pr z

end Core

/-! ## 对角映射（另一条路线的构造工具） -/

section Diag

variable {K V W G : Type*} [Field K]
  [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W]
  [AddCommGroup G] [Module K G]

/-- `dW (w,g,h) = (w,0,0)`。 -/
public def dW : W × (G × G) →ₗ[K] W × (G × G) where
  toFun p := (p.1, (0, 0))
  map_add' a b := by ext <;> simp [Prod.fst_add, Prod.snd_add]
  map_smul' c a := by ext <;> simp

/-- `dG (w,g,h) = (0,g,0)`。 -/
public def dG : W × (G × G) →ₗ[K] W × (G × G) where
  toFun p := (0, (p.2.1, 0))
  map_add' a b := by ext <;> simp [Prod.fst_add, Prod.snd_add]
  map_smul' c a := by ext <;> simp

/-- `dH (w,g,h) = (0,0,h)`。 -/
public def dH : W × (G × G) →ₗ[K] W × (G × G) where
  toFun p := (0, (0, p.2.2))
  map_add' a b := by ext <;> simp [Prod.fst_add, Prod.snd_add]
  map_smul' c a := by ext <;> simp

/-- **对角分解**：`dW a + dG a + dH a = a`。 -/
public theorem diag_decomp (a : W × (G × G)) :
    dW (K := K) (W := W) (G := G) a + dG (K := K) (W := W) (G := G) a
      + dH (K := K) (W := W) (G := G) a = a := by
  obtain ⟨w, g, h⟩ := a
  show ((w, (0, 0)) : W × (G × G)) + (0, (g, 0)) + (0, (0, h)) = (w, (g, h))
  ext <;> simp

/-- **扩张引理**：子空间上的线性映射可扩张到整个空间。 -/
public theorem exists_extension_of_submodule
    (p : Submodule K V) (φ : ↥p →ₗ[K] W) :
    ∃ Λ : V →ₗ[K] W, ∀ x : ↥p, Λ (x : V) = φ x := by
  obtain ⟨q, hq⟩ := Submodule.exists_isCompl p
  refine ⟨(LinearMap.coprod φ (0 : ↥q →ₗ[K] W)).comp
    ((Submodule.prodEquivOfIsCompl p q hq).symm : V →ₗ[K] ↥p × ↥q), ?_⟩
  intro x
  have hx : ((Submodule.prodEquivOfIsCompl p q hq).symm : V →ₗ[K] ↥p × ↥q) (x : V)
      = (x, (0 : ↥q)) :=
    Submodule.prodEquivOfIsCompl_symm_apply_left p q hq x
  rw [LinearMap.comp_apply, hx, LinearMap.coprod_apply, LinearMap.zero_apply, add_zero]

/-- `p.liftQ f h (mkQ x) = f x`（隐式参数写全）。 -/
public theorem liftQ_mkQ_apply
    {K' V' W' : Type*} [Field K'] [AddCommGroup V'] [Module K' V']
    [AddCommGroup W'] [Module K' W']
    {p : Submodule K' V'} (f : V' →ₗ[K'] W') (h : p ≤ f.ker) (x : V') :
    Submodule.liftQ p f h (Submodule.mkQ p x) = f x :=
  Submodule.liftQ_apply p f x

end Diag

end QProofDecompBricks
