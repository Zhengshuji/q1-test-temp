# Q1 证明中未解决的技术问题

> 2026-10-24。本文自足，不依赖任何其他文件。内容是：问题的精确陈述、等价形式、
> 已证明的部分、以及**尝试证明 q1（计算 $q_{\min}$ 是否 NP-hard）时卡住的四个具体步骤**。

---

## 1. 问题

给定 $A\in\mathbb R^{n\times n}$、$C\in\mathbb R^{p\times n}$、$L_0\in\mathbb R^{r\times n}$。求最小的 $q$，使存在 $R\in\mathbb R^{(q-r)\times n}$，令 $\mathcal L=[L_0;R]$ 满足

$$(5a)\quad\operatorname{rank}\begin{pmatrix}\mathcal LA\\ \mathcal L\\ CA\\ C\end{pmatrix}=\operatorname{rank}\begin{pmatrix}\mathcal L\\ CA\\ C\end{pmatrix},
\qquad
(5b)\quad\operatorname{rank}\begin{pmatrix}\lambda\mathcal L-\mathcal LA\\ CA\\ C\end{pmatrix}=\operatorname{rank}\begin{pmatrix}\mathcal L\\ CA\\ C\end{pmatrix}\quad\forall\lambda\in\mathbb C .$$

记最小值 $q_{\min}$。问题是：**计算 $q_{\min}$ 是多项式可解还是 NP-hard。**

（来源：Fernando–Trinh–Jennings, IEEE TAC 55(5), 2010 的最小阶功能观测器问题。该文给出枚举子集的指数算法，未讨论复杂度。）

记 $\alpha_0=L_0N$（$N$ 为 $K=\ker[C;CA]$ 的基）。**可行性**要求 $\alpha_0\in\mathcal V$（见 §2），否则无解。
以下假设 $\operatorname{rank}L_0=r$（$L_0$ 行满秩）；否则 $q_{\min}$ 与 $\min\dim\mathcal V$ 不等，需另行陈述。

---

## 2. 等价形式

记
$$\mathcal V=\operatorname{row}(\mathcal L),\quad \mathcal J=\operatorname{row}[C;CA],\quad K=\ker[C;CA]=\mathcal J^\perp,\quad d=\dim K .$$

### 2.1 只依赖行空间

$(5a)$、$(5b)$ 在 $\mathcal L$ 的行变换下不变，故只依赖 $\mathcal V=\operatorname{row}\mathcal L$，且

$$q_{\min}=\min\{\dim\mathcal V:\ \operatorname{row}(L_0)\subseteq\mathcal V,\ (5a)\wedge(5b)\}.$$

### 2.2 $(5a)$

$$(5a)\iff \mathcal V A\subseteq\mathcal V+\mathcal J .$$

满足它的 $\mathcal V$ 对 $+$ 封闭（两个之和仍满足），故含 $K_0:=\operatorname{row}(L_0)$ 的极小元唯一，可由迭代算出。

### 2.3 $(5b)$

因为 $\operatorname{row}[\lambda\mathcal L-\mathcal LA;CA;C]=\mathcal V(\lambda I-A)+\mathcal J$ 且由 $(5a)$ 它包含于 $\mathcal V+\mathcal J$，所以

$$(5b)\iff \mathcal V(\lambda I-A)+\mathcal J=\mathcal V+\mathcal J\quad\forall\lambda,$$

再由秩–零化度。注意 $\mathcal V$ 是**行空间**，映射 $v\mapsto v(\lambda I-A)$ 的核是**左**特征空间
$$E_\lambda^{\mathrm L}:=\{v\in\mathbb C^{1\times n}:\ vA=\lambda v\},$$
而不是 $\ker(\lambda I-A)$（右特征空间）。于是 $\dim(\lambda I-A)\mathcal V=\dim\mathcal V-\dim(\mathcal V\cap E_\lambda^{\mathrm L})$，从而

$$\boxed{\ (5b)\iff \dim\big((\lambda I-A)\mathcal V\cap\mathcal J\big)=\dim(\mathcal V\cap\mathcal J)-\dim(\mathcal V\cap E_\lambda^{\mathrm L})\quad\forall\lambda\ }$$

即：$\mathcal V$ 每含一个左 $\lambda$-特征向量，它与 $\mathcal J$ 的交必须恰好掉一维。

