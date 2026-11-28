# 803 THIN-FEAS：薄层可行性问题的陈述与结构

## 目标

把 801–802 得到的判据固定成一个**明确的判定问题**，并记下它的结构性质（哪些集合是闭的、哪些是开的），
为后续"从什么归约"做准备。本文不给出复杂度结论。

## 问题陈述

> **THIN-FEAS.** 输入：$k,d'\le k$、$t\le k$、整数矩阵 $Z''\in\mathbb C^{k\times k}$、$T\subseteq\mathbb C^{k}$
> （$\dim T=t$）、$U_0\subseteq T$。设 $H$ 的取法为"行张成 $U$"（$q$ 行、$d'=\operatorname{rank}H$）。
> 问：是否存在 $d'$ 维子空间 $U\supseteq U_0$，使
> 1. $\dim(U\cap T)<d'+t-k$ 之类**薄层条件**成立（见下注），
> 2. $UZ''\subseteq U+T$（相容），
> 3. $\deg g_\rho=0$（可行，见 802）？

**薄层条件**：$a=\dim(U\cap T)$ 满足 $d'+t-k<a$，且 $a<d'$——两个不等式同时把"薄"与"$\rho$-判据可用"
固定下来（$a<d'$ 是 802 命题的前提）。在最小例里 $k=4,t=2,d'=2$：$d'+t-k=0<a=1<2$ ✓。

## 结构（已证/易证）

| 事实 | 理由 |
|---|---|
| $\{U:\dim(U\cap T)\ge a_0\}$ 是闭的（Schubert 型） | 秩条件 |
| $\{U:UZ''\subseteq U+T\}$ 是闭的 | 含 $Z''$ 的线性条件：$(UZ'')\subseteq U+T$ 等价于某个矩阵的秩等式 |
| $\{U:\text{坏}\}$ 在固定层上闭（Paper V 推论 12） | 系数判据把坏写成有限个多项式的公共零点；投影 $\mathbb P^1\times G_\alpha\to G_\alpha$ 闭 |
| $\{U:\text{可行}\}$ 在固定层上开 | 它是坏集的补 |
| 802 的判据：可行 $\iff\deg g_\rho=0$ | $g_\rho$ 是 $[\,T\cap U;\lambda H-HZ''\,]$ 各 $d'$-子式的 gcd |

于是 THIN-FEAS 等价于：

> 给定 $Z'',T,U_0$，固定 $a$，"**相容且坏**"这个闭集是否等于整条薄层？

## 与 802 判据的接口

802 给出的两个条件都是有限、可计算的：

- 相容性：$UZ''\subseteq U+T$（纯线性代数，输入里是 $Z''$ 与 $U$）；
- 可行性：$\deg g_\rho=0$，其中 $g_\rho$ 的系数是 $U$ 的坐标（图卡内）的多项式，次数有界。

所以 THIN-FEAS 是一个"**含 $\exists U$ 的代数判定问题**"，输入数据（$Z'',T,U_0$）以整数矩阵给出。

## 可能的归约方向（尚未做）

1. **从多项式组可行性**：把"某组多项式有公共根"编码成"某个 $U$ 处 $\rho(\lambda_0)<d'$"，用
   $Z''$ 的分块结构承载方程。难点：$U$ 是 Grassmann 变量，不是自由向量，需先验证图卡可以编码足够多的自由度。
2. **从拟阵/子式选择问题**：若把 $Z''$ 限制成"投影到若干坐标"的矩阵，则 $UZ''\subseteq T\cap U$ 变成
   关于 $U$ 的**坐标选择**条件，"整层坏"可能对应图论/拟阵里的困难组合问题。
3. **上界方向**：THIN-FEAS 在 $d',t$ 固定时可能是多项式可解的（枚举图卡 + gcd），这给出参数化上界；
   这一类结果本身也有价值（与 Paper I 的 XP 结果平行）。

## 现状与边界

- 没有复杂度结论（NP-hard 或多项式都未定）；
- 判据本身在 $a=1$ 与 $a=2$ 的小例上验证过（801/802）；
- 本轮**只做问题陈述与结构整理**，不产生新定理。

## 残留价值

- 一个边界清楚、输入明确、可与既有复杂度文献对话的判定问题；
- 三条候选归约路径，每条都指明了第一道障碍；
- 与 Paper V 判据的接口已打通（都是 gcd／子式层面）。

## 相关文件

- [801](801_thin_stratum_probe.md)（薄层反例与可实现性）、[802](802_thin_two_extremes.md)（整层坏/整层可行与 $\rho$-判据）；
- 脚本：[thin_dim_criterion.py](../thin_dim_criterion.py)、[thin_rho_criterion.py](../thin_rho_criterion.py)、[thin_a2_test.py](../thin_a2_test.py)。

## 上界方向：一个 XP 型判定（本轮）

