# A2：固定 $S$ 的纤维上的谱可行性（按 QA17 修订）

**目标**：给定可容许 $S\subseteq G=\mathcal V\cap H$，判定纤维中是否存在谱可行的 $U$。
**修订依据**：[QA17](../../archive/expert_correspondence/QA17_2026-10-31.md)。

## 1. 记号与失败条件

$W=\ker C$、$\mathcal V=\ker[C;CA]$、$H=\ker[C;L_0]$、$G=\mathcal V\cap H$、$S\subseteq G$（$s=\dim S$）、
$r=d-s$、$t=v-s$、$m=\dim(H/S)$、$k=\dim T_S$、$B_S=G/S$、$Z=S\oplus U$、$U\subseteq H/S$、$\dim U=r$。

$\pi:W\to W/S$，$P(\lambda):\mathcal V/S\to W/S$，$P(\lambda)(v+S)=\pi(Av-\lambda v)$。

**关键更正（QA17 §1）**：$U$ 活在 $H/S$ 里，而 $P$ 的像在 $W/S$ 里，所以相关的 subspace 是
$$\boxed{I_\lambda:=\operatorname{im}P(\lambda)\cap(H/S),\qquad r_\lambda:=\dim I_\lambda.}$$
谱条件失败 $\iff$
$$\boxed{\ \ker P(\lambda)\ne0\quad\text{或}\quad U\cap I_\lambda\ne0.\ }$$

## 2. 两个**普适**障碍（QA17 §1）

**障碍 A（核）**：若 $\exists\lambda,\ v\notin S$ 使 $P(\lambda)(v+S)=0$，则**任何** $U$ 失败。
*证明*：$T_\lambda(v+S)=0$ 与 $U$ 无关。**等级：[Lean]**（`A2.lean`，`Submodule.mapQ` 非单射）。
**实例**：$Ae_3=e_5,Ae_4=e_6$ ⟹ 120/120 全败。

**障碍 B（$T_S$ 相交）**：若 $\exists\lambda$ 使 $T_S\cap I_\lambda\ne0$，则**任何** $U$ 失败。
*证明*：一切容许 $U\supseteq T_S$，故 $U\cap I_\lambda\ne0$ 自动成立。**等级**：[已证-纸面]（QA17 新增）。

**注**：障碍 A 与 B 独立；任何固定 $S$ 的可行性测试都应先查这两条。

## 3. 命题 1：核障碍（[Lean]）

即 §2 障碍 A。

## 4. 命题 2：$m\ge r+t+1$ ⟹ 可行（一般 $k$，按 QA17 §2 修订）

**假设**：(i) $P(\lambda)$ 对所有 $\lambda$ 单射；(ii) $T_S\cap I_\lambda=0$ 对所有 $\lambda$；(iii) $m\ge r+t+1$。

**结论**：存在容许 $U$ 满足 $(S)$。

*证明*（商掉 $T_S$）：令 $\widetilde H=(H/S)/T_S$（$\dim m-k$）、$\widetilde U=U/T_S$（$\dim r-k$）。
由 (ii)，$I_\lambda$ 在 $\widetilde H$ 中仍为 $r_\lambda$ 维。坏集
$$\widetilde\Sigma_\lambda=\{\widetilde U:\widetilde U\cap\widetilde I_\lambda\ne0\}\subseteq\operatorname{Gr}(r-k,\,m-k)$$
的余维为
$$(m-k)-(r-k)-r_\lambda+1=m-r-r_\lambda+1\ \ge\ m-r-t+1\ \ge\ 2 .$$
$\lambda$ 是单参数族，故**坏集 Zariski 闭包的维数** $\le\dim\operatorname{Gr}-1$（QA17 §2.2：不宣称坏集本身闭，
只宣称其闭包）。于是闭包是真子集。

**实点说明（QA17 §2.2，必须写）**：实 Grassmannian 在复化中是 Zariski 稠密的，真代数子集不能包含全部实点
⟹ 存在**实**可行 $U$。$\square$

**等级**：[已证-纸面]；维数核心另有 **[Lean]**（`A2dim.lean`：$\dim U+\dim I>\dim W\Rightarrow U\cap I\ne0$）。

## 5. 命题 3：全超平面情形的精确判据（QA17 §3）

