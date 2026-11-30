# 有限频率的秩分层：行列式因子方案

> 2026-11-30。按 [PINNED_FIXED_SPLITTING](PINNED_FIXED_SPLITTING.md) §"用 gcd 分支代替不可约因子分解"
> 与 [PINNED_MAIN_THEOREM](PINNED_MAIN_THEOREM.md) §5 的路线，把"异常频率上的秩查询"归约到一个
> 独立的代数命题。第 4–6 节保留早期 Smith 算法路线。第 7 节给出计算全部行列式因子的确定性多项式位算法。

## 1. 命题（秩分层）

设 $M(t)\in\mathbb Q[t]^{r\times s}$，$p(t)\in\mathbb Q[t]$ 平方自由。对 $j\ge0$ 定义
$j$ 阶行列式因子

$$
\delta_j(M)=\gcd\{\text{全部 }j\times j\text{ 子式}\}\ \text{（取首一）},\qquad \delta_0=1
$$

（$j>\min(r,s)$ 时没有 $j$ 阶子式，约定 $\delta_j=0$；并约定 $\gcd(p,0)=p$。）
令 $g_j=\gcd(p,\delta_j)$（取首一、平方自由），并置

$$
p_i=\frac{g_{i+1}}{g_i}\qquad(i=0,1,\dots,m),\qquad m=\min(r,s).
$$

**命题.** 对 $p$ 的每个根 $\alpha$（在 $\overline{\mathbb Q}$ 中），

$$
p_i(\alpha)=0\iff \operatorname{rank}M(\alpha)=i .
$$

并且 $p=\prod_{i=0}^{m}p_i$（首一形式下严格相等）。
（层指标用 $i$；总秩仍记 $\rho$。本文的 $r,s$ 是行、列数，与
[PINNED_SMITH_BOUND](PINNED_SMITH_BOUND.md) 的 $m,n$ 无关。）

## 2. 证明

**2.1 行列式因子判据.** 对任意 $\alpha$，

$$
\operatorname{rank}M(\alpha)<j
\iff \text{全部 }j\times j\text{ 子式在 }\alpha\text{ 处为零}
\iff \delta_j(\alpha)=0 .
$$

（$\delta_j$ 是全部 $j$ 阶子式的 gcd，其根恰为公共根。）

**2.2 分层.** $g_j=\gcd(p,\delta_j)$ 的根是"$p$ 的根且 $\operatorname{rank}<j$"。
由 $\operatorname{rank}<j\Rightarrow\operatorname{rank}<j+1$ 得 $g_j\mid g_{j+1}$（在 $p$ 平方自由时
两者都平方自由）。于是 $p_i=g_{i+1}/g_i$ 的根恰为

$$
\{\alpha:p(\alpha)=0,\ \operatorname{rank}M(\alpha)<i+1\}\setminus
\{\alpha:p(\alpha)=0,\ \operatorname{rank}M(\alpha)<i\}
=\{\alpha:p(\alpha)=0,\ \operatorname{rank}M(\alpha)=i\}.
$$

又 $\bigcup_{i=0}^{m}\{\operatorname{rank}=i\}$ 覆盖 $p$ 的全部根，且各层不交。
取 $m=\min(r,s)$：$\delta_{m+1}=0$，故 $g_{m+1}=p$；又 $g_0=\gcd(p,1)=1$。于是望远镜乘积给出

$$
\prod_{i=0}^{m}p_i=\frac{g_{m+1}}{g_0}=p
$$

（首一化后严格相等）。$\square$

## 3. 用到拟阵交查询上

设当前分支的根集合由平方自由因子 $f\mid p$ 表示。一次独立性查询涉及列子矩阵
$M_S(t)$（$|S|=h$）。查询流程：先算 $M_S$ 在 $\mathbb Q(t)$ 上的秩；若 $<h$，直接返回"依赖"；
否则取一个非零 $h$ 阶参考子式，把它的根按独立性二分。令

$$
d_S=\gcd\bigl(f,\ \delta_h(M_S)\bigr).
$$

则 $d_S$ 的根是"这批列在该频率不独立"，$f/d_S$ 的根是"独立"（在 $f$ 的根上二分）。
若两支都非空，就在两支上分别重启拟阵交；由于 $f$ 平方自由，非平凡二分树的叶子数
$\le\deg f$，节点数 $O(\deg f)$。

