# 最小阶功能观测器：需要咨询的四个具体问题

## 0. 问题

本问题是"最小阶功能观测器"的阶数最小化：给定 $(A,C)$ 与要估计的线性泛函 $L_0x$，求观测器的最少行数 $q$。文献中已有集合层面的刻画（例如"存在满足某些秩条件的子空间"），但没有关于 $q_{\min}$ 计算复杂度的结果；下面的四个问题是我在试图判定这个量时遇到的。

给定 $A\in\mathbb R^{n\times n}$、$C\in\mathbb R^{p\times n}$（$\operatorname{rank}C=p$）、$L_0\in\mathbb R^{r\times n}$（$\operatorname{rank}L_0=r$）。

令
$$L=\begin{pmatrix}L_0\\ R\end{pmatrix}\in\mathbb R^{q\times n},\qquad \operatorname{rank}L=q,\qquad \mathcal L=\operatorname{row}(L),\qquad \mathcal V=\operatorname{row}(\mathcal L).$$

记
$$\mathcal J=\operatorname{row}[C;CA],\qquad K=\ker[C;CA]\subseteq\mathbb R^n,\qquad d=\dim K .$$

**MIN-ROWS**：求最小的 $q$，使存在 $R$ 满足

$$\text{(5a)}\quad \operatorname{rank}[\mathcal LA;\ \mathcal L;\ CA;\ C]=\operatorname{rank}[\mathcal L;\ CA;\ C],$$
$$\text{(5b)}\quad \operatorname{rank}[\lambda\mathcal L-\mathcal LA;\ CA;\ C]=\operatorname{rank}[\mathcal L;\ CA;\ C]\qquad\forall\lambda\in\mathbb C.$$

已知 $q\ge r$（$L$ 满秩）。

---

## 1. 我推导的等价形式（请检查是否正确）

**(1.1)** $\text{(5a)}\iff \mathcal VA\subseteq\mathcal V+\mathcal J$。

**(1.2)** $\text{(5b)}\iff \mathcal V(\lambda I-A)+\mathcal J=\mathcal V+\mathcal J\ \forall\lambda$，且等价于

$$\dim\big((\lambda I-A)\mathcal V\cap\mathcal J\big)=\dim(\mathcal V\cap\mathcal J)-\dim(\mathcal V\cap E_\lambda^{\mathrm L})\qquad\forall\lambda,$$

其中 $E_\lambda^{\mathrm L}=\{v\in\mathbb C^{1\times n}:\ vA=\lambda v\}$ 是**左**特征空间（注意 $\mathcal V$ 是行空间）。

**(1.3)** 取 $N\in\mathbb R^{n\times d}$ 为 $K$ 的基，令
$$A'=(N^{\mathsf T}N)^{-1}N^{\mathsf T}AN,\qquad R_0=AN-NA',\qquad M=\mathcal LN,\qquad N'=\mathcal LR_0.$$
则
$$\text{(5b)}\iff\ker(\lambda M-MA'-N')=\ker M\qquad\forall\lambda .$$

**(1.4)** 由 (1.3)：写 $k=\operatorname{rank}M$、$M=UV^{\mathsf T}$（$U$ 为 $q\times k$、$V$ 为 $d\times k$，均满列秩）。方程
$$YV^{\mathsf T}=N'+MA'\qquad\big(\text{即 }N'=YV^{\mathsf T}-UV^{\mathsf T}A'\big)$$
关于 $Y$ 有解当且仅当
$$\ker V^{\mathsf T}\subseteq\ker(N'+MA')\ ;$$
该条件在 (5b) 成立时自动满足（(5b) 在 $\lambda=0$ 处给出 $\ker(MA'+N')=\ker M=\ker V^{\mathsf T}$）。**在方程有解的前提下**，
$$\text{(5b)}\iff \operatorname{rank}(\lambda U-Y)=k\qquad\forall\lambda .$$

*推导*：$\lambda M-MA'-N'=L(\lambda I-A)N=(\lambda U-Y)V^{\mathsf T}$（用 $YV^{\mathsf T}=N'+MA'$）；又 $V^{\mathsf T}$ 满行秩，故 $\ker((\lambda U-Y)V^{\mathsf T})=\ker V^{\mathsf T}\iff\ker(\lambda U-Y)=0$。

（注：在 $q\ge d$ 的随机测试里我曾见该方程"总可解"，那是退化现象——此时 $\operatorname{row}(LN)=\mathbb R^d$，包含关系自动成立；在 $q<d$ 的一般情形它不自动成立。）

---

## 2. 已确认的事实

**(a)** $q\ge\rho+1$，其中 $\rho=\operatorname{rank}(\mathcal LN)$。

*证明*：若 $q=\rho$，由 $\rho=\dim\mathcal V-\dim(\mathcal V\cap\mathcal J)$ 得 $\mathcal V\cap\mathcal J=0$，故 $\mathcal V+\mathcal J=\mathcal V\oplus\mathcal J$。定义线性映射 $\varphi:\mathcal V\to\mathcal V$，$v\mapsto v'$，其中 $vA=v'+j$（用 $\mathcal VA\subseteq\mathcal V+\mathcal J$ 的分解）。$\varphi$ 在 $\mathbb C$ 上有特征值 $\lambda$ 与特征向量 $v\ne0$，即 $vA=\lambda v+j$。于是
$$\dim\big((\lambda I-A)\mathcal V+\mathcal J\big)\le\dim(\lambda I-\varphi)\mathcal V+\dim\mathcal J\le(q-1)+j<q+j=\dim(\mathcal V+\mathcal J),$$
与 (1.2) 矛盾。$\square$

