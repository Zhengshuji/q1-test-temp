# 839 谱缺陷空间 $S_*$：可计算形式与三例

## 目标

把 838 末尾提出的 $S_*=\bigcap_{\lambda}\operatorname{row}P_0(\lambda)$ 化成可计算对象，核对 830/834/835，
并说明它恰好对应 $\mathcal E_S$ 精确性的三个已知情形。

## 定理（$S_*$ 的零空间刻画，[已证-纸面]）

设 $P_0(\lambda)=\lambda H_0-H_{A,0}$，$S_*=\bigcap_{\lambda\in\mathbb C}\operatorname{row}P_0(\lambda)\subseteq\mathbb C^{1\times k}$。则

$$\boxed{S_*^{\perp}=\sum_{\lambda\in\mathbb C}\ker P_0(\lambda)}.$$

**证明.** 对有限维空间，$(\bigcap_i W_i)^\perp=\sum_i W_i^\perp$。取 $W_\lambda=\operatorname{row}P_0(\lambda)\subseteq\mathbb C^{1\times k}$，
则 $W_\lambda^\perp=\{v:P_0(\lambda)v=0\}=\ker P_0(\lambda)$（把行空间看成 $\mathbb C^k\to\mathbb C^q$ 的像，行空间的零化子正是核）。$\square$

**可计算性**：$\sum_\lambda\ker P_0(\lambda)$ 是有限维的；取使 $P_0$ 的秩剖面稳定的有限个 $\lambda$（一般点 + 降秩点）即可张成。
实际计算只需在 $\mathbb Q$（或 $\mathbb C$）上对若干 $\lambda$ 求核并求和。

## 三例

| 例 | $P_0(\lambda)$ | $\sum_\lambda\ker P_0(\lambda)$ | $S_*$ | $S=\operatorname{row}H_0$ |
|---|---|---|---|---|
| 830 | 秩 2 恒成立（$k=2$）| $0$ | $\mathbb C^{1\times2}=S$ | $S$ |
| 834 | $0$ | $\mathbb C^2$ | $0=S$ | $0$ |
| 835 | $(\lambda-1)e_1$ | $\mathbb C^3$（$\lambda\ne1$ 给 $v_1=0$，$\lambda=1$ 给全空间）| $0$ | $\operatorname{span}\{e_1\}$ |

- 830：$P_0$ 列满秩（秩 $=k=2$）⇒ 行空间是整个 $\mathbb C^{1\times2}$ ⇒ $S_*=S$；
- 834：$P_0=0$ ⇒ 核全空间 ⇒ $S_*=0=S$；
- 835：$S_*=0\subsetneq S$。

## 与 $\mathcal E_S$ 精确性的对应

- 830、834：$S_*=S$；838 已核对的 $\mathcal E_S$ 在这两例是精确的（830 的 $Q\oplus0$、834 的恒等图）。
- 835：$S_*\subsetneq S$；838 已核对 $K_S(\lambda N-AN)\not\subseteq\operatorname{row}P_0(\lambda)$，$\mathcal E_S$ 不精确。

**判据（840 已证充分方向）**：固定门可行时，$S_*=S$ $\Longrightarrow$ $\mathcal E_S$ 对可行 $H$ 的刻画精确。
证明见 [840](840_Sstar_exact.md)：$S\subseteq\operatorname{row}P_0(\lambda)\ \forall\lambda$ 时，把自由行换成商代表不改变两个秩条件。
835 说明 $S_*\subsetneq S$ 时确实可能失败（本例即失败），但本文不声称一般必要性。

## 等级与状态

- 定理与三例计算：**[已证-纸面]**；
- $S_*$ 判据：**[猜想]**（三例吻合，未证）；
- 未 Lean（定理本身是有限维线性代数，后续可并入 EigenCore 的扩展）。

## 相关文件

- [838](838_necessary_conditions.md)、[837](837_rank_budget.md)、[835](835_R4_counterexample.md)、[830](830_rank1_W_gate.md)、
  [834](834_non_saturated_counterexample.md)。
