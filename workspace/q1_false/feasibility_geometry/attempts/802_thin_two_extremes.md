# 802 薄层的两个极端：整层可行 与 **整层坏**

## 目标

上一轮（[801](801_thin_stratum_probe.md)）用一致的建模（$U=\operatorname{row}H$）修好图卡扫描后，
只试了 $Z''=e_1e_3^\top$ 一族，得到"相容点全部可行"。本文要回答更基本的问题：

> 薄层里能不能出现"**整层坏**"？如果能，那 q1 的硬度归约就仍然可以build在薄层上。

## 设想与理由

$Z''$ 的形状决定 $HZ''$（即纤维的平移向量）。若 $HZ''$ 的行落在纤维方向 $T\cap U$ 里，
则 $G'=0$ 本身是可行点，铅笔退化成 $\lambda H-HZ''$，其 $d'$-子式都带因子…于是 gcd 有正次数。
这提示：**$Z''$ 的像落在 $T\cap U$ 会导致整层坏**。反过来，若 $HZ''$ 把纤维推出 $T\cap U$，就可能可行。

## 做法

对 $Z''$ 做扫描（20 个秩一或秩二矩阵），图卡仍取 $T=\operatorname{span}\{e_1,e_2\}$、
$U=\operatorname{row}\{e_1,(s,1+t,1,u)\}$（$a=1$、$U\supsetneq U_0$，即薄层），
**并按 $U$ 重建 $H=(u_1;u_2;u_1+u_2)$**（$q=3$、秩 $2$，保证 $U=\operatorname{row}H$）。
网格 $s\in\{0,1,2\}$、$t\in\{-1,0,1,2\}$、$u\in\{-1,0,1\}$，共 36 点/每个 $Z''$。
每个相容点用定理 4 判可行性。脚本：`thin_scan_allbad.py`。

## 进展（精确验证）

```
Z''                 compat  feas  BAD  verdict
e1 e1^T                 36     0   36  ALL BAD
e1 e2^T                 36    36    0  ALL FEASIBLE
e1 e3^T                 12    12    0  ALL FEASIBLE
e2 e1^T                 36     0   36  ALL BAD
e2 e2^T                 36    27    9  mixed
e2 e3^T                 18     9    9  mixed
e2 e4^T                  9     0    9  ALL BAD
e3 e1^T                 36     0   36  ALL BAD
e3 e2^T                 36    36    0  ALL FEASIBLE
e3 e3^T                 12     9    3  mixed
e4 e1^T                 36     0   36  ALL BAD
e4 e2^T                 36    24   12  mixed
e4 e3^T                 12     0   12  ALL BAD
e4 e4^T                 12     0   12  ALL BAD
e1e3^T + e2e4^T          3     3    0  ALL FEASIBLE
...
```

**7 个 $Z''$ 给出"整层坏"**（$e_1e_1^\top$、$e_2e_1^\top$、$e_2e_4^\top$、$e_3e_1^\top$、$e_4e_1^\top$、
$e_4e_3^\top$、$e_4e_4^\top$），另有"整层可行"与"混合"两类。三种行为都出现。

## 整层坏的机制（已证-纸面 + 精确验证）

取 $Z''=e_1e_1^\top$（$vZ''=v_1e_1$）。此时 $HZ''$ 的每一行都是 $(H_i)_1e_1\in\mathbb Ce_1=T\cap U$，
而 $T\cap U$ 正是纤维方向。于是**平移被方向吸收**：$G'=0$ 是纤维里的点（$T\cap U$ 中的平移不改变陪集），
铅笔变成 $\lambda H-HZ''$。在 $s=1,t=1,u=0$ 处直接算出其非零 $2$-阶子式为

$$2\lambda(\lambda-1),\ \lambda(\lambda-1),\ -2\lambda(\lambda-1),\ -\lambda(\lambda-1),$$

$$\gcd=\lambda(\lambda-1),\qquad \deg_\lambda=2>0\ \Longrightarrow\ \text{坏}.$$

一般地：若 $HZ''\subseteq (T\cap U)^q$，则 $G'=0$ 可行、铅笔 $\lambda H-HZ''$ 的 $d'$-子式都含因子…，
从而 gcd 有正次数 ⟹ 该 $U$ 坏。这就是"整层坏"的结构性来源。

## 最终结论

- **薄层可以整层坏，也可以整层可行，也可以混合**——三种都出现了具体例子；
- 因此 [801](801_thin_stratum_probe.md) 末尾"薄层不能用来做硬度归约"的推断**不成立**，
  那一句已就地更正；硬度归约仍有空间，关键是要让"整层坏"由组合结构决定；
