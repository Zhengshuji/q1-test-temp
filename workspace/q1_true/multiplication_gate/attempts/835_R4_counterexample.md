# 835 反例：R4 不成立——区域 4 存在"非空但非稠密"的可行集

## 目标

否定 [STATUS](../STATUS.md) 的猜想 R4：

> 区域 4（$L_0\ne0$、$\operatorname{row}(AN)\not\subseteq\operatorname{row}(H_0)$）中，可行 $H$ 集要么空、要么 Zariski 稠密。

构造属于区域 4、$L_0\ne0$、$H_0\ne0$ 的反例：可行集非空，但其 Zariski 闭包是固定行仿射空间中的**真线性子簇**。
并指出它产生了一个非平凡的 sound $H$-门。

## 构造（[已证-纸面]，单例反例）

$n=5$、$k=3$、$q=3$、$r_0=1$：

$$A=\begin{bmatrix}
1&0&0&0&0\\0&0&0&0&0\\0&0&0&0&0\\1&1&0&0&0\\0&0&0&1&0
\end{bmatrix},\qquad
C=e_5^{\mathsf T},\qquad
L_0=e_1^{\mathsf T},\qquad
N=\begin{bmatrix}I_3\\0\\0\end{bmatrix}.$$

则 $CA=e_4^{\mathsf T}$，$K_0=\ker[C;CA]=\operatorname{span}\{e_1,e_2,e_3\}=\operatorname{im}N$ ✓。

$$AN=\begin{bmatrix}1&0&0\\0&0&0\\0&0&0\\1&1&0\\0&0&0\end{bmatrix},\qquad
H_0=H_{A,0}=(1,0,0),\qquad
S=\operatorname{span}\{(1,0,0)\},$$

而 $\operatorname{row}(AN)=\operatorname{span}\{(1,0,0),(1,1,0)\}\not\subseteq S$：属于区域 4，且 $H_0\ne0$。

## 精确可行集

自由行 $\ell_i=(a_i,b_i,c_i,s_i,t_i)$（$i=1,2$），记 $a,b,c,s\in\mathbb C^2$。则

$$H=\begin{bmatrix}1&0&0\\ a_1&b_1&c_1\\ a_2&b_2&c_2\end{bmatrix},\qquad
H_A=\begin{bmatrix}1&0&0\\ a_1+s_1&s_1&0\\ a_2+s_2&s_2&0\end{bmatrix}.$$

**断言**：$(5a)\wedge(5b)\iff c=0$ 且 $\det[b,s]\ne0$。

**证明.**
- $(5b)$ 在 $\lambda=0$ 给 $\operatorname{rank}H_A=\operatorname{rank}H$；由 $(5a)$ 得 $\operatorname{row}H_A=\operatorname{row}H$。
- $H_A$ 的行都在 $\operatorname{span}\{e_1,e_2\}$ 中，故 $\operatorname{row}H$ 也在其中，于是 $c=0$（否则 $e_3$ 方向使 $\operatorname{rank}$ 不匹配）。
- 若 $\operatorname{rank}H=1$：$b=0$，行空间为 $\operatorname{span}\{e_1\}$；由行空间相等得 $s=0$，于是 $H_A=H$，$P(1)=0$，$(5b)$ 失败。
- 故 $\operatorname{rank}H=2$，即 $b\ne0$。此时 $\operatorname{row}H=\operatorname{span}\{e_1,b\}=\mathbb C^{1\times2}$（第三坐标为 0），$(5a)$ 自动成立。
  在基 $(e_1,e_2)$ 下 $P(\lambda)$ 的系数矩阵为
  $$B(\lambda)=\begin{bmatrix}\lambda-1&0\\ (\lambda-1)a_1-s_1&\lambda b_1-s_1\\ (\lambda-1)a_2-s_2&\lambda b_2-s_2\end{bmatrix}.$$
  $\lambda=1$ 时秩 2 $\iff\det[b,s]\ne0$（第一行消失）；$\lambda\ne1$ 时第一行给出 $e_1$ 方向，
  而 $s\not\parallel b$ 保证某个第二坐标 $\lambda b_i-s_i\ne0$。故 $(5b)\iff\det[b,s]\ne0$。$\square$

因此

$$\pi_H(\mathcal X_{\rm feas})=\left\{\begin{bmatrix}1&0&0\\ a_1&b_1&0\\ a_2&b_2&0\end{bmatrix}:\ a\in\mathbb C^2,\ b\in\mathbb C^2\setminus\{0\}\right\},$$

其 Zariski 闭包是

$$T=\{H:\ H_{1,*}=(1,0,0),\ H_{23}=H_{33}=0\},\qquad \dim T=4<6=\dim\{H:H_{1,*}=(1,0,0)\}.$$

**可行集非空但非稠密**；R4 为假。

## sound $H$-门

所有可行 $H$ 都满足 $H_{23}=H_{33}=0$，故 $g(H)=H_{23}$ 在可行集上恒零，但在整个固定行仿射空间上不恒零。
这是一个**非平凡的 sound $H$-门**（线性门，不是乘法门，也未解决变量编码）。

## 结构教训：特殊谱点

本例中固定铅笔

$$P_0(\lambda)=\lambda H_0-H_{A,0}=(\lambda-1)(1,0,0)$$

在 $\lambda=1$ **掉秩**（$\Sigma_0=\{1\}$）。自由行必须在该点补足秩，而补秩方式恰好迫使 $c=0$。
这解释了为什么 832 的商空间定理不能直接套用（它假设 $P_0$ 恒秩 $\rho$），也说明：

> 区域 4 的闭包形状由**固定铅笔的降秩谱点 $\Sigma_0$** 控制，而不是只由非饱和性控制。

## 下一步（参数无关）

研究 $\Sigma_0=\{\lambda:\operatorname{rank}P_0(\lambda)<\operatorname{rank}H_0\}$ 与可行 $H$ 闭包的关系：
$\Sigma_0$ 的大小/位置是否决定闭包是全空间、真子簇还是空集。这是参数无关的分类问题。

## 等级与状态

- 反例与可行集刻画：**[已证-纸面]**（单例；断言对全部自由行成立，脚本仅抽查）；
- 未 Lean。

## 相关文件

- [827](827_joint_rowspace_criterion.md)、[831](831_saturated_extension_rigidity.md)、[832](832_quotient_extension.md)、
  [834](834_non_saturated_counterexample.md)、[STATUS](../STATUS.md)。
