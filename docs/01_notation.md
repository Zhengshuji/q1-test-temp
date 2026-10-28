# 01 · 记号

| 记号 | 含义 |
|---|---|
| $A,C,L_0$ | 系统矩阵、输出矩阵、固定行块（$r$ 行） |
| $\mathcal L=\binom{L_0}{R}$ | 待求的行堆叠，$q$ 行 |
| $\mathcal V=\operatorname{row}\mathcal L$ | 行空间，$\dim\mathcal V=q$（要求行满秩） |
| $S=\operatorname{row}L_0$ | 固定部分，$\dim S=r$ |
| $\mathcal J=\operatorname{row}[C;CA]$ | 观测空间，$j=\dim\mathcal J$ |
| $K=\ker[C;CA]$ | 不可观测/不可检测 kernel，$d=n-j$ |
| $\pi:\mathbb C^n\twoheadrightarrow\mathbb C^n/\mathcal J$ | 商映射 |
| $\rho=\dim\pi(\mathcal V)$ | $\mathcal V$ 在商里的维数 |
| $c=\dim(\mathcal V\cap\mathcal J)$ | $\mathcal V$ 落在 $\mathcal J$ 里的维数；$q=\rho+c$ |
| $c_0=\dim(S\cap\mathcal J)$ | 固定部分的 $\mathcal J$-部分 |
| $U_0=\pi(S)$ | 固定部分的商像，$\dim U_0=r-c_0$ |
| $d_0=r-c_0$ | $=\dim U_0$（$P$ 的下界层） |
| $\varepsilon\in\{0,1\}$ | $L_0$ 本身是否已是解（$\varepsilon=0$ 表示是） |
| $\rho^*$ | 可行解中 $\rho$ 的最小值（$=\rho_{ci}$ 当 $(5a)$ 层最小可行时） |
| $U=\pi(\mathcal V)$ | 约化坐标里的子空间（$\subseteq\mathbb C^n/\mathcal J$，$\dim=d$） |
| $H=\mathcal V\cap\mathcal J$ | 约化坐标里的"$\mathcal J$ 部分" |
| $T$ | $A$ 在商 $X/B$ 上的作用。$(5a)\iff\pi(\mathcal VA)\subseteq U$，且**只**有 $(5a)\Rightarrow T(U)\subseteq U+B$（反向不成立 ✗，见 docs/02 A.0）|
| $B$ | $=\pi(\mathcal J A)$，商里的"控制方向" |
| $M=T+C$（或 $M=U_0+B$） | $P$ 的递归里的"已占空间" |
| $P(A,B,S)$ | $\min\{\dim W:\ W\supseteq S,\ AW\subseteq W+B\}$ |
| $\rho_{ci}$ | $=P(T,B,U_0)$，即"只满足 $(5a)$ 的最小 $\rho$" |
| $q_{\min}$ | MIN-ROWS 的最优值 |
| $q(\rho)$ | 固定 $\rho$ 层的最优 $q$；$q_{\min}=\min_\rho q(\rho)$ |
| 层 | 固定 $\rho$（或固定 $(\rho,c)$）的解族 |
| 可达集 | $\{(\rho,c):\ \exists$ 满足 $(5a)\wedge(5b)$ 的解$\}$ |
| 算术侧 | $\rho_{ci}=P(T,B,U_0)$（只由秩数据决定，不涉 $(5b)$） |
| ci | conditioned invariant：$AW\subseteq W+B$ 的子空间（亦称 $(A,B)$-不变） |
| 见证 / witness | 一个显式可行的 $W$（或 $\mathcal L$），用于核验数值 |
| 证书 / certificate | 带矩阵数字的 JSON，可由脚本精确复核 |
| 可信基线 | `tools/verification/c164_trusted_baseline.py`（$(5a)/(5b)$ 的有理数精确判据） |
