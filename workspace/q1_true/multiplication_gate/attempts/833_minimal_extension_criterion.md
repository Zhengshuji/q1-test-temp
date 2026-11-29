# 833 商空间判据下的最小非冗余扩展：$m=2,t=1$ 的精确条件

## 目标

在 832 的商空间框架里，把"两条自由行、新增秩 1"的扩展条件写成一个可检查的线性代数判据，
并说明它对门设计的要求。

## 设定

$Q=\mathbb C^{1\times k}/S$，$S=\operatorname{row}(H_0)=\operatorname{row}(H_{A,0})$，$\dim S=\rho$。
自由行经

$$\ell\longmapsto e(\ell):=(\pi(\ell N),\ \pi(\ell AN))\in Q\oplus Q$$

给出线性子空间 $\mathcal E=\operatorname{im}e$。

## 判据（$m=2,t=1$，[已证-纸面]）

取两条自由行 $\ell_1,\ell_2$，记 $e_i=(x_i,y_i)$。则 $t=1$ 且完整可行，当且仅当存在 $v\in Q\setminus\{0\}$ 与
$\alpha_i,\beta_i\in\mathbb C$，使

$$x_i=\alpha_i v,\qquad y_i=\beta_i v\quad(i=1,2),\qquad
\det\begin{bmatrix}\alpha_1&\alpha_2\\ \beta_1&\beta_2\end{bmatrix}\ne0.$$

**证明.** $t=1$ 且 $\operatorname{row}X=\operatorname{row}Y$ 迫使所有 $x_i,y_i$ 共线于某 $v$，写成上式。
(Q) 的秩条件化为 $\operatorname{rank}(\lambda\alpha-\beta)=1\ \forall\lambda$（$\alpha,\beta\in\mathbb C^2$），
即 $\beta\notin\operatorname{span}\{\alpha\}$，等价于该 $2\times2$ 行列式非零。$\square$

**充分条件（便于设计）**：若存在 $v\ne0$ 使 $(v,0)\in\mathcal E$ 且 $(0,v)\in\mathcal E$，
则取 $(\alpha_1,\beta_1)=(1,0)$、$(\alpha_2,\beta_2)=(0,1)$，行列式 $=1$，可行。

## 应用到 830

830 中 $\pi(AN)=0$，故 $\mathcal E\subseteq Q\oplus\{0\}$，$y_i=0$，行列式恒零；无 $m=2,t=1$ 扩展。与 831/832 一致。

## 对门设计的要求

要得到非冗余变量入口，门必须让 $\mathcal E$ 含"同一方向上的两个不同系数对"，最简的是

$$(v,0)\in\mathcal E,\qquad (0,v)\in\mathcal E.$$

这两条分别对应两个线性系统：

$$\exists\ell:\ \pi(\ell N)=v,\ \pi(\ell AN)=0;\qquad
\exists\ell':\ \pi(\ell'N)=0,\ \pi(\ell'AN)=v.$$

**设计目标**：让这两个系统在 $z=xy$ 时有公共解 $v\ne0$，而在 $z\ne xy$ 时无解（或方向不相容）。
等价地：$\mathcal E$ 的"垂直部分"$\mathcal E_0=\{(0,y)\in\mathcal E\}$ 与"水平部分"的像，只在门上相交于非零 $v$。

## 开放

- 是否存在 $N,AN,L_0$ 使上述相交条件 $\iff z=xy$？
- 若不存在，能否证明一个 no-go：饱和 + 门条件下 $\mathcal E_0\cap(\text{水平像})=0$？

## 等级与状态

- 判据与充分条件：**[已证-纸面]**；设计部分开放；未 Lean。

## 相关文件

- [832](832_quotient_extension.md)、[831](831_saturated_extension_rigidity.md)、[830](830_rank1_W_gate.md)、[827](827_joint_rowspace_criterion.md)。