### 2.4 压缩形式

令 $A'=(N^{\mathsf T}N)^{-1}N^{\mathsf T}AN$、$R_0=AN-NA'$、$M=\mathcal LN$、$N'=\mathcal LR_0$。则

$$(5b)\iff \ker(\lambda M-MA'-N')=\ker M\quad\forall\lambda .$$

### 2.5 对偶（$Z$）形式

令 $Z=\ker\binom{C}{\mathcal L}$（$n\times d$，此时 $d=n-p-q$）、$E=\ker C\cap L_0^\perp$。
（$CZ=0$、$\mathcal LZ=0$，故 $Z\subseteq\ker C$；可恢复性 $\operatorname{row}(L_0)\subseteq\operatorname{row}[C;\mathcal L]=Z^\perp$ 即 $Z\subseteq L_0^\perp$。）

- $(5a)$ 的 $Z$ 形式：由 $\operatorname{rank}[Z\ \ AZR_Z]=d$（$\operatorname{im}R_Z=\ker(CAZ)$）——该式等价于 $\operatorname{im}(AZR_Z)\subseteq\operatorname{im}Z$，而
  $\operatorname{im}(AZR_Z)=A\big(Z\cap\ker CA\big)=A(Z\cap K)$（用 $Z\subseteq\ker C$），故 $(5a)\iff A(Z\cap K)\subseteq Z$。
- $(5b)$ 的 $Z$ 形式：$\operatorname{rank}[(\lambda I-A)V\ \ Z]=\operatorname{rank}[V\ \ Z]$（$V$ 为 $K$ 的基），两边像分别是 $(\lambda I-A)K+Z$ 与 $K+Z$。注意
  $\dim(\lambda I-A)K=\dim K-\dim(K\cap E_\lambda)$（$E_\lambda=\ker(\lambda I-A)$，此处是列向量约定，用右特征空间），故
  $$\iff\dim((\lambda I-A)K\cap Z)=\dim(K\cap Z)-\dim(K\cap E_\lambda)\quad\forall\lambda .$$

又 $q=n-p-d$，最小化 $q$ 即最大化 $d$，于是

$$\boxed{\ q_{\min}=n-p-d_{\max},\qquad
d_{\max}=\max\Big\{\dim Z:\ Z\subseteq E,\ A(Z\cap K)\subseteq Z,\ \dim\big((\lambda I-A)K\cap Z\big)=\dim(K\cap Z)-\dim(K\cap E_\lambda)\ \forall\lambda\Big\}.}$$

---

## 3. 已证明的部分

### 引理 1（下界）

$$q\ \ge\ \rho+1,\qquad \rho:=\operatorname{rank}(\mathcal LN).$$

*证明*：反设 $q=\rho$。由 $\rho=\dim\mathcal V-\dim(\mathcal V\cap\mathcal J)$ 得 $\mathcal V\cap\mathcal J=0$。
由 $(5a)$ 有 $\mathcal VA\subseteq\mathcal V+\mathcal J$，于是映射
$$\varphi:\mathcal V\to\mathcal V,\qquad v\mapsto v'\ \text{（其中 }vA=v'+j,\ v'\in\mathcal V,\ j\in\mathcal J\text{）}$$
良定义（存在性来自 $(5a)$，唯一性来自 $\mathcal V\cap\mathcal J=0$）且线性。
于是 $(\lambda I-A)\mathcal V+\mathcal J=\{(\lambda-\varphi)v\}+\mathcal J$，故
$$\dim\big((\lambda I-A)\mathcal V+\mathcal J\big)\ \le\ \dim(\lambda-\varphi)\mathcal V+\dim\mathcal J
=\dim\mathcal V-\dim\ker(\lambda-\varphi)+\dim\mathcal J .$$
取 $\lambda$ 为 $\varphi$ 的任一复特征值，则 $\dim\ker(\lambda-\varphi)\ge1$，从而
$\dim\big((\lambda I-A)\mathcal V+\mathcal J\big)<\dim\mathcal V+\dim\mathcal J=\dim(\mathcal V+\mathcal J)$，与 $(5b)$（§2.3）矛盾。$\square$

> 这同时说明：$q=\rho$ 等价于 $\mathcal V\cap\mathcal J=0$，而后者会被"$\varphi$ 必有特征值"排除。

