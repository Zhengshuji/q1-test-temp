# 779 G1 被推翻：$t=2$、$a=1$ 的可行实例（含可实现 $(A,C,L)$）

> 2026-11-28。777 提出猜想 G1（$t\ge2$ 且 $a<t$ ⇒ 无相容 $U$ 或全不可行）。本文给出**反例**：$k=3$、$t=2$、$d'=2$、$a=1$、$q=3$，压缩判据给出 $\deg g=0$，并且**在原始矩阵上**验证 $(5a)$、$(5b)$。
> 状态：**[精确验证]**（符号 gcd + 可实现 $(A,C,L)$ 上的秩与 gcd 断言）+ **[已证-纸面]**（结构解释：$P=(\lambda X-B)V$，$q=d'$ 必败是 586）。

## 数据（压缩域）

$$k=3,\quad q=3,\quad d'=2,\quad T=\operatorname{span}\{e_1,e_2\},\quad U=\operatorname{span}\{e_1,e_3\}\ (a=1<t),$$

$$H=\begin{bmatrix}1&0&0\\0&0&1\\1&0&1\end{bmatrix},\qquad
Z''=\begin{bmatrix}1&2&1\\1&2&2\\-1&-1&2\end{bmatrix}.$$

$U+T=\mathbb C^3$，故相容**自动**。纤维：$x\in T$ 且 $x+H_iZ''\in U$，即 $x_i=(p_i,\,-(H_iZ'')_2,\,0)$，每个 $F_i$ 是 $1$ 维仿射空间。

铅笔 $P(\lambda)=\lambda H-HZ''-G'(p)$，全部 $2\times2$ 子式（3 个非零）：

```
λ² − λp0 − 3λ + 2p0 − p1 + 3
λ² − λp0 − 3λ + 3p0 − p2 + 3
−λ² − λp1 + λp2 + 3λ + 3p1 − 2p2 − 3
```

$\gcd=1$ ⟹ 内层判据（773）给**可行**。

## 可实现性（原始矩阵）

$n=7$、$k=3$、$p=2$：$N=[I_3;0]$，$W_{\mathrm{bot}}=\begin{bmatrix}1&0&0\\0&1&0\\0&0&0\\0&0&0\end{bmatrix}$（行空间 $=T$），$C=[0\mid C_2]$，$C_2=\begin{bmatrix}0&0&1&0\\0&0&0&1\end{bmatrix}$（$C_2W_{\mathrm{bot}}=0$），自由块由小整数搜索得到（要求 $\operatorname{rank}[C;CA]=n-k$ 且 $\ker[C;CA]=\operatorname{im}N$）。

取纤维点 $p=(0,1,-1)$，$L=[H\mid M]$、$MW_{\mathrm{bot}}=G'$：

```
(5a): rank 6 = 6   True
(5b): 最大子式尺寸 6，7 个非零，gcd = 4（非零常数）
PASS: t=2, a=1 FEASIBLE on the original matrices  =>  G1 is refuted
```

证书：[certificates/g1_refutation.py](../certificates/g1_refutation.py)。

## 为什么前面两次尝试会失败（结构解释）

由 $H=XV$（$X$ 列满秩 $q\times d'$、$V$ 行满秩）与 $K:=HZ''+G'=BV$（$\operatorname{row}K\subseteq U$）：

$$P(\lambda)=\lambda H-HZ''-G'=(\lambda X-B)V .$$

$V$ 行满秩 ⟹ $\operatorname{rank}P(\lambda)=\operatorname{rank}(\lambda X-B)$，且由 Cauchy–Binet，$P$ 的 $d'$-子式生成的理想与 $\lambda X-B$ 的相同。所以

$$\textbf{内层判据}=\ \text{“}q\times d'\ \text{的矩形铅笔 }\lambda X-B\ \text{在有限 }\lambda\ \text{处恒满列秩”}.$$

- **$q=d'$ 时必败**：$\det(\lambda X-B)$ 是 $d'$ 次多项式、首项系数 $\det X\ne0$，故必有根——这正是 586，也解释了 777 的尝试 2（$q=d'=3$ 时子式成比例、恒不可行）。
- **$q>d'$ 才可能**：本实例 $q=3>d'=2$ 成立。

## 对前面结论的影响（更正）

| 条目 | 之前 | 现在 |
|---|---|---|
| G1（777） | 猜想 | **推翻**（本文实例） |
| 774 的"连续外层只在 $Z$ 保 $T$ 时出现" | 推论 | **撤回**：本实例的 $Z''$ 一般，$T$ 不变性不成立，而 $U+T=\mathbb C^k$ 使相容自动、外层正维 |
| 774 定理 A（$t=1$ ⟹ 有限） | 无条件 | **仍成立**（$t=1$ 的论证不依赖 G1） |
| 外层的正确形状 | Grassmann 搜索 | **矩形铅笔 $\lambda X-B$ 的无有限特征值 + $B$ 的仿射约束** |

## 新的问题（外层重写）

$$\mathrm{DEC}\iff\exists U,\ B:\quad B\ \text{由纤维实现},\quad \operatorname{rank}(\lambda X-B)=d'\ \ \forall\lambda\in\mathbb C .$$

$B$ 的范围：$K_i\in U\cap(H_iZ''+T)$，$B=KV^+$。所以外层的自由度全在 $U$（即 $X,V$）与 $B$ 的仿射约束里。

下一步的两个具体问题：

1. **$q>d'$ 时的结构**：$\lambda X-B$ 无有限特征值 $\iff$ 它的 Kronecker 形没有右奇异块、没有有限正则块（Paper I 的 Remark 3 同款）。能否把"$B$ 由纤维实现"翻译成对 Kronecker 形的约束？
2. **$t=1$ 与 $t\ge2$ 的差别**：$t=1$ 时可行 $\Rightarrow T\subseteq U$（不变子空间，有限）；$t\ge2$ 时 $U+T=\mathbb C^k$ 的情形给出**正维**外层。后者的好 $U$ 集是否开稠密？若是，外层可随机化判定（RP）。

## 相关文件

- [777](777_t_ge_2_continuous_layer.md)（G1 原陈述）、[774](774_outer_t_stratification.md)、[773](773_generic_gcd_dichotomy.md)、[586](586_q3omega3_nogo.md)（$q=\omega$ 不可行）

## 状态

- 反例：**[精确验证]**（压缩 3 个子式 gcd=1；可实现 $(A,C,L)$ 上 $(5a)$ 秩相等、$(5b)$ 的 7 个最大子式 gcd=4）；
- $P=(\lambda X-B)V$ 与"$q=d'$ 必败"：**[已证-纸面]**（含 586 的再解释）；
- G1：**推翻**；
- 774 的"保 $T$"推论：**撤回**；
- 未做：$q>d'$ 的 Kronecker 约束；$t\ge2$ 好 $U$ 集是否开稠密。
