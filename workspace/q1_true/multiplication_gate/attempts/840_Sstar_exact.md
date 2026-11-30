# 840 $S_*=S$ 时商空间改写精确：839 猜想的充分方向

> **2026-11-30 更新**：841 把结论推广到商 $S_*$ 的精确改写；本文是 $S_*=S$ 的特例。
> 835 的 (IC) 在 $\lambda=1$ 确实失败（$[H_0;X]$ 秩 2 vs $[P_0(1);X-Y]$ 秩 1），改用 $S_*=0$ 的 $(\mathrm{IC}_*)$ 才精确。

## 目标

证明：若固定门可行且 $S\subseteq\operatorname{row}P_0(\lambda)$ 对所有 $\lambda$ 成立（等价于 $S_*=S$），
则 837 的商空间改写 (IC) 与原可行集**精确等价**。这给出 838 分因子条件的一个可检验充分判据。

## 设定

$S=\operatorname{row}H_0$，$Q=\mathbb C^{1\times k}/S$，$\pi$ 为商映射；$X=\pi(RN)$、$Y=\pi(RAN)$（$m$ 行）。

固定门可行：$(5a)$ 对 $L_0$ 成立，即 $\operatorname{row}H_{A,0}\subseteq S$。于是 $\operatorname{row}P_0(\lambda)\subseteq S$ 对一切 $\lambda$，
故 $S_*=\bigcap_\lambda\operatorname{row}P_0(\lambda)\subseteq S$。

## 定理（[已证-纸面]）

若 $S\subseteq\operatorname{row}P_0(\lambda)$ 对所有 $\lambda\in\mathbb C$ 成立（等价地 $S_*=S$），则对任意自由行：

$$(5a)\wedge(5b)\iff
\operatorname{row}(Y)\subseteq\operatorname{row}(X)
\ \text{且}\
\operatorname{rank}\begin{bmatrix}P_0(\lambda)\\\lambda X-Y\end{bmatrix}
=\operatorname{rank}\begin{bmatrix}H_0\\X\end{bmatrix}\ \forall\lambda. \tag{IC}$$

**证明.**
先注意两个秩不变事实：

1. $\operatorname{rank}H=\operatorname{rank}\begin{bmatrix}H_0\\RN\end{bmatrix}
   =\operatorname{rank}\begin{bmatrix}H_0\\X\end{bmatrix}$，因为 $RN-X$ 的行都在 $S=\operatorname{row}H_0$ 中；
2. $\operatorname{rank}P(\lambda)=\operatorname{rank}\begin{bmatrix}P_0(\lambda)\\\lambda RN-RAN\end{bmatrix}
   =\operatorname{rank}\begin{bmatrix}P_0(\lambda)\\\lambda X-Y\end{bmatrix}$，因为
   $(\lambda RN-RAN)-(\lambda X-Y)$ 的行都在 $S$ 中，而 $S\subseteq\operatorname{row}P_0(\lambda)$，
   把这些行换成商代表不改变整行的行空间。

$(5a)$：$\operatorname{row}H_A=\operatorname{row}H_{A,0}+\operatorname{row}(RAN)\subseteq S+\operatorname{row}(RAN)$，
$\operatorname{row}H=S+\operatorname{row}(RN)$。由 $\operatorname{row}H_{A,0}\subseteq S$，
$$\operatorname{row}H_A\subseteq\operatorname{row}H\iff \operatorname{row}(RAN)\subseteq S+\operatorname{row}(RN)
\iff \operatorname{row}(Y)\subseteq\operatorname{row}(X)\ \text{（在 }Q\text{ 中）}.$$

$(5b)$：由秩不变事实 2 与 1，$\operatorname{rank}P(\lambda)=\operatorname{rank}H$ 对一切 $\lambda$
$\iff$ (IC) 的秩等式对一切 $\lambda$。$\square$

## 与 $S_*$ 的关系

固定门可行时 $\operatorname{row}P_0(\lambda)\subseteq S$，故 $S_*\subseteq S$。于是

$$S_*=S\iff S\subseteq\operatorname{row}P_0(\lambda)\ \forall\lambda.$$

所以定理的条件就是 $S_*=S$。839 的三例：

- 830：$S_*=S$，IC 精确；
- 834：$S_*=S=0$，IC 精确；
- 835：$S_*=0\subsetneq S$，且 838 已核对 $K_S(\lambda N-AN)\not\subseteq\operatorname{row}P_0(1)$，IC 不精确。

835 说明条件 $S_*=S$ 在例子中是必要的：$S_*=0\subsetneq S$，且 835 的 (IC) 在 $\lambda=1$ 失败
（$[H_0;X]$ 秩 2，$[P_0(1);X-Y]$ 秩 1）。本文只证充分方向，不声称一般必要性。

## 意义

- 837 的 (IC) 可以放心使用，只要先算 $S_*=S$（839 给了可计算形式）；
- 当 $S_*\subsetneq S$ 时，应以 $B=\operatorname{row}H_0+\operatorname{row}H_{A,0}$ 为基准（838），或补谱缺陷数据；
- 这把"何时可以商掉 $S$"从经验判断变成一个可检验的线性代数条件。

## 等级与状态

- 定理：**[已证-纸面]**（证明是秩不变性 + 行空间包含，无外部引用）；
- 三例与 839 的 $S_*$ 计算一致；
- 未 Lean（若后续要并入，可把两个"秩不变"引理加入 EigenCore 扩展）。

## 相关文件

- [839](839_spectral_defect.md)、[838](838_necessary_conditions.md)、[837](837_rank_budget.md)、[835](835_R4_counterexample.md)。
