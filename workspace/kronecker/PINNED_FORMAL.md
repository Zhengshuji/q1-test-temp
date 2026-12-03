# PINNED DEC：两个接口的形式化状态

> 2026-11-30。对象是 [PINNED_DEC_AUDIT.md](PINNED_DEC_AUDIT.md) 末尾点名的两个接口：
> (1) 行满秩提升的双边维数条件；(2) 多项式核截断商与系数链的对应。
>
> **状态**：接口 1 已在 Lean 中完成（`MyProof.PinnedLift`，标准公理）；
> 接口 2 的自然截断商同构已在 Lean 完成。标准块下的坐标恢复见 §2 的纸面证明。

---

## 1. 接口 1：双边维数区间（Lean 完成）

### 1.1 建模

设 $V$ 是域 $K$ 上的有限维空间，$\rho:V\to T$ 是满射，$B=\ker\rho$，$A\le V$ 是给定的行空间
（应用中 $A=\operatorname{row}L_0$），$W\le T$ 是压缩后的目标子空间，$C=\rho^{-1}(W)$。
一个行空间 $X$（$X$ 的维数就是独立原始行数 $q$）实现该压缩，当且仅当

$$
A\le X\le C,\qquad X+B=C .
$$

（$X+B=C$ 就是说 $X$ 在 $C/B\cong W$ 下的像是整个 $W$；$X\le C$ 保证像落在 $W$ 内。）

### 1.2 定理

在 $A\le C$、$B\le C$ 下（$B\le C$ 自动；$A\le C$ 在应用中由 $W_0\subseteq W$ 保证，
即 $A\subseteq\rho^{-1}(W)=C$）：

$$
\exists X:\ A\le X\le C,\ X+B=C,\ \dim X=q
\iff
\dim(A\cap B)+\dim C\le q+\dim B\ \wedge\ q\le\dim C .
$$

**注意**：若去掉 $A\le C$，等价式不成立。反例：$V=\mathbb Q^2$、$B=C=\langle e_1\rangle$、
$A=\langle e_2\rangle$、$q=1$，两个不等式成立但不存在 $A\le X\le C$ 的 $X$。
Lean 声明 `pinned_lift_iff` 已显式带 `hAB : A ≤ C`、`hBC : B ≤ C`。

**与论文区间的等价**：$B\le C$（因 $B=\rho^{-1}(0)\le\rho^{-1}(W)$），故
$\dim C-\dim B=\dim W$，$\dim A-\dim(A\cap B)=\dim W_0=s_0$，$\kappa=\dim B$。
代入 $\dim C=\dim W+\kappa$、$\dim(A\cap B)=r_0-s_0$：

- 第一个不等式 $\dim(A\cap B)+\dim C\le q+\dim B$ 化为 $\dim W\le s_0+q-r_0$（**上界**）；
- 第二个不等式 $q\le\dim C$ 化为 $q-\kappa\le\dim W$（**下界**）。

合起来即 [PINNED_ORIGINAL_DEC](PINNED_ORIGINAL_DEC.md) 的区间。

### 1.3 证明

**必要性.** 设 $X$ 如所设。由 $X+B=C$ 与维数公式
$\dim(X+B)+\dim(X\cap B)=\dim X+\dim B$ 得 $\dim(X\cap B)=q-\dim W$。
又 $A\le X$ 给 $A\cap B\le X\cap B$，故 $\dim(A\cap B)\le q-\dim W$，即
$\dim(A\cap B)+\dim C\le q+\dim B$。另一侧 $q=\dim X\le\dim C$ 由 $X\le C$ 直接得到。

**充分性.** 设两个不等式成立。

1. 取 $E_0$ 使 $(A\cap B)\oplus E_0=V$（存在性：任何子空间都有补空间），令
   $A'=A\cap E_0$。则 $A=(A\cap B)\oplus A'$（模律），且 $A'\cap B=0$。
