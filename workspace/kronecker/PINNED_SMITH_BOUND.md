# 矩形秩亏 Smith：清分母、坏素数与位长记账

> 2026-11-30（按审阅意见重写）。对象是 [PINNED_RANK_STRATIFICATION](PINNED_RANK_STRATIFICATION.md)
> §5 第 1 项。本文把位长记账写到可引用的程度：归一化、次数/高度界、坏素数的 Bézout 判据与计数、
> 多数票 + CRT。仍不声称实现常数与模素数 Smith 的具体算法细节（后者引用 Kannan）。

## 1. 编码与归一化

设 $M\in\mathbb Q[t]^{m\times n}$，逐系数写成

$$
M_{ij}(t)=\sum_{\ell=0}^{d}\frac{u_{ij\ell}}{v_{ij\ell}}t^\ell,
\qquad |u_{ij\ell}|,|v_{ij\ell}|\le 2^\tau .
$$

令 $s=mn(d+1)$，$D$ 为全部系数分母的最小公倍数：

$$
D\le\prod_{i,j,\ell}v_{ij\ell}\le 2^{s\tau},\qquad
M^\ast=D\,M\in\mathbb Z[t]^{m\times n},\qquad
H\le 2^{\tau}D\le 2^{(s+1)\tau}.
$$

记 $\tau^\ast=\lceil\log_2 H\rceil=O\bigl(mn(d+1)\tau\bigr)$。

**首一 gcd 在标量缩放下的不变性.** 每个 $j$ 阶子式满足
$\det M^\ast_{I,J}=D^j\det M_{I,J}$；所有 $j$ 阶子式同乘 $D^j$，而 $\delta_j$ 取**首一** gcd，
故

$$
\boxed{\ \delta_j(M^\ast)=\delta_j(M)\ }
$$

（不是 $D^j\delta_j(M)$；最后也不需要除以 $D^j$）。

> **编码约定**：上面的 $D$ 按**逐系数**分母取。若输入约定为每个矩阵元素只有一个公共分母，
> 则 $D\le 2^{mn\tau}$、$\tau^\ast=O(mn\tau)$。论文必须写明采用哪一种。

## 2. 次数与高度界

**引理 1.** $\deg\delta_j\le jd$。

**引理 2（子式高度）.** 任一 $j$ 阶子式的系数满足
$|c|\le H_j:=j!\,(d+1)^{j-1}H^{j}$（排列展开；每个乘积的单个系数至多 $(d+1)^{j-1}$ 项）。

**引理 3（Mignotte）.** 设 $g_j$ 是全部 $j$ 阶子式的整数本原 gcd（正首项），$f$ 是其中任一非零子式。
则
$$
\|g_j\|_1\le 2^{\deg g_j}\|f_{\mathrm{prim}}\|_2
\le 2^{jd}\sqrt{jd+1}\,H_j ,
$$
其中 $\|f_{\mathrm{prim}}\|_2\le\sqrt{jd+1}\,H_j$。于是首一 gcd $\delta_j=g_j/\operatorname{lc}(g_j)$
的每个有理系数的分子、分母均不超过 $C_j=2^{jd}\sqrt{jd+1}\,H_j$，位长

$$
B_j\le jd+\log_2 H_j+\tfrac12\log_2(jd+1)+O(1).
$$

记 $B=\max_{1\le j\le\rho}B_j=O\bigl(\rho d+\rho\tau^\ast+\rho\log(\rho(d+1))\bigr)$。

## 3. 坏素数：判据与计数

### 3.1 秩不降、首项非零**不够**

$M(t)=\operatorname{diag}(t,t+2)$：$\delta_1=1$，$\delta_2=t(t+2)$。模 $p=2$ 后
$M_2=\operatorname{diag}(t,t)$，秩仍为 $2$、首项系数非零，但 $\delta_{1,2}=t\ne1$。
原因：模约化可能让原本互素的多项式出现新的公因子。所以坏素数的判据必须更强。

### 3.2 Bézout 线性系统与秩保持证书

设 $f_{j,1},\dots,f_{j,T_j}$ 为全部 $j$ 阶子式（$T_j=\binom{m}{j}\binom{n}{j}$），
$g_j$ 为它们的本原 gcd（正首项）。因 $g_j\mid f_{j,\nu}$，存在 $u_\nu\in\mathbb Q[t]$ 使

