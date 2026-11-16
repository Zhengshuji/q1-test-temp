# 358 CLP 在 $m=2$ 的反例：降秩层是**奇异三次超曲面**，可行集不在任何线性空间里

> 承接 357（$m=1$ 时 CLP 成立）与 356（98 号把 CLP 定为下一步）。
> 本文件给出**反例**：一个合法的 $\omega=2$ 层，两个可行点满足 $\det H=0$，但它们的中点 $\det H\ne0$。
> 于是**没有任何线性空间**能同时容纳这两点并落在该层里。
> 证书：[c358](../../../tools/verification/c358_nonlinear_stratum_witness.py)（精确算术）。

## 目标

判定 CLP（候选线性原理）在 $m\ge2$ 时是否成立。

## 设想与理由

357 已把 CLP 化归为：**$P_\omega=\{R:\operatorname{rank}H=\omega,(5a)\}$ 的分量是否线性**。

$P_\omega$ 由**子式**定义，所以自然要问：$\operatorname{rank}H=\omega$ 这个条件在
$\omega<\min(k,r_0+m)$ 时是**降秩**条件——它是行列式簇，**不是**线性的。
$\omega=\min(k,r_0+m)$（最高层）与 $\omega=\operatorname{rank}H_0$（最低层）是例外：
前者是开条件（闭包是整空间），后者迫使自由行落进 $\operatorname{row}H_0$（线性）。

所以第一个可能的反例在**中间层**。取最小的中间层：$k=3$、$r_0=1$、$m=2$，则
$$\operatorname{rank}H\in\{\,1,2,3\,\},\qquad \omega=2\ \text{是中间层},$$
而 $H$ 是 $3\times3$，条件 $\operatorname{rank}H=2$ 就是 $\det H=0$——一个**不可约三次超曲面**。

## 做法

实例用 79 号的 $3k$ 通用提升（$k=3$、$n=9$、$p=3$），于是每行的自由对 $(h,g)\in\mathbb C^3\times\mathbb C^3$ **任意**；
固定行只取一行：$H_0=[e_1]$、$H_{A,0}=[e_1]$（协调条件成立）。

**精确搜索**（[c358](../../../tools/verification/c358_nonlinear_stratum_witness.py)）：$h_1,g_1,h_2,g_2$ 的条目取 $\{-1,0,1\}$，筛出
$(5a)+(5b)$ 成立、$\operatorname{rank}H=2$ 的点（得 300 个），再找**中点满秩**的一对。找到：

$$H_p=\begin{pmatrix}1&0&0\\-1&-1&-1\\-1&-1&-1\end{pmatrix},\qquad
H_q=\begin{pmatrix}1&0&0\\-1&-1&0\\-1&0&0\end{pmatrix},$$

两者都 $\det=0$（$\omega=2$）、都满足 $(5a)$、$(5b)$（$\gcd$ 精确算出为 1），
但中点
$$H_m=\frac{H_p+H_q}{2}\ \text{满足}\ \det H_m=\tfrac14\ne0\quad(\operatorname{rank}H_m=3).$$

两个点的**压缩行空间也不相同**：$\operatorname{row}H_p=\operatorname{span}\{e_1,(1,1,1)\}$、
$\operatorname{row}H_q=\operatorname{span}\{e_1,(1,1,0)\}$。

## 进展

1. **反例已构造并验证**：两个可行点，中点不在该层里。
2. 由此：**任何同时包含这两点的线性空间都含中点，而中点的 $\det\ne0$**，
   所以不存在"包含该可行集的线性空间"——**CLP 的"闭包 = 线性空间"形式为假**。
3. 几何机制被指认：**中间秩层是行列式（奇异）簇**。$\omega=\min(k,r_0+m)$ 与 $\omega=\operatorname{rank}H_0$
   这两层是线性的，中间的层不是。

## 最终结论

1. **CLP 的朴素形式（可行集的闭包是线性空间）在 $m=2$、$\omega=2$ 时为假**，有精确证书。
2. **CLP 的分量级形式仍待定**：需要一个技术前提——$C:=\{\operatorname{rank}H=\omega\}\cap(5a)$ 是否不可约。
   $\{\det H=0\}$ 本身不可约（$\det$ 是不可约多项式），但再交上 $(5a)$ 是否仍不可约未证。
   若 $C$ 不可约且可行集在 $C$ 中稠密，则**分量级也假**。
3. **这正是 98 号说的"同样有价值"的分支**：反例指出了乘法的几何藏身处——
   **降秩（行列式）层的奇异几何**，而不是线性开集。

## 放弃原因

- 没有判定 $C$ 的不可约性，因此结论停在"朴素形式为假"；
- 没有在小实例上系统统计"哪些 $(\omega,k,r_0,m)$ 组合会出现非线性"；
- 没有利用这个反例去构造乘法门（那需要把 $\det H=0$ 的几何与编码变量对上）。

## 残留价值

- **一个精确证书的反例**，把 98 号的候选原理从"可能为真"改为"朴素形式为假"；
- 把 CLP 的失效位置精确定位到**中间秩层**（降秩条件 = 行列式簇）；
- 给出下一步的明确技术问题：$\{\operatorname{rank}H=\omega\}\cap(5a)$ 的不可约性。

## 相关文件

- [357](357_clp_single_row.md)（$m=1$ 的 CLP：成立）
- [356](356_expert98_audit.md)（98 号把 CLP 定为下一步）
- [355](355_maximality_lemma.md)（极大性引理）
- [c358](../../../tools/verification/c358_nonlinear_stratum_witness.py)

## 状态

- 反例（朴素形式）：**[精确验证]**（c358，严格算术，含 det 与 gcd 的断言）。
- 分量级结论：**[未定]**（依赖 $C$ 的不可约性）。
- 中间层非线性的**一般**判据：**[未做]**。