### 引理 2（$\rho^*=0$ 层封闭）

若存在解使 $\mathcal LN=0$，则 $L_0$ 本身是解，从而 $q_{\min}=r$。

*证明*：$\mathcal LN=0$ 即 $\mathcal V\subseteq K^\perp=\mathcal J$。由 $(5a)$，$K_0A\subseteq\mathcal VA\subseteq\mathcal V+\mathcal J=\mathcal J=\operatorname{row}(L_0)+\mathcal J$，故 $(5a)$ 对 $L_0$ 成立。又 $L_0N=0$（退化）时 $(5a)\Rightarrow(5b)$：此时 $\lambda L_0-L_0A\in\mathcal J$，而 $[\cdot\,;CA;C]$ 的行空间恰为 $\mathcal J$，秩恒为 $\dim\mathcal J$。$\square$

### 引理 3（可行族不是格）

存在满足 $A(Z_i\cap K)\subseteq Z_i$ 的 $Z_1,Z_2$，但 $Z_1+Z_2$ 不满足。例（$n=4$）：
$K=\operatorname{span}\{e_1,e_2\}$，$Ae_1=e_2$（其余为 $0$），$Z_1=\operatorname{span}\{e_3\}$，$Z_2=\operatorname{span}\{e_1-e_3\}$。

- $Z_i\cap K=0$，故 $A(Z_i\cap K)\subseteq Z_i$ 空真；
- $Z_1+Z_2=\operatorname{span}\{e_1,e_3\}$，$(Z_1+Z_2)\cap K=\operatorname{span}\{e_1\}$，而 $Ae_1=e_2\notin Z_1+Z_2$。

### 引理 4（坐标 + 对角只能退化）

设 $A$ 对角且特征值互异，$\mathcal J$ 为坐标子空间（支撑 $T$），$\mathcal V$ 为坐标子空间（支撑 $S$）。则 $(5b)\Rightarrow S\subseteq T$，即 $\mathcal V\subseteq\mathcal J$。

*证明*：$(\lambda_iI-A)\mathcal V=\operatorname{span}\{e_j:j\in S,\ j\ne i\}$，$\mathcal V\cap E_{\lambda_i}=\operatorname{span}\{e_i\}$（$i\in S$）。代入 §2.3 的恒等式得 $|(S\setminus\{i\})\cap T|=|S\cap T|-1$，即 $i\in T$，对一切 $i\in S$ 成立。$\square$

### 引理 5（顶部维数是单点）

若 $\dim Z=\dim E$ 且 $Z\subseteq E$，则 $Z=E$。故在最大维数处，代数可行集只有一个点；若该点不满足谱条件，就必须降维。

### 已知的界

$$\dim(\mathcal V^{\rm ci}_{\min})\ \le\ q_{\min}\ \le\ \dim V+1,$$

