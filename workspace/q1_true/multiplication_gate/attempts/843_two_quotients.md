# 843 两个商的分工：$S$ 管秩预算，$S_*$ 管精确改写

## 目标

841/842 之后容易把 $S_*$ 当作"统一基准"套到 838 的秩预算上。本文说明这不行：
$m\ge t+1$ 与 $\eta_B\ge1$ 必须用 $S=\operatorname{row}H_0$ 定义 $t=r-\dim S$；
若改用 $S_*$，835 会给出反例。两个商承担不同任务，不能混用。

## 两个量

- **秩预算基准** $S=\operatorname{row}H_0$，$s_0=\dim S$，$t=r-s_0$；
- **精确改写基准** $S_*=\bigcap_\lambda\operatorname{row}P_0(\lambda)$，$r_*=\dim S_*\le s_0$。

## 835 上的对照（[已证-纸面]）

835：$S=\operatorname{span}\{e_1\}$（$s_0=1$），$S_*=0$（$r_*=0$），可行解 $r=2$，自由行 $m=2$。

- 用 $S$：$t=2-1=1$，$m=2=t+1$ —— 838 的 $m\ge t+1$ **恰好取等**，一致；
- 用 $S_*$：$t_*=2-0=2$，$m=2<3=t_*+1$ —— 若照搬 838 就会**误判 835 不可行**，与事实矛盾。

所以 838 的定理**不能**把 $S$ 换成 $S_*$。

## 原因

838 的证明用 $\operatorname{rank}H=s_0+\operatorname{rank}X$ 与
$\operatorname{rank}P(\lambda)\le s_0+\operatorname{rank}(\lambda X-Y)$；
这两式要求商掉的空间同时"被 $P_0(\lambda)$ 的吸收"和"秩起点为 $s_0$"。
$S$ 满足 $P_0(\lambda)$ 的行都在 $S$ 中（故 $P$ 的秩以 $s_0$ 起算），
而 $S_*$ 更小，$P_0(\lambda)/S_*$ 仍有非零行，秩起点不再是 $r_*$。

841 用 $S_*$ 是为了**不丢 $S/S_*$ 的信息**（行包含与秩不变性），不是为了数秩预算。

## 结论（参数无关）

| 用途 | 基准 | 理由 |
|---|---|---|
| $m\ge t+1$、$\eta_B\ge1$ | $S=\operatorname{row}H_0$ | $P_0(\lambda)$ 的行全在 $S$ 中，$P$ 的秩以 $s_0$ 起算 |
| 无损改写 $(\mathrm{IC}_*)$ | $S_*=\bigcap_\lambda\operatorname{row}P_0(\lambda)$ | $S_*\subseteq\operatorname{row}P_0(\lambda)$ 对所有 $\lambda$，差行不改变秩 |

两者通过 $S_*\subseteq S$ 联系，但**不能互相替代**。

## 等级与状态

- 835 上的对照：**[已证-纸面]**（数字来自 835 的可行集刻画）；
- 未 Lean。

## 相关文件

- [838](838_necessary_conditions.md)、[841](841_minimal_quotient.md)、[842](842_finite_spectrum.md)、[835](835_R4_counterexample.md)。
