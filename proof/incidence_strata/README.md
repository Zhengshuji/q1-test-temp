# A2：固定 $S$ 的纤维上的谱可行性

**目标**：给定可容许的 $S\subseteq G=\mathcal V\cap H$，判定纤维
$$\mathcal F_S=\{U:\ \dim U=r,\ T_S\subseteq U\subseteq H/S,\ U\cap B_S=0\}$$
中是否存在谱可行的 $U$（即 $Z=S\oplus U$ 满足 $(S)$）。

**状态**：**两分支已证（纸面 + 部分 Lean）**，中间分支**开放**（见 §4）。

## 1. 记号

$W=\ker C$、$\mathcal V=\ker[C;CA]$、$H=\ker[C;L_0]$、$G=\mathcal V\cap H$、$S\subseteq G$（$s=\dim S$）、
$r=d-s$、$t=v-s$、$m=\dim(H/S)$、$b=\dim(G/S)$、$T_S=(A(S)+S)/S$（$k=\dim T_S$）、$B_S=G/S$。

记 $\pi:W\to W/S$，铅笔
$$P(\lambda):\mathcal V/S\longrightarrow W/S,\qquad P(\lambda)(v+S)=\pi(Av-\lambda v).$$
（$T_S\subseteq S$ 的像为零，故可下降到 $\mathcal V/S$；当 $k=0$ 即 $A(S)\subseteq S$ 时这显然成立。）

对 $U\subseteq H/S$，$Z=S\oplus U$；谱条件 $(S)$ 等价于
$$\forall\lambda:\ \ker\big(P(\lambda)\big)\cap\{v+S:\ \pi(Av-\lambda v)\in U\big\}=\{0\},$$
即 $P(\lambda)$ 在商掉 $U$ 后仍单射。

## 2. 分支①：核向量 ⟹ 不可行（已证）

**命题 1**：若存在 $\lambda_0$ 与 $v\in\mathcal V\setminus S$ 使 $P(\lambda_0)(v+S)=0$（即 $Av-\lambda_0v\in S$），
则**任何** $U$ 都不可行。

*证明*：$P(\lambda_0)(v+S)=0$ 意味着 $Av-\lambda_0v\in S\subseteq Z$ 对任何 $Z\supseteq S$ 成立，
故 $T_{\lambda_0}(v+S)=0$ 而 $v+S\ne0$ ⟹ $T_{\lambda_0}$ 非单射 ⟹ $(S)$ 失败。$\square$

**等级**：**[Lean]**（`Submodule.mapQ` 的核 ⟹ 非单射，见 [tools/lean/MyProof/A2.lean](../../tools/lean/MyProof/A2.lean)）；
**实例验证**：构造 $Ae_3=e_5,\ Ae_4=e_6$（使 $A(\mathcal V/S)\subseteq S$），纤维上 120/120 个代数可行 $U$ **全部**失败。

## 3. 分支②：大余维 ⟹ 可行（已证）

**命题 2**：若 $m\ge r+t+1$，则纤维中存在谱可行的 $U$（事实上一般 $U$ 可行）。

*证明*：对固定 $\lambda$，坏条件是 $U\cap\operatorname{im}P(\lambda)\ne0$，即
$U\in\Sigma_1(\operatorname{im}P(\lambda))\subseteq\operatorname{Gr}(r,H/S)$。该 Schubert 簇的余维为
$m-r-\operatorname{rank}P(\lambda)+1\ge m-r-t+1\ge2$。

$\lambda$ 是单参数，故 $\bigcup_\lambda\Sigma_\lambda$ 的维数至多
$$\dim\Sigma_\lambda+1\ \le\ r(m-r)-(m-r-t+1)+1\ <\ r(m-r).$$
所以坏集是真子集，纤维（开集）中存在好点。$\square$

**等级**：[已证-纸面]。
**注意**：证明用的是"$m-r-t+1\ge2$"，即 $m\ge r+t+1$；若只用 $\ge1$（即 $m\ge r+t$），
并集可能仍是超曲面，需要更细的论证。

## 4. 分支③：残留情形（**开放**）

剩 $m\le r+t$ 且无核向量。此时每个 $\Sigma_\lambda$ 余维 $\le1$，单参数族的并**可能覆盖**整个 Grassmannian
（例如 $\mathbb P^2$ 中过一点的直线族覆盖全平面）。判定"是否覆盖"是**Schubert 簇的扫掠/覆盖问题**，
目前**没有**多项式判据，也没有一般定理。

**已知实例**：
- R17（$m=3$、$r=1$、$t=2$，即 $m=r+t$）：坏集是**两条线**（真子集）⟹ 可行；
- 核情形：整个纤维坏 ⟹ 不可行（命题 1）。