$$
\sum_{\nu=1}^{T_j}u_\nu f_{j,\nu}=g_j .
$$

**引理 3（统一 Bézout 次数界）.** 设 $h_1,\dots,h_T\in K[t]$，$\gcd(h_1,\dots,h_T)=1$，
$D=\max_i\deg h_i\ge1$。则存在 $u_i$，$\deg u_i\le D-1$，且 $\sum_i u_i h_i=1$。

*证明*：取 $h_1$，$d=\deg h_1$；任取 Bézout 恒等式 $a_1h_1+\cdots+a_Th_T=1$。
对 $i\ge2$ 作带余除法 $a_i=q_ih_1+u_i$，$\deg u_i<d$；令 $u_1=a_1+\sum_{i\ge2}q_ih_i$。
则 $\sum_i u_ih_i=1$，且 $\deg\bigl(\sum_{i\ge2}u_ih_i\bigr)\le(d-1)+D$，
故 $\deg(u_1h_1)\le D+d-1$，即 $\deg u_1\le D-1$。其余 $\deg u_i<d\le D$。$\square$

（界的尖锐性：$h_1=t^D$、$h_2=(t-1)^D$ 时任何 Bézout 系数都有 $\deg u_i\ge D-1$。）

对 $h_\nu=f_{j,\nu}/g_j$ 应用引理 3（$D=D_j$，$D_j\ge1$），得到 $B_u=D_j-1$，
线性系统行数 $R_j=D_j+B_u=2D_j-1$。$D_j=0$（即 $d=0$）时所有子式为常数、$\delta_j$ 为常数，
不需要这一支。若某个 $h_\nu$ 是非零常数，引理 3 的"常数情形"直接给出 $u_\nu=1/h_\nu$。

把 $u_\nu$ 的系数（$T_j(B_u+1)$ 个变量）映到 $\sum_\nu u_\nu f_{j,\nu}$ 的系数（至多 $R_j$ 个），
得整数矩阵 $F_j$（$R_j$ 行）。令 $b=\operatorname{coeff}(g_j)$，$r_j=\operatorname{rank}_{\mathbb Q}F_j$。
Bézout 方程给出 $\operatorname{rank}F_j=\operatorname{rank}[F_j\mid b]$；取一个非零的 $r_j$ 阶子式
$\Delta_j\in\mathbb Z\setminus\{0\}$ 作为**秩保持证书**。另取一个非零 $j$ 阶子式 $f_j^0$，
记 $\ell_j=\operatorname{lc}(f_j^0)\ne0$。

**引理 4（模素数 gcd 保持）.** 若 $p\nmid\Delta_j\ell_j$，则
$$
\gcd_\nu(f_{j,\nu}\bmod p)\ =\ g_j\bmod p
$$
（允许差非零常数；两边首一后严格相等）。因此 $\delta_{j,p}=\delta_j\bmod p$。

*证明要点*：$p\nmid\Delta_j$ 使 $F_j$ 与增广矩阵模 $p$ 后秩仍相等，Bézout 方程模 $p$ 有解，
故 $\gcd_\nu(\bar f_{j,\nu})\mid\bar g_j$；又 $g_j\mid f_{j,\nu}$ 给反向整除。$p\nmid\ell_j$ 保证
$\bar g_j$ 次数不下降。$\square$

### 3.3 坏素数个数的上界

Hadamard：$|\Delta_j|\le r_j^{r_j/2}H_j^{r_j}$，$r_j\le R_j=2D_j-1$，故

$$
\log_2|\Delta_j|\le R_j\log_2H_j+R_j\log_2(2R_j),\qquad
\log_2|\ell_j|\le \log_2H_j .
$$

（引理 3 给 $R_j=2D_j-1$，即 $\log|\Delta_j|\le2D_j\log H_j+(2D_j-1)\log(4D_j)$。）

所有坏素数都包含在 $E=\prod_{j=1}^{\rho}\Delta_j\ell_j$ 的素因子中，于是不同坏素数的个数

$$
B_{\mathrm{bad}}\ \le\ \sum_{j=1}^{\rho}\Bigl[(R_j+1)\log_2H_j+R_j\log_2(2R_j)\Bigr],
$$

在 $R_j=2D_j-1$ 时 $B_{\mathrm{bad}}=O\bigl(d\rho^3(\tau^\ast+\log(\rho(d+1)+2))\bigr)$。
$d=0$ 时所有非零行列式因子为 $1$，单独处理。**注意**：$\Delta_j$ 只用于计数，不必实际构造或枚举子式。