其中 $\mathcal V^{\rm ci}_{\min}$ 是含 $K_0$ 的极小 $(5a)$-子空间，$V=\langle\operatorname{row}R_0\rangle_{A'}$。
$\dim\mathcal V^{\rm ci}_{\min}$ 与 $\dim V$ 都可用迭代/闭包在 $O(n^3)$ 内算出；上界的构造（$q=\dim V+1$ 行）此处不重述。

---

## 4. 卡住的四个步骤

### 问题 A（层紧性：压缩）

对可达的 $\rho$ 定义

$$q(\rho)=\min\{\dim\mathcal V:\ \operatorname{rank}(\mathcal VN)=\rho,\ (5a)\wedge(5b)\},\qquad
\rho^*=\min\{\rho:\ q(\rho)<\infty\}.$$

**目标**：证明 $q(\rho^*)=\max(r,\rho^*+1)$。

- 已知：$\rho^*=0$ 时成立（引理 2）；$\rho^*=\dim V$ 时成立（构造）；
- 未知：$0<\rho^*<\dim V$（"中间层"）。这类实例存在（例：$n=6,p=2,r=1,\rho_0=0,\rho^*=1$，$q(1)=2$），但稀有。

**卡在哪**：设 $\mathcal V$ 是解，$\dim\mathcal V=q>\max(r,\rho+1)$，要构造更小的解 $\mathcal V'$。自然候选是取子空间 $\mathcal V'\subseteq\mathcal V$，但 $(5a)$ **不被子空间继承**：$\mathcal V A\subseteq\mathcal V+\mathcal J$ 推不出 $\mathcal V'A\subseteq\mathcal V'+\mathcal J$。找不到任何保持 $(5a)$、又把维数压到 $\rho+1$ 的构造。

（附：该压缩在**所有** $\rho$ 上是不成立的——$d=1$ 时存在层 $\rho=1$ 只能取 $q=3$ 而非 $2$；但该实例 $\rho^*=0$，不影响 $q_{\min}$。真正未定的是：压缩在 $\rho^*$ 层是否总成立。）

### 问题 B（一个子空间优化的复杂度）

$$L_{\max}=\max\{\dim L:\ L\subseteq E\cap K,\ A(L)\subseteq E,\ A(L)\cap K\subseteq L\}.$$

- $A(L)\subseteq E$ 是线性的（$L\subseteq A^{-1}E$）；
- $A(L)\cap K\subseteq L$ 不是格条件（与引理 3 同型的现象）。

问：$L_{\max}$ 是否多项式可算？

它决定下面的分解中的"代数部分"：

$$q_{\min}=r+\big(\dim(E\cap K)-L_{\max}\big)+\text{（谱条件额外要求的降维）}.$$

### 问题 C（固定维数的可行性）

对固定的 $k$，令

$$\mathcal A_k=\{\mathcal V\in\mathrm{Gr}(k,n):\ \operatorname{row}(L_0)\subseteq\mathcal V,\ \mathcal V A\subseteq\mathcal V+\mathcal J\},\qquad
\Sigma=\{\mathcal V:\ (5b)\ \text{成立}\}.$$

**目标**：判定 $\mathcal A_k\cap\Sigma\ne\varnothing$。

- $\Sigma$ 是开集（$Z$ 形式下是一个 resultant $\ne0$ 的条件）；
- 若 $\mathcal A_k$ 不可约，则 $\mathcal A_k\cap\Sigma=\varnothing$ 当且仅当该 resultant 在 $\mathcal A_k$ 上恒为零——一次多项式恒等判定即可。

问：$\mathcal A_k$ 是否不可约？若可约，其不可约分支数是否有多项式上界？

（数值：对已知解做小扰动，仍满足 $(5a)$ 的扰动中只有约 10–15% 满足 $(5b)$（两例分别为 14.6%、10.7%），说明 $\Sigma$ 在 $\mathcal A_k$ 上是真子集。）

### 问题 D（set cover 编码的障碍）

已知：**"选最小传感器集使 $(A,C_S,F)$ 功能可观测"是 NP-hard**（Zhang–Fernando–Darouach, IEEE TAC 2025；由 set cover 归约。Dey–Balachandran–Chatterjee, Automatica 2021 给出相近的 NP-complete 结果，关于结构可观测指数）。

那篇的构造：状态 $x_1..x_{r+p}$，自环，边 $(x_j,x_{r+i})$ 当 $j\in S_i$，每个状态配一个专用传感器；选传感器子集 $J$；证明 $J$ 覆盖 $\iff$ 功能可观测。

**障碍**：在该构造上取 $C=I$（全部专用传感器可用）时，本问题的 $q_{\min}=r$，与覆盖数无关。原因是 $C=I$ 时 $\mathcal J=\mathbb R^n$、$K=0$，$(5a)(5b)$ 自动满足。

问：是否存在该构造的变体，使"集合的选择"体现在 $\mathcal L$ 的行上（而不是 $C$ 的行上），从而使 $q_{\min}=1+$ 最小覆盖数？

---

## 5. 数值观察（仅供参照，非证明）

- 50 个随机可行实例上，$q_{\min}=\max(r,\rho^*+1)$ 成立 50/50；逐层紧性 52/53（唯一例外是 $\rho^*=0$ 的无害情形，引理 2）；
- 可达 $\rho$ 集合在 45 个实例上都是区间；
- 试过的结构族（对角、2×2 交换块、幂零 Jordan 块）全部落在默认分支 $q_{\min}=\dim V+1$；
- 对已知解做小扰动：仍满足 $(5a)$ 的比例约 2–85%，其中再满足 $(5b)$ 的约 10–100%（依实例）。
