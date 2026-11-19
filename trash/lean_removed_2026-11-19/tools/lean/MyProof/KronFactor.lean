import Mathlib

/-!
# B.7 与 descriptor 约化的**线性代数内核**（2026-11-02）

本文件机器化两个近期命题中**纯线性代数**的部分（不含 Smith 形/行列式因子）：

1. `kron_block_factor` —— B.7 第 1 步：由 $(5a)$ 得到 $LA=XL+Y_1CA+Y_2C$ 后，铅笔的第一块满足
   $$\lambda L-LA=(\lambda I-X)L-Y_1CA-Y_2C .$$
   这是 $Q_L(\lambda)=P(\lambda)H$ 分块恒等式的"第一行"（另两行是 $CA$ 与 $C$，恒等）。

2. `descriptor_ker` —— descriptor 约化引理（线性映射形式）：若 $\ker J=\ker H$，则对任意
   $D$ 有 $\ker(J\circ D)=\ker(H\circ D)$。取 $J,H$ 为"左乘 $J$、左乘 $H^{\mathsf T}$"、
   $D$ 为"乘 $D(\lambda)^{\mathsf T}$"，就是 $R(\lambda)y=0\iff Q'(\lambda)^{\mathsf T}y=0$ 那一步。

**差异**：B.7 的其余部分（局部 Smith 形、行列式因子的 $\mu$-赋值）依赖 $\mathbb C[\mu]$ 上的
Smith 理论，仍未 Lean 化；见 [proof/t4b_infinite_divisors/theorem.md](../../../proof/t4b_infinite_divisors/theorem.md)。
-/

namespace KronFactor

open Matrix

variable {K : Type*}

/-- **B.7 第 1 步**：$LA=XL+Y_1CA+Y_2C$ ⟹ $\lambda L-LA=(\lambda I-X)L-Y_1CA-Y_2C$。 -/
theorem kron_block_factor [CommRing K] {q n p : ℕ}
    (L : Matrix (Fin q) (Fin n) K) (A : Matrix (Fin n) (Fin n) K)
    (C : Matrix (Fin p) (Fin n) K)
    (X : Matrix (Fin q) (Fin q) K) (Y₁ Y₂ : Matrix (Fin q) (Fin p) K)
    (hY : L * A = X * L + Y₁ * (C * A) + Y₂ * C) (lam : K) :
    lam • L - L * A = (lam • 1 - X) * L - Y₁ * (C * A) - Y₂ * C := by
  have h1 : (lam • 1 - X) * L = lam • L - X * L := by
    rw [Matrix.sub_mul, smul_mul, Matrix.one_mul]
  rw [h1, hY]
  abel

/-- **descriptor 约化引理**（线性映射形式）：$\ker J=\ker H$ ⟹ $\ker(J\circ D)=\ker(H\circ D)$。

矩阵版（$J$ = 左乘 $J$、$H$ = 左乘 $H^{\mathsf T}$、$D$ = 乘 $D(\lambda)^{\mathsf T}$）即
$R(\lambda)y=0\iff Q'(\lambda)^{\mathsf T}y=0$。 -/
theorem descriptor_ker [Field K]
    {V W Q : Type*} [AddCommGroup V] [Module K V] [AddCommGroup W] [Module K W]
    [AddCommGroup Q] [Module K Q]
    (J H : V →ₗ[K] W) (D : Q →ₗ[K] V) (hker : LinearMap.ker J = LinearMap.ker H) :
    LinearMap.ker (J.comp D) = LinearMap.ker (H.comp D) := by
  rw [LinearMap.ker_comp, LinearMap.ker_comp, hker]

end KronFactor