### 3.1 查询矩阵：系数空间与纤维空间

必须区分两个空间：

- **系数空间**：$V_{e}\subseteq\bigoplus_i S_{a_i-e}$，维数 $N_0=\sum_i(a_i+1)=A+b\le n$；
  它只用于地面集大小与参数化。
- **纤维空间**：$E=\bigoplus_{i=1}^{b}\mathcal O(a_i)$，$\operatorname{rank}E=b$；一个截面在频率 $\lambda$
  的求值像落在 $\mathbb C^{b}$。

逐点独立性用的是**求值矩阵**
$$M_S(t)\in\mathbb Q[t]^{b\times h},$$
第 $i$ 行是第 $i$ 个块坐标在 $[1:t]$ 处的取值（次数 $\le a_i-e_j$），不是系数向量拼成的 $N_0\times h$ 矩阵。

- **列数**：若 $h>b$，则 $h$ 列在每点的像都落在 $\mathbb C^b$ 内，自动相关；故只需 $h\le b\le n$。
- **次数**：$M_S$ 的元素次数 $\le a_{\max}\le n$；$h$ 阶子式满足
  $$\deg\le\sum_{i\in I}a_i-\sum_{j\in J}e_j\le A\le n .$$
- **位长**：$V_e$ 由块结构与 $W_0$ 的线性方程组定义，基向量系数位长 $\operatorname{poly}(\mathcal L)$；
  求值不增加位长。

**警告（系数独立 ≠ 逐点独立）**：单个 $\mathcal O(a)$ 中两个不同的多项式截面可以在系数空间线性独立，
但每点的像只占一维。因此任何用 $N_0\times h$ 系数矩阵算出的秩都必须先经求值映射 $t\mapsto[1:t]$
（或先证一条秩等价引理），否则不是逐点秩。

于是 $M_S$ 是 $b\times h$（$h\le b$）的多项式矩阵，元素次数 $\le n$、高度 $\operatorname{poly}(\mathcal L)$。
$\delta_h(M_S)$ 的粗界为 $\deg\le hn\le n^2$、位长 $\operatorname{poly}(\mathcal L)$；
结构化子式的更紧界是上面的 $A\le n$。两者不冲突。

$\gcd(f,\delta_h)$ 的位成本：主算法走 §8 的模 $f$ Schur 分支（不先算全局 $\delta_h$）；
若用全局 $\delta_h$，则由 [PINNED_SMITH_BOUND](PINNED_SMITH_BOUND.md) §2–4 的界控制。两条路都是
$\operatorname{poly}(\mathcal L)$。
这关闭了原先 §5.2 的接口。

## 4. $\delta_j$ 的计算：Smith 标准形路线

**命题（依赖矩形推广；原为"定理"）.** 设 $M\in\mathbb Q[t]^{m\times n}$，元素次数 $\le d$，
清分母后系数高度为 $H$（位长 $\tau^\ast=\log_2H$；编码约定见
[PINNED_SMITH_BOUND](PINNED_SMITH_BOUND.md) §1），$\rho=\operatorname{rank}_{\mathbb Q(t)}M$。
在 [PINNED_SMITH_BOUND](PINNED_SMITH_BOUND.md) §3–6 的矩形、秩亏推广成立时，可在
$\operatorname{poly}(m,n,d,\tau^\ast)$ 位时间内计算 $\delta_0,\dots,\delta_\rho$（首一）；
其**确定性**依赖模素数 Smith 的引用，见 SB §6.1（当前尚未闭合）。