### 4.1 $r=1$ 的化归（纸面，**2026-10-31 更正**）

$U=\operatorname{span}(u)$。对固定的 $\lambda$，坏条件是 $U\cap\operatorname{im}P(\lambda)\ne0$，即**直线 $u$ 落在子空间 $\operatorname{im}P(\lambda)$ 内**：
$$\text{bad}(u,\lambda)\iff u\in\mathbb P\big(\operatorname{im}P(\lambda)\cap H/S\big).$$
所以
$$\boxed{\ \text{bad}\ =\ \bigcup_{\lambda\in\mathbb C}\ \mathbb P\big(\operatorname{im}P(\lambda)\cap H/S\big)\ \subseteq\ \mathbb P(H/S)\ }$$
每个 $\mathbb P(\cdot)$ 是维数 $\le t-1$ 的射影子空间（因为 $\dim\operatorname{im}P(\lambda)\le t$）；$\lambda$ 是单参数族。

> **更正**：上一版把坏条件写成"单个线性形式 $f_\lambda(u)=0$"，这**只在 $\operatorname{rank}P(\lambda)=m-1$（超平面）时成立**；
> 一般情形坏集是**射影子空间**（$t<m-1$ 时维数更低），不是超曲面。

**与命题 2 的关系**：命题 2 说每个 $\Sigma_\lambda$ 余维 $\ge2$ 时并集不大；$r=1$ 且 $t=m-1$ 时 $\operatorname{im}P(\lambda)$ 是超平面，
坏集才退化为"超平面族"——这正是 R17 的情形（$m=3,t=2$，每个 $\mathbb P$ 是直线，两条线）。

**验证状态**：R17 上坏集 = 两条线 ✓（[c267](../layer_program/c267_fiber_generic.py)）；一般判据**尚未**机器核对。

### 4.2 超平面情形的**完整判据**（命题 3，已证-纸面）

若对**每个** $\lambda$，$\operatorname{im}P(\lambda)\cap H/S$ 都是 $H/S$ 的**超平面**，记它为零化形式
$f_\lambda(u)=0$（$f_\lambda$ 对 $u$ 线性、对 $\lambda$ 是次数 $\le t$ 的多项式：$f_\lambda=\sum_{j=0}^{t}\lambda^j f_j$）。则

$$p_u(\lambda):=f_\lambda(u)=\sum_j \lambda^j f_j(u)$$

是 $u$ 的"$\lambda$-多项式"，且
- $u\in L:=\bigcap_{j\ge1}\ker f_j$ ⟹ $p_u\equiv f_0(u)$ 是**常数** ⟹ 坏 $\iff f_0(u)=0$；
- $u\notin L$ ⟹ $p_u$ 非平凡 ⟹ 在 $\mathbb C$ 上**必有根** ⟹ 必坏。

于是

$$\boxed{\ \text{可行}\iff f_0\big|_L\ne0\ \big(\text{即 } \exists u\in L:\ f_0(u)\ne0\big)\ }$$

即：**可行集 = $L\setminus\ker f_0$，是线性子空间减一个超平面**；判定只需**线性代数**（$f_j$ 的核与 $f_0$ 的限制）。

**等级**：[已证-纸面]。**注意**：这只覆盖"每个 $\lambda$ 的交集都是超平面"的情形；R17 不是（$\lambda\ne0$ 时交集是点），
所以 R17 的两条线要单独分析（见 §4.1 的手算）。

### 4.3 A2（$r=1$、$k=0$）的**完整分类**（命题 4，已证-纸面）

记 $d_{\max}:=\max_{\lambda}\dim_{\mathbb P}\mathbb P\big(\operatorname{im}P(\lambda)\cap H/S\big)$（射影维数）。

**关键维数事实**：$\{(\lambda,u):u\subseteq\operatorname{im}P(\lambda)\}$ 是代数簇，维数 $\le 1+d_{\max}$；
投影到 $u$ 后 $\dim(\text{bad})\le d_{\max}+1$。而 $\dim\mathbb P(H/S)=m-1$。于是：

| 情形 | 结论 | 理由 |
|---|---|---|
| $d_{\max}\le m-3$ | **可行** | $\dim(\text{bad})\le m-2<m-1$，覆盖不了 |
| $d_{\max}=m-2$ 且一般 $\lambda$ 是超平面 | **命题 3 的判据**：可行 $\iff f_0|_L\ne0$ | 线性代数 |
| $d_{\max}=m-2$ 但一般 $\lambda$ 处更小 | **可行** | 一般部分维数 $\le m-2$，特殊 $\lambda$ 有限个超平面，并维数仍 $\le m-2$ |
| $d_{\max}=m-1$（即 $\operatorname{im}P(\lambda)\supseteq H/S$）| **不可行** | 每个 $u$ 都坏 |

