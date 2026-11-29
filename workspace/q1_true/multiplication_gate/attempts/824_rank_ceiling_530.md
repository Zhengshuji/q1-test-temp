# 824 固定行秩夹逼与 530 的 no-go（rank ceiling）

## 目标

把 ChatGPT 建议的"秩夹逼"落成引理，应用到 530，并更正 822 里 $\rho_0$ 的误读。
本文只用纸面代数，不依赖例子。

## 设定

$L=\begin{bmatrix}L_0\\R\end{bmatrix}$，$H=LN$，$H_A=LAN$，$P(\lambda)=\lambda H-H_A$。
关键恒等式：

$$\boxed{P(\lambda)=L(\lambda N-AN).}$$

## 引理 1（秩夹逼，[已证-纸面]）

若 $L$ 可行（$(5a)(5b)$），记 $r=\operatorname{rank}H$。则

$$\boxed{\operatorname{rank}(L_0N)\ \le\ r\ \le\ \rho_{\rm cap}:=\min_{\lambda\in\mathbb C}\operatorname{rank}(\lambda N-AN).}$$

**证明.**
- 上界：$P(\lambda)=L(\lambda N-AN)$，故 $\operatorname{rank}P(\lambda)\le\operatorname{rank}(\lambda N-AN)$；
  可行性给出 $\operatorname{rank}P(\lambda)=r$ 对一切 $\lambda$，取 $\min_\lambda$ 得 $r\le\rho_{\rm cap}$。
- 下界：$H=\begin{bmatrix}L_0N\\RN\end{bmatrix}$，故 $\operatorname{rank}H\ge\operatorname{rank}(L_0N)$。$\square$

**推论.** 若 $\operatorname{rank}(L_0N)>\rho_{\rm cap}$，则**不存在任何** $R$ 使实例可行。

> 更强但更繁的下界：设 $H=UV^{\mathsf T}$、$H_A=A'V^{\mathsf T}$（823 的 L-$r$），则
> $\operatorname{row}(H_0)+\operatorname{row}(H_{A,0})\subseteq\operatorname{row}(V^{\mathsf T})$，
> 故 $s_0:=\dim(\operatorname{row}H_0+\operatorname{row}H_{A,0})\le r$。本文只用较简单的 $\operatorname{rank}(L_0N)$。

## 引理 2（530 的秩上界，[已证-纸面]）

530 的数据（[530](530_p2_realization.md)）：$n=7$、$q=r_0=3$、$N=I_3$，且

$$AN=\begin{bmatrix}
0&0&0\\0&0&0\\0&0&0\\
-2y&-2&2\\0&0&-2\\0&0&0\\0&0&0
\end{bmatrix}.$$

第 4、5 行给出三个列向量 $(-2y,0)$、$(-2,-2)$、$(2,-2)$；后两者行列式 $=8\ne0$，
且第一列是它们的组合，故

$$\boxed{\operatorname{rank}(AN)=2\quad(\text{对一切 }y).}$$

由引理 1 的 $\lambda=0$ 特例，任何可行 $L$ 满足 $r\le\operatorname{rank}(AN)=2$。

## 530 的结构性结论

530 的 $H_0=L_0N=\begin{bmatrix}z&x&0\\y&1&0\\0&0&1\end{bmatrix}$，$\det H_0=z-xy$。

- **门外**（$z\ne xy$）：$\operatorname{rank}H_0=3$，故 $r\ge3$；但 $r\le2$。矛盾 ⇒ **任何 $R$ 都不可行**。
- **门上**（$z=xy$）：$\operatorname{rank}H_0=2$，故 $r\ge2$；又 $r\le2$ ⇒ **$r=2$**。

这比 530 原来的证明强：**"门外不可行"现在是对所有 $R$ 的结构性结论**，不再只依赖具体 $(5b)$ 计算。

## 与 575 合并：530 的自由行扩展是死的

575 已证：530 门上任何新增自由行都冗余（$\ell N\in\operatorname{row}H_0$、$\ell AN\in\operatorname{row}H_{A,0}$）。
结合本文的 $r=2$（秩被钉死），得到：

$$\boxed{\text{530 的任何完整可行自由行扩展都不增加有效自由度。}}$$

这是对 571/573 有限枚举的纸面加强。

## 更正 822 的 $\rho_0$

822 把 530 的 $\rho_0$ 写成 3。正确的量是 $\rho_0=\operatorname{rank}(L_0N)$，不是 $\operatorname{rank}L_0$：

$$\rho_0=\begin{cases}2,&z=xy,\\3,&z\ne xy.\end{cases}$$

配合 $\rho_{\rm cap}=2$：门外 $\rho_0=3>\rho_{\rm cap}$ 直接不可行；门上 $\rho_0=\rho_{\rm cap}=2$，秩被钉死。
822 的"530 免疫秩一逃逸"结论仍对，但理由应改为"秩被钉在 2，且 575 给冗余"，不是"$\rho_0=3$"。

## 一般接口

对任意族，先算 $\rho_{\rm cap}=\min_\lambda\operatorname{rank}(\lambda N-AN)$：

- 若 $\operatorname{rank}(L_0N)>\rho_{\rm cap}$：该族无可行解（与 $R$ 无关）；
- 若相等：所有可行解秩被钉死，再查 822 的联合行空间判据；
- 若小于：才有秩 $r\in[\operatorname{rank}(L_0N),\rho_{\rm cap}]$ 的逃逸空间，需用 822 判据与 823 的构造。

## 结论

1. 秩夹逼 $\operatorname{rank}(L_0N)\le r\le\rho_{\rm cap}$ 是从 $N,AN,L_0$ 直接可算的必要条件。
2. 530 的 $\rho_{\rm cap}=2$，门外结构性不可行，门上秩钉为 2；与 575 合并得自由行扩展 no-go。
3. 这给出一个通用的"先算秩上界"的筛子；下一步对 530 之外的族计算 $\rho_{\rm cap}$。

## 等级与状态

- 引理 1、引理 2、530 结论：**[已证-纸面]**；
- 575 的引用按其原等级；
- 未 Lean；未用例子。

## 相关文件

- [530](530_p2_realization.md)、[575](../../../q1_false/feasibility_geometry/attempts/575_530_degenerate_complete.md)；
- [821](821_reliability_framework_v0.md)、[822](822_rank1_realization.md)、[823](823_rank_r_escape.md)。