*证明路线.* $\mathbb Q[t]$ 是 PID，Smith 形 $UMV=\operatorname{diag}(s_1,\dots,s_\rho,0,\dots,0)$，
$s_1\mid\cdots\mid s_\rho$（Smith 对角元；勿与 [PINNED_FIXED_SPLITTING](PINNED_FIXED_SPLITTING.md)
的选列 $s_j$ 混淆）。行列式因子与 Smith 对角元的关系是
$\delta_j=\prod_{i\le j}s_i$（$j\le\rho$），$j>\rho$ 时 $\delta_j=0$；一次 Smith 计算即得全部 $\delta_j$。
方阵非奇异情形的确定性多项式时间算法见 Kaltofen–Krishnamoorthy–Saunders
（*SIAM J. Algebraic Discrete Methods* **8(4):683–690, 1987**，DOI 10.1137/0608057）Theorem 4.1；
**矩形/秩亏情形不能把该定理原样引用**（该文只做非奇异方阵）。矩形/秩亏的确定性 Smith 见
Storjohann 2000（ETH Diss. No. 13922）Prop. 7.16（任意主理想环、$O(nm\,r^{\theta-2}\log r)$ 环运算）；
判定层面另可用 [PINNED_SMITH_BOUND](PINNED_SMITH_BOUND.md) §3 的引理 4–5（统一 Bézout 次数界 +
模素数 gcd 保持）。

**三方面的界**（详细记账见 SB §2–4）。

1. **次数**：$\deg\delta_j\le jd$。
2. **位长**：$\operatorname{bitsize}(\delta_j)=O\bigl(jd+j\log_2H+j\log(j(d+1))\bigr)$。
3. **时间**：在上述推广成立时为 $\operatorname{poly}(m,n,d,\tau^\ast)$；确定性见 SB §6.1。

**加边子式的定位.** 它不作为全局 $\delta_j$ 计算的主引擎（避免组合爆炸），只保留在单次拟阵交的
局部秩查询中（[PINNED_FIXED_SPLITTING](PINNED_FIXED_SPLITTING.md) 的"加边"用法）。

### 4.1 与 DP 前缀条件的接口

DP 的三项数据 $g(e),c(e),D(e)$ 都从同一个秩分层读出：

- $g(e)$：$V_e$ 的求值矩阵在 $\mathbb Q(\lambda)$ 上的秩（函数域消元）。
- $c(e)=\min_{\lambda\in\mathbb P^1}\operatorname{rank}E_e(\lambda)$：有限处 $\delta_r(E_e)$ 无根
  $\iff$ 每点秩 $\ge r$；无穷远在另一图表检查。故 $c(e)$ 是使 $\delta_r$ 在两张图表都无根的最大 $r$。
  **算法上**直接读 §8 的分支树：每个叶子秩恒定，$c(e)=\min(\text{叶子秩})$（两张图表取 min），
  叶子数 $\le\deg p$。
- $D(e)$：令 $g=g(e)$。秩下降除子是全部 $g$ 阶子式的公共零点（含无穷远），故
  $$D(e)=ge+\deg\delta_g(E_e)+v_\infty,$$
  其中 $v_\infty$ 是另一图表上 $\delta_g$ 在局部坐标 $0$ 处的赋值；与
  [PINNED_SPLITTING_DP](PINNED_SPLITTING_DP.md) 的"$D(e)=ge+$秩下降除子总重数"一致。

$\deg\delta_g(E_e)$ 的**主路径**是 [最大子式 gcd 的直接计算](PINNED_MAX_MINOR_GCD.md) 的商环秩公式
（一次取 $\Delta$ + 商环上求秩）；$v_\infty$ 用其局部截断版本。§7 的 Taylor 秩与 §8 的 Schur 消元
保留为需要全部 $\delta_j$ 或局部最小秩时的备选。三项都在同一多项式位预算内。
于是 DP 的 $c(e_j)\ge j$、$g(e_j)=j\Rightarrow s_j=D(e_j)$ 不需要独立的计算路径。

> 注：$c(e)$ 由分支树的**叶子秩最小值**给出（§8），与 $D(e)$ 的商环秩公式是两次独立计算；
> 前者问"每点秩的最小值"，后者问"最大子式 gcd 的次数"。

## 5. 仍未闭合的接口

1. **显式常数**：矩形秩亏 Smith 的位长记账已在 [PINNED_SMITH_BOUND](PINNED_SMITH_BOUND.md) §1–4
   给出渐近界；显式常数与模素数 Smith 的确定性引用仍见 SB §6；
2. **拟阵交分支的常数与位长记账**：叶子 $\le\deg p$ 的计数见
   [PINNED_FIXED_SPLITTING](PINNED_FIXED_SPLITTING.md) §"位复杂度与结论范围"，这里缺的是显式常数。

（$M_S(t)$ 的规模与位长由 §3.1 关闭；DP 前缀数据 $g,c,D$ 的统一由 §4.1 关闭。）

