# 837 固定行秩预算与联合关系 $\mathcal E_S$（参数无关）

## 目标

把 ChatGPT 提出的两个参数无关对象落成定义与定理，并核对三个已有例子：

- **秩预算**：$\max\{s_0,\ q-(n-k)\}\le r\le\rho_{\rm comp}$；
- **联合关系** $\mathcal E_S=\{(\pi(\ell N),\pi(\ell AN))\}$，以及 $X_S,D_S,\eta_S$。

## 设定

$K_0=\ker[C;CA]=\operatorname{im}N$，$\dim K_0=k$；$L=[L_0;R]$ 行满秩，$q=r_0+m$。
$H=LN$、$H_A=LAN$、$P(\lambda)=\lambda H-H_A=L(\lambda N-AN)$。
$H_0=L_0N$、$H_{A,0}=L_0AN$，$S=\operatorname{row}(H_0)$，$Q=\mathbb C^{1\times k}/S$，$\pi$ 为商映射。

$$\mathcal E_S=\{(\pi(\ell N),\pi(\ell AN)):\ell\in\mathbb C^{1\times n}\}\subseteq Q\oplus Q,$$
$$X_S=\{x\in Q:(x,0)\in\mathcal E_S\},\qquad D_S=\{y\in Q:(0,y)\in\mathcal E_S\},\qquad \eta_S=\dim(X_S\cap D_S).$$

## 定理（秩预算，[已证-纸面]）

记 $s_0=\dim(\operatorname{row}H_0+\operatorname{row}H_{A,0})$，

$$\kappa_m(\lambda)=\min\{\operatorname{rank}P_0(\lambda)+m,\ \operatorname{rank}(\lambda N-AN)\},\qquad
\rho_{\rm comp}=\min_\lambda\kappa_m(\lambda).$$

若存在完整可行解，$r=\operatorname{rank}H$，则

$$\boxed{\max\{s_0,\ q-(n-k)\}\ \le\ r\ \le\ \rho_{\rm comp}.}$$

**证明.**
- 下界 1：$(5a)$ 给 $\operatorname{row}H_A\subseteq\operatorname{row}H$，故 $\operatorname{row}H_0+\operatorname{row}H_{A,0}\subseteq\operatorname{row}H$，$s_0\le r$。
- 下界 2：$\operatorname{rank}(LN)\ge\operatorname{rank}L-\dim\ker N=q-(n-k)$（Sylvester）。
- 上界：$P(\lambda)=\begin{bmatrix}P_0(\lambda)\\R(\lambda N-AN)\end{bmatrix}$，故
  $\operatorname{rank}P(\lambda)\le\operatorname{rank}P_0(\lambda)+m$ 且 $\le\operatorname{rank}(\lambda N-AN)$；
  可行性给 $r=\operatorname{rank}P(\lambda)$ 对一切 $\lambda$，取 $\min_\lambda$。$\square$

**判据**：下界 $>$ 上界 ⇒ 可行集为空；相等 ⇒ 秩被钉死；有间隙 ⇒ 才可能有非冗余扩展。

## 三个例子的核对（[已证-纸面]）

| 量 | 830 | 834（修正版）| 835 |
|---|---|---|---|
| $n,k,q,r_0,m$ | 7,3,3,3,0 | 3,2,2,1,1 | 5,3,3,1,2 |
| $s_0$ | 2 | 0 | 1 |
| $q-(n-k)$ | $-1$ | $1$ | $1$ |
| $\rho_{\rm comp}$ | 2 | 0 | 2 |
| 预算 $[r_{\min},r_{\max}]$ | $[2,2]$ | $[1,0]$（空）| $[1,2]$ |
| $\mathcal E_S$ | $Q\oplus0$ | 恒等图的 $\{(x,x)\}$ | $Q\oplus\operatorname{span}\{\bar e_2\}$ |
| $D_S$ | 0 | 0 | $\operatorname{span}\{\bar e_2\}$ |
| $\eta_S$ | 0 | 0 | 1 |

- 830：$r$ 被钉在 2，$\mathcal E_S=Q\oplus0$ ⇒ 自由行不能增加 $H$ 的行空间；与 831 一致。
- 834：预算 $[1,0]$ 为空，直接判死（不必写 $\lambda=1$ 的细节）。
- 835：预算 $[1,2]$ 有间隙；$\mathcal E_S$ 有多值方向（$\eta_S=1$），但 $\operatorname{row}X=\operatorname{row}Y\subseteq\operatorname{span}\{\bar e_2\}$ 强制 $H_{23}=H_{33}=0$。

## 精确改写（IC）

对 $m$ 条自由行取 $(x_i,y_i)\in\mathcal E_S$，组成 $X,Y$。定义 $\mathcal I_m$ 为满足

$$\operatorname{row}\begin{bmatrix}H_{A,0}\\Y\end{bmatrix}\subseteq\operatorname{row}\begin{bmatrix}H_0\\X\end{bmatrix},
\qquad
\operatorname{rank}\begin{bmatrix}P_0(\lambda)\\\lambda X-Y\end{bmatrix}=\operatorname{rank}\begin{bmatrix}H_0\\X\end{bmatrix}\ \forall\lambda$$

的 $(X,Y)$ 集合。则

$$\pi_H(\mathcal X_{\rm feas})=\left\{\begin{bmatrix}H_0\\X\end{bmatrix}:\exists Y,\ (X,Y)\in\mathcal I_m\right\},$$

这是原可行集的**等价重写**，把实现约束压到固定线性空间 $\mathcal E_S$。

## 下一步（参数无关）

1. 用 RB 预算先筛：下界 $>$ 上界直接判死；
2. 分类 $\mathcal E_S$ 的图型/多值型（$\eta_S$ 是否为 0），以及 $X_S\cap D_S$ 的作用；
3. 在预算有间隙且 $\mathcal E_S$ 多值时，检查全部谱点的**共同补秩**（不只 $\rho_{\rm comp}$ 的最小值）；
4. 最后才算消去理想。

## 等级与状态

- RB 定理、$\mathcal E_S$ 的定义与三例核对：**[已证-纸面]**；
- 未 Lean；三例的矩阵计算是纸面一步，未用采样。

## 相关文件

- [827](827_joint_rowspace_criterion.md)、[831](831_saturated_extension_rigidity.md)、[832](832_quotient_extension.md)、
  [834](834_non_saturated_counterexample.md)、[835](835_R4_counterexample.md)。
