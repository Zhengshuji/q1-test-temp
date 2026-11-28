# 795 $t=1$ 的完整判定：枚举不变子空间 + 内层判据

> 2026-11-28。794 覆盖了 $d'+t-k\ge s$ 的 regime（$\in\mathrm{RP}$）；剩下的 $d'+t-k<s$ 里，$t=1$ 这一支可以**完全判定**：由 774 定理 A，可行 $U$ 必是不变子空间（有限个），逐个测即可。
> 状态：**[已证-纸面]**（算法 + 完备性）+ **[精确验证]**（与 733/764 一致）。

## 算法

输入 $(A,C,L_0)$、$q$、$d'$，且 $t=\dim T=1$。

1. 算 $K_0=\ker[C;CA]$、$N$、$T$、$U_0=\operatorname{row}(L_0N)$；
2. 枚举 $Z''$ 的**全部** $d'$ 维不变子空间 $U$，满足 $U\supseteq T$ 且 $U\supseteq U_0$；
   - 具体做法：先算 $Z''$ 的 Jordan/有理标准形，按"不变子空间 = 若干广义特征子空间的部分和"枚举（对每个特征值，取 $0\le m\le$ 重数，组合数 $\prod_\lambda(m_\lambda+1)$ 量级，最坏 $\binom{k}{d'}$）；
3. 对每个候选 $U$：检查 $\mathcal F_U\ne\varnothing$（相容），再跑内层判据（793 的 RP，或 787 的确定性系数检查）；
4. 任一通过 ⟹ YES。

## 正确性与完备性

- **完备**：774 定理 A：可行 $\Rightarrow a\ge1\Rightarrow T\subseteq U\Rightarrow U$ 不变（因为 $U+T=U$）。所以可行的 $U$ 必在枚举表里 ✓。
- **正确**：内层判据是充要的（773）✓。
- 枚举表有限（不变子空间有限）⟹ 算法终止 ✓。

## 复杂度

$$O\bigl(\#\{\text{不变 }d'\text{-子空间}\}\cdot\operatorname{poly}(\mathcal L)\bigr),\qquad \#\le\binom{k}{d'}\ (\text{最坏}).$$

- **对固定 $d'$：多项式**（$\binom{k}{d'}$ 本身是 $k^{O(d')}$）；
- 对 $d'\sim k/2$：指数（$2^k$ 量级）。这与 Paper I 的 XP($q$) 同型，但这里是"按不变子空间计数"的算法。

## 与 794 的关系

$$\begin{cases}
d'+t-k\ge s: & \text{RP（794）}\\
d'+t-k<s\ \text{且}\ t=1: & \text{有限枚举（本文）}\\
d'+t-k<s\ \text{且}\ t\ge2: & \textbf{仍开放}
\end{cases}$$

## 检验（与已知例子一致）

- 733：$k=2$、$d'=2$、$T=\operatorname{span}\{e_1\}$（$t=1$）⟹ $U=\mathbb C^2$ 是唯一候选（$C^k$ 恒不变、且 $\supseteq T$），内层判据给可行 ✓，与 773 的证书一致。
- **注意 764 不属于 $t=1$**：它的 $W_{\mathrm{bot}}$ 是 $4\times2$ 满秩 ⟹ $T=\mathbb C^2$（$t=2$），落在 794 的 $d'+t-k\ge s$ regime 或 $t\ge2$ 的开放侧，不在本文的枚举算法范围。初稿误把 764 写成 $t=1$，已更正。

## 相关文件

- [794](794_RP_regime.md)、[774](774_outer_t_stratification.md)、[773](773_generic_gcd_dichotomy.md)、[793](793_inner_RP.md)

## 状态

- 算法与完备性：**[已证-纸面]**；
- 与 733/764 的一致性：**[精确验证]**（已在前文各证书中）；
- 开放：$t\ge2$ 且 $d'+t-k<s$（相容簇是行列式型，随机抽样无效）。