## 6. 与现有文本的关系

- 正确性部分（§2–3）是 [PINNED_FIXED_SPLITTING](PINNED_FIXED_SPLITTING.md) §"用 gcd 分支代替
  不可约因子分解"的精确化：原文用"加边子式"做同一件事；这里改用行列式因子，便于引用标准 Smith 算法。
- 算法部分（§4）把 $\delta_j$ 的计算归约到 Smith 标准形；矩形秩亏的位长记账见
  [PINNED_SMITH_BOUND](PINNED_SMITH_BOUND.md) §1–4，确定性引用见其 §6.1。
- 位复杂度、见证提取与原始模型对应仍见 [PINNED_MAIN_THEOREM](PINNED_MAIN_THEOREM.md) §5–6 与
  [PINNED_WITNESS](PINNED_WITNESS.md)。

## 7. 用截断 Taylor 秩恢复全部行列式因子

**命题。** 对稠密有理表示的 $M(t)\in\mathbb Q[t]^{r\times s}$，一般秩 $\rho$ 及所有首一行列式因子 $\delta_0,\ldots,\delta_\rho$ 可在确定性多项式位时间内计算。计算调用有理线性代数、行列式和一元 gcd。Smith 形仅用于证明正确性。

设元素次数至多 $d$。求一般秩和一个非零 $\rho$ 阶参考子式 $\Delta$，可用 $\min(r,s)d+1$ 个整数处的特化秩与子式插值。$\rho=0$ 时只输出 $\delta_0=1$。若 $\Delta$ 为常数，则所有非零行列式因子都为 $1$。其余情形令 $L=\deg\Delta$，$p$ 为 $\Delta$ 的首一平方自由部分。因为 $\delta_\rho\mid\Delta$，所有非零赋值都来自 $p$ 的根。

对 $h=1,\ldots,L$ 构造 $rh\times sh$ 块矩阵 $J_h(M;t)$。块 $(i,j)$ 在 $i\ge j$ 时为 $M^{(i-j)}(t)/(i-j)!$，其余为零。对 $\alpha$ 特化后，它表示 $M(\alpha+\varepsilon)$ 在 $\overline{\mathbb Q}[\varepsilon]/(\varepsilon^h)$ 上的乘法。

记 Smith 非零因子为 $u_1\mid\cdots\mid u_\rho$，$v_i(\alpha)=\operatorname{ord}_{t=\alpha}u_i$。Smith 两侧的幺模变换代入 $\alpha+\varepsilon$ 后仍可逆。每个因子的局部单位乘法也可逆，因此第 $i$ 个因子贡献 $\max(0,h-v_i(\alpha))$ 的秩。矩形零块的贡献为零。于是

$$
z_h(\alpha):=\rho h-\operatorname{rank}J_h(M;\alpha)
=\sum_{i=1}^\rho\min(h,v_i(\alpha)).
$$

取 $z_0=0$，差 $z_h-z_{h-1}$ 恰为赋值至少 $h$ 的因子数。所有赋值至多 $L$，且按 Smith 因子的整除顺序非降。因此

$$
\operatorname{ord}_{t=\alpha}\delta_j
=\sum_{h=1}^{L}\max(0,j+z_h(\alpha)-z_{h-1}(\alpha)-\rho).
$$

**根集合细化。** 初始以 $p$ 表示所有根。对每个 $h$，用加边子式和 gcd 按 $J_h$ 的特化秩细化每个当前因子。当前主元子式须在分支的全部根上非零。一个加边子式的 gcd 给出其消失的根，在其余根上升级主元。若所有加边子式都消失，则由 Schur 补得到该分支的秩。每层始终划分同一个 $p$ 的根集合，故最多有 $\deg p$ 个非空因子。各末端因子上的赋值序列恒定，用上式计算其在 $\delta_j$ 中的指数，再相乘即可。

**位界。** $L\le\rho d$。$J_h$ 是 $rh\times sh$ 的块矩阵，$h\le L\le\rho d\le n^2$，故尺寸至多
$\rho n^2\times\rho n^2$；元素次数 $\le n$（Taylor 系数为原系数乘二项式系数），清分母后位长
$\operatorname{poly}(\mathcal L,\log n)$。加边子式可直接在当前矩阵上用有理行列式和插值计算。
每个根至多经历 $h\min(r,s)$ 次主元升级，所有真分裂按根分割，因此每一层的总节点数是多项式。
分支因子始终整除同一个 $p$，位长由其因子高度界控制。输出的每个 $\delta_j$ 整除 $\Delta$，
重构也保持多项式次数与位长。