设 $k=0$、$r=1$，且**每个** $\lambda$ 的 $I_\lambda$ 都是 $H/S$ 的超平面，$I_\lambda=\ker f_\lambda$，
$f_\lambda=\sum_{j=0}^{D}\lambda^j f_j$，$L=\bigcap_{j\ge1}\ker f_j$。则
$$\boxed{\ \text{可行}\iff f_0|_L\ne0\ }$$
*证明*：$u\in L$ ⟹ $p_u(\lambda)=f_\lambda(u)\equiv f_0(u)$ 常数 ⟹ 坏 $\iff f_0(u)=0$；
$u\notin L$ ⟹ $p_u$ 非常数 ⟹ $\mathbb C$ 上有根 ⟹ 坏。$\square$

**技术前提（QA17 §3，必须补）**：需要**多项式的**定义形式 $f_\lambda$，且对每个 $\lambda$ 非零
（不能在每个 $\lambda$ 单独任选）。依据：$\mathbb C[\lambda]$ 是 PID，常数秩代数码族在 $\mathbb A^1$ 上的
annihilator 线丛自由 ⟹ 可取多项式基。**这不自动成立，须作为引理陈述。**

**等级**：[已证-纸面]（给定该引理）；代数核心 **[Lean]**（`A2root.lean`：$\mathbb C$ 上次数 $\ge1$ 的多项式有根）。

## 6. 命题 4：$r=1,k=0$ 的完整分类（QA17 §4）

$d_{\max}=\max_\lambda\dim_{\mathbb P}\mathbb P(I_\lambda)$，$\dim\mathbb P(H/S)=m-1$，入射簇维数 $\le 1+d_{\max}$：

| 情形 | 结论 | 说明 |
|---|---|---|
| $d_{\max}\le m-3$ | **可行** | 坏集闭包维数 $\le m-2<m-1$ |
| $d_{\max}=m-2$，一般 $\lambda$ 给超平面 | **命题 3 判据** | **上半连续（QA17 §4.1）**：一般维数已达最大值 ⟹ 例外处不能下降 ⟹ 每个 $\lambda$ 都是超平面 |
| $d_{\max}=m-2$，最大维仅在有限个 $\lambda$ | **可行** | 一般部分 $\le m-2$ + 有限个 $\le m-2$ ⟹ 并 $\le m-2$ |
| $d_{\max}=m-1$ | **不可行** | 某 $\lambda$ 有 $I_\lambda=H/S$ ⟹ 每条线都坏 |

**补充（QA17 §4）：$r=1$、$k=1$ 时 $U$ 唯一**：$T_S\subseteq U$、$\dim U=\dim T_S=1$ ⟹ $U=T_S$；
无纤维可搜，直接构造 $U=T_S$ 并做铅笔检验。

⟹ **固定 $S$ 的整个 $r=1$ 问题可判定**：$k=0$ 用命题 4，$k=1$ 直接检验。
（全局问题仍未解：$S$ 本身还在变。）

**验证**：

| 实例 | 参数 | 纤维采样 | 分类预测 |
|---|---|---|---|
| R17 | $m=3$、$d_{\max}=1=m-2$ | 196 点中 **147 可行（75%）**；坏集 = 两条线 | 可行 ✓ |
| 第二实例 | $m=2$、$d_{\max}=m-1$ | 24 点中 **0 可行** | 不可行 ✓ |

R17 手算：$\lambda\ne0$ 给点 $(-\lambda,0,1)$（线 $w_2=0$）、$\lambda=0$ 给 $\operatorname{span}(e_7,e_8)$（线 $w_1=0$）⟹ 与 49 个失败点吻合 ✓

## 7. 命题 5：一般 $r$（$k=0$）的三分（QA17 §5）

$c_\lambda=m-r-r_\lambda+1$（**$r_\lambda=\dim I_\lambda$**，QA17 §1 的更正）：

| 条件 | 结论 |
|---|---|
| 所有 $c_\lambda\ge2$ | **可行**（命题 2）|
| 某 $c_\lambda\le0$（$r+r_\lambda>m$）| **不可行**（每个 $r$-平面都与 $I_\lambda$ 相交）|
| 某 $c_\lambda=1$ | **除子情形**，未定 |

