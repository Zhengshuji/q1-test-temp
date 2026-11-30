# 选列判据充分性的独立复核

> 2026-11-30。对象是 [PINNED_FIXED_SPLITTING](PINNED_FIXED_SPLITTING.md) 的
> "逐点 Hall + 最大紧集合 $B$ 的全频率检验"判据，以及 [PINNED_MAIN_THEOREM](PINNED_MAIN_THEOREM.md) §4 的同一判据。
> 本文给出与原文"全频率充分性的代数复核"（$\mathbb Q(\mathbf u)$ 上的超越次数论证）**独立**的第二条证明：
> 关联集的维数记账。两者结论一致，互为校验。
>
> 本文不覆盖：几何构造（列 $\to$ 子丛 $\to$ 上同调消失）、判定算法、位复杂度。

## 1. 抽象模型与假设

设 $X=\mathbb P^1$，$E\to X$ 是向量丛（或只需一族向量空间 $E_x$），$V_1,\dots,V_k$ 是有限维
$\mathbb Q$-向量空间，求值映射 $\mathrm{ev}_x:V_j\to E_x$。记

$$
E_j(x)=\mathrm{ev}_x(V_j),\qquad r_x(J)=\dim\sum_{j\in J}E_j(x),\qquad
g(J)=\max_{x\in X}r_x(J).
$$

$r_x(J)$ 上半连续，故 $r_x(J)\le g(J)$。

**假设**

- **(H1) 逐点 Hall**：$\forall x,\forall J:\ r_x(J)\ge|J|$。
- **(H2) $B$-列存在**：令 $B=\bigcup\{J:g(J)=|J|\}$。存在 $b_j\in V_j$（$j\in B$），使
  $(\mathrm{ev}_x(b_j))_{j\in B}$ 在每个 $x$ 无关。

**注**：$B$ 是紧集合之并。由 $g$ 的次模性，两个紧集合之并仍紧，故 $B$ 本身紧：$g(B)=|B|$。

## 2. 必要性

**2.1** 全局选择 $s_j$ 在每个 $x$ 给出 $|J|$ 个无关向量，故 $r_x(J)\ge|J|$。

**2.2** 两组一般独立的 $B$-列的行列式是同一线丛
$\det(F_B)\otimes\mathcal O(-\sum_{j\in B}e_j)$ 的截面；若其中一组处处非零，其比值是 $X$ 上无极点的
有理函数，从而是常数，故另一组也处处非零。（这把判据第二项的"任意"从"存在"推出。）

## 3. 充分性（独立证明）

固定 (H2) 的 $b_j$，$W_x=\sum_{j\in B}E_j(x)$，$\dim W_x=|B|$，$Q_x=E_x/W_x$，$\pi_x:E_x\to Q_x$。

**3.1 商空间里的逐点 Hall.** 对 $J\subseteq B^c$，

$$
\dim\sum_{j\in J}\pi_x(E_j(x))=r_x(B\cup J)-r_x(B)\ge(|B|+|J|)-|B|=|J|,
$$

其中 $r_x(B)=|B|$ 由 $r_x(B)\le g(B)=|B|$ 与 (H1) 夹逼。由 Rado 独立代表定理，每个固定的 $x$
都有商空间里的独立选择。

**3.2 一般频率的坏集是真闭集.** 参数空间 $\mathcal P=\prod_{j\in B^c}\mathbb P(V_j)$，$N=\dim\mathcal P$。
对非空 $J\subseteq B^c$、支撑 $J'\subseteq J$、射影系数 $c\in\mathbb P^{|J'|-1}$、频率 $x$，坏条件是
$\sum_{j\in J'}c_j\,\mathrm{ev}_x(s_j)\in W_x$。该线性映射的像为 $(E_{J'}(x)+W_x)/W_x$
（$c_j\ne0$ 不改变张成），维数 $=r_x(B\cup J')-|B|$。由于 $J'\subseteq B^c$ 非空，
$B\cup J'$ 严格包含极大紧集 $B$，故不紧：$g(B\cup J')\ge|B\cup J'|+1=|B|+|J'|+1$。
一般频率 $x$ 上 $r_x(B\cup J')=g(B\cup J')$，故像维数 $\ge|J'|+1$。于是坏集维数至多

