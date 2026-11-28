# 761 固定行空间 $U$ 的仿射存在性定理

> 2026-11-27。把 678/687/697/739/755 合并为“$U$ 层”的判据，全部使用中心化对象 $(Z'',G')$。
> 状态：**[已证-纸面]**（在 $N$ 标准化的约定下）。

## 约定

- 取 $N=\begin{bmatrix}I_k\\0\end{bmatrix}$（$n\times k$ 列满秩）。一般 $N$ 可通过状态空间的可逆换基化到此形；秩条件在该换基下不变。
- $W=\begin{bmatrix}W_{\mathrm{top}}\\W_{\mathrm{bot}}\end{bmatrix}$，$T=\operatorname{row}(W_{\mathrm{bot}})$，$Z''=Z'+W_{\mathrm{top}}$。
- 固定 $U\subseteq\mathbb C^k$、$\dim U=d'$，$U_0=\operatorname{row}(H_0)\subseteq U$；取 $q\times k$ 的行满秩矩阵 $H$ 使 $\operatorname{row}H=U$。
- 定义**仿射纤维**
$$\boxed{\mathcal F_U=\prod_{i=1}^{q}\big(T\cap(U-H_iZ'')\big).}$$

## 定理

存在 $L$（$q\times n$，$LN=H$）与 $Z$ 使 $(5a)(5b)$ 成立，且 $\operatorname{row}H=U$，当且仅当

1. $\mathcal F_U\ne\varnothing$（等价地 $H_iZ''\in U+T$ 对所有 $i$）；
2. 存在 $G'\in\mathcal F_U$，使 $P_{G'}(\lambda)=\lambda H-HZ''-G'$ 的全部 $d'$-子式的 $\gcd=1$（即 $\operatorname{rank}M=2d'$）。

## 证明

**（⇒）** 设 $L,Z$ 可行。令 $G=LW$、$G'=G-HW_{\mathrm{top}}\in T^q$（757），$Z''=Z'+W_{\mathrm{top}}$。由 $ZH=HZ'+G=HZ''+G'$ 与 $Z_iH\in U$：
$$G'_i=Z_iH-H_iZ''\in U-H_iZ'',\qquad G'_i\in T,$$
故 $G'\in\mathcal F_U$。$(5b)$ 给 $\operatorname{rank}P_{G'}(\lambda)=d'$ 对所有 $\lambda$，由引理 S 得 $\gcd=1$。

**（⇐）** 设 $G'\in\mathcal F_U$ 且 $\gcd=1$。逐行 $H_iZ''+G'_i\in U$，取 $Z_i$ 使
$$Z_iH=H_iZ''+G'_i\quad(\text{存在，因 } H \text{ 行满秩、}z\mapsto zH\text{ 满射到 }U).$$
逐行拼接得 $Z$，且 $ZH=HZ''+G'$。

再构造 $L$：$G'\in T^q=\operatorname{row}(W_{\mathrm{bot}})^q$，取 $M$（$q\times(n-k)$）使 $MW_{\mathrm{bot}}=G'$；令
$$L=\big[\,H\ \big|\ M\,\big]\quad(q\times n).$$
则 $LN=H$，且
$$LW=H\,W_{\mathrm{top}}+M\,W_{\mathrm{bot}}=HW_{\mathrm{top}}+G'=G .$$
于是 $ZH=HZ''+G'=HZ'+G$，$(5a)$ 成立；$\gcd=1$ 给 $(5b)$。$\square$

## 基选择不变性

若 $H$ 换成 $SH$（$S$ 可逆），则 $F_U$ 逐行作线性组合、$P$ 左乘 $S$，$\gcd$ 与 $d'$-子式空间不变；故“$U$ 可行”与 $H$ 的选取无关。

> **更正（2026-11-28，778）**：上式对**任意**可逆 $S$ 不成立——$H$ 的前 $r_0$ 行是被钉住的（$H_0=L_0N$），一般 $S$ 会把钉住行与自由行混在一起，$SH$ 就不是同一个问题。正确陈述：只对块三角 $S$（左上为 $I_{r_0}$、右下 $S_{\rm free}$ 可逆）成立。证明三行：$G''=SG'$ 满足 $(G'')_i+(SH)_iZ''=\sum_jS_{ij}\bigl((G')_j+H_jZ''\bigr)\in U$，且 $\lambda(SH)-(SH)Z''-SG'=S(\lambda H-HZ''-G')$，子式全体乘 $\det S\ne0$。见 [778](778_basis_invariance_761.md)。

