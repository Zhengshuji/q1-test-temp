# 783 列掉落判据：$k-d'+1$ 列同时被 $HZ''$ 吃掉 ⟹ 不可行

> 2026-11-28。782 的反例机制是"某几列在同一个 $\lambda_0$ 处整列消失"。本文把它写成一条**已证的必要条件**（列掉落判据），并在 $(k,q,d')=(3,3,2)$、$t=2$ 上与"整族坏"做了 50 例对照。
> 状态：**[已证-纸面]**（判据）+ **[精确验证]**（50 例对照，45/45 与 5/5 一致）。

## 判据

设 $T\subseteq\mathbb C^k$（行空间），$U=\operatorname{row}H$（$\dim U=d'$），$Z''$ 给定，$K:=HZ''+G'$（$\operatorname{row}K\subseteq U$，$G'\in\mathcal F_U$）。记 $\operatorname{supp}(T)=\{j:\ T\not\subseteq\{x_j=0\}\}$——**在 $j\notin\operatorname{supp}(T)$ 的列上，$G'_{:,j}=0$，故 $K_{:,j}=(HZ'')_{:,j}$ 与纤维点无关**。

$$\boxed{\text{若存在 }\lambda_0\in\mathbb C\text{ 与集合 }J\subseteq\{1,\dots,k\}\setminus\operatorname{supp}(T),\ |J|>k-d',\ \text{使 }(HZ'')_{:,j}=\lambda_0H_{:,j}\ (\forall j\in J),}$$

$$\text{则 }U\ \textbf{不可行}.$$

### 证明

对 $j\in J$：$G'_{:,j}=0$，故

$$P(\lambda_0)_{:,j}=\lambda_0H_{:,j}-(HZ'')_{:,j}=0 .$$

于是 $P(\lambda_0)$ 至多有 $k-|J|$ 个非零列，$\operatorname{rank}P(\lambda_0)\le k-|J|<k-(k-d')=d'$，与 $(5b)$ 要求的 $\operatorname{rank}P(\lambda_0)=d'$ 矛盾。$\square$

判据可多项式检查：对每对 $(j,\lambda_0)$（$\lambda_0$ 由任何一列的比例给出）数一数有多少列同比例地"被吃掉"。

## 两个实例

- **782**：$k=3,d'=2,t=2$、$\operatorname{supp}(T)=\{1,2\}$。列 3 上 $(HZ'')_{:,3}=(0,-3,0)^{\mathsf T}=-3\,H_{:,3}$，但 $|J|=1\not>k-d'=1$——**单列不够**。真正的 $J$ 是 $\{2,3\}$：列 2 也满足（$G'_{:,2}$ 恰好与 $HZ''$ 的列 2 抵消），$\lambda_0=-3$，$|J|=2>1$ ✓。这与 782 直接算出的 $\gcd=\lambda+3$ 一致。
- **779**（可行）：$HZ''_{:,3}=(1,2,3)^{\mathsf T}$ 与 $H_{:,3}=(0,1,1)^{\mathsf T}$ 不成比例 ⟹ 无列掉落 ⟹ 判据不触发，与可行一致。

## 50 例对照（$(k,q,d')=(3,3,2)$、$t=2$、$a=1$）

随机 $Z''$ 与 5 个图卡点 $(a,b)$，各自算 (i) 纤维上的 $\deg_\lambda g$（$\ge1$ 即整族坏），(ii) 列掉落判据（同一 $\lambda_0$、$|J|>k-d'$）：

```
(整族坏?, 列掉落?) 计数：
  (False, False): 45
  (True,  True):   3
  (True,  False):  2
```

**所以列掉落是充分条件，不是必要条件**——有 2 个整族坏的实例没有列掉落。原先的等价猜想（CD）**否掉**。

## 反例：列掉落之外的机制

$k=q=3$、$d'=2$、$T=\operatorname{span}\{e_1,e_2\}$、

$$Z''=\begin{bmatrix}0&0&1\\1&-2&1\\2&2&1\end{bmatrix},\qquad U=\{y:y_3=y_1+y_2\}\ (a=1),$$

$$\gcd=\lambda-2,\qquad
P(\lambda)=\begin{bmatrix}\lambda-p_0-2&p_0&\lambda-2\\ -p_1-3&\lambda+p_1+1&\lambda-2\\ -p_2&p_2&0\end{bmatrix}.$$

没有一列是"被 $H$ 的列吃掉"的（每列最多一个 $\lambda_0$ 比例关系，$|J|=1\not>1$）。但在 $\lambda_0=2$：

$$P(2)=\begin{bmatrix}-p_0&p_0&0\\-p_1-3&p_1+3&0\\-p_2&p_2&0\end{bmatrix},\qquad \text{列}_1+\text{列}_2=0,\ \text{列}_3=0\ \Longrightarrow\ \operatorname{rank}\le1<2 .$$

**机制是列之间的线性依赖**（$\text{列}_1+\text{列}_2=0$），不是单列消失。列掉落只是"依赖向量是坐标向量"的特例。

## 正确的框架（经 ChatGPT 修正）

**不能**把整族坏写成"存在**统一的** $\lambda_0$ 使整族在该点秩亏"——秩亏点可以随纤维参数移动。ChatGPT 明确提了这条，我核对后同意：它只有在"$h$ 的根不随 $t$ 变"时才成立。

正确的一般判据仍是 **773**：

$$\text{纤维整族坏}\iff \deg_\lambda g\ge1,\qquad g=\gcd_{\mathbb C(t)[\lambda]}(\text{全部 }d'\text{-子式}),$$

其证明用"本原代表 + 首项系数为常数 ⟹ 特化不降次"，允许公共因子 $h(t,\lambda)$ 的根随 $t$ 移动，但**次数**不变。

所以 783 的两种机制（列掉落、列依赖）都是**统一 $\lambda_0$** 型的**特例**：它们的公共因子是 $\lambda-\lambda_0$ 的常数倍（不随 $t$ 变）。一般的坏族还可能有"移动的根"，那时 $h$ 依赖 $t$。

**因此下一步不是猜"Grassmann 上的二次条件"，而是**：

1. 先判定"坏族的公共因子是否与 $t$ 无关"（即 $h\in\mathbb C[\lambda]$）；
2. 若无关，则可用统一 $\lambda_0$ 的线性代数（列依赖）刻画——这一支可完全分类；
3. 若有关，则进入"移动根"的机制，需要用 773 的符号 gcd 处理，不能化成固定 $\lambda_0$ 的条件。

## 与 773、779 的关系

- 773 给的是"给定 $U$ 的精确判据"（$\deg g=0$）；783 给的是**充分不必要**的结构条件（列掉落 ⟹ 不可行），但它可多项式检查，且不吃符号 gcd。
- 779 的 $q>d'$ 必要性仍是独立的：$q=d'$ 时 $\lambda X-B$ 是方阵，$\det$ 必根——那是"整族坏"的另一种机制（不表现为列掉落，因为 $k$ 列都参与）。

## 待办

1. 分类"固定 $\lambda_0$、对所有纤维点都成立的列依赖关系"：这是关于 $[H_{:,j}\mid (HZ'')_{:,j}\mid \text{纤维方向}]$ 的线性代数问题。
2. 把该条件翻译成 $\mathrm{Gr}$ 上的条件（$H$ 的列满足某个 $2\times2$ 子式为零 ⟹ 二次条件），从而外层变成"$\exists U$ 避开一族二次条件"。
3. 若 1 完成，外层就分成"避开结构条件"（代数，可枚举机制）+ "泛点判据"（773 的 gcd）两块。

## 相关文件

- [782](782_g2_refuted_observer_level.md)、[779](779_g1_refuted.md)、[773](773_generic_gcd_dichotomy.md)、[781](781_chatgpt_audit_g2.md)

## 状态

- 判据（列掉落 ⟹ 不可行）：**[已证-纸面]**（三行）；
- 两实例核对：**[精确验证]**；
- 50 例对照：**[精确验证]**（3 drop / 2 no-drop，CD 否掉）；
- 反例（列依赖型）：**[精确验证]**；
- 未做：列依赖关系的完全分类；$\mathrm{Gr}$ 上的翻译。