## 4. 确定性重构：多数票 + CRT

取前 $K=2B_{\mathrm{bad}}+2B+3$ 个素数。对每个素数 $p$：

1. 若 $p\mid E_0:=\prod_{j=1}^{\rho}\ell_j$，跳过（只需 $\gcd(p,E_0)$，不必分解 $E_0$）；
2. 计算 $M^\ast\bmod p$ 的矩形 Smith 形（$\mathbb F_p[t]$ 上，引用 Kannan 的多项式矩阵算法），
   记 $\rho_p=\operatorname{rank}_{\mathbb F_p(t)}(M^\ast\bmod p)$。若 $\rho_p<\rho$，丢弃该 $p$
   （秩下降必为坏素数）；否则记录长度固定为 $\rho$ 的次数向量
   $\mathbf d(p)=(\deg s_{1,p},\dots,\deg s_{\rho,p})$。

坏素数至多 $B_{\mathrm{bad}}$ 个，故至少 $K-B_{\mathrm{bad}}>K/2$ 个素数保持全部行列式因子，
它们的次数向量相同且等于真实值。取严格多数票的次数向量，得集合 $G$，$|G|>K/2$。
对 $p\in G$，若次数向量与真实值一致，则 $\delta_{j,p}=\delta_j\bmod p$（引理 4）。

CRT：$\prod_{p\in G}p\ge 2^{K-B_{\mathrm{bad}}}>2^{2B+1}$，故每个系数（分子、分母 $\le 2^B$）
可唯一有理重构。最后的确定性检查：

- 逐 $p\in G$ 比较重构的 $\delta_j\bmod p$ 与 $\delta_{j,p}$；
- 首一性；$\delta_{j-1}\mid\delta_j$；次数向量与多数票一致；
- $j>\rho$ 直接返回 $0$。

这些检查不枚举子式，全部是多项式位运算。

## 5. 矩形、秩亏与 KKS 的引用范围

- **秩**：先算 $\rho=\operatorname{rank}_{\mathbb Q(t)}M^\ast$。用 Bareiss 无分数消元（每步消去只做
  乘减，不做除法），第 $j$ 个主元对应某个 $j$ 阶子式的行列式；消元过程中间量都是原矩阵的子式，
  由引理 2 界住，步数与位长均为多项式。$j>\rho$ 时 $\delta_j=0$ 直接赋值。
- **$\ell_j$ 的计算**：同一消元的第 $j$ 个主元给出一个非零 $j$ 阶子式 $f_j^0$；其系数由引理 2 界住，
  $\ell_j=\operatorname{lc}(f_j^0)$ 是其中一个非零系数，故 $\log_2|\ell_j|\le\log_2H_j+O(1)$；
  确定它只需读出该主元多项式的首项，代价已含在消元里。
- **降秩对齐**：对每个素数 $p$，若 $\rho_p<\rho$ 丢弃；否则把长度 $\rho$ 的次数向量与多数票比较。
  这样 $j\le\rho$ 的不变因子逐项对齐，$j>\rho$ 不参与重构。
- **模素数 Smith**：在 $\mathbb F_p[t]$ 上计算，引用 Kannan 的多项式矩阵算法（多项式位时间）；
  其常数与矩形/秩亏情形下的具体界仍需按原文核对（见 §6）。
- **KKS 1987 的引用范围**：其 §4 Theorem 4.1 给出**非奇异方阵**的确定性模素数重构算法；
  本文把其 Bézout 线性系统论证推广到全部 $j$ 阶子式的集合（引理 4），从而覆盖矩形、秩亏输入。
  不应把方阵定理原样写成矩形定理。

## 6. 仍未闭合

1. 模素数 Smith 算法（Kannan）在矩形、秩亏输入下的复杂度引用与常数；
2. 上述消元/重构各环节的显式位长常数（本文只给渐近多项式界）。

## 7. 相关文件

- [PINNED_RANK_STRATIFICATION.md](PINNED_RANK_STRATIFICATION.md)（$\delta_j$ 分层与 Smith 路线）
- [PINNED_FIXED_SPLITTING.md](PINNED_FIXED_SPLITTING.md)（gcd 分支与位复杂度声明）
- [PINNED_MAIN_THEOREM.md](PINNED_MAIN_THEOREM.md) §5