## 推论（实例级判据）

实例可行 $\iff$ 存在 $U$（$\dim U=d'$、$U_0\subseteq U$）使 $\mathcal F_U\ne\varnothing$ 且 $\exists G'\in\mathcal F_U$ 使 $\gcd=1$。

这仍然是 $\exists U$（Grassmann）+ $\exists G'$（仿射）的两层存在性；第二层正是 PIT 缺口的所在。

## 检验：733

733：$W_{\mathrm{top}}=0$（$W=e_3e_1^{\mathsf T}$），$U=\mathbb C^2$、$T=\operatorname{span}\{e_1\}$、$Z''=Z'$。
$$F_U=\prod_i\big(T\cap(\mathbb C^2-H_iZ')\big)=T^q\ni G'=(-3,0)\text{ 的行},$$
$\gcd=1$ ⇒ 定理判定可行 ✓（与 733 一致）。

## 检验：$W_{\mathrm{top}}\ne0$ 的合成例

取 $n=4,k=2$、$N$ 前两坐标、$Z'=\begin{bmatrix}1&2\\1&1\end{bmatrix}$、$W=\begin{bmatrix}1&0\\0&0\\1&0\\0&0\end{bmatrix}$（$W_{\mathrm{top}}\ne0$、$T=\operatorname{span}\{e_1\}$）、$A=N Z'+W$（其余列取 $A e_3=e_4$、$A e_4=0$）、$H$ 同 733、$Z''=Z'+W_{\mathrm{top}}=\begin{bmatrix}2&2\\1&1\end{bmatrix}$。

取 $M=\begin{bmatrix}-3&0\\-3&0\\-3&0\end{bmatrix}$，$G'=MW_{\mathrm{bot}}=\begin{bmatrix}-3&0\\-3&0\\-3&0\end{bmatrix}\in T^q$，$L=[H|M]$。
逐行解 $Z_iH=H_iZ''+G'_i$，精确计算得：

- $LN=H$ ✓；$LW=\begin{bmatrix}-1&0\\-4&0\\-1&0\end{bmatrix}=H W_{\mathrm{top}}+G'$ ✓；
- $ZH=LAN=\begin{bmatrix}3&6\\-6&-3\\2&5\end{bmatrix}$ ✓；
- $\operatorname{rank}[L;CA;C]=4$，且在 $\lambda=0,3,\tfrac12$ 处 $\operatorname{rank}[\lambda L-LA;CA;C]=4$ ✓。

**更正记录**：本文初稿把 $M$ 写成 $\begin{bmatrix}-3&0\\0&0\\0&0\end{bmatrix}$、却仍取 $G'$ 的三行都为 $(-3,0)$，导致 $MW_{\mathrm{bot}}\ne G'$（子 agent check-761 发现并给出最小修正）。上面的 $M$（三行都 $-3$）是修正后的版本；另一种等价修正是保留旧 $M$、取 $G'=MW_{\mathrm{bot}}=\begin{bmatrix}-3&0\\0&0\\0&0\end{bmatrix}$（此时 $G'$ 仍在 $T^q$、$\gcd$ 仍为 1）。

子 agent 的完整核验（修正后）：$[P;CA;C]$ 的 4×4 子式为 $0,\ -9\lambda^2(\lambda-3),\ -9(\lambda-3),\ -2\lambda^2+3\lambda+3,\ \lambda^2+3\lambda-24$，$\gcd=1$ ⇒ $(5b)$ 成立。

**限制**：该合成例中 $\operatorname{rank}[L;CA;C]=4=n$，故 $(5a)$ 对任意 $LA$ 自动成立，这个例子只检验了构造的代数一致性，**没有非平凡地检验 $(5a)$**。

## 与旧结果的关系

- 678 是“固定 $H$”的版本；本定理把它提升为“固定 $U$”，并显式分离 $\mathcal F_U$；
- 687 的 $Z$ 消去在本定理的 $(\Leftarrow)$ 中体现为“取 $Z_i$ 使 $Z_iH=\cdots$”；
- 755 的相容性即 $\mathcal F_U\ne\varnothing$；
- 739 的 $\dim E_H$ 等式用于分析 $\mathcal F_U$ 的维数（$\dim E_H=\dim(U\cap T)+\operatorname{cls}$）。

## 状态

- 定理：**[已证-纸面]**（$N$ 标准化约定下）；
- 733 检验：**[精确验证]**；
- 一般 $N$ 的换基说明：**[待补严格化]**。