> **2026-11-29 更正**：以下 XP 论证**不成立**。THIN-FEAS 问的是 $C_a\subseteq B_a$，
> 不是 $X=C_a\cap B_a$ 是否等于整条 $S_a$；$C_a$ 真闭时 $S_a$ 的一般点不在 $C_a$ 里，
> 该检验不提供信息。详见 [805](805_thin_generic_point_gap.md) 与证书
> [thin_generic_gap.py](../thin_generic_gap.py)。本节的"XP 已证"结论撤回；
> 可判定性仍由代数闭域的量词消去给出。

**命题（可判定性，XP 型）.** 在 $q>d'$ 的前提下，THIN-FEAS 可判定；更具体地，它等价于
**在一个一般点（generic point）上做一次检验**，而这一次检验由有限次 gcd 计算组成。

**论证.** 由 802 与 Paper V：
1. "相容"$\{UZ''\subseteq U+T\}$ 与"坏"$\{\deg g_\rho>0\}$ 在固定层上都是**闭**条件
   （前者是秩条件，后者是 Paper V 推论 12 加定理 13 的"逐点坏 $\Rightarrow$ 一致坏"）；
2. 因此 $X=\{U:\text{相容且坏}\}$ 是薄层里的闭集；THIN-FEAS 问的是 $X$ 是否等于整条薄层；
3. 代数闭域上，不可约簇的**真**闭子集不含非空开集，故
   $$X=\text{整层}\iff X\ \text{含非空 Zariski 开集}\iff \text{一般点}\in X .$$
   于是把图卡坐标取成形如 $t_1,\dots,t_N$ 的独立超越元、在有理函数域 $\mathbb C(t_1..t_N)$ 上做一次判定即可；
4. 那一次判定是：相容性（$\mathbb C(t)$ 上的秩）、以及"$\deg g_\rho>0$"（$\mathbb C(t)[\lambda]$ 上有限个
   $d'$-子式的 gcd 次数）——都是有限次消元，$d'$ 固定时为 $k$ 的多项式规模的算术运算。

**结论的强度**（如实）：这给出 THIN-FEAS 的可判定性与一个 **XP（参数 $d'$）** 型的上界；
但它**不是**"$q1$ 在 P 里"的结论——两个理由：
- 判据只覆盖薄层里的固定 $a$；外层还要对所有 $a$（以及所有 $d'$）量词化；
- 位复杂度（系数高度增长）未做；消元的实际代价随 $d'$ 指数增长。

**意义**：它把"NP-hard 的难度必须来自哪里"定位清楚——不能来自"薄层可行性本身不可判定"，
也不能来自固定 $d'$ 的枚举；只能来自 $d'$ 或 $Z''$ 的编码规模。

## 路径 2 的第一批数据：坐标投影型 $Z''$（本轮）

取 $Z''_S=\operatorname{diag}(1_S)$（行向量作用就是**投影到坐标子集 $S$**），$k=4$、$T=\operatorname{span}\{e_1,e_2\}$、
薄图卡 36 点，逐个 $S$ 统计（脚本 `thin_projection.py`）：

```
S              compat  feas  bad   verdict
{}                36     0   36   ALL BAD
{1}               36     0   36   ALL BAD
{2}               36    27    9   mixed
{1,2}             36    27    9   mixed
{3}               12     9    3   mixed
{1,3}             12     9    3   mixed
{2,3}             12     0   12   ALL BAD
{1,2,3}           12     0   12   ALL BAD
{4}               12     0   12   ALL BAD
{1,4}             12     0   12   ALL BAD
{2,4}             12     9    3   mixed
{1,2,4}           12     9    3   mixed
{3,4}             36    27    9   mixed
{1,3,4}           36    27    9   mixed
{2,3,4}           36     0   36   ALL BAD
{1,2,3,4}         36     0   36   ALL BAD
```

两个观察：

1. **补集不变性**：$S$ 与 $[4]\setminus S$ 的判定总相同
   （$\emptyset\leftrightarrow[4]$、$\{1\}\leftrightarrow\{2,3,4\}$、$\{4\}\leftrightarrow\{1,2,3\}$、
   $\{1,4\}\leftrightarrow\{2,3\}$ 全为 ALL BAD；其余四对全为 mixed）。这不奇怪：$Z''$ 与 $1-Z''$ 只差一个平移。
2. **判定确实随 $S$ 变化**：16 个子集里 8 个"整层坏"、8 个"混合"，**没有**简单的"$|S|$ 大小"规律
   （$\{1\}$ 全坏而 $\{2\}$ 混合、$\{4\}$ 全坏而 $\{3\}$ 混合）。

所以"整层坏"在坐标投影这一族里**是组合性的**：它依赖 $S$ 与 $T$、与图卡的相对位置，而不只依赖维数。
这正是路径 2 想要的形状——但要把它变成归约，还需要一个**干净的谓词**（哪个 $S$ 给出整层坏），本轮没有找到。

## 谓词找到了：临界 $\lambda_0$ 就是 $Z''$ 的特征值（本轮）

