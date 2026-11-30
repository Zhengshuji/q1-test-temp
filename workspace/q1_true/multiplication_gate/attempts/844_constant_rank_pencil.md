# 844 常秩铅笔的正确形式：$P_0$ 必须进入，Segre 只是特例

## 目标

核对"常秩 = 与 Segre 纤维交维数恒定"的提案：
$$\operatorname{rank}(\lambda X-Y)=\dim F-\dim(F\cap\Gamma_\lambda),\qquad \Gamma_\lambda=\{(x,\lambda x)\}.$$
这个恒等式本身正确，但它只描述**下块** $\lambda X-Y$。q1 的条件是
$\operatorname{rank}[P_0(\lambda);\lambda X-Y]=\operatorname{rank}[H_0;X]$，
$P_0(\lambda)$ 不能丢。835 就是丢 $P_0$ 会误判的例子。

## 恒等式（下块，[已证-纸面]）

设 $F\le Q\oplus Q$，$\dim F=d$，取基 $(x_i,y_i)$ 组成 $X,Y$。则
$$D_\lambda:=\lambda X-Y: F\to Q,\quad (x,y)\mapsto \lambda x-y,$$
$$\operatorname{rank}D_\lambda=d-\dim\ker D_\lambda=d-\dim(F\cap\Gamma_\lambda).$$
所以"下块常秩 $\rho$" $\iff$ $\dim(F\cap\Gamma_\lambda)=d-\rho$ 对一切 $\lambda$。

## 但 q1 的条件不是下块常秩

$(5b)$ 要求
$$\operatorname{rank}\begin{bmatrix}P_0(\lambda)\\\lambda X-Y\end{bmatrix}
=\operatorname{rank}\begin{bmatrix}H_0\\X\end{bmatrix}=:\rho_0 .$$
即
$$\boxed{\dim\big(P_\lambda+D_\lambda(F)\big)=\rho_0,\qquad P_\lambda:=\operatorname{row}P_0(\lambda).}$$
下块常秩只是 $P_\lambda=0$ 且 $\rho_0=d$ 的特例。

**835 的反例**：$S=\operatorname{span}\{e_1\}$，$S_*=0$，$P_0(\lambda)=(\lambda-1)e_1$。
取可行见证的自由行 $\ell_1=e_2$、$\ell_2=e_4$，则
$$x_1=\ell_1N=(0,1,0),\ y_1=\ell_1AN=0;\qquad x_2=\ell_2N=0,\ y_2=\ell_2AN=(1,1,0),$$
故 $F=\operatorname{span}\{(0,1,0\,|\,0,0,0),\ (0,0,0\,|\,1,1,0)\}$（$Q=\mathbb C^3$，坐标 $x\,|\,y$），$d=2$。
- $\Gamma_0=\{(x,0)\}$，$F\cap\Gamma_0=\operatorname{span}\{(0,1,0\,|\,0,0,0)\}$，维数 1，故 $\operatorname{rank}D_0=1$；
- 但 $\rho_0=\operatorname{rank}[H_0;X]=2$，而 $P_0(0)=-e_1$ 补上了缺的一维：
  $\operatorname{rank}[P_0(0);D_0]=2$。

所以"$\mathbb P(F)\cap\Sigma_{\rm fin}=\varnothing$"（$\dim F=\rho$ 时的 Segre 判据）**不是** q1 的条件；它只对应 $P_0=0$ 的退化情形。

## 修正后的判据

固定门可行，$S_*=\bigcap_\lambda P_\lambda$，$S=\operatorname{row}H_0$。对 $F\le\mathcal E_*$，记 $X_S=\pi_S(X)$、$Y_S=\pi_S(Y)$（模 $S$）。则：

1. **一般谱点**（$\lambda\notin\sigma(M_0)$，此时 $P_\lambda=S$）：
   $$\operatorname{rank}(\lambda X_S-Y_S)=\operatorname{rank}X_S\qquad\forall\lambda\notin\sigma(M_0).$$
   这是一条**常秩铅笔**条件。
2. **特殊谱点**（$\mu\in\sigma(M_0)$）：
   $$\dim\big(P_\mu+D_\mu(F)\big)=\rho_0,$$
   有限个条件（842：$|\sigma(M_0)|\le r_0$）。

第 1 条是新的结构入口：常秩铅笔。由 Kronecker 标准形，$\lambda X_S-Y_S$ 在 $\mathbb C$ 上常秩
$\iff$ 它没有有限特征值，即其 Kronecker 形只含**右奇异块与无穷块**（无有限正则块）。
835 的 $2\times2$ 铅笔就是一个右奇异块。

## 对"Segre 方向"的修正

- 正确的对象不是 $\mathbb P(F)\cap\Sigma_{\rm fin}$，而是"$\lambda X_S-Y_S$ 的 Kronecker 形无有限正则部分"；
- Segre 交维数恒定的提法只在 $P_0=0$、$S=0$ 时与 q1 重合；
- 若要保留 Grassmannian 语言，应研究
  $$\mathfrak G_{\rho,d}=\{F\le\mathcal E_*:\ \lambda X_S-Y_S\text{ 常秩},\ \text{且每个 }\mu\in\sigma(M_0)\text{ 处 }(2)\text{ 成立}\},$$
  而不是"$F$ 与 Segre 纤维交维数恒定"。

## 一个直接的结构性推论（[已证-纸面]）

若 $\operatorname{rank}X_S=m$（$X_S$ 行满秩，$m=\dim F$ 的投影维数），则 $\lambda X_S-Y_S$ 常秩
$\iff$ $Y_S=T X_S$ 且 $T$ 无特征值——在 $\mathbb C$ 上不可能（$T$ 是方阵）。
所以常秩实现**必须**有 $\operatorname{rank}X_S<m$，即 $X$ 在 $S$ 商空间中有核方向。
这正是 838 的 $\eta_B\ge1$ 在常秩语言下的对应：核方向必须与 $D$ 相交。

## 等级与状态

- 恒等式、835 核对、修正判据：**[已证-纸面]**；
- Kronecker 常秩分类为引用（标准形理论），本文只用"无有限特征值"这一必要条件；
- 未 Lean。

## 相关文件

- [841](841_minimal_quotient.md)、[842](842_finite_spectrum.md)、[843](843_two_quotients.md)、[838](838_necessary_conditions.md)、[835](835_R4_counterexample.md)。
