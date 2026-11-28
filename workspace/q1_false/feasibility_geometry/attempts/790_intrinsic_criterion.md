# 790 补空间/分解不变性：判据只依赖内在的可达集 $\mathcal K(H)$

> 2026-11-28。round 10 发现一个基础缺口：$T=\operatorname{row}(A_{21})$ 依赖补空间的选择，而判据是用 $(Z'',T)$ 写的。本文把它修掉：把判据改写成**内在**形式（只依赖 $H$ 与可达集），并用 8 个实例 × 4 种 $Z'$ 检验不变性。
> 状态：**[已证-纸面]**（内在刻画）+ **[精确验证]**（32 次判定一致）。

## 内在对象

给定 $A$、$C$、$N$（$K_0$ 的基）。可达集（Paper I 的 $\operatorname{row}[N|AN]$）：

$$\mathcal K(H):=\bigl\{K\in\mathbb C^{q\times k}:\ (H_i,K_i)\in\operatorname{row}[N\ |\ AN]\ \ \forall i\bigr\}.$$

**这是内在的**：它只用到 $N$ 的列空间（$K_0$）与 $A$，不依赖补空间、也不依赖任何 $Z'$ 的选取（$N$ 换基只是把 $H,K$ 同时右乘，同构）。

## 判据的内在形式

$$\boxed{U\ \text{可行}\iff\exists K\in\mathcal K(H)\cap U^q:\ \gcd\bigl(d'\text{-子式 of }\lambda H-K\bigr)=1.}$$

（$\cap U^q$ 就是 $(5a)$：$K$ 的行必须在 $U=\operatorname{row}H$ 里。）

配上 773 的结论：对任意把 $\mathcal K(H)$ 参数化的仿射坐标 $t$，这个条件 $\iff\deg_\lambda g=0$。

## 为什么它与 $Z',T$ 的选取无关

设 $H_A=L A N$ 对某个 $L$（$LN=H$）。取 $Z'$ 使 $W:=AN-NZ'$ 的 $\{lW:\ lN=0\}$ 等于 $T$。则

$$K_i=H_iZ'+l(AN-NZ')\quad(lN=H_i)\ \Longrightarrow\ K_i\in H_iZ'+T,$$

且 $T=\{lAN:\ lN=0\}$——**只依赖 $A,N$**。故 $\mathcal K(H)=HZ'+T^q$，右边随 $Z'$ 变化的部分被 $T$ 吸收；换 $Z'$ 只改参数化，不改集合。$\square$

## 检验（8 实例 × 4 种 $Z'$）

$n=4$、$k=2$、$q=2$、$p=1$，随机 $(A,C,L)$；对每个实例取 $Z'_0=(N^{\mathsf T}N)^{-1}N^{\mathsf T}AN$ 以及 $Z'_0+\begin{bmatrix}a&b\\c&d\end{bmatrix}$ 的三种扰动，各算一次 $\deg g$：

```
四种 Z' 选择给出的 (deg,deg,deg,deg)：
  (2,2,2,2): 6 个实例
  (1,1,1,1): 8 个实例中的 2 个
```

即 **32 次判定全部与 $Z'$ 无关**。与上面的内在论证一致。

## 对 paper 的影响

- 论文里应以**内在形式**陈述判据（$\mathcal K(H)$ + 子式 gcd），$(Z'',T)$ 只作为一种方便的坐标；
- 这样 round 10 记的"补空间依赖"缺口就闭合了（同时也不必再证 $T$ 的变换公式）。

## 相关文件

- [16_paperV_source_of_truth.md](../../../support/project_management/16_paperV_source_of_truth.md)（缺口 §二.1 已由本文闭合）、[773](773_generic_gcd_dichotomy.md)、[761](761_fixed_U_existence.md)

## 状态

- 内在刻画：**[已证-纸面]**；
- 不变性检验：**[精确验证]**（8×4）；
- 剩余：$N$ 换基（$H\mapsto HS$）的显式陈述（内在上显然，但要写进论文的记号里）。
