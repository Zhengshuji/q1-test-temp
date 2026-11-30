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

## 2. 证明（全局 Smith 形）

令 $D=\deg\Delta$。在 PID $\mathbb Q[t]$ 上取 Smith 形
$$UMV=\operatorname{diag}(s_1,\dots,s_\rho,0,\dots,0),\qquad s_1\mid\cdots\mid s_\rho,$$
$U,V$ 幺模。行列式因子的基本关系给出 $g_\rho=s_1\cdots s_\rho$（首一化）。因 $g_\rho\mid\Delta$
（$\Delta$ 是其中一个 $\rho$ 阶子式），每个 $s_i\mid\Delta$。

令 $R=\mathbb Q[t]/(\Delta)$。$U,V$ 模 $\Delta$ 后仍可逆，故 $M\bmod\Delta$ 与
$\operatorname{diag}(s_1,\dots,s_\rho)$ 在 $R$ 上有相同的 $\mathbb Q$-线性秩。

对单个 $s_i$：写 $\Delta=s_iq_i$。乘法 $x\mapsto s_ix$ 在 $R$ 上的核为理想 $(q_i)$，其
$\mathbb Q$-维数为 $\deg\Delta-\deg q_i=\deg s_i$；故其秩为 $D-\deg s_i$。对 $i=1,\dots,\rho$ 求和：

$$
\operatorname{rank}_{\mathbb Q}(M\bmod\Delta)
=\sum_{i=1}^{\rho}(D-\deg s_i)
=\rho D-\deg(s_1\cdots s_\rho)
=\rho D-\deg g_\rho . \qquad\square
$$

（$\rho=0$ 时两边为 $0$。该证明不需要在 $\overline{\mathbb Q}$ 上分解 $\Delta$，也不需要局部赋值。）

## 3. 算法与位成本

1. 求 $\rho$ 与一个非零 $\rho$ 阶子式 $\Delta$：用 $\mathbb Q(t)$ 上的无分数消元（Bareiss），
   $\Delta$ 的系数是原矩阵的子式，位长由子式界控制；
2. 在 $\mathbb Q[t]/(\Delta)$ 中把 $M$ 表成 $\mathbb Q$-线性映射（乘 $t$ 的伴随矩阵幂给出每个元素的
   乘法矩阵），得 $m\deg\Delta\times n\deg\Delta$ 的有理矩阵；
3. 一次有理消元求其秩。

位成本：$\deg\Delta\le\rho d$，矩阵尺寸 $O(m\rho d)\times O(n\rho d)$，元素位长
$\operatorname{poly}(\mathcal L)$；消元 $\operatorname{poly}(m,n,d,\mathcal L)$。
**不需要任何 Smith 形、不需要枚举子式。**

原型 `verify_pinned_pipeline.py` 的 `Sections.profile` 已把有限部分切换到该公式（无穷远用 §3.5 的局部截断），
并对每个 $e$ 断言它与旧的 Plücker gcd、对角 Gram 无穷远阶一致；实跑通过。

## 3.5 无穷远的局部截断

有限图表用 $\Delta$；无穷远（局部坐标 $t=0$）**不能**直接套整个 $\deg g_\rho$——那会同时计入其他
有限点。改用局部截断：设局部 Smith 赋值为 $v_1,\dots,v_\rho$ 且 $v_i\le A$，取 $B=A+1$，在
$R_B=\mathbb Q[t]/(t^B)$ 上，$M_\infty\bmod t^B$ 的 $\mathbb Q$-秩为
$$\sum_{i=1}^{\rho}(B-v_i)=\rho B-v_\infty,$$
故
$$\boxed{\ v_\infty=\rho B-\operatorname{rank}_{\mathbb Q}(M_\infty\bmod t^B)\ }$$
（$t^B$ 不必是最大子式，只需 $B>\max_i v_i$）。证明与 §2 相同：在局部 DVR 上取 Smith 形，
$U,V$ 模 $t^B$ 仍可逆，逐个 $s_i$ 的乘法核维数为 $v_i$。

## 4. 与 DP 的接口

取求值矩阵的 $g=g(e)$ 个一般独立列组成标架 $B_e$，两张图使用相同列。标架外积是 $\det F_e\otimes\mathcal O(-ge)$ 的非零截面。取其有限图表的一个非零满阶子式 $\Delta$，得到
$D(e)=ge+\deg g_g(B_e)+v_\infty,\qquad
\deg g_g(B_e)=g\deg\Delta-\operatorname{rank}_{\mathbb Q}(B_e\bmod\Delta).$
无穷远的 $v_\infty$ 按 §3.5 对同一标架作局部截断。$g=0$ 时取 $D(e)=0$。例如 $E=\mathcal O(1)$、$e=0$，全截面矩阵在两图都是无公共零点的一行，直接用它会得到零。取标架 $X$，其外积总零阶为一，给出正确的 $D(0)=1$。全截面矩阵用于最低求值秩 $c(e)$。

于是 $D(e)$ 的计算只需**两次**（两张图表）§3 的线性代数，不需要 §7 的全部 $\delta_j$、
也不需要 §8 的整棵 Schur 树；后者仍可用于需要全部 $\delta_j$ 的场合。

## 5. 备注

- 该恒等式也解释了为什么"最大子式 gcd 的次数"比"全部行列式因子"容易：它只依赖
  **一个**参考子式与商环上的秩，不依赖每个 $\delta_j$ 的完整赋值。
- 用平方自由部分 $\Delta_{\rm sf}$ 时，缺陷变为 $\sum_{\alpha:\Delta(\alpha)=0}(\rho-\operatorname{rank}M(\alpha))$。每个丢秩点按秩亏计数。例如 $M=tI_2$、$\Delta=t^2$，平方自由模数给出缺陷 $2$，但不同坏根只有一个。要保持原零阶，使用 $\Delta$，或保证每个根的模数指数至少为该根处最大的局部 Smith 赋值。

## 6. 相关文件

- [PINNED_SPLITTING_DP.md](PINNED_SPLITTING_DP.md)（$D(e)$ 的原始计算）
- [PINNED_RANK_STRATIFICATION.md](PINNED_RANK_STRATIFICATION.md)（§7 Taylor 秩、§8 Schur 消元）
- [PINNED_END_TO_END_COMPLEXITY.md](PINNED_END_TO_END_COMPLEXITY.md)
