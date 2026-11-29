# 826 三门筛选表：$\rho_{\rm cap}$ 排除与完整 q1 排除的分界

## 目标

把 825 的粗筛写成正式表：对 598/601/613 分别计算 $\rho_{\rm cap}$ 与门外/门上的 $\operatorname{rank}H$，
明确哪些由**秩上界**排除、哪些只能由 **$(5a)$** 排除。全部纸面，不做采样。

## 引理（$\rho_{\rm cap}$ 的压缩形式，[已证-纸面]）

若 $AN=NZ'$ 且 $N$ 列满秩，则 $\lambda N-AN=N(\lambda I-Z')$，故

$$\rho_{\rm cap}=\min_{\lambda}\operatorname{rank}(\lambda N-AN)=\min_{\lambda}\operatorname{rank}(\lambda I-Z').$$

（$N$ 列满秩给出 $\operatorname{rank}(NM)=\operatorname{rank}M$。）

## 筛选表

| 门 | $Z'$ | $\rho_{\rm cap}$ | 门外 $\operatorname{rank}H$ | 门上 $\operatorname{rank}H$ | 门外 | 门上 |
|---|---|---|---|---|---|---|
| 598 | $\operatorname{diag}(0,1,0)$ | $1$（$\lambda=0$）| $2$ | $1$ | **秩上界排除** | 需 $(5a)$/L1-W0 |
| 601 | 幂零 $J$ | $2$（$\lambda=0$）| $2$ | $1$ | 不排除 | 需 $(5a)$ |
| 613 | 三阶循环 $C_3$ | $2$（$\lambda=1,\omega,\omega^2$）| $3$ | $2$ | **秩上界排除** | 需 $(5a)$ |

- 598：$Z'$ 在 $0$ 的几何重数为 2，故 $\operatorname{rank}(0\cdot I-Z')=1$；门外 $\operatorname{rank}H=2>1$ ⇒ 无可行解。
- 601：幂零 $J$ 的零特征值几何重数 1，$\operatorname{rank}(0\cdot I-J)=2$；门外秩 2 不超过上界，**秩筛不能区分**。
- 613：$C_3$ 在特征值处秩 2；门外 $3>2$ ⇒ 排除。

## 与完整 q1 的关系

| 门 | 秩上界结论 | 完整 q1 结论 | 依据 |
|---|---|---|---|
| 598 | 门外排除；门上 $r=1$ | 门上仍违反 $(5a)$；且 $W=0$ 时 L1-W0 排除秩一 | 820、821 |
| 601 | 门外不排除 | 门外 $(5b)$ 失败；门上 $(5a)$ 失败 | 601、820 |
| 613 | 门外排除；门上 $r=2$ | 门上仍违反 $(5a)$ | 820 |

**结论**：$\rho_{\rm cap}$ 能把 598/613 的"乘法关系"恢复为**必要条件**（门外即死），但**不能**使任一门成为有效 q1 门；
601 连必要条件都恢复不了。三者失效的最终原因仍是 $(5a)$（820），不是维数或秩上界。

## 方法论

- 秩上界是**粗筛**：$\operatorname{rank}(L_0N)>\rho_{\rm cap}$ ⇒ 直接判死；
- 当 $\operatorname{rank}(L_0N)\le\rho_{\rm cap}$ 时，必须查 $(5a)$（820 引理）或联合行空间（822）；
- 不能把"秩上界允许"误当成"门可实现"。

## 等级与状态

- 表与引理：**[已证-纸面]**（秩计算是纸面一步；无采样）；
- 与 820/821 的衔接：已有各自主张；
- 未 Lean。

## 相关文件

- [598](../../../q1_false/feasibility_geometry/attempts/598_right_pencil_product_gate.md)、
  [601](../../../q1_false/feasibility_geometry/attempts/601_linear_gate_exists.md)、
  [613](613_irreducible_gate.md)；
- [820](820_5a_gap_right_pencil.md)、[821](821_reliability_framework_v0.md)、[824](824_rank_ceiling_530.md)、[825](825_rho_cap_screen.md)。