⟹ **A2（$r=1$、$k=0$）完全可判定**：只需算 $d_{\max}$ 与（超平面情形下的）$f_j$，全是**多项式/线性代数**。

**第二实例的核对（2026-10-31）**：=6,p=1$、=\\operatorname{span}(e_3,e_4)$、=1$、=2$（$\\mathbb P^1$）。
纤维采样 24 个代数可行 $，**全部失败（0/24）** ⟹ 属第 4 类（{\\max}=m-1=1$，$\\operatorname{im}P\\supseteq H/S$）⟹ 不可行 ✓
与分类预测**一致**。

**R17 的核对**：$m=3$、$d_{\max}=0=m-3$（$\lambda\ne0$ 时交集是点，$\lambda=0$ 时是一条线即 $d=1$；$d_{\max}=1$ 由 $\lambda=0$ 这一个特殊值给出）。
$\lambda=0$ 的超平面贡献（线 $w_1=0$）+ 一般 $\lambda$ 的点族（线 $w_2=0$）：并维数 $1\le m-2=1$ ✓ 与"可行"一致。

### 4.4 推广到一般 $r$（仍 $k=0$）：命题 5

对一般的 $r$（$U$ 是 $r$ 维），$\Sigma_\lambda=\{U:U\cap\operatorname{im}P(\lambda)\ne0\}\subseteq\operatorname{Gr}(r,m)$ 的余维为
$$c_\lambda=m-r-r_\lambda+1\qquad(r_\lambda=\operatorname{rank}P(\lambda)).$$
于是

| 情形 | 结论 |
|---|---|
| $\max_\lambda r_\lambda\le m-r-1$（所有 $c_\lambda\ge2$）| **可行**：$\dim(\text{bad})\le\dim\Sigma_\lambda+1\le r(m-r)-1<r(m-r)$ |
| 某 $\lambda$ 有 $r_\lambda\ge m-r+1$（$c_\lambda\le0$）| **不可行**：$\Sigma_\lambda=$ 整个 Grassmannian |
| $\max_\lambda r_\lambda=m-r$（某 $c_\lambda=1$）| **除子情形**：$\Sigma_\lambda$ 是除子，单参数族**可能覆盖**——$r=1$ 时由命题 3 处理，一般 $r$ 下**未解** |

**$r=1$ 的对照**：$m-r=m-1$，所以 $c_\lambda=1$ 就是"交集是超平面"（命题 3）✓；
$c_\lambda\le0$ 就是"$\operatorname{im}P\supseteq H/S$"（命题 4 第 4 类）✓。

**除子情形的化归**：固定 $U$ 时 $U\in\Sigma_\lambda\iff q_U(\lambda)=0$，其中 $q_U$ 是 $\lambda$ 的多项式、
系数是 $U$ 的 Plücker 坐标的多项式。于是
$$\text{可行}\iff\exists U:\ q_U\ \text{是非零常数}\quad(\text{同命题 3 的形状，用行列式代替线性形式}).$$
**状态**：这一层的判定**未解**。

**R17 的手算核对（2026-10-31）**：$S=\operatorname{span}(e_5,e_6)$、$\mathcal V/S=\operatorname{span}(e_3,e_4)$、
$W/S$ 的基 $e_3,e_4,e_7,e_8$、$H/S$ 的基 $e_4,e_7,e_8$，且
$$P(\lambda)e_3=e_7-\lambda e_3,\qquad P(\lambda)e_4=e_8-\lambda e_4 .$$
$\operatorname{im}P(\lambda)\cap H/S$ 要求 $e_3$-系数为零（即 $-\lambda\alpha=0$）：
- $\lambda\ne0$：$\alpha=0$，交集 $=\operatorname{span}(e_8-\lambda e_4)$ ⟹ 投影点 $(w_1,w_2,w_3)=(-\lambda,0,1)$ ⟹ **线 $w_2=0$**；
- $\lambda=0$：交集 $=\operatorname{span}(e_7,e_8)$ ⟹ **线 $w_1=0$**。

$$\Longrightarrow\ \text{bad}\ =\ \{w_1=0\}\cup\{w_2=0\},$$

与 [c267](../layer_program/c267_fiber_generic.py) 的实验（196 点中 49 个失败，恰为这两条线上的点）**完全一致** ✓

## 5. 验证记录

