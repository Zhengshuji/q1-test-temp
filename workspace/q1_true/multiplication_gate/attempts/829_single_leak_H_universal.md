# 829 单行泄漏族是 $H$-通用的：任意秩 $r$ 的 $H$ 都可行，故 $H$-门不可能 sound

## 目标

分析 827 的单行泄漏族：算 $s_0,\rho_{\rm cap},\Gamma_V$，并证明一个强结论——
**该族中任意满列秩的 $H$ 都可实现**，因此任何只约束 $H$ 的门都可被绕过。

## 族（827）

$n=r+2$、$k=r$、$q=r+1$；$N=[I_r;0;0]$、$C=e_{r+2}^{\mathsf T}$，

$$A=\begin{bmatrix}J_r&0&0\\ e_1^{\mathsf T}&0&0\\ 0&1&0\end{bmatrix},\qquad
AN=NJ_r+W,\quad W=\begin{bmatrix}0\\ e_1^{\mathsf T}\\ 0\end{bmatrix},\ \operatorname{rank}W=1.$$

$K_0=\operatorname{im}N$，$CA=e_{r+1}^{\mathsf T}$。

## 三个边界量（[已证-纸面]）

- $L_0=0$，故 $s_0=\operatorname{rank}(L_0N)=0$。
- $\rho_{\rm cap}=\min_\lambda\operatorname{rank}(\lambda N-AN)=\min_\lambda\operatorname{rank}\begin{bmatrix}\lambda I_r-J_r\\ -e_1^{\mathsf T}\\ 0\end{bmatrix}=r$：
  $\lambda\ne0$ 时上块可逆；$\lambda=0$ 时上块的核为 $\operatorname{span}\{e_1\}$，被 $-e_1^{\mathsf T}$ 打掉。
- $\operatorname{row}(M)=\{(x,\ xJ_r+s\,e_1^{\mathsf T}):\ x\in\mathbb C^{1\times r},\ s\in\mathbb C\}$，故
  $$\Gamma_{I_r}=\{(u,a):\ a-uJ_r\in\operatorname{span}\{e_1^{\mathsf T}\}\},\qquad E_{I_r}=\mathbb C^{1\times r},\quad D_{I_r}=\operatorname{span}\{e_1^{\mathsf T}\}\ne0.$$

## 定理（$H$-通用性，[已证-纸面]）

对任意 $U\in\mathbb C^{(r+1)\times r}$ 满列秩，存在 $L$（$L_0=0$）使

$$H=LN=U,\qquad H_A=LAN=UJ_r+t\,e_1^{\mathsf T},$$

其中 $t\in\mathbb C^{r+1}$ 可任取在 $\operatorname{col}U$ 之外。

**构造.** 取 $t\notin\operatorname{col}U$，令 $L=[\,U\ \mid\ t\ \mid\ 0\,]$（按 $r,1,1$ 分块）。
则 $LN=U$，$LAN=UJ_r+t e_1^{\mathsf T}$。行条件 $(u_i,a_i)\in\Gamma_{I_r}$ 自动满足（$a_i-u_iJ_r=t_i e_1^{\mathsf T}$）。
$(5b)$：$P(\lambda)=U(\lambda I-J_r)-t e_1^{\mathsf T}$。$\lambda\ne0$ 时 $U(\lambda I-J_r)$ 秩 $r$；
$\lambda=0$ 时 $UJ_r$ 秩 $r-1$，而 $-t e_1^{\mathsf T}$ 提供 $\operatorname{col}U$ 之外的一个方向，故秩 $r$。$\square$

## 推论：$H$-门不可能 sound

若门条件只依赖 $H$（如 $r_1r_2=z$、$r_1=0$），则对任意 $U$ 违反该门的满列秩 $H=U$，定理给出可行解。
**故在该族中，任何只约束 $H$ 的门都可被绕过。**

这解释了为什么 598/601/613 的乘法门注定失败：一旦 $L_0=0$、$W$ 只有单行泄漏，$H$ 就完全自由。
$W=0$ 更糟（828：无正秩解）；$W\ne0$ 的自由度反而让 $H$ 任意。

## 边界与下一步

- 要限制 $H$，必须让 $L_0\ne0$（固定行给出 $s_0>0$ 与 $H$ 的前几行）；
- 但固定行一旦足够大到能约束门，变量就难以进入自由行——这正是 531/533 的接口问题；
- 开放：是否存在 $L_0\ne0$、$s_0<\rho_{\rm cap}$ 且 $H$-门 sound 的族？这是下一步要算的。

## 等级与状态

- 定理与推论：**[已证-纸面]**；未用例子；未 Lean。

## 相关文件

- [827](827_joint_rowspace_criterion.md)、[828](828_W0_unified_nogo.md)；
- [530](530_p2_realization.md)（$L_0\ne0$ 的对照）。