上一轮只列了"哪些 $S$ 整层坏"，没给谓词。本轮把它算出来了：对 $Z''_S=\operatorname{diag}(1_S)$（一个投影，
谱 $\operatorname{spec}(Z'')=\{0,1\}$），检验

$$\text{坏}\iff \exists\lambda_0\in\{0,1\}:\quad \rho(\lambda_0)=\dim\operatorname{span}\bigl(T\cap U,\ \{\lambda_0H_i-H_iZ''\}\bigr)<d' .$$

**结果：384 个相容图卡点（16 个 $S$ × 全部相容点）全部吻合，0 处不符**（脚本 `thin_proj_predicate.py`）：

```
S              compat  match  mismatch
{}                36     36         0
{1}               36     36         0
...
{2,3,4}           36     36         0
{1,2,3,4}         36     36         0
合计              ——    384         0
```

（上一轮用"只看 $\lambda_0=0$"的版本只有 264/384 吻合——$S\ni3$ 的点需要 $\lambda_0=1$，
因为 $w_3=1$ 是常数，投影后 $\lambda w_3-w_3=(\lambda-1)w_3$ 恰在 $\lambda=1$ 消失。）

### 猜想（[初步验证]，有明确动机）

> **临界 $\lambda_0$ 落在 $Z''$ 的谱上**：$U$ 坏 $\iff$ 存在 $\lambda_0\in\operatorname{spec}(Z'')$ 使
> $\dim\operatorname{span}(T\cap U,\{\lambda_0H_i-H_iZ''\})<d'$。

动机：$\lambda H-HZ''=H(\lambda I-Z'')$，当 $\lambda$ 是 $Z''$ 的特征值时 $\lambda I-Z''$ 退化，
秩下降最可能发生；反过来若 $\lambda\notin\operatorname{spec}(Z'')$，$\lambda I-Z''$ 可逆，
$\rho(\lambda)=d'$ 自动成立（$H$ 行满秩时 $H(\lambda I-Z'')$ 的行空间仍是 $U$）。

若这条猜想成立，它把"薄层坏"完全化成**有限个特征值上的线性代数检验**：
不再需要 $\gcd$，只需要在 $\operatorname{spec}(Z'')$ 上各算一次秩。

### 与本分支先前结果的关系

- 802 里 7 个"整层坏"的例子用的都是 $\lambda_0=0$——它们的 $Z''=e_ie_j^\top$ 都是幂零的，
  $\operatorname{spec}=\{0\}$ ✓ 与猜想一致；
- 802 的可形例子 $Z''=e_1e_3^\top$ 也是幂零的，$\lambda_0=0$ 处 $\rho=2=d'$ 不掉 ✓ 也一致。

## 猜想的一半已证：谱外的 $\lambda_0$ 永不掉秩（本轮）

> **引理.** 设 $H$ 行满秩（$\operatorname{rank}H=d'$，行空间 $U$），$Z''\in\mathbb C^{k\times k}$，
> $\lambda_0\in\mathbb C$。若 $\lambda_0 I-Z''$ 可逆，则
> $$\rho(\lambda_0)=\dim\operatorname{span}\bigl(T\cap U,\ \{\lambda_0H_i-H_iZ''\}\bigr)\;\ge\;d' .$$

**证明.** $\{\lambda_0H_i-H_iZ''\}$ 是 $H(\lambda_0 I-Z'')$ 的行。令 $M=\lambda_0I-Z''$，$M$ 可逆，
故右乘 $M$ 是 $\mathbb C^{k}$ 的自同构，于是
$$\operatorname{row}(HM)=U\cdot M,\qquad \dim(U\cdot M)=\dim U=d' .$$
把 $T\cap U$ 的行并进去只会让张成变大，不会变小，故 $\rho(\lambda_0)\ge d'$。$\square$

> **定理（判据的谱形式）.** $$U\ \text{坏}\iff \exists\lambda_0\in\operatorname{spec}(Z''):\ \rho(\lambda_0)<d' .$$

> **2026-11-29 更正（806）**：本定理的"$\Rightarrow$"方向**假**。反例：
> $k=4,T=\operatorname{span}\{e_1,e_2\},Z''=\operatorname{diag}(0,0,1,0),U=\operatorname{span}\{e_1,e_2+e_3\}$，
> 严格薄层 $a=1$；$U$ 坏（gcd $\lambda-1$）但 $\rho(0)=\rho(1)=2=d'$。
> 只有"$\Leftarrow$"（$\rho<d'\Rightarrow$ 坏）成立。详见 [806](806_rho_criterion_not_necessary.md)
> 与证书 [thin_rho_gap.py](../thin_rho_gap.py)；下面依赖必要性的推论需重审。