| 实例 | 参数 | 结果 |
|---|---|---|
| R17 纤维（$S=\operatorname{span}(e_5,e_6)$）| $r=1,k=0,m=3,t=2$ | 196 个代数可行 $U$：**147 满足 $(S)$（75%）**，49 失败；坏集 = $\{w_1=0\}\cup\{w_2=0\}$ |
| 核构造（$Ae_3=e_5,Ae_4=e_6$）| 同上 | 120/120 **全部失败**（命题 1 预测）|

## 6. 结论

$$\text{A2}\ =\ \underbrace{\text{命题 1（核 ⟹ 不可行）}}_{\text{已证 + Lean}}\ +\ \underbrace{\text{命题 2（}m\ge r+t+1\ \Longrightarrow\ \text{可行）}}_{\text{已证-纸面}}\ +\ \underbrace{\text{残留（}m\le r+t\text{）}}_{\text{开放}}$$

**对 $q1$ 的意义**：命题 1、2 把"纤维上是否有谱可行点"在**两端**判定了；中间的分支正是"代数可行 ≠ 谱可行"
的唯一来源，也是 R17 反例所在的层次。

### 4.5 除子情形的精确形状

$c_\lambda=1$ 时，$\Sigma_\lambda$ 由单个行列式定义：
$$q_U(\lambda)=\det[U\mid B(\lambda)],$$
其中 $B(\lambda)$ 是 $\operatorname{im}P(\lambda)$ 的一组 $m-r$ 列的基（对 $\lambda$ 多项式）。
$q_U$ 对 $U$ 的列是**多线性**的（$r$ 次），对 $\lambda$ 是次数 $\le (m-r)d$ 的多项式（$d=\deg P$）。

- $r=1$：$q_U$ 对 $u$ **线性** ⟹ 条件"$q_U\equiv$ 非零常数"是**线性方程组** ⟹ 命题 3 的判据，**可判** ✓
- $r\ge2$：$q_U$ 多线性 ⟹ 条件是**多项式方程组**（在 $U$ 的 Plücker 坐标上）⟹ **未解**

## 7. A2 交付清单

| 内容 | 纸面 | Lean | 实例验证 |
|---|---|---|---|
| 命题 1：核向量 ⟹ 不可行 | ✓ | ✓（`A2.lean`）| 120/120 ✓ |
| 命题 2：$m\ge r+t+1$ ⟹ 可行 | ✓ | 维数核心 ✓（`A2dim.lean`）| — |
| 命题 3：全超平面（$r=1$）| ✓ | — | — |
| 命题 4：$r=1,k=0$ 完整分类 | ✓ | — | R17（75%）+ 第二实例（0/24）✓ |
| 命题 5：一般 $r$ 的两极端 | ✓ | — | — |
| 除子情形 $r\ge2$ | 化归为 Grassmannian 多项式可行性（§4.6）| — | — |

### 4.6 除子情形（$r\ge2$）为什么会难

$q_U(\lambda)=\det[U\mid B_0+\lambda B_1]$ 对 $B$ 的列多线性，故 $\lambda^j$ 的系数是
$$\sum_{\text{选 }j\text{ 列取自 }B_1}\det[U\mid\cdots],$$
其中最高项 $\lambda^{m-r}$ 的系数是 $\det[U\mid B_1]=0$，即 $U\cap\operatorname{im}B_1\ne0$——
一个 **Schubert 除子**（余维 1）。

于是可行集被包含在这个除子里（对 $r\ge2$ 是正维集），而"所有系数 $\ge1$ 的项为零且常数项非零"
是**Plücker 坐标上的多项式方程组**。

$$\boxed{\ \text{除子情形（}r\ge2\text{）}\ =\ \text{Grassmannian 上的多项式可行性问题}\ }$$

这正是专家说的"固定 $A$ 的 $Z$ 族"——**硬度可能就藏在这一层**。它与 ETR 的联系尚未建立。

## 8. Lean 文件清单

| 文件 | 内容 | 退出码 |
|---|---|---|
| [tools/lean/MyProof/A2.lean](../../tools/lean/MyProof/A2.lean) | 命题 1：`mapQ` 有核向量则非单射 | 0 ✓ |
| [tools/lean/MyProof/A2dim.lean](../../tools/lean/MyProof/A2dim.lean) | 命题 2 的维数核心：$\dim U+\dim I>\dim W\Rightarrow U\cap I\ne0$ | 0 ✓ |
| [tools/lean/MyProof/A2root.lean](../../tools/lean/MyProof/A2root.lean) | 命题 3 的代数核心：代数闭域上次数 $\ge1$ 的多项式有根 | 0 ✓ |

回归：`wsl -e bash tools/lean/check_lean.sh`（9 个文件全部 OK）。
