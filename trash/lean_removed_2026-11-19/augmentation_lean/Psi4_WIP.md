# WIP：5c-4 满射与同构（未编译通过）

> 2026-11-08。在 Psi3（`psi_mem`/`psi_inj`/`psiK` 已过）基础上，本轮写了满射、`kerEquiv`、
> `rank_identity` 的草稿，但**未编译通过**；失败点已定位。状态：**[WIP]**。

## 已写的内容（草稿）

* `psiK_surj`：给定 `z : ker (pairMap)`，取 $z=(c_a,c_b)$；
  $T(c_a\sigma,c_b\sigma)=c_a N\sigma+c_b A N\sigma=0$，故 $(c_a\sigma,c_b\sigma)\in\ker T=\operatorname{im}[Z_1;Z_2]$；
  取 $u_0$，验证 $u_0\in K$，且 $a(u_0)=c_a$、$b(u_0)=c_b$（唯一性），故 `psiK u0 = z`。
* `kerEquiv := LinearEquiv.ofBijective (psiK S hrel) ⟨psi_inj, psiK_surj⟩`；
* `rank_identity`：秩-零化度 + `kerEquiv.finrank_eq` + `finrank (ℂ×ℂ)=2`。

## 第二轮尝试的新发现（2026-11-08）

* `LinearEquiv.ofBijective` 是给**半线性映射** `M →ₛₗ[σ₁₂] M₂` 用的；直接传 `LinearMap` 会报参数形状错。
  需要显式给 `σ₁₂ = RingHom.id ℂ`、`σ₂₁ = RingHom.id ℂ` 与两个 `RingHomInvPair` 实例，
  或改用 `LinearEquiv.mk`（toFun/invFun + 左右逆）。
* `finrank_prod`（root 名，非 `Module.finrank_prod`）与 `finrank_self` 的 `rw` 在
  `finrank ℂ (ℂ × ℂ)` 上没找到模式；可能需要 `show`/`change` 或 `Module.finrank_prod` 的命名空间版本。
  该行的 `synthInstanceFailed` 指向 `[Free ℂ ℂ] [Module.Finite ℂ ℂ]` 的实例搜索。
* `hle2` 的 `rw [finrank_top, hone]` 同样没匹配。
* `rfl` 收尾仍报 “No goals to be solved”——说明 `rw [show psi S u = ... , ha, hb]` 已关闭目标，
  该 `rfl` 应删除。

## 失败点（首轮编译错误）

1. `LinearEquiv.ofBijective` 的参数形状不对（`Application type mismatch`）；
   需查确切签名（可能要求 `LinearMap` 与 `Function.Bijective` 分开传）。
2. `finrank ℂ (ℂ × ℂ) = 2` 的 `simp` 触发 `synthInstanceFailed`（缺 `FiniteDimensional ℂ (ℂ×ℂ)` 实例？）；
   改用 `Module.finrank_prod` + `Module.finrank_self`。
3. 最终 `omega` 缺 `finrank (range pairMap) ≤ 2` 的假设（`hle2` 因第 2 条失败而未成立）。
4. 小问题：`show z.1 = (c_a,c_b) from by ext <;> rfl` 之后 `No goals to be solved`（`ext` 已关闭目标，
   多余的 `rfl` 要去掉）。

## 下一步（下一轮）

1. 查 `LinearEquiv.ofBijective` 签名（`#check @LinearEquiv.ofBijective`）；
2. 用 `Module.finrank_prod`/`finrank_self` 证 `finrank (ℂ×ℂ)=2`；
3. 补 `hle2`，再 `omega`；
4. 编译通过后替换 Psi3 的版本，记 `[Lean 内核]`，并接秩恒等式。

## 相关文件

* [Psi](Psi.md)（5c-3，已过）
* [attempts/140](../attempts/140_hyperplane_rank_identity.md)（纸面证明）

## 状态

* **[WIP，未编译通过]**；Psi3 仍是最后编译通过的版本。