**证明.** "$\Leftarrow$"：这样的 $\lambda_0$ 处所有 $d'$-子式对一切 $G'$ 为零，故 $\lambda-\lambda_0\mid$ 每个子式，坏。
"$\Rightarrow$"：802 的判据给出某个 $\lambda_0$ 使 $\rho(\lambda_0)<d'$；由引理，$\lambda_0$ 必在 $\operatorname{spec}(Z'')$ 里。$\square$

**意义.** 薄层的坏/可行判定从"对所有 $\lambda$ 检验"退化成"**在 $Z''$ 的有限个特征值上各算一次秩**"。
谱外的 $\lambda$ 完全不必看。这与上一轮的 384/384 数据一致（投影的谱是 $\{0,1\}$，两处都查）。

**与数据的一致性**：$e_1e_3^\top$ 幂零（谱 $\{0\}$），$\rho(1)=3\ge2=d'$ ✓ 谱外不掉；
$\rho(0)=2=d'$ 也不掉 ⟹ 可行 ✓，与 802 的判定一致。

**边界**：本定理依赖 802 判据的两向（其中"坏 $\Rightarrow$ 存在掉秩的 $\lambda_0$"用了 Paper V 定理 13 的逆否，
前提 $q>d'$）。定理本身是纯线性代数 + 该前提，没有新的未证假设。

## Lean：谱形式的线性代数核心已机器检查（本轮）

`Q1Paper/PaperV/SpectralRank.lean`（artifact 仓库的 Lean 树，`lake build` 通过、公理审计干净）：

```lean
theorem rank_mul_of_det_ne_zero (H) (M) (hM : M.det ≠ 0) : (H * M).rank = H.rank
theorem rank_smul_sub_mul_of_det_ne_zero (H) (Z) (lam)
    (h : (lam • 1 − Z).det ≠ 0) : (lam • H − H * Z).rank = H.rank
theorem exists_minor_ne_zero_of_det_ne_zero (H) (Z) (lam)
    (hd : H.rank = d) (h : (lam • 1 − Z).det ≠ 0) :
    ∃ e f, ((lam • H − H * Z).submatrix e f).det ≠ 0
```

第三条正是本轮定理的线性代数内核：**若 $\lambda\notin\operatorname{spec}(Z'')$，则 $\lambda$ 处必有一个 $d'$-子式非零**，
故谱外的 $\lambda$ 不可能是公共根。审计到 48 条声明（其中 7 条由并行的另一条工作线加入），
`#print axioms` 全绿、无 `sorryAx`。

### 并发注意

artifact 仓库当前有另一条工作线在活动（提交 `19a6ed2`、`a575c07`，并新增 `RootBound.lean`）。
本轮只**新增**一个自包含模块 `SpectralRank.lean` 与三行接线（import、`#print axioms`、`#check`），
**未改动** 论文 tex 与既有 Lean 声明的语义；工作树里另有对方的未提交改动，本轮不代为提交。

## 核形式：坏必须"碰到特征空间"（本轮）

把谱形式再化一步。记 $K_\lambda=\ker(\lambda I-Z'')$（$\lambda\in\operatorname{spec}(Z'')$ 时非零）。对行满秩的 $H$（行空间 $U$，$\dim U=d'$）：

$$\dim\bigl(U\,(\lambda I-Z'')\bigr)\;=\;d'-\dim(U\cap K_\lambda).$$

> **命题（核形式）.** 若 $U\cap K_\lambda=0$，则 $\rho(\lambda)=d'$，即 $\lambda$ 处**不掉秩**。
> 因此 $U$ 坏 $\Rightarrow$ 存在特征值 $\lambda_0$ 使 $U\cap K_{\lambda_0}\ne0$；
> 等价地，若 $U$ 与所有特征空间都平凡相交，则 $U$ **可行**。

**证明.** $\dim U M=\dim U-\dim(U\cap\ker M)$（线性映射的秩–零化度，限制在 $U$ 上），
$M=\lambda I-Z''$；$\rho(\lambda)\ge\dim UM=d'$。$\square$

**与例子的一致性**：$Z''=e_1e_1^\top$（谱 $\{0\}$，$K_0=\{x_1=0\}$），
$U=\operatorname{span}\{e_1,w\}$、$w=(1,1+t,1,u)$：$e_1-w\in K_0$ 且 $\ne0$，故 $U\cap K_0\ne0$，
$\dim U(-Z'')=2-1=1$ ✓ 与"$\rho(0)=1<2$ 整层坏"完全对上。
而 $Z''=e_1e_3^\top$（$K_0=\{x_1=0\}$）时 $\rho(0)=2=d'$——说明**碰到特征空间只是坏的必要条件，不充分**；
还取决于 $T\cap U$ 能否补上缺的那一维。

### 这给出的问题形状（接归约的入口）

于是 THIN-FEAS 的困难部分等价于：

> 存在薄层中的 $U$，使它在**每个**特征值处要么 $U\cap K_\lambda=0$、要么
> $\operatorname{span}(T\cap U,\ U(\lambda I-Z''))$ 仍达到 $d'$。