**$k\ge1$ 的推广（QA17 §7）**：商掉 $T_S$ 后余维**不变**（$m-r-r_\lambda+1$），所以三分对 $k\ge1$ 同样成立。
⟹ **固定 $S$ 的约化定理**：先排除 $T_S\cap I_\lambda\ne0$，余下是 $\dim(m-k)$ 的 Grassmannian 上、维数 $r-k$ 的
子空间问题，Schubert 余维不变。**这使 $k\ge1$ 不需要单独理论。**

## 8. 除子情形（$r\ge2$）：按 QA17 §6 重写

**8.1 多项式基的存在性（须证）**：需多项式矩阵 $B(\lambda)$，$\operatorname{im}B(\lambda)=I_\lambda$ 且
$\operatorname{rank}B(\lambda)=m-r$ 对所有 $\lambda$。依据：$\mathbb C[\lambda]$ 是 PID（常数秩代数码族 ⟹ 自由）。
**但必须先证 $I_\lambda$ 在除子区域确有常数秩、构成子丛**——不自动成立。

**8.2 首项系数的更正（QA17 §6.2）**：设 $B(\lambda)=\sum_{j=0}^{D}\lambda^j B_j$，则
$q_U(\lambda)=\det[U\mid B(\lambda)]$ 的 $\lambda^{Dr}$ 系数是 $\det[U\mid B_D]$。
**但 $B_D$ 不必满列秩**，此时 $\det[U\mid B_D]=0$ 不定义 Schubert 除子。
所以**"最高项给 Schubert 除子"需要额外假设**（例如 $\deg B=1$ 且 $B_1$ 满列秩）。
上一版把这一点写成了无条件的，**已撤回**。

**8.3 正确的表述**：
$$\text{可行}\iff\exists U:\ q_{U,0}\ne0\ \text{且}\ q_{U,j}=0\ (j=1,\dots,Dr),$$
其中 $q_{U,j}$ 是 $q_U$ 的 $\lambda^j$ 系数（$U$ 的 Plücker 坐标的多项式）。这是 Grassmannian 上的**准仿射可行性**，
给不出多项式算法，也不构成归约。

## 9. 状态清单

| 内容 | 纸面 | Lean | 验证 |
|---|---|---|---|
| 障碍 A（核）| ✓ | ✓ | 120/120 |
| 障碍 B（$T_S$ 相交）| ✓ | — | — |
| 命题 2（含 $k\ge1$、实点）| ✓ | 维数核心 ✓ | — |
| 命题 3（全超平面）| ✓（+ 多项式基引理）| 代数核心 ✓ | — |
| 命题 4（$r=1$ 完整）| ✓（+ 上半连续）| — | R17 75% + 第二实例 0/24 |
| 命题 5（一般 $r$ 三分）| ✓ | — | — |
| 除子情形 | 化为 Plücker 准仿射可行性；**首项除子论断已撤回** | — | — |

**Lean 文件**：`A2.lean`（障碍 A）、`A2dim.lean`（维数核心）、`A2root.lean`（根存在），退出码均 0；
回归 `tools/lean/check_lean.sh` 覆盖 9 个文件。

## 10. A2.3：多项式基定理（QA17 要求；**引理 10.1 有反例、10.2(b) 未证，见 §12**）

**引理 10.1（常数秩 ⟹ 多项式基）**：设 $\dim I_\lambda=d$ 对所有 $\lambda\in\mathbb C$ 成立。
则存在多项式矩阵 $B(\lambda)$（$m-r$ 列、$\deg$ 有限），使
$$\operatorname{im}B(\lambda)=I_\lambda,\qquad \operatorname{rank}B(\lambda)=d\ \ \forall\lambda .$$

*证明要点*：$\{I_\lambda\}$ 是 $\mathbb A^1$ 上的秩 $d$ 代数子丛；其整体截面模 $M=\Gamma(\mathbb A^1,I)$
是有限生成投射 $\mathbb C[\lambda]$-模。由 Quillen–Suslin（或 $\mathbb C[\lambda]$ 是 PID 的直接论证）$M$ 自由，
取一组基即得 $B(\lambda)$；由"丛"的定义，$B(\lambda)$ 在每个 $\lambda$ 张成 $I_\lambda$，故秩恒为 $d$。$\square$

