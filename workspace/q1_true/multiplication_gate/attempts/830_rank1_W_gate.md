# 830 rank-one $W$ 的 sound 乘法门（数据分离型）与两条可复用引理

## 目标

记录并核对 ChatGPT 提出的构造：**$\operatorname{rank}W=1$ 即可造出完整、无坏参数的 sound 乘法门**
（数据分离型，$q=r_0$）。并收入两条一般引理（图型 $\Gamma_V$ no-go、秩一泄漏可观测性判据）。

## 构造

$n=7$、$k=3$、$q=r_0=3$：

$$C=\begin{bmatrix}e_6^{\mathsf T}\\e_7^{\mathsf T}\end{bmatrix},\qquad
N=\begin{bmatrix}I_3\\0_{4\times3}\end{bmatrix},\qquad
A=\begin{bmatrix}
0&0&0&0&0&0&0\\
0&0&0&0&0&0&0\\
0&0&1&0&0&0&0\\
y&1&1&0&0&0&0\\
0&0&0&0&0&0&0\\
0&0&0&1&0&0&0\\
0&0&0&0&1&0&0
\end{bmatrix},$$

$$L_0=\begin{bmatrix}z&x&0&1&0&0&0\\ y&1&0&0&1&0&0\\ 0&0&1&0&0&0&0\end{bmatrix}.$$

则 $CA=\begin{bmatrix}e_4^{\mathsf T}\\e_5^{\mathsf T}\end{bmatrix}$，
$K_0=\ker[C;CA]=\operatorname{span}\{e_1,e_2,e_3\}=\operatorname{im}N$ ✓（$[C;CA]$ 秩 4，$N$ 秩 3，且 $[C;CA]N=0$）。

$$H_0=L_0N=\begin{bmatrix}z&x&0\\ y&1&0\\ 0&0&1\end{bmatrix},\qquad
H_{A,0}=L_0AN=\begin{bmatrix}y&1&1\\0&0&0\\0&0&1\end{bmatrix}.$$

记 $h_2=(y,1,0)$、$h_3=(0,0,1)$（$H_0$ 的第二、三行）。

$Z'=\operatorname{diag}(0,0,1)$，$AN-NZ'=e_4\,(y,1,1)$，故 $\operatorname{rank}W=1$（且 $w=(y,1,1)\ne0$ 恒成立）。

## 定理（[已证-纸面]）

$$\boxed{\text{q1 可行}\iff z=xy.}$$

**证明.**
- $s_0$：门上 $h_1=(z,x,0)=x h_2$，$H_{A,0}$ 的行属于 $\operatorname{span}\{h_2,h_3\}$，故 $s_0=2$；门外 $H_0$ 可逆，$s_0=3$。
- $\rho_{\rm cap}=2$：$\lambda N-AN$ 在 $\lambda=0$ 秩 2、$\lambda\ne0$ 秩 3，故最小值 2。
- 门外：$s_0=3>\rho_{\rm cap}=2$，由 824 的秩夹逼，任何 $L$（此处 $q=r_0$，无自由行）不可行。
- 门上：$\ker H_0=\operatorname{span}\{(1,-y,0)\}$，$H_{A,0}(1,-y,0)=0$，$(5a)$ 成立。
  $P(\lambda)$ 的三行在基 $(h_2,h_3)$ 下的系数矩阵
  $$B(\lambda)=\begin{bmatrix}\lambda x-1&-1\\ \lambda&0\\ 0&\lambda-1\end{bmatrix},$$
  三个二阶子式为 $\lambda$、$(\lambda x-1)(\lambda-1)$、$\lambda(\lambda-1)$：
  $\lambda=0$ 时第二式 $=1$，$\lambda=1$ 时第一式 $=1$，其余 $\lambda$ 时第三式 $\ne0$。
  故 $\operatorname{rank}P(\lambda)=2$ 对所有 $\lambda$，$(5b)$ 成立。$\square$

**等级**：纸面证明完整；脚本检查（$\lambda$ 抽样、矩阵秩）只作[初步验证]，不作依据。

## 定位

- 这是**数据分离型**门（$q=r_0=3$，没有自由行 $R$）：$x,y,z$ 在固定数据里，判定 $z=xy$。
- 它**没有**解决变量编码问题；若加自由行，门上仍有大量自由度（`H` 的额外行自动落在 $\Gamma_V$ 里）。
- 与 530 相比：同样数据分离，但这里 $\operatorname{rank}W=1$ 且 $W\ne0$，说明"$W=0$ 才安全"的直觉是错的；
  真正的分界是**变量入口**（$R$），不是 $W$ 的秩。

## 两条可复用引理

### 引理 B（图型 $\Gamma_V$ no-go，[已证-纸面]）

若 $D_V:=\{a:(0,a)\in\Gamma_V\}=\{0\}$，则 $\Gamma_V$ 是图，存在 $T$ 使 $A'=UT$；
于是 $P(\lambda)=U(\lambda I-T)V^{\mathsf T}$，在 $T$ 的特征值处掉秩 ⇒ $(5b)$ 失败。
故完整可行的一个必要条件是 $D_V\ne\{0\}$。

### 引理 C（秩一泄漏可观测性判据，[已证-纸面]）

设 $A'=UT+\beta d$（$U$ 列满秩、$T\in\mathbb C^{r\times r}$、$\beta\in\mathbb C^q$、$d\in\mathbb C^{1\times r}$）。则

$$\operatorname{rank}(\lambda U-A')=r\ \forall\lambda
\iff \beta\notin\operatorname{col}U\ \text{且}\ \operatorname{rank}\begin{bmatrix}d\\ dT\\ \vdots\\ dT^{r-1}\end{bmatrix}=r.$$

**证明.** $P=U(\lambda I-T)-\beta d$。若 $\beta=Uc$，则 $A'=U(T+cd)$，在 $T+cd$ 的特征值处掉秩。
若 $\beta\notin\operatorname{col}U$：$(\lambda U-A')v=0$ ⇒ 商去 $\operatorname{col}U$ 得 $dv=0$，再得 $(\lambda I-T)v=0$；
故掉秩 $\iff$ $T$ 有被 $d$ 杀掉的（广义）特征向量 $\iff$ 可观测矩阵不满秩。$\square$

这两条把"秩一泄漏为何能撑起门"讲清楚了：$\beta\notin\operatorname{col}U$ 提供垂直方向，$(d,T)$ 的可观测性保证该方向在每个 $\lambda$ 都能补秩。

## 与 827/829 的关系

- 827 的单行泄漏族（$L_0=0$）：$s_0=0$，$\rho_{\rm cap}=m$，$\Gamma_V$ 有 $D_V=\operatorname{span}\{e_1^{\mathsf T}V^{-\mathsf T}\}$，可行集由 $t\ne0$ 刻画；
- 829 的 $H$-通用性只对 $L_0=0$ 成立；
- 若取 $L_0=I_m$ 切片，则 $s_0=m$、秩被钉死，但那是另一族。
本文的 830 是**固定数据**门，不属于上述自由行族。

## 等级与状态

- 定理与引理 B/C：**[已证-纸面]**；
- 脚本：仅为[初步验证]；
- 未 Lean。

## 相关文件

- [530](530_p2_realization.md)（数据分离对照）、[827](827_joint_rowspace_criterion.md)、[829](829_single_leak_H_universal.md)；
- [824](824_rank_ceiling_530.md)（秩夹逼）。