这是"**子空间与给定子空间族的交维数**"型条件——与拟阵表示、子空间选择的经典困难问题同型。
谱形式的作用是把"对所有 $\lambda$"的连续条件压成**有限个特征空间上的交维数条件**，
这正是做归约时需要的形状。

## 分块若尔当实例：核形式的正面检验（本轮）

取 $Z''_J=\operatorname{diag}(J_2(0),J_2(1))$（行作用 $e_1\mapsto e_2$、$e_3\mapsto e_3+e_4$），
于是 $\operatorname{spec}=\{0,1\}$、$K_0=\ker Z''=\operatorname{span}\{e_2,e_4\}$、$K_1=\ker(Z''-I)=\operatorname{span}\{e_4\}$。
这类 $Z''$ 的特征空间就是**坐标子空间**，正是上一节希望出现的形状。脚本 `thin_jordan_test.py`：

```
Z''                 spec      match  mismatch   (bad, feasible)
diag(J2(0),J2(1))   [0, 1]     12       0        (0, 12)
diag(J2(0),J2(0))   [0]         0       0        (0,  0)   ← 该 Z'' 下无相容图卡点
diag(J2(0),2)       [0, 2]     12       0        (0, 12)
```

两个有数据的例子里**全部可行**，谱形式与纤维级判定 12/12 吻合。

**为什么全可行——正好验证核形式的充分方向**：$U=\operatorname{span}\{e_1,(s,1+t,1,u)\}$。
- $U\cap K_0$：$ae_1+bw\in\operatorname{span}\{e_2,e_4\}$ 要求 $e_1$ 与 $e_3$ 坐标同时为零，即 $a=-bs$ 且 $b=0$，故 $a=b=0$：
  $U\cap K_0=0$；
- $U\cap K_1$：$e_4\in U$ 要求 $b\cdot u=1$ 且 $b(1+t)=0$、$b=0$，矛盾，故 $=0$。

于是 $U$ 与两个特征空间都平凡相交 ⟹ 由核形式在每个特征值处都不掉秩 ⟹ 可行 ✓（与数值一致）。

**测试覆盖的诚实说明**：若尔当族在这里只给出了"避开 ⟹ 可行"的正面例；**含"坏点"的检验仍以投影族
（384/384，谱 $\{0,1\}$，8 个整层坏）为主**。两族合起来，谱形式的两向都有数据支撑。

## 坐标投影族的精确谓词：整层坏 $\iff[2\in S]=[3\in S]$（本轮，已证）

上一轮只列了 16 个 $S$ 的判定，没有谓词。本轮**把它算出来了**，而且与 16 组数据全部吻合。

设 $Z''=\operatorname{diag}(1_S)$（即 $\pi_S$），薄图卡 $U=\operatorname{span}\{e_1,w\}$、$w=(s,1+t,1,u)$，
$H=(e_1;w;e_1+w)$，$T=\operatorname{span}\{e_1,e_2\}$，故 $S_0=T\cap U=\mathbb Ce_1$（$a=1$）。

**第一步：$\rho$ 的形状.** $\lambda H_i-\pi_S(H_i)$ 三行里，第一行是 $(\lambda-[1\in S])e_1\in\mathbb Ce_1$，
第三行是第一行与第二行的和。故
$$\rho(\lambda)=\dim\operatorname{span}\bigl(e_1,\ \lambda w-\pi_S(w)\bigr)\le 2 .$$

**第二步：$\lambda w-\pi_S(w)$ 的坐标.** 逐坐标
$$\bigl(\lambda w-\pi_S(w)\bigr)_i=(\lambda-[i\in S])\,w_i .$$
因 $w_3=1$ 是常数，$\rho(\lambda)=1$ 迫使 $\lambda=[3\in S]\in\{0,1\}$；此时剩下的两个非平凡坐标条件是
$$(\lambda-[2\in S])(1+t)=0,\qquad (\lambda-[4\in S])\,u=0 .$$

**第三步：在相容点上化简.** $\pi_S(w)\in\operatorname{span}\{e_1,e_2,w\}$；因 $w$ 的 $e_3$ 与 $e_4$ 分量是 $(1,u)$，
故相容性为
$$[3\in S]=0\Rightarrow[4\in S]u=0,\qquad [3\in S]=1\Rightarrow[4\in S]=1\ \text{或}\ u=0 .$$
在这两种情形下，"$e_4$ 条件" $([4\in S]=[3\in S]$ 或 $u=0$) 都**自动满足**。于是"整层坏"只取决于
$e_2$ 条件对**所有** $t$ 成立：$[2\in S]=[3\in S]$ 或 $t=-1$ 要对一切 $t$ 成立，只能靠前者。

> **定理（坐标投影族）.** $Z''=\operatorname{diag}(1_S)$ 时，
> $$\text{薄层整层坏}\iff [2\in S]=[3\in S] .$$