**引理 10.2（次数界，[已证-纸面]，2026-10-31 修正假设）**：设
(a) $\operatorname{rank}P(\lambda)=\rho$ 对一切 $\lambda$ 成立；**(b) $\dim I_\lambda=\dim K-\operatorname{rank}M(\lambda)$ 常数**
（等价于 $M(\lambda)$ 的秩常数）；$d=\deg P$。则 $I_\lambda$ 有次数 $\le (m-r)\,\rho\,d$ 的多项式基。

> **修正说明**：(a) **不能**推出 (b)——R17 是反例：$\operatorname{rank}P\equiv2$，但 $\dim I_\lambda$ 在 $\lambda=0$ 处从 1 跳到 2。
> 所以多项式基的存在需要**两个**常数性假设；上一版只写了 (a)，已补上 (b)。

*证明*：$k\in I_\lambda\iff k\in K:=H/S$ 且 $k\in\operatorname{im}P(\lambda)$。后者等价于
$$\text{全体 }(\rho+1)\times(\rho+1)\text{ 子式 of }[P(\lambda)\mid k]\ \text{全为零}.$$
每个这样的子式对 $k$ **线性**、对 $\lambda$ 次数 $\le\rho d$（$\rho$ 列取自 $P$，其元素次数 $\le d$）。
由常数秩，这族条件的解空间维数恒为 $d$；写成矩阵 $M(\lambda)k=0$（$M$ 的元素次数 $\le\rho d$）。
$\mathbb C[\lambda]$ 是 PID ⟹ $M$ 有 Smith 型，其核的基（"右零化子"）可取为多项式，次数由
Smith 因子次数控制，上界 $\rho\,d\,(m-r)$（$m-r$ 列）。$\square$

**注**：这里的 $\deg P=d=1$（线性铅笔 $\lambda E-F$），所以 $\deg B\le \rho(m-r)$，是**多项式**界。

### 10.1 关键限制：常数秩是**必要**的

**反例（R17 本身）**：$I_\lambda=\operatorname{im}P(\lambda)\cap H/S$ 在 R17 上**不是常数维**：
- $\lambda\ne0$：$P(\lambda)e_3=e_7-\lambda e_3$、$P(\lambda)e_4=e_8-\lambda e_4$，交集要求 $-\lambda a=0$
  ⟹ $a=0$ ⟹ $\dim I_\lambda=1$；
- $\lambda=0$：两向量都在 $H/S$ 内 ⟹ $\dim I_0=2$。

所以**不存在**恒满秩的多项式基覆盖全部 $\lambda$。上一版（§8）的化归
"$q_U=\det[U\mid B(\lambda)]$ 非零常数"**只在常数秩情形成立**——必须作为假设，不能默认。

### 10.2 跳变情形的正确形态

设一般 $\lambda$ 的维数为 $d$，例外值 $\lambda_1,\dots,\lambda_s$（有限，维数 $>d$）。则
$$\text{可行}\iff \exists U:\ \underbrace{q_U(\lambda)\ \text{非零常数}}_{\text{一般 }\lambda\text{ 的条件}}\ \wedge\ \underbrace{U\cap I_{\lambda_j}=0\ (j=1,\dots,s)}_{\text{例外值：更强的条件}} .$$
后半是有限个 Schubert 条件，可显式写出；前半是一族多项式方程。
**R17 正属于此情形**（$s=1$，$\lambda_1=0$，$d=1$），这与命题 4 的"特殊 $\lambda$ 给超平面"分析**一致**。

### 10.3 首项系数的正确陈述（QA17 §6.2）

$B(\lambda)=\sum_{j=0}^{D}\lambda^jB_j$ 时 $q_U$ 的 $\lambda^{Dr}$ 系数为 $\det[U\mid B_D]$。
仅当 $B_D$ 满列秩（$\operatorname{rank}=m-r$）时，$\det[U\mid B_D]=0$ 才定义 Schubert 除子。
**一般情形不成立**；上一版的"最高项给 Schubert 除子"已撤回。

**状态**：10.1、10.2、10.3 均为 [已证-纸面] 或 [已陈述-待证]（10.1 的模论部分用了 Quillen–Suslin，
未形式化；10.2 是逻辑拆解）。

## 11. A2.4：除子情形的系数方程（**§11.2 的充分条件已撤回、§11.4 两处已更正，见 §12**）

