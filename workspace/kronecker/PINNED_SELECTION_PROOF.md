# 选列判据充分性的独立复核

> 2026-11-30。对象是 [PINNED_FIXED_SPLITTING](PINNED_FIXED_SPLITTING.md) 的
> "逐点 Hall + 最大紧集合 $B$ 的全频率检验"判据，以及 [PINNED_MAIN_THEOREM](PINNED_MAIN_THEOREM.md) §4 的同一判据。
> 本文给出与原文"全频率充分性的代数复核"（$\mathbb Q(\mathbf u)$ 上的超越次数论证）**独立**的第二条证明：
> 关联集的维数记账。两者结论一致，互为校验。参数空间用**仿射**空间、坏集取**投影闭包**，
> 与 [PINNED_FIXED_SPLITTING](PINNED_FIXED_SPLITTING.md) §充分性的写法一致。
>
> 本文不覆盖：几何构造（列 $\to$ 子丛 $\to$ 上同调消失）、判定算法、位复杂度。

## 1. 抽象模型与假设

设 $X=\mathbb P^1_{\mathbb Q}$，$E$ 是其上的有理定义向量丛，每个标签的允许空间是有理子空间
$V_j\subseteq H^0(X,E(-e_j))$。秩与逐点条件在 $X(\mathbb C)$ 上检查，对 $V_j$ 扩标量到 $\mathbb C$。在频率图表上平凡化各 $\mathcal O(e_j)$ 后作求值；换平凡化对该标签只乘非零标量。记

$$
E_j(x)=\mathrm{ev}_x(V_j),\qquad r_x(J)=\dim\sum_{j\in J}E_j(x),\qquad
g(J)=\max_{x\in X}r_x(J).
$$

秩 $r_x(J)$ 下半连续：$\{x:r_x(J)<h\}$ 由 $h$ 阶子式的消失定义。每个 $J$ 的最大秩在一个非空开集上达到。射影直线不可约，有限多个这样的开集有非空交，因此所有 $g(J)$ 同时是在一个公共频率上计算的子空间秩，具有次模性。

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

**3.2 一般频率的坏集：关联簇的投影闭包.** 参数空间取**仿射**空间
$\mathcal A=\prod_{j\in B^c}V_j$，$N=\dim\mathcal A$（不对各 $V_j$ 射影化；列的非零缩放不改变相关性，
最后在 $\mathcal A$ 中取非零点即可）。对非空支撑 $J'\subseteq B^c$ 定义关联簇

$$
\mathcal I_{J'}=\Bigl\{(s,\lambda,[\alpha]):\ \lambda\in\Omega,\ [\alpha]\in\mathbb P^{|J'|-1},\ \alpha_j\ne0\ (\forall j\in J'),\
\sum_{j\in J'}\alpha_j\,\mathrm{ev}_\lambda(s_j)\in W_\lambda\Bigr\},
$$

其中 $\Omega$ 取在有限仿射图上，使所有 $r_\lambda(B\cup J')$ 达到一般值，并固定各标签的平凡化。无穷远并入 §3.4。这里的关联集是局部闭集。若允许某个 $\alpha_j=0$，下一行的像维数公式可能失效；这样的关系已由其实际非零支撑计入。
固定 $(\lambda,[\alpha])$ 后条件是线性的，像为 $(E_{J'}(\lambda)+W_\lambda)/W_\lambda$，维数
$=r_\lambda(B\cup J')-|B|$。由于 $J'\subseteq B^c$ 非空，$B\cup J'$ 严格包含极大紧集 $B$，故不紧：
$g(B\cup J')\ge|B|+|J'|+1$；在 $\Omega$ 上 $r_\lambda(B\cup J')=g(B\cup J')$，故像维数 $\ge|J'|+1$。
于是

$$
\dim\mathcal I_{J'}\le N-(|J'|+1)+1+(|J'|-1)=N-1 .
$$

投影 $\pi_{\mathcal A}(\mathcal I_{J'})$ **不一定闭**，但其 Zariski 闭包维数 $\le N-1$
（投影不增加维数），从而是真闭集。有限个支撑 $J'$ 取并，仍为真闭集（余维 $\ge1$）。

> **记账要点**：必须按**支撑** $J'$ 分别计数（$J'$ 只有有限个），而**相关系数 $[\alpha]$ 不逐一枚举**——
> 它整体作为关联簇的一个坐标，最后统一投影取闭包。原文的关联维数段与此一致（用到的正是余维 $\ge1$）。

**3.3 例外频率有限.** 每个 $r_x(J)$ 由有限个子式的最大秩给出；非零子式只有有限个根。故使某个
$r_x(J)<g(J)$ 的 $x$ 只有有限多个 $x_1,\dots,x_m$。

**3.4 每个例外频率的坏集是真闭集.** 固定 $x_i$。由 3.1 存在商空间里的独立代表，即"在 $x_i$ 好"的
选列集合非空；它是开集（某子式非零），其补为真闭集。

**3.5 收尾.** 3.2 的投影闭包与 3.4 的闭集共有限个，取并仍真闭；其补为非空 Zariski 开集。
有理基给 $\mathcal A$ 确定有理坐标。即使闭包先在 $\mathbb C$ 上取，任意非空开集仍含一个有理坐标点：在一个非空主开集 $D(f)$ 中，逐变量使用非零一元多项式只有有限个根，归纳即得 $f$ 在某个有理元组处非零。这一步不要求异常频率为有理数。若最初只知道复数紧列存在，先用一般点独立的有理基列取代它们：在公共一般点，一组独立代表的外积按各标签基展开，至少一项非零；该项选定的有理基列由 §2.2 处处独立。
取该点即得处处无关的完整选列。$\square$

**边界检验。** 单标签 $V=\langle X,Y\rangle\subset H^0(\mathcal O(1))$ 在每个射影点都有非零值，但每个固定线性形式都有射影零点。这里标签紧，(H2) 失败。再取单标签 $V=\langle (X^2+Y^2,0),(0,X^2+Y^2)\rangle\subset H^0(\mathcal O(2)^2)$。一般秩为二，紧集为空，所有实频率都通过，但在 $[1:\pm i]$ 两个复频率秩为零，(H1) 失败。这两个例子分别检验紧列条件及异常点的底域。

## 4. 与原文"代数复核"的对照

| 项 | 原文（$\mathbb Q(\mathbf u)$ 超越次数） | 本文（关联集维数） |
|---|---|---|
| 一般频率 | 相关式给出秩 $\ge|J|+1$ 的线性系统，自由坐标 $\le N-|J|-1$，与 $N$ 个变量的代数独立性矛盾 | 关联簇 $\mathcal I_{J'}$ 维数 $\le N-1$，投影闭包真闭 |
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