**与数据的核对：16/16 全中**（上一轮的表）：$\emptyset,\{1\},\{4\},\{1,4\},\{2,3\},\{1,2,3\},\{2,3,4\},\{1,2,3,4\}$
八个"整层坏"恰好是 $[2\in S]=[3\in S]$ 的八个；其余八个"混合"恰好是不等的八个。

**两个副产品**：
1. 上一轮观察到的**补集不变性**由此得到解释：$S\mapsto S^{c}$ 把 $[i\in S]$ 换成 $1-[i\in S]$，等式保持 ✓；
2. 整层坏是 $(S)$ 的一个**布尔函数**（只依赖 $[2\in S]$ 与 $[3\in S]$）——这正是接组合归约需要的形状：
   输入是坐标子集，输出是一位判定。

### 等级

**已证-纸面**（三步推导都是逐坐标的初等计算），并与 16 组精确数据吻合。推导用到了 $w_3=1$ 常数这一本图卡的特殊性，
故这是"该图卡族"的定理，不是全 Grassmannian 的定理。

## 谓词与 $k$ 无关（本轮，已证 + 32/32 验证）

把上一节的推导推广到任意 $k$：$T=\operatorname{span}\{e_1,e_2\}$、$d'=2$、$a=1$、$q=3$，图卡
$$w=(s,\ 1+t,\ 1,\ u_4,\dots,u_k),\qquad U=\operatorname{span}\{e_1,w\},\qquad H=(e_1;w;e_1+w).$$

**推导的关键一步**：相容性要求 $\pi_S(w)\in\operatorname{span}\{e_1,e_2,w\}$。因 $w_3=1$，其 $e_3$ 分量为 $1$，
故 $\pi_S(w)$ 的各坐标必须按 $w$ 的比例：对每个 $i\ge3$ 有
$$[i\in S]\,u_i=\mu u_i,\quad \mu=[3\in S]\ \Longrightarrow\ u_i\ne0\Rightarrow[i\in S]=[3\in S].$$
而坏性的坐标条件是 $u_i\ne0\Rightarrow[i\in S]=\lambda$，取 $\lambda=[3\in S]$ 后**逐条自动满足**；
唯一剩下的、对一切 $(s,t,u)$ 都不可能被相容性消灭的条件是 $i=2$ 那条（$w_2=1+t$ 不是常数也不是自由变量）。

> **定理（任意 $k$）.** 对这些图卡，
> $$\text{薄层整层坏}\iff[2\in S]=[3\in S],$$
> 与 $k$ 无关。

**验证**：$k=5$（32 个子集、每个 12/36/108 个相容点）——`thin_k5_predicate.py` 输出 **32/32 全部吻合**。

### 这条结论的真正含义（负向信息）

它说明**坐标投影族 $\{Z''=\operatorname{diag}(1_S)\}$ 不足以承载硬度**：该族给出的"整层坏"谓词只是
"两位相等"，是常数时间可判定的。原因很具体：**相容性把自由坐标的隶属位全部钉在 $[3\in S]$ 上**，
只剩一个非自由坐标（$i=2$）能提供信息。

要得到更复杂的谓词，必须让**多个坐标都不自由**（例如 $w$ 有若干个常数坐标），此时坏性条件变成
"$[i\in S]$ 与 $[j\in S]$ 对一串坐标相等"的多路等式——仍然是简单谓词。于是这个方向的天花板已经清楚：
**投影型 $Z''$ 的谓词永远是"若干位的等式"，不会变难。**

结论：若要 hardness，$Z''$ 不能是坐标投影；必须让 $Z''$ 的特征空间是**一般的子空间**（不是坐标子空间），
这样"$U\cap K_\lambda\ne0$"才是真正的子空间相交条件，而不是坐标位的相等。

## 待查：一般幂等 $Z''$ 的扫描与已证核形式冲突（本轮，**未定论**）

按上一节的建议，取 $Z''=P$ 为**一般**幂等矩阵（$P=V\operatorname{diag}(1,1,0,0)V^{-1}$，$V$ 取一般整数可逆阵），
在薄图卡上扫（脚本 `thin_general_idem.py`）。结果里出现**与已证结论冲突**的项：

```
=== general A   P = [[1,0,0,0],[0,1,0,0],[1,0,0,0],[0,1,0,0]]
  ker P = span{e3,e4},   im P = span{(1,0,1,0),(0,1,0,1)}
  其中两例被判为 BAD 但既不交 ker P 也不交 im P：
    (s,t,u) = (0,0,-1) 与 (1,0,-1)
```

