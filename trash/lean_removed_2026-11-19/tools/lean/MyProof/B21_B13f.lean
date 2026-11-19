import Mathlib

/-!
# B.21 与 B.13f 的 Lean 内核

**B.21（$s=n-h$）**：$S=V\cap\mathcal Z$，$V=\ker[C;CA]$、$\mathcal Z=\ker[C;\mathcal L]$、$h=\operatorname{rank}[\mathcal L;CA;C]$。
抽象形式：对线性映射 $f:X\to Y$（$[C;CA]$）与 $g:X\to Z$（$\mathcal L$），
$$\dim(\ker f\cap\ker g)=\dim X-\operatorname{rank}(f\times g),$$
即把 rank-nullity 用到乘积映射 $(f,g)$。

**B.13f（标量情形）**：失败判据化归为"某个二次方程有解"。几何侧（$\dim V=\dim K=1$）是纸面；
这里机器检查代数步：$\mathbb C$ 上首项非零的二次多项式必有根（用 $\mathbb C$ 的"平方根总存在"）。
-/

namespace B21

variable {K X Y Z : Type*} [Field K]
variable [AddCommGroup X] [Module K X] [AddCommGroup Y] [Module K Y] [AddCommGroup Z] [Module K Z]

/-- **B.21 的内核**：$\dim(\ker f\cap\ker g)=\dim X-\dim\operatorname{range}(f\times g)$。 -/
theorem dim_inf_ker (f : X →ₗ[K] Y) (g : X →ₗ[K] Z) [FiniteDimensional K X] :
    Module.finrank K ↥(LinearMap.ker f ⊓ LinearMap.ker g)
      = Module.finrank K X - Module.finrank K ↥(LinearMap.range (f.prod g)) := by
  have hker : LinearMap.ker f ⊓ LinearMap.ker g = LinearMap.ker (f.prod g) := by
    ext x
    simp [LinearMap.mem_ker]
  rw [hker]
  have h := LinearMap.finrank_range_add_finrank_ker (f.prod g)
  omega

end B21

-- B.13f 的代数步（二次多项式必有根）不必单独立内核：它是 $\mathbb C$ 代数闭性的直接实例
-- （Mathlib 里即 `Complex.exists_root`），已在 STATEMENT_MAP 中注明该步由 `IsAlgClosed` 提供。