[精确回归](verify_pinned_invariants.py)在 6 支铅笔上与 Smith 形的累计因子完全一致，覆盖矩形秩亏、重复根、非实根及参考子式的多余根。Kronecker 主定理继续使用更小的局部加边秩查询和所需的最高子式总重数。

局部块 Toeplitz 秩与部分重数的关系可参见 Noferini–Van Dooren。这里把 Taylor 展开的中心保留为符号变量，再用 gcd 在参考子式的根集上统一重构全局行列式因子。 [Computing a compact local Smith–McMillan form](https://doi.org/10.1080/03081087.2024.2340746)

## 8. 模平方自由因子的 Schur 消元

主算法的局部秩查询可以直接维护模 $f$ 的 Schur 补。这里 $f$ 是原平方自由参考因子的分支因子。节点保存已消去的主元数 $k$，以及 Schur 补各项在 $\mathbb Q[t]/(f)$ 中的标准余式。初始化取原矩阵模 $f$，令 $k=0$。

**循环不变量.** 节点写为 $(f,I,J,\Delta_{I,J},S)$：$f$ 平方自由；$I,J$ 是已消去的原始行、列索引；
$\Delta_{I,J}$ 是当前主元子式；$\gcd(f,\Delta_{I,J})=1$（主元在当前根集上可逆）；$S$ 是标准余式矩阵，且
$$S_{ij}\equiv\frac{\det M_{I+i,J+j}}{\Delta_{I,J}}\pmod f .$$
这条恒等式由 Schur 补公式与 bordered minor 恒等式直接得出，是下面高度界的基础。

若全部余式为零，则每个根处的秩均为 $k$。否则取一个非零余式 $v$，令 $d=\gcd(v,f)$。在 $d$ 的根上保留当前主元数并将现有矩阵模 $d$。在 $f/d$ 的根上，$v$ 是单位，可以用模逆作一次 Schur 更新、删除一行一列，并把 $k$ 加一。每个根上都与相同标量主元的消元一致，因此返回的秩分层与加边子式算法相同。其节点数由根数和主元数的乘积界住。

关键是累积 Schur 更新的**系数高度**。对任一节点，设当前消去的原始行列索引为 $I,J$，$\Delta_{I,J}$ 为相应主元子式。它在当前 $f$ 的全部根上非零。当前每个 Schur 余式都是以下有理式在商环中的唯一标准代表：

$$
\frac{\det M_{I+i,J+j}(t)}{\Delta_{I,J}(t)}\pmod f.
$$

行列索引沿选主元的顺序排列。分子和分母都可从原始查询矩阵用多项式位时间计算。考虑在幂基中乘 $\Delta_{I,J}$ 的矩阵。其系数由模 $f$ 的伴随矩阵幂给出，并具有多项式位长。它可逆，所以标准余式也可以由这一有理线性系统和分子的余式恢复。子式界由此给出对**所有节点**统一的多项式高度界。实际更新使用一元 gcd、模逆和余式运算。每轮在持久化前归约到标准余式，因而每轮运算的输入都受该界控制。模逆可用扩展 gcd，或用同一个商环乘法矩阵求解。

[原型](verify_pinned_pipeline.py)已把有限异常频率的秩查询切换到这个版本。[独立算例](verify_pinned_invariants.py)在同一参考因子中包含多个不同秩、非实根及有理分母，并对换基后的秩分层做精确比较。第 7 节恢复全部行列式因子的实现也可复用此接口。

## 9. 相关文件

- [PINNED_FIXED_SPLITTING.md](PINNED_FIXED_SPLITTING.md)（固定分裂型判据与 gcd 分支）
- [PINNED_MAIN_THEOREM.md](PINNED_MAIN_THEOREM.md) §5（位复杂度）
- [PINNED_SELECTION_PROOF.md](PINNED_SELECTION_PROOF.md)（选列充分性）
- [PINNED_DEC_AUDIT.md](PINNED_DEC_AUDIT.md)
