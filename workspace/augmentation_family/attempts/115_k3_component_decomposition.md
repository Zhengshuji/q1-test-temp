# $k=3$ 的分量分解：秩层就是不可约分量

> 2026-11-08。补专家 52 号 §7 的"per irreducible component"要求：对 $k=3$、$e=0$ 的情形，
> 证明 112 的秩层表**就是**不可约分量表——秩条件都是 $\sigma$ 的线性条件，层是射影子空间或其开集，
> 因而不可约。状态：**M2（纸面）**；对五个实例逐条核对。

## 目标

对 $k=3$、$q=3$、$\omega=2$、$e=\dim E=0$，证明：112 表中每个秩层
$(\operatorname{rank}Q,\operatorname{rank}[P;Q],\dim X_S,t=0)$ 是一个不可约分量（或分量之并，需按子空间拆开）。

## 设想与理由

* $B^\top:\mathbb C^3\to\mathbb C^2$ 的核是 $\operatorname{span}\{\sigma\}$（因为 $S=\ker\sigma$）。
* 于是
  $$\operatorname{rank}Q=\operatorname{rank}(B^\top Z_2)=\operatorname{rank}Z_2-\dim(\operatorname{im}Z_2\cap\operatorname{span}\{\sigma\}).$$
  右边只依赖 $\sigma$ 是否落在固定子空间 $\operatorname{im}Z_2$ 里——这是**线性**条件。
* 同理 $\operatorname{rank}[P;Q]$ 只依赖 $\operatorname{im}Z_1\cap\operatorname{span}\{\sigma\}$、
  $\operatorname{im}Z_2\cap\operatorname{span}\{\sigma\}$ 的维数；这些"$\sigma$ 落在某子空间"的条件也是线性的。
* 线性条件在 $\mathbb P^2$ 上切出射影子空间；子空间不可约，其非空开集也不可约。故每个秩层（若在一个子空间上）
  是不可约的；若同一秩元组出现在多个不相交子空间上，则该行是并，需要拆开。

## 做法

**命题**：设 $k=3$、$e=0$。对每个秩元组 $(\operatorname{rank}Q,\operatorname{rank}[P;Q])$，其 locus 是
$$\{\sigma\in\mathbb P^2:\ \dim(\operatorname{im}Z_i\cap\operatorname{span}\sigma)=s_i\ (i=1,2)\}$$
的有限布尔组合，其中每个 $s_i$ 条件都是"$\sigma$ 属于/不属于某个固定子空间"。故 locus 是若干射影子空间
之差；每个非空连通片是射影子空间的开集，不可约。

*证明*：$\operatorname{rank}Q$ 的公式如上；$\operatorname{rank}[P;Q]$ 由 $S\times S\to\mathbb C^d$ 的核维数决定，
而核只依赖 $S$ 与 $\operatorname{im}Z_1,\operatorname{im}Z_2$ 的交；这些交的维数只依赖 $\sigma$ 落在哪些固定子空间里。
固定交维数的 locus 是"$\sigma$ 在子空间 $U$ 中且不在更小子空间 $U'$ 中"的有限交，即射影子空间之差。
射影子空间不可约，其非空开集不可约。$\square$

**对五个实例的核对**：

| 实例 | $d$ | $\operatorname{im}Z_2$ 与底空间 | 分量 |
|---|---|---|---|
| 179/589/794 | 1 | $\operatorname{im}Z_2=\langle e_1\rangle$；底 $\mathbb P^1$ 含点 $(1,0,0)$ | 开集 $\mathbb P^1\setminus\{pt\}$（$\operatorname{rank}Q=1$，全坏）+ 点（$\operatorname{rank}Q=0$，好） |
| 138 | 2 | $\operatorname{im}Z_2=\langle e_2,e_3\rangle$ = 底空间 | $\operatorname{rank}Q=1$ 全底；按 $\operatorname{rank}[P;Q]$ 分成开集与点 |
| 261 | 2 | $\operatorname{im}Z_2=\langle e_1,e_2\rangle$；底 $\mathbb P^2$ | 线 $\mathbb P(\operatorname{im}Z_2)$（$\operatorname{rank}Q=1$，再分 $(1,1)/(1,2)$）+ 开集（$\operatorname{rank}Q=2$） |

这些与 112 的表一致；每个秩元组在一个子空间或其开集上，故 112 的行就是分量。

## 进展

* 命题与证明已写；五个实例逐条核对。
* 由此 112 的表可以改称"分量表"（在 $k=3,e=0$ 的范围内）。
* $d=1$ 开层的 generic gcd $=\lambda t$（104）就是该分量的判定证书；例外点 gcd $=1$。
* $d=2$ 的分量全坏（110 的命题；261 采样）。

## 最终结论

* 对 $k=3,e=0$，**秩层 = 不可约分量**；112 的表满足专家 §7 的"per irreducible component"要求。
* 分量上的好坏由 generic gcd 判定：$d=1$ 开层 $\lambda t$、例外点 $1$；$d=2$ 全坏。
* 这把 112 从"秩层表"升级为"分量表"，补上了专家 §7 的第 4–7 项。

## 放弃原因

* 只处理 $e=0$；$e>0$ 时 $t=\dim(E\cap X_S)$ 的 locus 需要单独的线性性检查（可能仍是线性的，但未证）。
* 只处理 $k=3$；$k>3$ 时秩条件不再是射影空间的线性条件，需要一般的 determinantal variety 理论。
* "同一秩元组在多个子空间上"的拆分没有写成算法；五个实例里未出现。

## 残留价值

* 一条干净的"秩层 = 分量"命题，适用于 $k=3,e=0$。
* 112 的表由此成为分量表，可直接用于修正版投影定理（113）的实例化。
* 给出了 $e>0$ 与 $k>3$ 的明确边界。

## 相关文件

* [attempts/112](112_incidence_table.md)（秩层表）
* [attempts/113](113_projective_theorem_corrected.md)（修正版投影定理）
* [attempts/104](104_p2_constrained_locus.md)（$d=1$ 的符号 gcd）
* [attempts/110](110_d2_all_bad_example.md)（$d=2$ 全坏）

## 状态

* 命题：**[已证-纸面，M2]**（$k=3,e=0$）。
* 实例核对：**[精确验证 5 实例]**。
* 未做：$e>0$、$k>3$、多子空间拆分的算法。
