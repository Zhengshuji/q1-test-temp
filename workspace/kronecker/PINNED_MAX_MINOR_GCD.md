# 最大子式 gcd 次数的直接计算

> 2026-11-30。回应"不经完整 Smith 形，直接算最大子式 gcd 次数"的方向。
> 本文给出一条**初等恒等式**，把 $\deg\gcd(\text{全部 }\rho\text{ 阶子式})$ 化为一次商环上的
> 有理线性代数。等级：**[已证-纸面]**（证明见 §2）；与 DP 的接口见 §3。

## 1. 陈述

设 $M(t)\in\mathbb Q[t]^{m\times n}$，$\rho=\operatorname{rank}_{\mathbb Q(t)}M\ge1$，
$\Delta$ 是任一非零 $\rho$ 阶子式。记
$$g_\rho=\gcd\{\text{全部 }\rho\text{ 阶子式}\}$$
（首一；$\rho=0$ 时约定 $g_\rho=1$）。考虑 $\mathbb Q$-线性映射
$$M\bmod\Delta:\ \bigl(\mathbb Q[t]/(\Delta)\bigr)^{n}\longrightarrow\bigl(\mathbb Q[t]/(\Delta)\bigr)^{m},$$
即把 $M$ 的每个元素模 $\Delta$ 后作乘法。则

$$
\boxed{\ \deg g_\rho=\rho\deg\Delta-\operatorname{rank}_{\mathbb Q}(M\bmod\Delta)\ }
$$

（$\operatorname{rank}_{\mathbb Q}$ 指把商环当作有限维 $\mathbb Q$-向量空间后的秩）。

## 2. 证明

在 $\overline{\mathbb Q}$ 上分解 $\Delta=c\prod_{\alpha}(t-\alpha)^{m_\alpha}$（$\Delta$ 非零，
$m_\alpha\ge1$）。由中国剩余，
$$\mathbb Q[t]/(\Delta)\otimes\overline{\mathbb Q}\cong\bigoplus_\alpha\overline{\mathbb Q}[\varepsilon]/(\varepsilon^{m_\alpha}).$$
秩在扩域下不变，故只需逐 $\alpha$ 计算 $M(\alpha+\varepsilon)$ 在
$\overline{\mathbb Q}[\varepsilon]/(\varepsilon^{m_\alpha})$ 上的秩。

设局部 Smith 因子为 $u_1\mid\cdots\mid u_\rho$（$\rho\times\rho$ 对角块），
$v_i=\operatorname{ord}_{t=\alpha}u_i$。在 $\alpha+\varepsilon$ 处，$u_i$ 是单位乘以
$\varepsilon^{v_i}$；乘以 $\varepsilon^{v_i}$ 在 $\overline{\mathbb Q}[\varepsilon]/(\varepsilon^{m})$
上的秩为 $m-\min(m,v_i)$。矩形零块（$n-\rho$ 列、$m-\rho$ 行）贡献为零。故
$$\operatorname{rank}\bigl(M(\alpha+\varepsilon)\bigr)=\sum_{i=1}^{\rho}\bigl(m_\alpha-\min(m_\alpha,v_i)\bigr).$$

关键：$g_\rho\mid\Delta$（$g_\rho$ 是全部 $\rho$ 阶子式的 gcd，$\Delta$ 是其中之一），所以在每个 $\alpha$
$$m_\alpha=\operatorname{ord}_\alpha\Delta\ \ge\ \operatorname{ord}_\alpha g_\rho=\sum_{i=1}^{\rho}v_i\ \ge\ \max_i v_i .$$
于是 $\min(m_\alpha,v_i)=v_i$，从而
$$\operatorname{rank}\bigl(M(\alpha+\varepsilon)\bigr)=\rho m_\alpha-\sum_i v_i .$$

对 $\alpha$ 求和：
$$\operatorname{rank}_{\mathbb Q}(M\bmod\Delta)
=\sum_\alpha\Bigl(\rho m_\alpha-\sum_i v_i\Bigr)
=\rho\deg\Delta-\sum_i\deg u_i
=\rho\deg\Delta-\deg g_\rho . \qquad\square$$

（最后一步用 $g_\rho=\prod_{i=1}^{\rho}u_i$ 的首一化，$\deg g_\rho=\sum_i\deg u_i$。）

## 3. 算法与位成本

1. 求 $\rho$ 与一个非零 $\rho$ 阶子式 $\Delta$：用 $\mathbb Q(t)$ 上的无分数消元（Bareiss），
   $\Delta$ 的系数是原矩阵的子式，位长由子式界控制；
2. 在 $\mathbb Q[t]/(\Delta)$ 中把 $M$ 表成 $\mathbb Q$-线性映射（乘 $t$ 的伴随矩阵幂给出每个元素的
   乘法矩阵），得 $m\deg\Delta\times n\deg\Delta$ 的有理矩阵；
3. 一次有理消元求其秩。

位成本：$\deg\Delta\le\rho d$，矩阵尺寸 $O(m\rho d)\times O(n\rho d)$，元素位长
$\operatorname{poly}(\mathcal L)$；消元 $\operatorname{poly}(m,n,d,\mathcal L)$。
**不需要任何 Smith 形、不需要枚举子式。**

## 4. 与 DP 的接口

DP 需要 $D(e)=ge+\deg g_g(E_e)+v_\infty$（[RANK §4.1](PINNED_RANK_STRATIFICATION.md#41-与-dp-前缀条件的接口)）。
DP 需要 $D(e)=ge+\deg g_{g(e)}(E_e)+v_\infty$（[RANK §4.1](PINNED_RANK_STRATIFICATION.md#41-与-dp-前缀条件的接口)），
其中 $g_{g}(E_e)$ 是 $E_e$ 的全部 $g$ 阶子式的 gcd（$g=g(e)$）。它直接用 §1 的恒等式算：
取一个非零 $g$ 阶子式 $\Delta$，
$$\deg g_g=g\deg\Delta-\operatorname{rank}_{\mathbb Q}(E_e\bmod\Delta).$$
无穷远在另一图表重复一次，$v_\infty$ 同理（局部坐标 $0$ 处的赋值）。

于是 $D(e)$ 的计算只需**两次**（两张图表）§3 的线性代数，不需要 §7 的全部 $\delta_j$、
也不需要 §8 的整棵 Schur 树；后者仍可用于需要全部 $\delta_j$ 的场合。

## 5. 备注

- 该恒等式也解释了为什么"最大子式 gcd 的次数"比"全部行列式因子"容易：它只依赖
  **一个**参考子式与商环上的秩，不依赖每个 $\delta_j$ 的完整赋值。
- 若把 $\Delta$ 换成它的**平方自由部分** $\Delta_{\rm sf}$，则 $m_\alpha=1$，关键不等式
  $m_\alpha\ge\max_i v_i$ 可能失败；此时同一推导给出的是 $\deg\operatorname{rad}(g_\rho)$
  （即 $g_\rho$ 的不同根数），**不是重数**。要得到 $\deg g_\rho$ 必须保留原来的 $\Delta$
  （或至少保留 $\ge\max_i v_i$ 的幂次）。

## 6. 相关文件

- [PINNED_SPLITTING_DP.md](PINNED_SPLITTING_DP.md)（$D(e)$ 的原始计算）
- [PINNED_RANK_STRATIFICATION.md](PINNED_RANK_STRATIFICATION.md)（§7 Taylor 秩、§8 Schur 消元）
- [PINNED_END_TO_END_COMPLEXITY.md](PINNED_END_TO_END_COMPLEXITY.md)