**设定**：常数秩情形（引理 10.1、10.2），$B(\lambda)=\sum_{j=0}^{D}\lambda^jB_j$，$D\le\rho(m-r)$，$\deg P=1$。
$$q_U(\lambda)=\det[U\mid B(\lambda)]=\sum_{j=0}^{Dr}\lambda^j\,q_{U,j},$$
其中 $q_{U,j}$ 是 $U$ 的 $r$ 个列与 $B_0,\dots,B_D$ 的若干列组成的行列式之和。

**可行判据**：
$$\boxed{\ \exists U\in\operatorname{Gr}(r,H/S):\ q_{U,0}\ne0,\quad q_{U,j}=0\ (1\le j\le Dr).\ }$$

**结构观察**：

1. **对 $U$ 多线性**：每个 $q_{U,j}$ 是 $U$ 的 $r$ 个列的多线性函数；在 Plücker 坐标 $p_I(U)$ 下，
   $q_{U,j}$ 是 $p_I$ 的**齐次线性函数**（因为 $\det[U\mid\cdot]$ 是 Plücker 坐标的线性组合）。
   所以整个系统是 **Plücker 坐标上的线性方程组**（$Dr$ 个方程）**加一个非零条件**！

2. **这是关键简化**：$\{U:q_{U,j}=0\ (j\ge1)\}$ 是 Grassmannian 的**线性截面**（它由 Plücker 坐标的线性方程给出，
   定义了一个线性子空间 $\mathcal L\subseteq\mathbb C^{\binom{m}{r}}$），而可行性是
   $$\exists\,p\in\mathcal L\setminus\{q_{U,0}=0\}\ \text{使得}\ p\ \text{是 Plücker 向量（可分解）}.$$
   注意：Plücker 向量的可分解性是二次 Plücker 关系；所以这是"线性空间 ∩ Grassmannian ∩ 开集"的问题。

3. **因此**：除子情形的可行性 = 一个**线性空间是否与 Grassmannian 相交于 $q_{U,0}\ne0$ 处**。
   对 $r=1$：Grassmannian $=\mathbb P^{m-1}$，线性空间 = 射影子空间 ⟹ 就是命题 3 的线性代数 ✓
   对 $r\ge2$：需要"线性空间 ∩ Grassmannian"的非空性——这是**经典的、且有算法的**问题
   （线性空间与 Grassmannian 的交是"线性子空间里的可分解张量"问题）。

**状态**：[已证-纸面]（第 1、2 点是行列式/Plücker 的线性代数；第 3 点是化归）。
**下一步**：对 $r\ge2$，这个"线性空间 ∩ Grassmannian"问题是否有特殊结构（由线性铅笔诱导）——
专家说这才是"要么揭示可解结构、要么暴露复杂度来源"的地方。

### 11.1 为什么方程是 Plücker 线性的（证明补全）

$\det[U\mid B(\lambda)]$ 对 $U$ 的 $r$ 列多线性，且在换基 $U\mapsto Ug$ 下乘 $\det g$；
Plücker 坐标 $p_I$ 恰是"对 $U$ 的列多线性、换基乘 $\det g$"的函数的**基**。故
$$q_{U,j}=\sum_{|I|=r}c_{j,I}\,p_I(U),\qquad c_{j,I}\in\mathbb C .$$
所以 §11 的"线性方程组"论断**成立**：$\mathcal L=\{p:\ \sum_I c_{j,I}p_I=0\ (j\ge1)\}$ 是 Plücker 空间的**线性子空间**。

### 11.2 一个维数充分条件

设方程数 $E$（$\le Dr$）。Plücker 空间 $\mathbb P(\wedge^r\mathbb C^m)$ 的维数 $N=\binom{m}{r}-1$，
Grassmannian 的维数 $G=r(m-r)$。则
$$\dim(\mathcal L\cap\operatorname{Gr})\ \ge\ N-E+G-N\ =\ G-E .$$
所以

$$\boxed{\ E<G\ \Longrightarrow\ \mathcal L\cap\operatorname{Gr}\ne\varnothing\ }$$

**但**：$E\le Dr$、$D\le\rho(m-r)$、$G=r(m-r)$，所以 $E<G$ 要求
$$\rho\,r\,(m-r)^2\ <\ r(m-r)\iff \rho(m-r)<1,$$
在 $\rho\ge1$、$m-r\ge1$ 时**一般不成立**。⟹ 维数计数**不能**解决除子情形；这正是专家说的"维数不再有结论"。