**这与核形式矛盾**：若 $U$ 与 $\ker P$、$\operatorname{im}P$ 都平凡相交，则 $\rho(0)=\rho(1)=d'$，
不该有一点坏。手工验算 $(0,0,-1)$：$w=(0,1,1,-1)$、$HZ$ 的三行都是 $(1,0,0,0)$；在 $\lambda=0$ 处
铅笔是 $-(HZ+G')$，各行都在 $\operatorname{span}\{e_1,e_2\}$ 里、可取到秩 2，故 $\lambda=0$ **不掉秩**；
$\lambda=1$ 处同理可构造秩 2。所以该点应当**可行**，脚本判成 bad 是**脚本的问题**。

**结论：本轮不作为结果**，只登记一个待修的数值问题。可能原因（下一步逐个排查）：
1. `fibre_bad` 里用 `gcd_list` 处理"系数含符号参数 $y_i$"的多项式，可能在退化点上返回了错误次数；
2. `if not ms: return True`（全部子式为零即判坏）——在 $a=1$ 时若构造的 $G'$ 恰好退化，会误判；
3. 该 $P$ 的 $\operatorname{im}P$ 与 $T$ 有非平凡交，图卡的分母（$1+t$ 等）在 $t=-1$ 处退化，需单独处理。

**在修好之前，一般幂等 $Z''$ 的数据一律不引用。**

## 上一节的冲突已查明并修好：左/右零空间的约定错误（本轮）

**根因**：脚本用 `P.nullspace()` 算 `ker P`，那是**列作用** $Px=0$ 的核；而本文所有矩阵都是**行向量作用**
$v\mapsto vP$，其核是**左零空间**，即 $P^{\mathsf T}$ 的零空间。所以上一轮打印的
"$\ker P=\operatorname{span}\{e_3,e_4\}$" 是错的：对
$P=[[1,0,0,0],[0,1,0,0],[1,0,0,0],[0,1,0,0]]$ 正确的核是
$\{x:xP=0\}=\operatorname{span}\{(1,0,-1,0),(0,1,0,-1)\}$。

改用 `P.T.nullspace()`（及 $(P-I)^{\mathsf T}$）后重跑：

```
coord       compatible 36: bad  9, feasible 27   bad & meets an eigenspace  9;  meets none 0
general A   compatible 36: bad  6, feasible 30   bad & meets an eigenspace  6;  meets none 0
general B   compatible 36: bad  9, feasible 27   bad & meets an eigenspace  9;  meets none 0
general C   compatible 36: bad  0, feasible  0   （无相容点）
```

**结论**：一例都没有"坏却不交特征空间"——与核形式完全一致。上一轮的"冲突"是我的约定错误，不是数学问题。
于是**一般幂等 $Z''$ 的数据可以用了**：三个一般幂等的 36 个相容点上，坏点全部落在某个特征空间上。

同时注意"可行但交特征空间"的点大量存在（27/30 例）：**交特征空间是坏的必要条件，远不充分**——
这与核形式的陈述一致（充分方向是"不交 ⟹ 可行"，不是"交 ⟹ 坏"）。

### 教训（值得写进规范）

**行向量作用的核是左零空间。** 用 `nullspace()` 前必须先问"这个矩阵是按行作用还是按列作用"，
否则"核"会算成另一个东西——本次差点把它当成"核形式被反例推翻"。

## 幂等 $Z''$：从"必要"到"充要"（本轮，$a=1,d'=2$，已证 + 108/108 验证）

> **2026-11-29 撤回（806）**：本节的"充要条件"**假**。取 $P=\operatorname{diag}(0,0,1,0)$、
> $U=\operatorname{span}\{e_1,e_2+e_3\}$、$S=\mathbb Ce_1$：$UP=\mathbb Ce_3\not\subseteq S$，
> $U(I-P)=\operatorname{span}\{e_1,e_2\}\not\subseteq S$，但 $U$ 坏（$P(1)$ 的秩 $1<2$）。
> 108/108 只覆盖同族数据，不能升级为充要；下面的推导依赖了被 806 否定的 $\rho$ 必要性。

设 $Z''=P$ 幂等（$\operatorname{spec}=\{0,1\}$），$S=T\cap U$，$a=\dim S=1$，$d'=2$。由
$$\rho(\lambda)=\dim\operatorname{span}\bigl(S,\ U(\lambda I-P)\bigr),\qquad
\dim U(\lambda I-P)=d'-\dim\bigl(U\cap\ker(\lambda I-P)\bigr),$$
$\rho(\lambda)<2$ 当且仅当 $\operatorname{row}\bigl(U(\lambda I-P)\bigr)\subseteq S$。于是

> **命题（幂等情形的充要条件）.** $U$ 坏 $\iff$
> $$\operatorname{row}(UP)\subseteq S\quad\text{或}\quad\operatorname{row}\bigl(U(I-P)\bigr)\subseteq S .$$

**为什么这是"充要"而不是"必要"**：$\rho(\lambda)<d'$ 的定义就是"$S$ 加上投影后的 $U$ 仍然张不满"，
而 $a=1<d'=2$ 时这只可能发生在"投影后的 $U$ 掉进 $S$ 的方向上"。这也解释了上一轮
"可行但交特征空间"的 27/30 例：**交特征空间只让秩可能掉，必须正好掉到 $S$ 才是坏**。

**验证**（`thin_idem_refined.py`，三个幂等 $P$ × 36 个相容点）：

```
coord      compatible 36, bad 9:  match 36, mismatch 0
general A  compatible 36, bad 6:  match 36, mismatch 0
general B  compatible 36, bad 9:  match 36, mismatch 0
```

108/108 全中。注意"$\operatorname{row}(UP)\subseteq S$"包含 $UP=0$ 的退化情形（那时 $\rho(0)=1<2$，也是坏），
命题用"包含"而非"相等"正是为了覆盖它。

### 边界

命题的证明用的是 $a=1,d'=2$（于是 $\rho<d'$ 只能由"掉到 $S$"实现）；$a\ge2$ 时 $S$ 更大，
"部分掉进 $S$"也可能使 $\rho<d'$，届时条件要换成一般的维数不等式
$$\dim\operatorname{span}\bigl(S,\ U(\lambda I-P)\bigr)<d' .$$

## $a=2$ 上的谱形式检验（本轮）

在 $k=5,t=3,d'=3,q=4$、$T=\operatorname{span}\{e_1,e_2,e_3\}$、$U=\operatorname{span}\{e_1,e_2,w\}$、
$w=(a_1,a_2,1,g,d)$、$Z''=\operatorname{diag}(1,1,0,0,0)$（幂等，谱 $\{0,1\}$）上，只取 $a=\dim(U\cap T)=2$ 的点：

```
a=2, idempotent Z''=diag(1,1,0,0,0): compatible 32, bad 32
spec-restricted criterion: match 32, mismatch 0
```

即"坏 $\iff\exists\lambda\in\operatorname{spec}(Z'')$ 使 $\rho(\lambda)<d'$"在 $a=2$ 上同样成立（32/32）。
本案例里全部相容点都坏，所以这是**较弱**的一次检验（只覆盖"全坏"一侧）；要做强检验需要找 $a=2$ 下混合的例子。

### $a=2$ 的强检验：找到混合例子（本轮）

上一节只有"全坏"的弱检验。本轮把 $Z''$ 扫遍 32 个坐标幂等 $\operatorname{diag}(1_S)$（$k=5$），
找到**八个混合配置**（$5\in S$ 的八个），每个都有 16 个相容点、其中 8 坏 8 可行：

```
MIXED S=[5]          compat 16, bad 8, feasible 8, match 16, mismatch 0
MIXED S=[1,5]        ...  同上
MIXED S=[2,5]        ...
MIXED S=[1,2,5]      ...
MIXED S=[3,5]        ...
MIXED S=[1,3,5]      ...
MIXED S=[2,3,5]      ...
MIXED S=[1,2,3,5]    ...
```

**8 个配置 × 16 点 = 128 个点，谱限制判据 128/128 全中、0 处不符**，且同时覆盖了坏点与可形点。
于是"坏 $\iff\exists\lambda\in\operatorname{spec}(Z'')$ 使 $\rho(\lambda)<d'$"在 $a=2$ 上有了**强检验**。

## $a\ge2$：判据的"交数形式"（本轮）

$a=1$ 时坏意味着"投影后的 $U$ 整条落进 $S$"。$a\ge2$ 时这是过强的要求，正确的形式是**维数记账**：

$$\rho(\lambda)=\dim S+\dim U(\lambda I-Z'')-\dim\bigl(S\cap U(\lambda I-Z'')\bigr),\qquad
\dim U(\lambda I-Z'')=d'-\dim\bigl(U\cap\ker(\lambda I-Z'')\bigr),$$

于是

> **判据（交数形式）.** $U$ 坏 $\iff\exists\lambda\in\operatorname{spec}(Z'')$：
> $$\dim S+\bigl[d'-\dim(U\cap K_\lambda)\bigr]-\dim\bigl(S\cap U(\lambda I-Z'')\bigr)<d',\qquad K_\lambda=\ker(\lambda I-Z'').$$

即坏性只依赖**两个交数**：$\dim(U\cap K_\lambda)$ 与 $\dim(S\cap U(\lambda I-Z''))$。

**在 $a=2,d'=3$ 上的检验**（`thin_a2_formula.py`，$k=5$、$q=4$、$T=\operatorname{span}\{e_1,e_2,e_3\}$、幂等 $Z''$）：

```
diag(1,1,1,0,0)   compatible 32, bad 0:  match 32, mismatch 0
diag(1,1,0,0,1)   compatible 16, bad 8:  match 16, mismatch 0
```

两个幂等（一个全可行、一个混合）合计 **48/48 全中**。于是 $a\ge2$ 的判据与 $a=1$ 的"落进 $S$"相容：
后者正是 $\dim U(\lambda I-Z'')=1$ 且该直线等于 $S$ 的特例。

**它把 THIN-FEAS 的困难部分进一步收窄**：判定"整层坏"现在只需比较**两个交维数**，
即 Grassmann 变量 $U$ 与给定子空间 $K_\lambda$、$U(\lambda I-Z'')$ 的相交结构。
