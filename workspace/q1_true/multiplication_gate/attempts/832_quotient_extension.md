# 832 饱和固定门的商空间扩展定理

## 目标

831 的精确版只说"$\operatorname{row}(AN)\subseteq\operatorname{row}(H_0)$ 时扩展只能冗余"。
本文把自由行问题压到商空间 $Q=\mathbb C^{1\times k}/S$（$S=\operatorname{row}(H_0)$），给出完整的判据 (Q)，
并得到两条结构性推论：一条自由行不可能非冗余；$m$ 条自由行最多新增 $m-1$ 维秩。

## 设定

固定门在成立侧完整可行且饱和：

$$\operatorname{row}(H_0)=\operatorname{row}(H_{A,0})=S,\quad \dim S=\rho,\quad \operatorname{rank}P_0(\lambda)=\rho\ \forall\lambda.$$

（由 831 的精确版：$\operatorname{rank}H_0=\rho$、$\operatorname{rank}P_0(0)=\rho$、$\operatorname{row}(AN)\subseteq S$ 推出。）

令 $Q=\mathbb C^{1\times k}/S$，$\pi$ 为商映射。对自由行矩阵 $R$ 定义

$$X=\pi(RN)\in\mathbb C^{m\times\dim Q},\qquad Y=\pi(RAN).$$

## 定理（商空间约化，[已证-纸面]）

$$\operatorname{rank}H=\rho+\operatorname{rank}X,\qquad
\operatorname{rank}P(\lambda)=\rho+\operatorname{rank}(\lambda X-Y).$$

且

$$(5a)\iff \operatorname{row}(Y)\subseteq\operatorname{row}(X),\qquad
(5b)\iff \operatorname{rank}(\lambda X-Y)=\operatorname{rank}X\ \forall\lambda.$$

合并（取 $\lambda=0$ 得 $\operatorname{rank}Y=\operatorname{rank}X$）得到完整判据

$$\boxed{(5a)\wedge(5b)\iff \operatorname{row}(X)=\operatorname{row}(Y)
\ \text{且}\ \operatorname{rank}(\lambda X-Y)=t\ \forall\lambda,\quad t:=\operatorname{rank}X.}\tag{Q}$$

**证明.** $H=\begin{bmatrix}H_0\\RN\end{bmatrix}$，其行空间为 $S+\operatorname{row}(RN)$，商掉 $S$ 后维数为 $\operatorname{rank}X$；
$P(\lambda)=\begin{bmatrix}P_0(\lambda)\\\lambda RN-RAN\end{bmatrix}$，$P_0(\lambda)$ 的行张成 $S$，商掉后为 $\lambda X-Y$。
行包含 $(5a)\iff S+\operatorname{row}(Y)\subseteq S+\operatorname{row}(X)\iff\operatorname{row}Y\subseteq\operatorname{row}X$（在 $Q$ 中）。
$(5b)$ 由维数加法直接得到。$\lambda=0$ 时 $\operatorname{rank}P(0)=\operatorname{rank}H$ 给 $\operatorname{rank}Y=\operatorname{rank}X$，
与行包含合起来即行空间相等。$\square$

## 推论 1：一条自由行不可能非冗余（[已证-纸面]）

$m=1$ 时 $X,Y$ 是单行。$t=0$ 即冗余；$t=1$ 时 $\operatorname{row}X=\operatorname{row}Y$ 给 $Y=cX$，
于是 $(\lambda X-Y)|_{\lambda=c}=0$，$(5b)$ 失败。故**饱和门加一条自由行没有非冗余完整扩展**。

## 推论 2：$m\ge t+1$（[已证-纸面]）

设 $\operatorname{rank}X=\operatorname{rank}Y=t$、行空间相同。写 $X=UV^{\mathsf T}$、$Y=AV^{\mathsf T}$（$U,A\in\mathbb C^{m\times t}$ 列满秩）。
则 $\operatorname{rank}(\lambda X-Y)=\operatorname{rank}(\lambda U-A)$。若 $m=t$，$U$ 可逆，
$\det(\lambda U-A)=\det U\cdot\det(\lambda I-U^{-1}A)$ 必有复根，$(5b)$ 失败。故 $m\ge t+1$。

这与 823 的 $q>r$ 一致：新增秩 $t$ 至少需要 $t+1$ 条自由行。

## 应用到 830

830 有 $\operatorname{row}(AN)=S$，故 $Y=\pi(RAN)=0$ 对任意 $R$。由 (Q)：$\operatorname{row}X=\operatorname{row}Y=0$ ⇒ $X=0$
⇒ $\operatorname{row}(RN)\subseteq S$。这正是 831 的结论（本文从商空间角度重证）。

## 下一步：$\mathcal E$ 与最小情形 $m=2,t=1$

定义

$$\mathcal E=\{(\pi(\ell N),\pi(\ell AN)):\ell\in\mathbb C^{1\times n}\}\subseteq Q\oplus Q.$$

每条自由行从 $\mathcal E$ 选一个点。最小非冗余情形 $m=2,t=1$：$X=uv^{\mathsf T}$、$Y=av^{\mathsf T}$（$v\in Q$，$u,a\in\mathbb C^2$），
(Q) 化为 $\operatorname{rank}(\lambda u-a)=1\ \forall\lambda\iff a\notin\operatorname{span}\{u\}$。

所以问题变成：**能否设计 $N,AN,L_0$，使 $\mathcal E$ 中的两个点满足 $a\notin\operatorname{span}u$ 当且仅当 $z=xy$？**
这需要在 $N,AN,L_0$ 的耦合上做文章，而不是再调 $W$ 的秩。

## 等级与状态

- 定理与两条推论：**[已证-纸面]**；
- 未 Lean；未用例子。

## 相关文件

- [831](831_saturated_extension_rigidity.md)、[830](830_rank1_W_gate.md)、[827](827_joint_rowspace_criterion.md)、[823](823_rank_r_escape.md)。