**结论**：§11 的化归（线性空间 ∩ Grassmannian）是**正确且更锋利**的表述，但它把困难集中到
"线性空间是否含可分解张量"——一个经典但一般很难的问题。**线性铅笔是否诱导额外结构，仍是开放点。**

### 11.3 R17 上的显式核算：次数 $D=1$，两条坏线的来源

R17 的 $I_\lambda$（$\dim\mathcal V/S=2$、$H/S$ 基 $e_4,e_7,e_8$）：
$$I_\lambda=\operatorname{span}(e_8-\lambda e_4)\ (\lambda\ne0),\qquad I_0=\operatorname{span}(e_7,e_8).$$
一般部分有**次数 1** 的多项式基 $B(\lambda)=e_8-\lambda e_4$ ✓（与引理 10.2 的界 $\rho(m-r)=1\cdot2=2$ 相容）。

**一般 $\lambda\ne0$**：$U=\mathbb Cu$ 要与 $I_\lambda$ 不交，$\iff u\not\propto(-\lambda,0,1)$ 对一切 $\lambda\ne0$
$$\iff w_2\ne0 .$$
（点 $(-\lambda,0,1)$ 随 $\lambda$ 描出**线 $w_2=0$** ✓）

**例外 $\lambda=0$**：$U\cap I_0=0\iff u\notin\operatorname{span}(e_7,e_8)\iff w_1\ne0$ ✓

$$\text{bad}=(w_2=0)\cup(w_1=0)$$

与 [c267](../layer_program/c267_fiber_generic.py) 的实验（196 点里 49 个失败，恰在这两条线上）**完全一致**，也与命题 4 的"特殊 $\lambda$ 给超平面"分析一致 ✓

**要点**：一般部分给的是**点族**（不是超平面族），所以不能直接用命题 3 的"$q_U$ 非零常数"判据——
必须先分离一般部分与例外值（§10.2 的形态），这一点在 R17 上得到明确印证。

### 11.4 对偶形式：共同补空间问题

令 $W:=U^\perp\subseteq K^*$（$\dim m-r$）、$J_\lambda:=I_\lambda^\perp\subseteq K^*$（$\dim r$）。则
$$U\cap I_\lambda=0\iff U^\perp+I_\lambda^\perp=K^*\iff W+J_\lambda=K^* .$$
于是除子情形等价于：

$$\boxed{\ \text{是否存在 }(m-r)\text{ 维的 }W,\ \text{使 }W+J_\lambda=K^*\ \text{对一切 }\lambda\ ?\ }$$

即**一族 $r$ 维子空间 $\{J_\lambda\}_{\lambda\in\mathbb C}$ 是否有共同补空间**（"common complement" 问题）。
$\{J_\lambda\}$ 是一条**有理曲线**（线性铅笔的对偶像），不是任意族。

**已知的两端**：
- 若 $\dim\operatorname{span}_\lambda J_\lambda\le m-r$：可取 $W\supseteq(\operatorname{span}J_\lambda)^\perp$ ⟹ 可行 ✓
- 若某个 $J_\lambda$ 已经是 $K^*$（$c_\lambda\le0$）：不可行 ✓

**中间（除子情形）**：需要"共同补空间存在性"的判据。这与经典文献（如"Forney 的 common complements"、
"子空间族的横截性"）相邻，但是否有可判定判据**未定**。

**状态**：[已证-纸面]（等价变换）；**判据未定**。

---

## 12. 更正汇总（QA18，2026-10-31 下午）

专家的审阅发现了五处错误，本文档以下各节**以此为准**。

### 12.1 引理 10.1 **是错的**（反例）

**反例**（QA18 §2）：$\mathcal W=\operatorname{span}(e_1,e_2,f)$、$H=\operatorname{span}(e_1,e_2)$、$P(\lambda)=[e_1+\lambda f\mid\lambda e_2]$。
- $\lambda\ne0$：$\operatorname{im}P=\operatorname{span}(e_1+\lambda f,e_2)$ ⟹ $I_\lambda=\operatorname{span}(e_2)$；
- $\lambda=0$：$\operatorname{im}P(0)=\operatorname{span}(e_1)$ ⟹ $I_0=\operatorname{span}(e_1)$。

**$\dim I_\lambda\equiv1$ 但子空间在 $0$ 处跳变** ⟹ 不存在多项式基（$e_1,f$ 坐标必须恒零，但 $b(0)\in\operatorname{span}(e_2)\ne I_0$）。

