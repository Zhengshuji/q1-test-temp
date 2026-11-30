# 842 $S_*$ 的有限谱公式：只需固定行矩阵 $M_0$

## 目标

证明 839/841 中的 $S_*=\bigcap_\lambda\operatorname{row}P_0(\lambda)$ 可以只在一个**有限**谱集上取交：
存在 $r_0\times r_0$ 矩阵 $M_0$ 使 $H_{A,0}=M_0H_0$，则

$$\boxed{S_*=\bigcap_{\mu\in\sigma(M_0)}\operatorname{row}\big((\mu I-M_0)H_0\big).}$$

特别地，$S_*$ 只依赖 $M_0$ 的特征值（至多 $r_0$ 个），不需要对 $\lambda$ 连续取值。

## 设定与 $M_0$ 的存在性

固定门可行：$\operatorname{row}H_{A,0}\subseteq\operatorname{row}H_0=S$。于是 $H_{A,0}$ 的每一行都是 $H_0$ 的行的线性组合，
即存在 $r_0\times r_0$ 矩阵 $M_0$ 使

$$H_{A,0}=M_0H_0.$$

（逐行求解即可；**不要求** $H_0$ 行满秩，$M_0$ 也不唯一。）

于是

$$P_0(\lambda)=\lambda H_0-H_{A,0}=(\lambda I-M_0)H_0.$$

注意 $P_0$ 与 $M_0$ 的选取无关：任何满足 $M_0H_0=H_{A,0}$ 的 $M_0$ 都给同一 $P_0$。

## 定理（[已证-纸面]）

$$S_*=\bigcap_{\mu\in\sigma(M_0)}\operatorname{row}\big((\mu I-M_0)H_0\big).$$

若 $\sigma(M_0)=\varnothing$，则 $S_*=S$。

**证明.**
- 若 $\lambda\notin\sigma(M_0)$：$\lambda I-M_0$ 可逆，故 $\operatorname{row}((\lambda I-M_0)H_0)=\operatorname{row}H_0=S$。
- 若 $\lambda\in\sigma(M_0)$：$(\lambda I-M_0)H_0$ 的行空间含于 $S$（因为它是 $H_0$ 的行的组合）。

所以对一切 $\lambda$，$\operatorname{row}P_0(\lambda)\subseteq S$；非特征值处恰为 $S$，特征值处才可能变小。
交集只需在特征值处取：

$$S_*=\bigcap_{\lambda\in\mathbb C}\operatorname{row}P_0(\lambda)
=\bigcap_{\mu\in\sigma(M_0)}\operatorname{row}P_0(\mu). \qquad\square$$

## 三例

| 例 | $H_0$ | $M_0$ | $\sigma(M_0)$ | $P_0(\mu)$ | $S_*$ |
|---|---|---|---|---|---|
| 830 | 秩 2（$3\times2$）| 任一满足 $H_{A,0}=M_0H_0$ 的 $3\times3$ | 有限 | 秩 2（恒等）| $S$ |
| 834 | $0$ | 任意（$H_{A,0}=0$）| 任意有限 | $0$ | $0=S$ |
| 835 | $(1,0,0)$ | $(1)$ | $\{1\}$ | $P_0(1)=0$ | $0$ |

830 的 $P_0(\lambda)$ 对一切 $\lambda$ 秩 2，故每个 $\mu$ 处行空间都是 $S=\mathbb C^{1\times2}$，交集为 $S$。
835 只有 $\mu=1$ 一个谱点，且 $P_0(1)=0$，故 $S_*=0$。

## 计算意义

- $M_0$ 由解线性方程组得到（每行独立的 $r_0$ 个方程）；
- $\sigma(M_0)$ 至多 $r_0$ 个特征值；
- 有理输入时，可在代数数域中精确计算特征值，或改用 839 的核和
  $S_*^\perp=\sum_\lambda\ker P_0(\lambda)$（只需有限个 $\lambda$）；
- 两种算法给出同一 $S_*$，可互相校验。

## 与 841 的关系

841 的 $(\mathrm{IC}_*)$ 需要 $S_*$；842 把 $S_*$ 变成一个有限谱计算对象，
因而 $(\mathrm{IC}_*)$ 的"$\forall\lambda$"也只剩有限个候选谱点需要特别处理（其余 $\lambda$ 处行空间已满）。

## 等级与状态

- 定理：**[已证-纸面]**（只用 $P_0=(\lambda I-M_0)H_0$ 与可逆矩阵保持行空间）；
- 三例为纸面计算；
- 未 Lean。

## 相关文件

- [841](841_minimal_quotient.md)、[839](839_spectral_defect.md)、[840](840_Sstar_exact.md)、[835](835_R4_counterexample.md)。