**(b)** 在 50 个精确验证的实例上观察到
$$q_{\min}=\max\big(r,\ \rho^*+1\big),\qquad \rho^*=\min_{\mathcal V\ \text{可行}}\operatorname{rank}(\mathcal VN).$$
没有证明，也没有反例。若这个公式成立，则 $q_{\min}$ 的计算就化为 $\rho^*$ 的计算。

**(c)** 存在 $\rho^*<\dim V$ 的实例（"中间层"）。一个精确证书：

$$A=\begin{pmatrix}-1&1&-1&0&1&1\\-1&1&0&-1&0&-1\\0&1&0&0&-1&-1\\1&1&1&1&1&-1\\1&-1&-1&1&0&0\\1&-1&0&-1&-1&0\end{pmatrix},\quad
C=\begin{pmatrix}0&1&0&-1&-1&1\\-1&0&0&0&0&0\end{pmatrix},\quad
L_0=\begin{pmatrix}0&-1&2/3&-1&-1&-1\end{pmatrix},$$

$$L=\begin{pmatrix}0&-1&2/3&-1&-1&-1\\0&1&0&1&1&-1\end{pmatrix}.$$

该实例：$n=6,\ p=2,\ r=1,\ d=2,\ \dim V=2$，$L$ 满足 (5a)(5b)，$\operatorname{rank}(\mathcal LN)=1$，故 $q_{\min}\le2<\dim V+1$。

**(d)** "最优解是坐标子空间"是**假**的。反例：

$$A=\operatorname{diag}(1,2,3,4,5,6),\qquad
C=\begin{pmatrix}1&2&1&1&0&1\\-1&0&0&2&-2&-2\end{pmatrix},\qquad
L_0=e_1,$$

$$L=\begin{pmatrix}e_1\\ u\end{pmatrix},\qquad u=(0,-1,-1,0,1,1).$$

逐条精确验证：$\operatorname{rank}L=2$；(5a) 成立；(5b) 中 $[\lambda L-LA;CA;C]$ 的所有 $5\times5$ 子式的 $\gcd$ 为常数（次数 0）；$d=2$、$\dim V=2$、$\operatorname{rank}(\mathcal LN)=1$。而**任何** $\mathcal V=\operatorname{span}\{e_i:i\in S\}$（$e_1\in S$）都不可行当 $|S|\le2$，故坐标最优 $q_{\text{coord}}=3>2=q_{\min}$。

---

## 3. 具体问题

### Q1（公式的证明或反例）

$q_{\min}=\max(r,\rho^*+1)$ 是否恒成立？

我试过：按 $\rho$ 分层（$\rho=0$ 层 = conditioned invariant，已证；$0<\rho<\dim V$ 的中间层已构造出证书；$\rho=\dim V$ 层是经典情形）。中间层的下界紧性我证不出来。

### Q2（一个独立子问题）

设 $E=\ker C\cap L_0^{\perp}$、$F=(E\cap K)\cap A^{-1}E$、$G=F\cap A^{-1}K$。求
$$L_{\max}=\max\big\{\dim L:\ L\subseteq F,\ A(L\cap G)\subseteq L\big\}.$$

我证明了两件事：可行族对**交**封闭（两个可行 $L$ 之交可行）；但对**并**不封闭（$\dim((L_1+L_2)\cap G)$ 可能大于 $\dim(L_1\cap G)+\dim(L_2\cap G)$）。若 $A(G)\subseteq F$ 则 $L_{\max}=\dim F$。

**问**：这个量有多项式算法吗？它是否是已知问题（例如某种"半不变子空间"/"conditioned invariance"的优化形式）？若是 NP-hard，有没有文献中的对应问题？

### Q3（坐标 vs 非坐标）

事实 (d) 说明最优 $\mathcal V$ 不必是坐标子空间。**问**：

是否存在一个定理，把任意可行 $\mathcal V$ 换成"接近坐标"的 $\mathcal V'$ 而维数不增？例如 $\mathcal V'=\mathcal V\cap W$（$W$ 为某个坐标块）、或 $\mathcal V'$ 为 $(\mathcal V+\mathcal J)$ 在某个商空间下的投影？

如果没有这样的定理，"Grassmannian 上的极值不落在环面不动点"这类现象在文献中有什么通用处理技术？

### Q4（铅笔判定）

由 (1.4)，(5b) 等价于：存在 $k$ 维子空间 $V\subseteq\mathbb R^d$，使方程 $YV^{\mathsf T}=N'+MA'$ 有解，且解 $(U,Y)$（$U$ 为 $q\times k$、$Y$ 为 $q\times k$）满足 $\operatorname{rank}(\lambda U-Y)=k$ 对所有 $\lambda$ 成立（$q\times k$ 铅笔无零点）。

**问**：这个"$\exists V$ 使仿射空间不被判别式簇包含"的判定，在文献中是否出现过？它是否可判定（多项式），或者已知属于某个困难类？

---

## 4. 数据

§2(c)、§2(d) 的实例都在正文中给出，可直接用有理数验证（所有矩阵元素为整数或分母为 3 的有理数）。

以上四个问题，若任一有已知结果或反例，请指出具体论文或构造。