**修正后的引理 10.1'**：需**两个**假设——$\operatorname{rank}P(\lambda)=\rho$ 常数 **且** $\dim I_\lambda=d$ 常数。
此时 $\operatorname{im}P$ 是秩 $\rho$ 代数子丛，与固定 $H/S$ 的常维交是秩 $d$ 子丛 ⟹ 截面模有限生成投射 ⟹ 自由（PID）⟹ 多项式基。$\square$

### 12.2 引理 10.2 的**次数界未证明**

- **10.2(a) 存在性**：可修（12.1' 的假设下）✓
- **10.2(b) 次数界 $\le\rho d(m-r)$**：**未证明**。Smith 标准形的幺模变换次数不由原矩阵次数控制。
  反例（QA18 §3）：$M(\lambda)=\begin{pmatrix}1&0&\lambda^D\\0&\lambda^D&1\end{pmatrix}$ 常数秩 2，核基次数 $2D$ 而非 $D$。

**结论**：在复杂度估计里**不得**使用该界；需要极小基/Forney 指标理论单独证明。

### 12.3 §10.2 的"一般/例外"判据**不完整**

两个问题：
1. **一般基不必特化到例外纤维**（12.1 的反例：$B(\lambda)=e_2$ 但 $I_0=\operatorname{span}(e_1)$）；
2. **一般条件不是"$q_U$ 为常数"**，而是 $q_U(\lambda)\ne0$ 对 $\lambda\in\Omega=\mathbb C\setminus E$。
   例如 $q_U(\lambda)=\lambda$ 在 $\Omega$ 上非零但不是常数。

**正确形式**：
$$\text{可行}\iff\exists U:\ q_U\ne0\ \text{于}\ \Omega\ \text{上},\ \text{且}\ U\cap I_{\lambda_j}=0\ (j=1,\dots,s).$$
只有当初值基**满秩延拓到整条仿射线**时，才能退化为"$q_U$ 是非零常数"。

### 12.4 §11.2 的维数充分条件**不成立**

$E<r(m-r)$ 只保证 $\mathcal L\cap\operatorname{Gr}\ne\varnothing$，**不保证**交不在超平面 $\{c_0=0\}$ 内。
需要证明 $\mathcal L\cap\operatorname{Gr}\not\subseteq\{c_0=0\}$（比较两个交的维数）——**该不等式未证**。
**§11.2 的充分条件已撤回。**

### 12.5 §11.4 对偶形式的**两处错误**

1. **充分条件错**：应为 $\boxed{\dim E\le r}$（$E=\operatorname{span}_\lambda J_\lambda$），不是 $\dim E\le m-r$。
   证明：若 $\dim E\le r$，把 $E$ 扩成 $r$ 维 $E'$，取 $W$ 为 $E'$ 的 $(m-r)$ 维补 ⟹ $W\cap J_\lambda=0$ ✓
2. **不可能端点反了**：$J_\lambda=K^*$ 时 $W+J_\lambda=K^*$ **自动成立**；真正不可能的是 $J_\lambda=0$
   （即 $I_\lambda=H/S$）——此时 $W+0=W\ne K^*$ ✓

### 12.6 §11.3 的 R17 坏集**需精确化**

$I_\lambda=\operatorname{span}(e_8-\lambda e_4)$ 要求 $u\propto(-\lambda,0,1)$，即 $w_2=0$ **且 $w_3\ne0$**。
所以 $\mathbb P(H/S)$ 上的精确坏集是
$$\{w_2=0,\ w_3\ne0\}\ \cup\ \{w_1=0\},$$
**不是**两条完整的线。$U=\mathbb Ce_4$（$w=(1,0,0)$）谱上可行，但它**不在纤维里**
（$U\cap B_S\ne0$，$B_S=\operatorname{span}(e_4)$）——所以 196 点实验（只采纤维内点，$(w_2,w_3)\ne(0,0)$）不受影响，
75% 的数字不变 ✓。但"两条完整线"的说法**已更正**。

### 12.7 优先级（QA18 §9）

1. **先更正 A2.3/A2.4 的陈述**（本节）；
2. **转 A3**（基族 $\mathcal B_{s,k}$ 与 $S$ 的选择）；
3. 除子情形作为**并行**开放问题，不作为 A3 的前提。