- "整层坏"的充分机制：$HZ''\subseteq(T\cap U)^q$（平移被纤维方向吸收）。

## 遗留与边界

- 全部结果是对**有限网格**（36 点/每 $Z''$）的 [精确验证]，"整层"的断言只对网格；
  要升级需对 $s,t,u$ 做符号处理（下一步）；
- 图卡固定 $T=\operatorname{span}\{e_1,e_2\}$ 与 $H=(u_1;u_2;u_1+u_2)$ 这一族，未穷尽所有 $(H,Z'')$；
- 没有给出复杂度结论。

## 残留价值

- 一个**可复用的判据级实验台**：给定 $(T,Z'',\text{图卡})$，能批量判"相容/可行/坏"，并已抓到三种极端的实例；
- 一条结构性机制（$HZ''\subseteq(T\cap U)^q$ ⟹ 整层坏），这是后续把组合约束编码进 $Z''$ 的抓手。

## 相关文件

- 脚本：[thin_scan_allbad.py](../thin_scan_allbad.py)、[thin_perturb3.py](../thin_perturb3.py)（修正建模的版本）；
- 前序：[801](801_thin_stratum_probe.md)；
- Paper V：artifact 仓库（§VI(A) 的薄层问题）。

## 整层坏的充分条件（[已证-纸面]，本轮）

上面的机制可以写成一条干净的命题。

> **命题.** 设 $U$ 相容、$\mathcal F_U\ne\varnothing$，且 $HZ''$ 的每一行都落在 $T\cap U$ 里。
> 若 $a=\dim(T\cap U)<d'$，则 $U$ 坏——而且是**一致坏**：$\lambda_0=0$ 同时杀死整族的全部 $d'$-子式。

**证明.** 取任意 $G'\in\mathcal F_U$。由纤维的定义 $G_i'\in T\cap(U-H_iZ'')$，故
$G_i'+H_iZ''\in U$；又 $G_i'\in T$ 且 $H_iZ''\in T$（假设），故 $G_i'+H_iZ''\in T$。于是

$$G_i'+H_iZ''\ \in\ U\cap T\qquad(i=1,\dots,q),$$