$$
N-(|J'|+1)+(|J'|-1)+1=N-1 .
$$

有限个 $(J,J',c)$ 取并仍为真闭集（余维 $\ge1$）。

> **记账要点**：必须按**支撑** $J'$ 分别计数；只对"支撑恰为 $J$"计数会漏掉 $J$ 的真子集相关的可能。
> 原文的关联维数段与此一致（用到的正是余维 $\ge1$），此处把每一步写出。

**3.3 例外频率有限.** 每个 $r_x(J)$ 由有限个子式的最大秩给出；非零子式只有有限个根。故使某个
$r_x(J)<g(J)$ 的 $x$ 只有有限多个 $x_1,\dots,x_m$。

**3.4 每个例外频率的坏集是真闭集.** 固定 $x_i$。由 3.1 存在商空间里的独立代表，即"在 $x_i$ 好"的
选列集合非空；它是开集（某子式非零），其补为真闭集。

**3.5 收尾.** 3.2 与 3.4 是有限个真闭集之并，仍真闭；其补为非空 Zariski 开集。坏集由 $\mathbb Q$
系数多项式定义，故该开集含 $\mathbb Q$-点（非零 $\mathbb Q$ 多项式沿有理直线取非零值）。
取该点即得处处无关的完整选列。$\square$

## 4. 与原文"代数复核"的对照

| 项 | 原文（$\mathbb Q(\mathbf u)$ 超越次数） | 本文（关联集维数） |
|---|---|---|
| 一般频率 | 相关式给出秩 $\ge|J|+1$ 的线性系统，自由坐标 $\le N-|J|-1$，与 $N$ 个变量的代数独立性矛盾 | 像维数 $\ge|J'|+1$，坏集维数 $\le N-1$ |
| 异常频率 | 逐点独立代表 + 固定 $B$ 列张成同一空间，再取补 | 同左，写成开集非空 |
| 有理点 | Bézout 清分母后取非零有理参数 | 非空 Zariski 开集含 $\mathbb Q$-点 |
| 结论 | 泛型矩阵的最大子式 gcd 为常数 | 坏集真闭，选列存在 |

两条证明的假设相同（(H1)(H2)），结论相同；差异只在"一般频率"的记账方式。两者都不覆盖 §5 的缺口。

## 5. 覆盖范围与剩余缺口

1. **几何构造**：由处处独立的列得到子丛 $\mathcal K\subseteq E$，并验证
   $H^1(\mathcal K)=H^1(\mathcal K(-1))=0$ 从而两次截面映射满射；
2. **判定算法**：$B$ 的构造（复制标签 + 拟阵交）、逐点 Hall 的有限检验（gcd 分支）；
3. **位复杂度**与有理见证的确定性提取；
4. 抽象模型 $(V_j,\mathrm{ev}_x)$ 与原始铅笔/标准块坐标的对应（见
   [PINNED_ORIGINAL_DEC](PINNED_ORIGINAL_DEC.md)）。

(1) 是标准的向量丛论证；(2)(3) 是算法与位模型问题；(4) 已有纸面接口。

## 6. 相关文件

- [PINNED_FIXED_SPLITTING.md](PINNED_FIXED_SPLITTING.md)（判据与代数复核）
- [PINNED_MAIN_THEOREM.md](PINNED_MAIN_THEOREM.md) §4
- [PINNED_DEC_AUDIT.md](PINNED_DEC_AUDIT.md)
- [PINNED_FORMAL.md](PINNED_FORMAL.md)（两个线性接口的 Lean 状态）