2. 取 $F$ 使 $(B+A')\oplus F=V$，令 $D_0=A'+F$。则 $B\oplus D_0=V$ 且 $A'\le D_0$。
   （$B\cap D_0=0$ 的验证：若 $b=a'+f$，则 $f=b-a'\in(B+A')\cap F=0$，于是 $b=a'\in A'\cap B=0$。）
3. 令 $D=C\cap D_0$。模律给 $B+D=C$；又 $B\cap D\le B\cap D_0=0$，故 $B\oplus D=C$。
   于是 $\dim D=\dim C-\dim B=\dim W$，且 $A'\le D$。
4. 取 $Z$ 使 $A\cap B\le Z\le B$、$\dim Z=q-\dim W$。存在性由两个不等式保证
   （这是"中间维数"引理：区间 $[\dim(A\cap B),\dim B]$ 中每个整数都可由某个中间子空间实现）。
5. 令 $X=Z+D$。则：
   - $X\le C$：$Z\le B\le C$，$D\le C$；
   - $X+B=Z+D+B=D+B=C$；
   - $A=(A\cap B)+A'\le Z+D=X$；
   - $\dim X=\dim Z+\dim D=(q-\dim W)+\dim W=q$（$Z\le B$ 与 $D\cap B=0$ 给出 $Z\cap D=0$）。

$\square$

### 1.4 Lean

模块 `MyProof.PinnedLift`（`namespace PinnedLift`），已接入聚合图：

| 声明 | 内容 |
|---|---|
| `pinned_lift_iff` | 上述定理（无减法的和形式；显式带 `hAB : A ≤ C`、`hBC : B ≤ C`） |
| `exists_between` | 中间维数引理 |
| `finrank_sup_of_inf_bot` | 不交子空间之和的维数可加 |

`lake build MyProof` exit 0；`#print axioms` 仅 `propext`、`Classical.choice`、`Quot.sound`。

**陈述保真**：Lean 版把 $\dim(A\cap B)+\dim C\le q+\dim B$ 作为第一个不等式（避免 $\mathbb N$ 截断减法），
在 $B\le C$ 时它等价于**上界** $\dim W\le s_0+q-r_0$；**下界** $q-\kappa\le\dim W$ 由第二项
$q\le\dim C$ 给出。定理本身不涉及 $W$ 与 $\rho$：
$C=\rho^{-1}(W)$ 的建模属于原始输入接口（[PINNED_ORIGINAL_DEC](PINNED_ORIGINAL_DEC.md) §环境铅笔），
不在本定理的覆盖范围内。

---

## 2. 接口 2：多项式核截断与系数链（纸面完成）

### 2.1 设定

设 $T,Y$ 是 $K$ 上的有限维空间，$H,G:T\to Y$ 线性，$P(t)=tH-G\in\operatorname{Hom}_K(T,Y)[t]$。
对 $d\ge0$ 令

$$
K_d=\{f\in T[t]:\ \deg f\le d,\ P(t)f(t)=0\},\qquad K_{-1}=0 .
$$

记 $T[t]_{\le d}$ 为次数 $\le d$ 的向量多项式空间。

### 2.2 引理 1（系数链）

写 $f=\sum_{i=0}^d v_i t^i$（$v_i\in T$）。则

$$
P(t)f(t)=\sum_{j=0}^{d+1}c_jt^j,\qquad
c_0=-Gv_0,\quad c_j=Hv_{j-1}-Gv_j\ (1\le j\le d),\quad c_{d+1}=Hv_d .
$$

因此

$$
f\in K_d\iff Gv_0=0,\quad Gv_j=Hv_{j-1}\ (1\le j\le d),\quad Hv_d=0 .
$$

*证明*：$tH\cdot\sum v_it^i=\sum Hv_i t^{i+1}$，$G\cdot\sum v_it^i=\sum Gv_it^i$，逐项相减并按 $t$ 的幂合并。$\square$

### 2.3 引理 2（截断正合）

自然的包含 $K_{d-1}\subseteq K_d$（次数 $\le d-1$）与"最高系数"映射
$\tau_d:K_d\to T,\ f\mapsto v_d$ 是线性的，且 $\ker\tau_d=K_{d-1}$。于是

$$
0\longrightarrow K_{d-1}\longrightarrow K_d\xrightarrow{\ \tau_d\ }\operatorname{im}\tau_d\longrightarrow0
$$

正合，从而 $\dim K_d=\dim K_{d-1}+\dim\operatorname{im}\tau_d$。

*证明*：$\tau_d$ 线性显然；$\tau_d f=0$ 即 $v_d=0$，此时 $f$ 的次数 $\le d-1$ 且仍满足 2.2 的方程，
即 $f\in K_{d-1}$；反之显然。维数公式由秩-零化度。$\square$

### 2.4 引理 3（标准块分解与商）

**标准形假设**（Kronecker 标准形，存在性作为黑箱引用；本项目的铅笔只有列最小指标块）：
$T=\bigoplus_r T_r$，$Y=\bigoplus_r Y_r$，每个块 $I_{a_r}$ 有一个核生成元
$g_r\in K_{a_r}$（$\deg g_r=a_r$，$Pg_r=0$），其系数链 $g_r=\sum_{i=0}^{a_r}v_{r,i}t^i$ 满足 2.2 的方程，
且各 $g_r$ 的源坐标互相独立（不同块不共享坐标）。此时

$$
K_d=\bigoplus_{a_r\le d} g_r\cdot K[t]_{\le d-a_r}.
$$

*证明*：在标准形中，$P$ 限制到每个块是移位的伴随；每个块的多项式核恰是 $g_r\cdot K[t]$，
次数约束给出 $\le d-a_r$。块之间无最高次消去（源坐标独立），故直和。$\square$

于是，记 $m_d=\#\{r:a_r=d\}$，

$$
K_{d-1}+tK_{d-1}
=\bigoplus_{a_r\le d} g_r\cdot\bigl(K[t]_{\le d-1-a_r}+tK[t]_{\le d-1-a_r}\bigr)
=\bigoplus_{a_r<d} g_r\cdot K[t]_{\le d-a_r},
$$

这里用了：$a_r<d$ 时 $K[t]_{\le d-1-a_r}+tK[t]_{\le d-1-a_r}=K[t]_{\le d-a_r}$
（任一次数 $\le d-a_r$ 的多项式写成常数项加 $t\cdot$ 低一次多项式）；
$a_r=d$ 时两项都是 $0$。因此

$$
\boxed{\ K_d/(K_{d-1}+tK_{d-1})\ \cong\ \bigoplus_{a_r=d}K\cdot g_r\ \cong\ K^{m_d}.\ }
$$

**注意：最高系数映射不能直接下降到该商.** 虽然 $\tau_d$ 杀掉 $K_{d-1}$，但对 $g\in K_{d-1}$ 有
$\tau_d(tg)=\tau_{d-1}(g)$，一般非零。正确的自然同构是

$$
K_d/(K_{d-1}+tK_{d-1})\ \cong\ \operatorname{im}\tau_d/\operatorname{im}\tau_{d-1},
$$

由 $\varphi(f)=\tau_df \bmod \operatorname{im}\tau_{d-1}$ 给出：$K_{d-1}\subseteq\ker\varphi$；
$tK_{d-1}\subseteq\ker\varphi$，因为 $\tau_d(tg)=\tau_{d-1}(g)$；反过来若
$\tau_df=\tau_{d-1}(h)$（$h\in K_{d-1}$），则 $f-th$ 的最高系数为 $0$，故 $f-th\in K_{d-1}$，
即 $f\in K_{d-1}+tK_{d-1}$。

**推论（坐标恢复）.** 在标准块坐标下，
$\operatorname{im}\tau_d=\operatorname{span}\{v_{r,a_r}:a_r\le d\}$（取 $g_r$ 乘以适当的
$t^{d-a_r}$ 即得最高系数 $v_{r,a_r}$），故

$$
\operatorname{im}\tau_d/\operatorname{im}\tau_{d-1}\cong\operatorname{span}\{v_{r,a_r}:a_r=d\},
$$

与上面的直和计算一致。于是：把有理代表元的系数按块排列，**等长块**上的系数矩阵是可逆常数矩阵
（在这些块上该同构就是恒等），短块项只进入分块三角变换的非对角部分。

**G6：三角变换的可逆性.** 设块按长度降序排列。对每个长度 $a_r$ 的块，取算法选出的有理代表
$f_r\in K_{a_r}$，它与标准核生成元 $g_r$ 在商 $K_{a_r}/(K_{a_r-1}+tK_{a_r-1})$ 中同类。由引理 3，
$$K_{a_r-1}+tK_{a_r-1}=\bigoplus_{a_s\le a_r-1}g_s\,K[t]_{\le a_r-1-a_s},$$
只含长度 $\le a_r-1$ 的块。故 $f_r-g_r$ 只含**更短块**的项。以标准系数 $\{v_{r,i}\}$ 为行、
$\{f_r\}$ 为列的矩阵中，第 $r$ 列在第 $s$ 块非零仅当 $a_s\le a_r$；当 $a_s=a_r$ 时该块恰为
$g_r$ 的系数（恒等）。所以按长度降序排列，矩阵是**块三角、对角块恒等**，因而可逆。
目标坐标（$Hv_{r,i}$）同理：$H$ 保持块分解，短块仍只进非对角部分。
于是从商代表系数到标准块坐标的变换可逆；用它定义的 $V_e$ 与标准块一致
（相差可逆变基，不改变逐点秩与可行性）。$\square$

### 2.5 与原始输入的对应

把 $K_d$ 的有理基按 2.4 的商逐层取出代表元，其系数链给出源基；目标基取
$Hv_0,\dots,Hv_{d-1}$。由引理 1，这些 $v_i$ 满足

$$
Gv_0=0,\qquad Gv_i=Hv_{i-1}\ (1\le i\le d),\qquad Hv_d=0,
$$

即 [PINNED_ORIGINAL_DEC](PINNED_ORIGINAL_DEC.md) §"用多项式核取得有理块坐标"的滑窗坐标。
这一步只用 Kronecker 标准形的**存在性**；实际计算全部是有理线性代数。

### 2.6 Lean 验证范围

接口 2 的**自然截断商同构**已在 `MyProof/PinnedChains.lean` 验证。Kronecker 标准形的存在性继续按文献引用。

用有限系数序列（`Fin (d+1) → T`）建模，得到

$$
K_{d+1}/(K_d+tK_d)\ \cong\ \operatorname{im}\tau_{d+1}/\operatorname{im}\tau_d,
$$

接口规格为 $[f]\mapsto[\tau_{d+1}(f)]$。不需要 `PolynomialModule`，也不需要标准形。

链层：

- `chainK H G d`：有限系数链空间（`Fin (d+1) → T`）与三条方程；
- `snocLM`（末尾补零）、`consLM`（开头补零）两个线性嵌入；
- `top H G d`（最高系数）、`top_snoc`、`top_cons`（$\tau_{d+1}(tg)=\tau_d(g)$）；
- `eq_snoc_of_top_eq_zero`：$\ker\tau_{d+1}=\operatorname{im}(\text{末尾补零})$。

商层：

- `PinnedChains.ker_topToQuot` 证明取最高系数再模上一层像，其核恰好是两个补零像之和。
- `PinnedChains.quot_equiv` 给出商上的线性同构，`PinnedChains.quot_equiv_mk` 逐类验证 $[f]\mapsto[\tau_{d+1}(f)]$。
- `PinnedChains.zero_equiv` 给出次数零时从链空间到其系数像的同构。

`MyProof.PinnedChains` 已接入 A 块，`lake build MyProof` 通过（9126 jobs）。对 `quot_equiv_mk`、`ker_topToQuot` 和 `zero_equiv` 执行 `#print axioms`，均只依赖 `propext`、`Classical.choice` 和 `Quot.sound`。

**可选的第二步（条件性定理）**：把标准块分解作为显式输入，证明截断商的一组基代表在等长块上给出
可逆的常数对角块、短块项只进入三角非对角部分。这条验证的是"给定标准块分解后坐标恢复算法为何正确"。

证据层级为 **[Lean]** 自然截断商同构，**[已证-纸面]** 标准块下的坐标恢复。

## 3. 动态规划的状态合并与回溯

[PinnedDP.lean](lean/MyProof/PinnedDP.lean) 给出与论文记号对应的有限表。配置中的块数、最大次数和次数预算分别取 $b,a_{\max},a_\Sigma$。利用 splittingConfig 把 $c(e)$、$g(e)$、$D_{\det}(e)$ 三张表实例化为布尔前缀测试。

| Lean 定理 | 覆盖 |
| --- | --- |
| PinnedDP.table_state_iff | 表中状态恰为所有合法次数列表的终态。合并可替换回溯代表，但保留该终态 |
| PinnedDP.table_readback_dimension_iff | 表中维数恰为具有合法前缀、对应长度和次数和的列表给出的维数。回溯列表倒序存储 |
| PinnedDP.Valid.sourceDim_exact | 用原始源大小 $a_\Sigma+b$ 时，预算保证维数减法无截断误差 |

这里的数学输入是[前缀充要条件](PINNED_SPLITTING_DP.md)。Lean 证明覆盖有限表及回溯。求值像嵌套、前缀条件的几何充分性、三张数值表的计算和整体位界由纸面证明给出。

在 MyProof 的 Mathlib 环境中，将本文件以 UTF-8 送入 lake env lean --stdin，已编译通过。状态等价与回溯维数定理的公理仅为 propext、Classical.choice、Quot.sound，减法边界仅为 propext。文件末尾保留三条公理查询。源码随本项目保存为可单独编译的文件。

---

## 3. 仍未闭合的部分（不变）

分裂定理（[PINNED_FIXED_SPLITTING](PINNED_FIXED_SPLITTING.md)）、选列的余维充分性、
整体位复杂度：仍各自需要内部闭合审查，本文不涉及。