即 $G'+HZ''$ 的每一行都在维数为 $a$ 的空间 $U\cap T$ 里，故 $\operatorname{rank}(G'+HZ'')\le a<d'$。
在 $\lambda=0$ 处铅笔是 $P(0)=-(HZ''+G')$，于是它的所有 $d'$-阶子式在 $\lambda=0$ 处为零；由于这对
**每个** $G'$ 成立，每个 $d'$-子式都被 $\lambda$ 整除，故 $\gcd$ 含因子 $\lambda$、次数 $\ge1$，
由定理 4 该 $U$ 不可行。$\square$

**与本轮扫描的对应**：20 个 $Z''$ 里有 7 个"整层坏"，其中 4 个
（$e_1e_1^\top$、$e_2e_1^\top$、$e_3e_1^\top$、$e_4e_1^\top$）恰好满足 $HZ''\subseteq(T\cap U)^q$，
被本命题直接覆盖；另外 3 个（$e_2e_4^\top$、$e_4e_3^\top$、$e_4e_4^\top$）是**别的机制**，尚未解释。

**直接验证**（`thin_uniform_bad.py`，$s=1,t=1,u=0$，$Z''=e_1e_1^\top$）：纤维行是 $(\tau_0+y_i,0,0,0)$，
6 个非零 $2$-阶子式在 $\lambda_0=0$ 处**全部恒等于零**（在 $\lambda_0=1,2,-1$ 处则不然），
与命题的 $\lambda_0=0$ 一致。

## 七个整层坏例子的统一证书（本轮）

用 `thin_uniform_all.py` 逐个检查：在每个 $Z''$ 的一个**相容图卡点**上，把 $d'$-子式写成纤维参数的
多项式，再问"哪个 $\lambda_0$ 使它们全部恒零"。

```
Z''      HZ'' 行落在 T cap U 里?   杀死全部子式的 lambda_0
e1e1     True                      [0]
e2e1     True                      [0]
e2e4     True（在相容点 (0,−1,0)）  [0]
e3e1     True                      [0]
e4e1     True                      [0]
e4e3     True                      [0]
e4e4     True                      [0]
```

**七个全部以 $\lambda_0=0$ 为统一证书**，即在各自测到的相容点上满足上一节命题的前提
$HZ''\subseteq(T\cap U)^q$，于是被命题直接覆盖。（其中 $e_4e_3^\top$、$e_4e_4^\top$ 的情形里
$HZ''=0$——$H$ 的第 4 列本来就为零；$e_2e_4^\top$ 则在相容点处 $H$ 也把 $Z''$ 杀掉。）

### 需要如实说明的口径

上一节我写"命题只覆盖 7 个中的 4 个"，那是**按 $(H,Z'')$ 的固定配方**数的；本节的检查表明：
在**实际测到的相容点**上，七个都由同一机制（$\lambda_0=0$）解释，差别只在于"$HZ''$ 是否被 $H$ 杀掉"
取决于该点的 $H$（而 $H$ 又由 $U$ 决定）。所以：

- **成立**：$\lambda_0=0$ 是这七个例子的统一坏证书，机制统一；
- **不成立**（仍未知）：整条薄层的**每一点**都满足该机制——那需要对图卡里所有 $U$ 验证
  $H(U)Z''\subseteq(T\cap U)^q$，这依赖图卡的参数化，本轮未做。

## 判据的干净形式：只含 $(U,Z'',T)$

上一节的命题里出现 $H$，但 $HZ''$ 的行张成的正是 $UZ''$（因为 $H$ 的 行张成 $U$），所以前提
可以完全用 $U$ 表述：

> **命题（坏的充分条件，干净形式）.** 设 $U\supseteq U_0$ 相容、$a=\dim(U\cap T)<d'$，且
> $$UZ''\subseteq T\cap U .$$
> 则纤维上**每个** $G'$ 都在 $\lambda=0$ 处使全部 $d'$-子式为零，故 $U$ 是一致坏的。

**证明**：$G_i'\in T\cap(U-H_iZ'')$ ⟹ $G_i'+H_iZ''\in U$，且两者都在 $T$ 里 ⟹ $G_i'+H_iZ''\in T\cap U$。
又 $HZ''$ 的行在 $T\cap U$ 里（前提），故 $G'+HZ''$ 的行全在 $T\cap U$，其秩 $\le a<d'$；
$P(0)=-(HZ''+G')$ 的所有 $d'$-子式为零。对每个 $G'$ 成立 ⟹ $\lambda\mid$ 每个子式 ⟹ 坏。$\square$

注意它与相容性 $UZ''\subseteq U+T$ 是**两个不同的条件**：一个要求像落进 $T\cap U$（更小），
另一个只要求落进 $U+T$（更大）。两者可以同时成立（就是坏的薄层点），也可以只成立后者（可行的点）。

## 在测试族里它恰好划开"坏/可行"（[初步验证]）

`thin_clean_bad.py` 在八个代表例子上同时检查"前提"与"$\lambda_0=0$ 证书"：

```
 Z''      chart point   compat  a  UZ''⊆T∩U   λ0=0 杀掉全部子式
 e1e1     ( 1, 1,0)     True    1  True       True
 e2e1     ( 1, 1,0)     True    1  True       True
 e2e4     ( 0,-1,0)     True    1  True       True
 e3e1     ( 1, 1,0)     True    1  True       True
 e4e1     ( 1, 1,0)     True    1  True       True
 e4e3     ( 1, 1,0)     True    1  True       True
 e4e4     ( 1, 1,0)     True    1  True       True
 e1e3     ( 1, 1,0)     True    1  False      False
```

七个"整层坏"的例子全部满足前提、也全部拿到证书；唯一"整层可行"的代表 $e_1e_3^\top$
**不**满足前提、也拿不到证书。于是有：

> **观察（[初步验证]，待证）**：在本族里，$U$ 坏 $\iff UZ''\subseteq T\cap U$（在 $a<d'$ 的薄层点上）。

> **2026-11-29 更正（806）**：该观察**假**。$Z''=\operatorname{diag}(0,0,1,0)$、$U=\operatorname{span}\{e_1,e_2+e_3\}$
> （即本族 $s=0,t=0,u=1$）时 $UZ''=\mathbb Ce_3\not\subseteq T\cap U=\mathbb Ce_1$，但 $U$ 坏（gcd $\lambda-1$）。
> 因此"坏与否取决于 $UZ''\subseteq T\cap U$"不能作为分界；它只是充分条件。

这正是我们要找的分界：**坏与否取决于 $UZ''$ 是否落进 $T\cap U$**。若这个等价成立，
"整层坏/整层可行"就变成"图卡里 $UZ''\subseteq T\cap U$ 是否处处成立"的纯线性代数问题。

## 可行性判据：一个维数函数 $\rho(\lambda)$（本轮）

> **2026-11-29 更正（806）**：下面把 $\rho(\lambda)$ 说成"纤维参数任意取值时铅笔能达到的最大秩"
> **不成立**。纤维的每一行是**仿射 coset** $\lambda H_i-(T\cap(U-H_iZ''))$，它的基点带有
> $H_iZ''$ 的分量；把方向取成 $S=T\cap U$ 的线性张成会**高估**最大秩。反例：
> $Z''=\operatorname{diag}(0,0,1,0)$、$U=\operatorname{span}\{e_1,e_2+e_3\}$ 时 $\rho(0)=\rho(1)=2=d'$，
> 但整条纤维在 $\lambda=1$ 处 rank $=1$，$U$ 坏。详见 [806](806_rho_criterion_not_necessary.md)。
> 因此"坏 $\iff\exists\lambda:\rho<d'$"与 802 的"干净判据"观察都需要重审。

把上一节的必要条件升级为**充要**的形式。对固定 $U$（$U=\operatorname{row}H$，$S=T\cap U$）定义

$$\rho(\lambda)\;=\;\dim\operatorname{span}\bigl(S,\ \{\,\lambda H_i-H_iZ''\ :\ i=1,\dots,q\,\}\bigr).$$

$\rho(\lambda)$ 正是"在 $\lambda$ 处、纤维参数任意取值时铅笔能达到的最大秩"：纤维让
$(H_A)_i$ 在陪集 $H_iZ''+S$ 里任意移动，于是第 $i$ 行 $\lambda H_i-(H_A)_i$ 的全体取值张成
$\operatorname{span}(S,\lambda H_i-H_iZ'')$。

> **判据（观察，[初步验证]）.** $U$ 可行 $\iff$ $\rho(\lambda)\ge d'$ 对一切 $\lambda$ 成立；
> 等价地，**$U$ 坏 $\iff$ 存在 $\lambda_0$ 使 $\rho(\lambda_0)<d'$**。

两点依据：(i) 若某 $\lambda_0$ 使 $\rho<d'$，则该 $\lambda_0$ 处所有 $d'$-子式对所有 $G'$ 都为零，
$\lambda-\lambda_0$ 整除每个子式 ⟹ 坏（这就是上一节 $\lambda_0=0$ 的机制，推广到任意 $\lambda_0$）；
(ii) 反向用 Paper V 定理 13（$q>d'$ 时逐点坏 ⟹ 一致坏）的逆否：若每个 $\lambda_0$ 都有 $G'$ 使
某子式非零，则不存在统一坏点，故可行。

**计算验证**（`thin_dim_criterion.py`，$\lambda_0\in\{0,1,-1,2,\tfrac12\}$ 上取 $\rho$ 的最小值）：

```
Z''     chart pt    verdict    rho at lam=0,1,-1,2,1/2      min rho >= d'=2?
e1e1    (1,1,0)     bad        [1, 2, 2, 2, 2]             False
e2e1    (1,1,0)     bad        [1, 2, 2, 2, 2]             False
e2e4    (0,-1,0)    bad        [1, 2, 2, 2, 2]             False
e3e1    (1,1,0)     bad        [1, 2, 2, 2, 2]             False
e4e1    (1,1,0)     bad        [1, 2, 2, 2, 2]             False
e4e3    (1,1,0)     bad        [1, 2, 2, 2, 2]             False
e4e4    (1,1,0)     bad        [1, 2, 2, 2, 2]             False
e1e3    (1,1,0)     feasible   [2, 3, 3, 3, 3]             True
e1e2    (1,1,0)     feasible   [2, 3, 3, 3, 3]             True
e3e2    (1,1,0)     feasible   [2, 2, 2, 2, 2]             True
```

**10 个例子全部分对**：七个坏点的 $\rho$ 在 $\lambda=0$ 掉到 $1<d'$，三个可形点的 $\rho$ 处处 $\ge d'$。

### 与上一节的关系

上一节的充分条件是 $\lambda_0=0$ 的特例：$HZ''\subseteq(T\cap U)^q$ 时
$\operatorname{span}(S,H_iZ'')=S$，故 $\rho(0)=a<d'$，掉到 $a$。一般情形下 $\rho(0)$ 可以更大
（例如 $e_1e_3^\top$ 的 $\rho(0)=2=d'$，正好不掉），于是可行。

### 边界

- 判据的**方向 (i)** 是证明的；方向 (ii) 依赖 Paper V 定理 13（其前提 $q>d'$ 在本文族里成立：$3>2$）；
- $\rho$ 只在五个有理 $\lambda$ 上取值，未做全 $\lambda$ 的符号判定（下一步）；
- 例子只覆盖 $a=1,d'=2$ 的薄层，未测 $a\ge2$。

## 判据变成有限代数检验（本轮）

$\rho(\lambda)\ge d'$ 对所有 $\lambda$ 成立，等价于矩阵

$$M(\lambda)=\begin{pmatrix}\text{span}(T\cap U)\\ \lambda H_1-H_1Z''\\ \vdots\\ \lambda H_q-H_qZ''\end{pmatrix}$$

的某个 $d'$-阶子式在 $\lambda$ 处非零——这是**有限个多项式**的条件。于是判据可写成：

> **判据（有限形式，[精确验证]）.** 记 $g_\rho=\gcd_{\mathbb C[\lambda]}\{\,M(\lambda)\text{ 的全部 } d'\text{-阶子式}\,\}$。则
> $$U\ \text{可行}\iff \deg g_\rho=0 .$$

也就是说：薄层里的可行性检验**与 Paper V 自己的判据同型**——只是把"铅笔的子式"换成"$T\cap U$ 与铅笔拼起来的矩阵的子式"。
这把它完全纳入了已有的 gcd 技术，不再需要扫描纤维。

**与纤维级判定的一致性**（`thin_rho_criterion.py`，十个代表例）：

```
Z''     verdict    deg gcd of rho-minors   rho-criterion   agree?
e1e1    bad        1                        bad             True
e2e1    bad        1                        bad             True
e2e4    bad        1                        bad             True
e3e1    bad        1                        bad             True
e4e1    bad        1                        bad             True
e4e3    bad        1                        bad             True
e4e4    bad        1                        bad             True
e1e3    feasible   0                        feasible        True
e1e2    feasible   0                        feasible        True
e3e2    feasible   0                        feasible        True
```

7 个坏例子 $\deg g_\rho=1$（恰好一个公共根，与"一致坏"相符），3 个可行例子 $\deg g_\rho=0$。

### 边界

- 有限判据与纤维级判据在**这十个例子**上一致；一般等价性只证了方向 (i)（$\deg g_\rho>0\Rightarrow$ 坏），
  反方向用的是 Paper V 定理 13 的逆否，前提 $q>d'$ 在本族成立；
- 仍未做 $a\ge2$ 的检验，也没有把 $\deg g_\rho$ 与 $H,Z'',U$ 的关系写成闭式。

## 非最小薄层（$a=2$）上的检验（本轮）

上一节的判据只在 $a=1,d'=2$ 上验过。这里换到更大的薄层：

$$k=5,\ t=3,\ d'=3,\ q=4,\quad T=\operatorname{span}\{e_1,e_2,e_3\},\quad U_0=\operatorname{span}\{e_1,e_2\}\ (s=2),$$
$$U=\operatorname{span}\{e_1,e_2,\ w\},\quad w=e_3+e_1+e_2+e_4 ,$$

于是 $a=\dim(U\cap T)=2$，而 $d'+t-k=1<s=2$：仍是薄层，但 $a\ge2$，纤维维数 $q\,a=8$。
$H$ 取 $(e_1;e_2;w;e_1+e_2+w)$（$q=4$、秩 $3=d'$、$\operatorname{row}H=U$）。脚本 `thin_a2_test.py`：

```
Z''        纤维级判定     rho-判据     一致?
e1 e1^T    bad          bad          True
e1 e2^T    bad          bad          True
e1 e4^T    feasible     feasible     True
e2 e1^T    bad          bad          True
e1 e5^T    incompatible feasible     —— (前提不成立)
e4 e5^T    incompatible feasible     —— (前提不成立)
```

**在所有相容的点上，两个判定完全一致（4/4）**；另两行之所以"不一致"，是因为那两个 $Z''$ 使 $U$ 根本不相容
（$UZ''\not\subseteq U+T$，纤维为空），而 $\rho$-判据**本身不检验相容性**——它必须在相容的前提下使用。

于是判据的正确表述应加上前提：

> 设 $U$ 相容（$UZ''\subseteq U+T$）。则 $U$ 可行 $\iff \deg g_\rho=0$，其中 $g_\rho$ 是
> $[\,T\cap U;\ \lambda H-HZ''\,]$ 的全部 $d'$-阶子式的 gcd。

### 边界

- $a=2$ 只测了一个图卡点、六个 $Z''$；不是全图卡；
- $\rho$-判据不检测相容性，必须与 $UZ''\subseteq U+T$ 配对使用（本轮已明确写入）。
