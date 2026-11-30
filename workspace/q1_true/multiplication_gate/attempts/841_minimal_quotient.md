# 841 最小商空间 $S_*$ 上的精确改写（840 的推广）

## 目标

把 840 从"商掉 $S=\operatorname{row}H_0$"推广到"商掉 $S_*=\bigcap_\lambda\operatorname{row}P_0(\lambda)$"：
后者总是无损的，且 $S_*\subseteq S$，所以商空间更小。835 是 $S_*=0$（平凡商）的情形，840 是 $S_*=S$ 的特例。

## 设定

固定门可行：$\operatorname{row}H_{A,0}\subseteq S$。于是 $\operatorname{row}P_0(\lambda)\subseteq S$ 对一切 $\lambda$，故
$$S_*=\bigcap_{\lambda}\operatorname{row}P_0(\lambda)\subseteq S=\operatorname{row}H_0.$$
令 $Q_*={\mathbb C}^{1\times k}/S_*$，$\pi_*$ 为商映射；$X_*=\pi_*(RN)$、$Y_*=\pi_*(RAN)$。

## 定理（[已证-纸面]）

$$(5a)\wedge(5b)\iff
\operatorname{row}(Y_*)\subseteq (S/S_*)+\operatorname{row}(X_*)
\ \text{且}\
\operatorname{rank}\begin{bmatrix}P_0(\lambda)\\\lambda X_*-Y_*\end{bmatrix}
=\operatorname{rank}\begin{bmatrix}H_0\\X_*\end{bmatrix}\ \forall\lambda. \tag{IC}_*$$

**证明.** 关键：$S_*\subseteq\operatorname{row}P_0(\lambda)$ 对**一切** $\lambda$（由 $S_*$ 的定义），且 $S_*\subseteq S=\operatorname{row}H_0$。

1. $\operatorname{rank}H=\operatorname{rank}\begin{bmatrix}H_0\\X_*\end{bmatrix}$：$RN-X_*$ 的行在 $S_*\subseteq\operatorname{row}H_0$ 中。
2. $\operatorname{rank}P(\lambda)=\operatorname{rank}\begin{bmatrix}P_0(\lambda)\\\lambda X_*-Y_*\end{bmatrix}$：差行
   $\lambda(RN-X_*)-(RAN-Y_*)$ 在 $S_*\subseteq\operatorname{row}P_0(\lambda)$ 中。
3. $(5a)$：$\operatorname{row}H_A=\operatorname{row}H_{A,0}+\operatorname{row}(RAN)$，$\operatorname{row}H=S+\operatorname{row}(RN)$；
   商掉 $S_*$ 后，条件即 $\operatorname{row}(Y_*)\subseteq(S/S_*)+\operatorname{row}(X_*)$。

于是两个秩条件分别化为 $(\mathrm{IC}_*)$ 的两个条件。$\square$

## 与 840、835 的关系

- 若 $S_*=S$：$S/S_*=0$，$(\mathrm{IC}_*)$ 退化为 840 的 (IC)（行包含 $\operatorname{row}Y\subseteq\operatorname{row}X$）。
- 835：$S_*=0$（839 计算），商是平凡的，$X_*=RN$、$Y_*=RAN$；
  $(\mathrm{IC}_*)$ 直接用完整 $X,Y$，因此精确。838 的 $K_S$ 失败只说明**商掉 $S$** 会丢信息，不说明 $S_*$ 也不够。
- 834：$S_*=S=0$，两者相同。

**所以 838 的 caveat 应读作**："$S$ 不一定是无损商；$S_*$ 总是。"这比"必须用 $B$"更干净。

## 意义

- 837 的 (IC) 应替换为 $(\mathrm{IC}_*)$：商空间取 $S_*$，而不是 $S$；
- $S_*$ 可计算（839：$S_*^\perp=\sum_\lambda\ker P_0(\lambda)$）；
- 840 成为 $S_*=S$ 的推论，不再需要单独假设。

## 等级与状态

- 定理：**[已证-纸面]**（三个秩不变事实 + 行空间包含）；
- 835 的 $S_*=0$ 由 839 的核和计算给出；
- **初步验证（只筛假，不作证明）**：对 835 随机取 119 个行满秩 $L$（固定首行 $L_0$），
  用 $\lambda\in\{0,\tfrac12,1,2\}$ 比较原条件与 $(\mathrm{IC}_*)$：5 个可行、**0 个不一致**。
  该抽样不覆盖 $\forall\lambda$，也不能替代证明。
- 未 Lean。

## 相关文件

- [840](840_Sstar_exact.md)、[839](839_spectral_defect.md)、[838](838_necessary_conditions.md)、[837](837_rank_budget.md)、[835](835_R4_counterexample.md)。
