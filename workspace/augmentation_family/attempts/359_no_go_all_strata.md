# 359 完整 no-go：仿射线性解码下，**任何层**都编不出非平凡乘法

> 承接 354（pinned no-go）、357（$m=1$）、358（中间层的 Grassmannian 结构）。
> 本文件证明一条**覆盖所有秩层**的 no-go，它把 354 与 357 都作为特例包含，
> 也是 98 号"tiered no-go"建议的最后一层。

## 目标

证明：在**仿射线性解码**（$x,y,z$ 是自由行参数的仿射线性函数）下，
不存在 q1 gadget 能在任何层上强加**非平凡**的乘法关系 $z=xy$。

## 设想与理由

358 把降秩层写成 Grassmannian 上的并：
$$P_\omega=\{R:\operatorname{rank}H=\omega,(5a)\}
=\bigcup_{W\in\mathrm{Gr}(\omega,k),\ W\supseteq\operatorname{row}H_0}M_W,$$
$$M_W=\{R:\ h_i\in W,\ g_i\in W\}\qquad(\text{线性空间}),$$
并指出：**在每个 $M_W$ 的开稠密子集上 $(5a)$ 自动成立**——因为 $\operatorname{rank}H=\omega$ 时
$\operatorname{row}H=W$，而 $g_i\in W$ 故 $\operatorname{row}H_A\subseteq W=\operatorname{row}H$。

于是可行集在每个层块上就是"$\operatorname{rank}H=\omega$（开）$\cap$ $(5b)$（开）"——**开集**。
而 $(5b)$ 是打开放条件，所以"$z=xy$ 在每个可行点上成立"就变成"二次多项式在开集上为零"，
从而在该线性空间上恒零。剩下的只是一件初等的事：**两个仿射线性函数之积等于一个仿射线性函数，必退化**。

## 做法与证明

> **定理（no-gadget，仿射线性解码）.** 固定 $(A,C,L_0)$ 与层 $\omega$。设
> 1. 固定行协调（$\operatorname{row}H_{A,0}\subseteq\operatorname{row}H_0$）；
> 2. $x,y,z$ 是自由行参数的**仿射线性**函数；
> 3. $z=xy$ 在**每个**可行 $R$ 上成立（可行集非空）。
>
> 则对每个使 $\mathcal F\cap M_W\ne\varnothing$ 的 $W\in\mathrm{Gr}(\omega,k)$：
> $$\text{或者 } x|_{M_W}\equiv\text{常数},\quad\text{或者 } y|_{M_W}\equiv\text{常数},$$
> 因而在该层块上 $z=xy$ 退化成**线性**关系。特别地，$z=xy$ 在**每个**层块上都退化，
> 不存在非平凡的乘法编码。

*证明.*
**第一步（可行性在层块内是开集）.** 在 $M_W$ 上，$\operatorname{rank}H=\omega$ 是开条件
（补集 $\{\operatorname{rank}\le\omega-1\}$ 由子式定义，闭）；$(5b)$ 是开条件（322：坏集闭）。
且二者成立时 $\operatorname{row}H=W$，故 $(5a)$ 自动成立（$g_i\in W$）。
所以
$$\mathcal F\cap M_W=\{\operatorname{rank}H=\omega\}\cap(5b)\cap M_W$$
是 $M_W$ 中的 **Zariski 开集**。若它非空，则因 $M_W$ 是不可约仿射空间而 **Zariski 稠密**。

**第二步（二次式在开集上为零 ⟹ 在线性空间上恒零）.** 由假设 $z-xy$ 在 $\mathcal F\cap M_W$ 上为零；
稠密 ⟹ 它在 $M_W$ 上恒为零（作为 $\mathcal F\cap M_W$ 的闭包）。即
$$z|_{M_W}=(x|_{M_W})\cdot(y|_{M_W})\quad\text{作为 }M_W\text{ 上的多项式恒等式}.$$

**第三步（退化）.** $M_W$ 是仿射空间，$x|,y|,z|$ 都是**仿射线性**的。把它们的线性部分记为 $\dot x,\dot y,\dot z$。
比较二次部分：
$$0=\text{二次部分}(z-xy)=-\dot x\cdot\dot y .$$
多项式环是整环，故 $\dot x=0$ 或 $\dot y=0$，即 $x|_{M_W}$ 或 $y|_{M_W}$ 是**常数**。
于是 $z=xy$ 在该块上退化为"$z=$ 常数 $\times$ 另一因子"，是**线性**关系。$\square$

**推论 1（354 是特例）**：钉住时只有一个 $W_0$，退化的结论就是 354 的"只能线性"。
**推论 2（357 是特例）**：$m=1$、$\omega=r$ 时可行集落在 $(\operatorname{row}H_0)^2$ 里。

## 进展

1. **完整 no-go 已证**（三步），覆盖所有秩层，比 354 + 357 更强；
2. 关键的结构输入是 358 的 Grassmannian 分解——**降秩层是线性层块之并，而 $(5a)$ 在张满的开集上自动成立**；
3. 证明用到的实质只有两条：$(5b)$ 是开条件；两个仿射函数之积是二次的。

## 最终结论

1. **在仿射线性解码下，乘法门不可能存在**（任何层）。
2. 因此 83/96 号设想的"用 q1 编 ETR 的乘法"这条路，在这个架构里**走不通**——
   与 5 轮 gadget 尝试全部失败的经验完全一致，但现在有了**证明**。
3. **硬度方向必须换架构**（或者接受"q1 没有 hardness"），例如：
   让解码非线性（$x,y,z$ 允许是参数的任意多项式），或放弃逐行同一性。

## 放弃原因

- 定理**只覆盖仿射线性解码**：若 $x,y,z$ 是三次多项式，则 $z-xy$ 是六次，第二步仍成立
  （六次式在开集上为零 ⟹ 在 $M_W$ 上恒零），但第三步的"退化"论证需要重新做——
  六次恒等式可以有非平凡解。**这是唯一没覆盖的情形**。
- 没有讨论"用可行性本身（而非 $z=xy$）编码"的非 gadget 方案。

## 残留价值

- **一条覆盖所有秩层的 no-go**（仿射线性解码），把 354/357 统一；
- 明确了硬度的**唯一可能出口**：非线性解码（或放弃逐行同一性）；
- 顺带确认了 358 的 Grassmannian 分解是这条线的核心结构。

## 相关文件

- [358](358_clp_counterexample.md)（Grassmannian 分解与判据）
- [354](354_pinned_gadgets_cannot_multiply.md)（pinned no-go，本定理的特例）
- [357](357_clp_single_row.md)（$m=1$ 的 CLP，本定理的特例）
- [356](356_expert98_audit.md)（98 号建议的 tiered no-go）
- [322](322_hyperplane_determinism_components.md)（坏集闭）

## 状态

- 定理（仿射线性解码）：**[已证-纸面]**（三步：开集 + 稠密 + 二次退化）。
- 非线性解码：**[未覆盖]**（唯一缺口）。
- 对硬度路线的影响：**[结构性否定]**。
