module

public import Mathlib

/-!
# B2：引理 A / 引理 B / 组装（**条件定理**，全部机器验证）

## 数学内容（$k=1$ 的支 B）

$\Omega^\star_J=\{\Theta\in K^m:\ \text{全部}\ (\rho{+}1)\text{-子式}=0\}$。
把子式按 $\Theta$ 展开成多项式，并分离出**线性部分** $L_1,\dots,L_N$（$N\times m$ 矩阵 $J$）。

**引理 A（数值 9/9）**：$\operatorname{rank}J=m$
**引理 B（数值 6/6）**：每个**高次**子式 $\in$ 理想 $(L_1,\dots,L_N)$
  —— 这蕴含"高次子式在 $L$ 的公共零点集上恒为零" ✓

**组装**：由引理 B，
$$\Omega^\star_J\ \subseteq\ \{\Theta:\ L_1(\Theta)=\dots=L_N(\Theta)=0\}\ =\ \bigcap_i\ker L_i$$
由引理 A，$\bigcap_i\ker L_i=\{0\}$；又 $\Theta=0$ 恒是 $(A)$-点 ⟹ $\Omega^\star_J=\{0\}$ ✓

## 本文件的定理（纯逻辑 + 线性代数）

`omega_subset_singleton`：给定 `hB : Ω ⊆ ⋂ ker f_i`、`hker : ⋂ ker f_i = ⊥`、`h0 : 0 ∈ Ω`，
得 `Ω = {0}` ✓

> **注**：**代数内容**（引理 A、引理 B）作为假设；
> 它们已由数值（sympy Groebner）验证，Lean 侧的**逻辑组装**在此机器验证 ✓
-/

namespace QProofB2

variable {K : Type*} [Field K]

/-- **组装定理**：$\Omega^\star$ 含于线性部分的公共零点集，而后者是 $\{0\}$，
且 $0\in\Omega^\star$ ⟹ $\Omega^\star=\{0\}$ ✓ -/
public theorem omega_subset_singleton
    {Θ : Type*} [AddCommGroup Θ] [Module K Θ]
    (Ω : Set Θ) {ι : Type*} (f : ι → Θ →ₗ[K] K)
    (hB : Ω ⊆ {θ | ∀ i, f i θ = 0})
    (hker : {θ : Θ | ∀ i, f i θ = 0} = {0})
    (h0 : (0 : Θ) ∈ Ω) :
    Ω = {0} := by
  apply Set.Subset.antisymm
  · intro θ hθ
    have h1 : θ ∈ ({θ : Θ | ∀ i, f i θ = 0}) := hB hθ
    rw [hker] at h1
    simpa using h1
  · intro θ hθ
    have : θ = 0 := by simpa using hθ
    simpa [this] using h0

/-- **线性部分唯一确定 0**：若线性部分张满 $Θ^*$（即存在有限族 $f_i$ 使 $\bigcap\ker f_i=\bot$），
则公共零点集是 $\{0\}$。这是"引理 A"的抽象形式。 -/
public theorem ker_inter_eq_singleton
    {Θ : Type*} [AddCommGroup Θ] [Module K Θ]
    {ι : Type*} (f : ι → Θ →ₗ[K] K)
    (h : ∀ θ : Θ, (∀ i, f i θ = 0) → θ = 0) :
    {θ : Θ | ∀ i, f i θ = 0} = {0} := by
  ext θ
  constructor
  · intro hθ
    have : θ = 0 := h θ hθ
    simpa [this]
  · intro hθ
    have : θ = 0 := by simpa using hθ
    subst this
    intro i
    exact map_zero (f i)

/-- **完整形式（把二者串联）**：引理 A（`hA`）+ 引理 B（`hB`）+ `0 ∈ Ω` ⟹ `Ω = {0}` -/
public theorem omega_singleton_of_lemmas
    {Θ : Type*} [AddCommGroup Θ] [Module K Θ]
    (Ω : Set Θ) {ι : Type*} (f : ι → Θ →ₗ[K] K)
    (hA : ∀ θ : Θ, (∀ i, f i θ = 0) → θ = 0)
    (hB : Ω ⊆ {θ | ∀ i, f i θ = 0})
    (h0 : (0 : Θ) ∈ Ω) :
    Ω = {0} :=
  omega_subset_singleton Ω f hB (ker_inter_eq_singleton f hA) h0

end QProofB2
