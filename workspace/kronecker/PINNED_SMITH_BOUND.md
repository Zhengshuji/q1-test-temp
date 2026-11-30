# 矩形秩亏 Smith：清分母、坏素数与位长记账

> 2026-11-30（按审阅意见重写）。对象是 [PINNED_RANK_STRATIFICATION](PINNED_RANK_STRATIFICATION.md)
> §5 第 1 项。本文把位长记账写到可引用的程度：归一化、次数/高度界、坏素数的 Bézout 判据与计数、
> 多数票 + CRT。仍不声称实现常数与模素数 Smith 的具体算法细节（后者引用 Storjohann 2000 与 KKS 1987）。
> 这份记录讨论完整 Smith 计算路线。主定理走局部加边秩分支。全部行列式因子可另用[截断 Taylor 秩](PINNED_RANK_STRATIFICATION.md#7-用截断-taylor-秩恢复全部行列式因子)确定性计算。

## 1. 编码与归一化

设 $M\in\mathbb Q[t]^{m\times n}$，逐系数写成

$$
M_{ij}(t)=\sum_{\ell=0}^{d}\frac{u_{ij\ell}}{v_{ij\ell}}t^\ell,
\qquad |u_{ij\ell}|,|v_{ij\ell}|\le 2^\tau .
$$

令 $N=mn(d+1)$，$D$ 为全部系数分母的最小公倍数：

$$
D\le\prod_{i,j,\ell}v_{ij\ell}\le 2^{N\tau},\qquad
M^\ast=D\,M\in\mathbb Z[t]^{m\times n},\qquad
H\le 2^{\tau}D\le 2^{(N+1)\tau}.
$$

记 $\tau^\ast=\lceil\log_2 H\rceil=O\bigl(mn(d+1)\tau\bigr)$。

> **记号**：本文的 $H$ 是**系数高度**，与 [PINNED_FIXED_SPLITTING](PINNED_FIXED_SPLITTING.md)
> 铅笔里的线性映射 $H$ 无关；本文的 $B$（位长界）与那里的紧集合 $B$ 也无关。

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

**引理 4（统一 Bézout 次数界）.** 设 $h_1,\dots,h_T\in K[t]$，$\gcd(h_1,\dots,h_T)=1$，
$N=\max_i\deg h_i\ge1$。则存在 $u_i$，$\deg u_i\le N-1$，且 $\sum_i u_i h_i=1$。

*证明*：取 $h_1$，$d=\deg h_1$；任取 Bézout 恒等式 $a_1h_1+\cdots+a_Th_T=1$。
对 $i\ge2$ 作带余除法 $a_i=q_ih_1+u_i$，$\deg u_i<d$；令 $u_1=a_1+\sum_{i\ge2}q_ih_i$。
则 $\sum_i u_ih_i=1$，且 $\deg\bigl(\sum_{i\ge2}u_ih_i\bigr)\le(d-1)+N$，
故 $\deg(u_1h_1)\le N+d-1$，即 $\deg u_1\le N-1$。其余 $\deg u_i<d\le N$。$\square$

（界的尖锐性：$h_1=t^N$、$h_2=(t-1)^N$ 时任何 Bézout 系数都有 $\deg u_i\ge N-1$。）

对 $h_\nu=f_{j,\nu}/g_j$ 应用引理 4（$N=D_j:=jd$，$D_j\ge1$），得到 $B_u=D_j-1$。
乘积 $u_\nu f_{j,\nu}$ 的次数 $\le(D_j-1)+D_j=2D_j-1$，故线性系统取
$R_j=2D_j$ 行（系数 $t^0,\dots,t^{2D_j-1}$；$b=\operatorname{coeff}(g_j)$ 补零对齐）。
$D_j=0$（即 $d=0$）时所有子式为常数、$\delta_j$ 为常数，不需要这一支。
若某个 $h_\nu$ 是非零常数，引理 4 的"常数情形"直接给出 $u_\nu=1/h_\nu$。

把 $u_\nu$ 的系数（$T_j(B_u+1)$ 个变量）映到 $\sum_\nu u_\nu f_{j,\nu}$ 的系数，
得整数矩阵 $F_j$（$R_j$ 行）。令 $r_j=\operatorname{rank}_{\mathbb Q}F_j$。
Bézout 方程给出 $\operatorname{rank}F_j=\operatorname{rank}[F_j\mid b]$；取一个非零的 $r_j$ 阶子式
$\Delta_j\in\mathbb Z\setminus\{0\}$ 作为**秩保持证书**。另取一个非零 $j$ 阶子式 $f_j^0$，
记 $\ell_j=\operatorname{lc}(f_j^0)\ne0$。

**引理 5（模素数 gcd 保持）.** 若 $p\nmid\Delta_j\ell_j$，则
$$
\gcd_\nu(f_{j,\nu}\bmod p)\ =\ g_j\bmod p
$$
（允许差非零常数；两边首一后严格相等）。因此 $\delta_{j,p}=\delta_j\bmod p$。

*证明要点*：$p\nmid\Delta_j$ 使 $F_j$ 与增广矩阵模 $p$ 后秩仍相等，Bézout 方程模 $p$ 有解，
故 $\gcd_\nu(\bar f_{j,\nu})\mid\bar g_j$；又 $g_j\mid f_{j,\nu}$ 给反向整除。$p\nmid\ell_j$ 保证
$\bar g_j$ 次数不下降。$\square$

### 3.3 坏素数个数的上界

Hadamard：$|\Delta_j|\le r_j^{r_j/2}H_j^{r_j}$，$r_j\le R_j=2D_j$，故

$$
\log_2|\Delta_j|\le R_j\log_2H_j+\tfrac{R_j}{2}\log_2R_j,\qquad
\log_2|\ell_j|\le \log_2H_j .
$$

即 $\log|\Delta_j|\le2D_j\log H_j+D_j\log(2D_j)$。

所有坏素数都包含在 $E=\prod_{j=1}^{\rho}\Delta_j\ell_j$ 的素因子中，于是不同坏素数的个数

$$
B_{\mathrm{bad}}\ \le\ \sum_{j=1}^{\rho}\Bigl[(R_j+1)\log_2H_j+\tfrac{R_j}{2}\log_2R_j\Bigr],
$$

在 $R_j=2D_j$ 时 $B_{\mathrm{bad}}=O\bigl(d\rho^3(\tau^\ast+\log(\rho(d+1)+2))\bigr)$。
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
对 $p\in G$，模 $p$ 的 Smith 次数向量与真实值一致，故 $\deg\delta_{j,p}=\deg\delta_j$。
另一方面 $p\nmid E_0$ 给出 $p\nmid\ell_j$，而 $\operatorname{lc}(g_j)\mid\operatorname{lc}(f_j^0)=\ell_j$，
故 $\deg(\bar g_j)=\deg g_j$；又 $\bar g_j\mid\gcd_\nu(\bar f_{j,\nu})=\delta_{j,p}$。
于是两个首一多项式次数相同且一个整除另一个，故
$\delta_{j,p}=\operatorname{monic}(\bar g_j)=\delta_j\bmod p$。
**这一步不需要 $p\nmid\Delta_j$**（引理 5 只用于给出坏素数的上界）。

CRT：$\prod_{p\in G}p\ge 2^{K-B_{\mathrm{bad}}}>2^{2B+1}$，故每个系数（分子、分母 $\le 2^B$）
可唯一有理重构。最后的确定性检查：

- 逐 $p\in G$ 比较重构的 $\delta_j\bmod p$ 与 $\delta_{j,p}$；
- 首一性；$\delta_{j-1}\mid\delta_j$；次数向量与多数票一致；
- $j>\rho$ 直接返回 $0$。

这些检查不枚举子式，全部是多项式位运算。

## 5. 矩形、秩亏与 KKS 的引用范围

- **秩**：先算 $\rho=\operatorname{rank}_{\mathbb Q(t)}M^\ast$。用 Bareiss 无分数消元（每步做乘、减与
  **精确除法**：除以上一主元，整除性由 Sylvester 恒等式保证；不做一般有理数除法），第 $j$ 个主元对应
  某个 $j$ 阶子式的行列式；消元过程中间量都是原矩阵的子式，由引理 2 界住，步数与位长均为多项式。
  $j>\rho$ 时 $\delta_j=0$ 直接赋值。
- **$\ell_j$ 的计算**：同一消元的第 $j$ 个主元给出一个非零 $j$ 阶子式 $f_j^0$；其系数由引理 2 界住，
  $\ell_j=\operatorname{lc}(f_j^0)$ 是其中一个非零系数，故 $\log_2|\ell_j|\le\log_2H_j+O(1)$；
  确定它只需读出该主元多项式的首项，代价已含在消元里。
- **降秩对齐**：对每个素数 $p$，若 $\rho_p<\rho$ 丢弃；否则把长度 $\rho$ 的次数向量与多数票比较。
  这样 $j\le\rho$ 的不变因子逐项对齐，$j>\rho$ 不参与重构。
- **模素数 Smith（$\mathbb F_p[t]$，确定性）**：Storjohann 2000（ETH Diss. No. 13922）
  Prop. 7.16 给出任意 $m\times n$、任意秩 $r$、任意主理想环（含 $\mathbb F_p[t]$）上的**确定性**
  Smith 算法：$S$ 用 $O(nm\,r^{\theta-2}\log r)$ 次环运算，含变换 $(U,V)$ 用
  $O(nm\,r^{\theta-1}(\log n+m))$。对 $\mathbb F_p[t]$，每次 Arith/Gcdex/Stab 的位代价由次数
  $O(nd)$ 与 $\log p$ 控制（Storjohann 的复杂度模型保证中间矩阵次数为 $O(nd)$；引用时须把这一步
  与 Prop. 7.16 的操作模型逐项对齐），故总位复杂度为多项式。
  - KKS 1987 Theorem 4.1 只覆盖 $\mathbb Q[x]$ 的**非奇异方阵**，且只写 "in P"（无显式界）；
    §1 末段的矩形推广只是 remark（cf. KKS 1990）。
  - KKS 1990（*Linear Algebra Appl.* 136:189–208）覆盖任意形状/秩，但为 **Las Vegas**。
  - Kannan 1985 的 Hermite 是确定性的；其 Smith 部分的多项式时间被 KKS 1987 §1 质疑。
  - **快速**确定性 Smith（$\tilde O(n^\omega d)$）仍是公开问题（Labahn–Neiger–Zhou 2017 §1），
    但不影响这里的 $\mathbf P$ 成员性。
- **KKS 1987 的引用范围**：*SIAM J. Algebraic Discrete Methods* **8(4):683–690, 1987**
  （DOI 10.1137/0608057）；Theorem 4.1 = "SMITH FORM over $\mathbb Q[x]$ is in P"（确定性、串行、
  **未给显式复杂度界**）；本文把其 Bézout 线性系统论证推广到全部 $j$ 阶子式的集合
  （引理 4–5），从而给出模素数 gcd 保持的判定。不应把方阵定理原样写成矩形定理。

## 6. 仍未闭合

1. **快速确定性 Smith**：Storjohann 2000 已给确定性多项式算法（basic-operation 界），
   但确定性 $\tilde O(n^\omega d)$ 仍 open（LNJ 2017）；本文只需要 $\mathbf P$ 成员性，故不阻塞。
2. 上述消元/重构各环节的显式位长常数（本文只给渐近多项式界）。

## 7. 相关文件

- [PINNED_RANK_STRATIFICATION.md](PINNED_RANK_STRATIFICATION.md)（$\delta_j$ 分层与 Smith 路线）
- [PINNED_FIXED_SPLITTING.md](PINNED_FIXED_SPLITTING.md)（gcd 分支与位复杂度声明）
- [PINNED_MAIN_THEOREM.md](PINNED_MAIN_THEOREM.md) §5
