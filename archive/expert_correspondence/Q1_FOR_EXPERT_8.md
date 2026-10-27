# MIN-ROWS：当前证明方案与待核查的环节

## 0. 问题

给定 $A\in\mathbb C^{n\times n}$、$C\in\mathbb C^{p\times n}$（$\operatorname{rank}C=p$）、$L_0\in\mathbb C^{r\times n}$（$\operatorname{rank}L_0=r$）。**求未知矩阵 $R$**，令

$$L=\binom{L_0}{R},\quad q=\operatorname{rank}L,\quad \mathcal V=\operatorname{row}(L),\quad \mathcal J=\operatorname{row}[C;CA],\quad j=\dim\mathcal J,\quad d=n-j,$$

满足

$$\text{(5a)}\ \operatorname{rank}[\mathcal LA;\mathcal L;CA;C]=\operatorname{rank}[\mathcal L;CA;C],\qquad \text{(5b)}\ \operatorname{rank}[\lambda\mathcal L-\mathcal LA;CA;C]=\operatorname{rank}[\mathcal L;CA;C]\ \ \forall\lambda\in\mathbb C,$$

并使 $q$ 最小。记

$$c=\dim(\mathcal V\cap\mathcal J),\quad c_0=\dim(S\cap\mathcal J)\ (S=\operatorname{row}L_0),\quad m=\max(c_0,1),\quad \rho=\operatorname{rank}(\mathcal VN),$$

其中 $N$ 是 $\ker[C;CA]$ 的基。

---

## 1. 已证的基础（每条附证明）

**定理 1**（交维数刻画）. 令 $F_\lambda=\{v:v(\lambda I-A)\in\mathcal J\}$（原像，不假定 $(\lambda I-A)$ 可逆）。则

$$(\lambda I-A)\mathcal V\cap\mathcal J=(\lambda I-A)(\mathcal V\cap F_\lambda),$$

$$(5b)\iff\dim(\mathcal V\cap F_\lambda)=\dim(\mathcal V\cap\mathcal J)\quad\forall\lambda\in\mathbb C.$$

*证明*. 包含关系由定义直得。$v\mapsto v(\lambda I-A)$ 在 $\mathcal V$ 上核为 $\mathcal V\cap E_\lambda^{\mathrm L}$（维数 $e_\lambda$），在 $\mathcal V\cap F_\lambda$ 上核相同。故

$$\dim\big((\lambda I-A)\mathcal V+\mathcal J\big)=(q-e_\lambda)+j-\big(\dim(\mathcal V\cap F_\lambda)-e_\lambda\big)=q+j-\dim(\mathcal V\cap F_\lambda),$$

与 $\dim(\mathcal V+\mathcal J)=q+j-\dim(\mathcal V\cap\mathcal J)$ 比较即得。$\square$

**定理 2**（商空间矩阵铅笔）. 令 $\pi:\mathbb C^{1\times n}\to\mathbb C^{1\times n}/\mathcal J$ 为商映射，$L$ 为 $\mathcal V$ 的行基。则

$$Q_{\mathcal V}(\lambda)=\lambda\,\pi(L)-\pi(LA)$$

是 $q\times d$ 铅笔，且

$$(5b)\iff\operatorname{rank}Q_{\mathcal V}(\lambda)=\rho\quad\forall\lambda.$$

*证明*. $\ker Q_{\mathcal V}(\lambda)=\mathcal V\cap F_\lambda$，故秩 $=q-\dim(\mathcal V\cap F_\lambda)$，用定理 1。$\square$

**定理 3.** 可行 $\mathcal V$ 满足 $\rho\le d$、$c\ge1$、$q\le d+c$。

*证明*. $c=\dim(\mathcal V\cap F_\lambda)\ge\max(0,q+j-n)=\max(0,q-d)$。$\square$

**定理 4.** $q\ge\rho+1$。

*证明*. 若 $q=\rho$ 则 $\mathcal V\cap\mathcal J=0$，$A$ 诱导 $\varphi:\mathcal V\to\mathcal V$；其特征向量 $v$ 满足 $(\lambda I-A)v\in\mathcal J$，矛盾。$\square$

**定理 5.** $q\ge\rho+\max(c_0,1)$。

*证明*. $\operatorname{rank}(L_0N)=r-c_0$（因 $\ker(L_0N)=S\cap\mathcal J$），秩次可加给出 $q\ge\rho+c_0$；与定理 4 合并。$\square$

**定理 6.** $q=d$ 且 $c=0$ 时不可行。

*证明*. $\mathcal V$ 是 $\mathcal J$ 的补空间，$\pi|_{\mathcal V}$ 同构，$\det Q_{\mathcal V}(\lambda)$ 首一，次数 $d$，必有根。$\square$

**定理 7.** $\rho^*=0\iff S\subseteq\mathcal J$ 且 $SA\subseteq\mathcal J$。

*证明*. $\rho=0\Rightarrow\mathcal V\subseteq\mathcal J$，$(5a)$ 给 $\mathcal VA\subseteq\mathcal J$，故 $S\subseteq\mathcal J$、$SA\subseteq\mathcal J$。反向取 $\mathcal V=S$。$\square$

**定理 8.** 在层 $\{\mathcal V:\mathcal V\supseteq S,\ \dim\mathcal V=q=d+m,\ \dim(\mathcal V\cap\mathcal J)=m\}$ 上：$\mathcal V+\mathcal J=\mathbb C^n$，故 $(5a)$ 自动；且 $\rho=d$，故 $(5b)$ 等价于 $Q_{\mathcal V}$ 的 $\binom{q}{d}$ 个 $d\times d$ 极大子式**无公共根**（最大公因式为常数）。

---

## 2. 当前的构造方案

取 $q=d+1$（即 $m=1$ 的情形），考虑**显式参数族**

$$\mathcal V=\operatorname{span}\{j_0\}\oplus W,\qquad j_0\in\mathcal J\setminus\{0\},\quad \dim W=d,\quad W\cap\mathcal J=0.$$

此时 $\dim(\mathcal V+\mathcal J)=d+j=n$，$(5a)$ 自动成立。

**定理 9.** 若 $j_0A\in\mathcal J$，则 $\mathcal V$ 不可行。

*证明*. 因 $j_0\in\mathcal J$，$\pi(j_0)=0$，故对 $x=aj_0+w$：

$$Q_{\mathcal V}(\lambda)x=a\big(-\pi(j_0A)\big)+\big(\lambda\pi(w)-\pi(wA)\big).$$

于是

$$Q_{\mathcal V}(\lambda)=\big[-\pi(j_0A)\ \big|\ \lambda\pi(W)-\pi(WA)\big].$$

若 $j_0A\in\mathcal J$，则第一列恒为零，$\operatorname{rank}Q_{\mathcal V}(\lambda)\le d-1<d=\rho$，由定理 2 知 $(5b)$ 失败。$\square$

**推论 10.** 若 $\mathcal J$ 在 $A$ 下不变（即 $\mathcal J A\subseteq\mathcal J$），则整个显式族都不可行。

---

## 3. 待证的反方向

要证：$j_0A\notin\mathcal J$ 时存在 $W$ 使 $\operatorname{rank}Q_{\mathcal V}(\lambda)=d\ \forall\lambda$。

把 $Q_{\mathcal V}(\lambda)$ 的 $d+1$ 列放在 $d$ 维商空间里，秩 $<d$ 当且仅当存在非零线性泛函在其上为零。写该泛函为 $\psi\circ\pi$（$\psi\in\mathcal J^\perp$），条件是

$$\boxed{\ \operatorname{rank}Q_{\mathcal V}(\lambda)<d\iff\exists\,0\ne\psi\in\mathcal J^\perp:\ \psi(j_0A)=0\ \text{且}\ \psi(wA)=\lambda\psi(w)\ \forall w\in W\ }$$

最后一式等价于 $W\subseteq\ker(\psi A-\lambda\psi)$。

**未证之处**：$\psi$ 跑遍整个 $\mathcal J^\perp$（连续族），而 $\dim\ker(\psi A-\lambda\psi)$ 随 $\psi$ 变化。若某个 $\psi$ 使该核的维数 $\ge d$，则它排除掉所有 $W$。这一步没有完成。

**可能的路线**：把 $\psi\mapsto\psi A$ 看作 $A$ 在 $\mathcal J^\perp$ 上的作用，其"特征行"只有有限多个（当 $\mathcal J^\perp$ 上该作用可对角化时），而 $\psi(j_0A)=0$ 是额外一个超平面条件，一般不同时满足。要用这条，需要 $\mathcal J^\perp$ 上 $A$-作用的具体结构。

---

## 4. 已推翻的公式（每个带反例）

**(4.1)** $q_{\min}=\max(r,\rho^*+1)$ 为假。$n=5$、$p=2$、$r=2$、$d=1$、$c_0=2$：

$$A=\begin{pmatrix}5&3&5&4&2\\0&1&3&0&6\\2&5&6&2&2\\3&6&4&0&6\\0&6&5&3&1\end{pmatrix},\quad
C=\begin{pmatrix}5&5&1&3&6\\6&0&4&4&1\end{pmatrix},\quad
L_0=\begin{pmatrix}1&0&0&0&-\frac{9869}{14034}\\0&1&0&0&\frac{2040}{2339}\end{pmatrix},$$

$q_{\min}=3$，$\rho^*=1$，$\max(r,\rho^*+1)=2$。（该例中 $\operatorname{rank}(L_0N)=0<r$，故旧公式违反定理 5。）

**(4.2)** $q_{\min}=d+\max(c_0,1)$ 为假。$A=0$、$C=(1,0,\dots,0)$、$L_0=C$：$q_{\min}=r$，而公式给 $n$。

**(4.3)** $\max(r+\varepsilon,\rho^*+m)$ 为假（22/63）。反例：$A$ 为 $4\times4$ 幂零 shift，$d=2$、$m=1$、$q_{\min}=3$、$\rho^*=1$。

**(4.4)** "$q=d$ 且 $c\ge1$ 不可行" 为假。$n=4$、$A=0$、$C=[I_3\mid0]$、$L_0=e_1$：$q=1=d$、$c=1$，$(5a)(5b)$ 都成立。

**(4.5)** "$\rho<d$ 只在退化 $A$" 为假。$A$ 为幂零 Jordan 块、$C=L_0=e_1$：$d=2$、$q=1$、$c=1$、$\rho=0<d$，且 $\mathcal J$ 不是 $A$-不变的。

---

## 5. 数值证据（非证明）

- 300 个随机整数实例（$n\in\{4,5\}$、$p,r\in\{1,2\}$）：**$q_{\min}=d+\max(c_0,1)$ 全部成立**；
- 显式族 $\operatorname{span}\{j_0\}\oplus W$：在 $j_0A\in\mathcal J$ 时 3/3 不可行，在 $j_0A\notin\mathcal J$ 时 5/5 可行；
- 退化 $A$（$A=0$、重特征值、rank 1）时 $q_{\min}$ 掉到 $r$。

---

## 6. 需要核查的地方

**Q1** 定理 2 的铅笔表述与定理 8 的"极大子式无公共根（最大公因式为常数）"是否正确？特别是：多个子式可以两两有公共根而无共同根，所以我认为判据必须是最大公因式而非两两结式——这个理解对吗？

**Q2** 定理 9 的证明是否有漏洞？我用了 $\pi(j_0)=0$（因 $j_0\in\mathcal J$）把 $j_0$ 那一列化为常数 $-\pi(j_0A)$。这一步看起来直接，但请核查：$Q_{\mathcal V}(\lambda)$ 的列对应 $\mathcal V$ 的基向量，行对应商空间坐标，$j_0$ 列是否真的与 $\lambda$ 无关。

**Q3** 推论 10 是否正确？即：$\mathcal J A\subseteq\mathcal J$ 时，对任意 $j_0\in\mathcal J$ 都有 $j_0A\in\mathcal J$，故显式族全失效。

**Q4** 反方向（$\S3$）的 $\psi$-条件是否等价于 $W\subseteq\ker(\psi A-\lambda\psi)$？我用的是 $\psi\circ\pi$ 形式的泛函，需要 $\psi\in\mathcal J^\perp$——这个参数化是否遗漏了某些泛函？

**Q5** 若反方向成立，则 $\mathcal J A\not\subseteq\mathcal J$ 时 $q_{\min}\le d+1$；结合定理 5 得 $q_{\min}\in[\rho^*+1,\ d+1]$。而 300/300 显示 $q_{\min}=d+1$（$m=1$ 时）。这个断言（$\mathcal J$ 非 $A$-不变 $\Rightarrow q_{\min}=d+1$）是否可信？有没有显然的反例？

**Q6** $\mathcal J A\subseteq\mathcal J$ 时显式族失效，此时 $q_{\min}$ 降到 $r$ 量级（$A=0$ 时确切为 $r$）。这条分支的正确刻画是什么？已知 $A=0$、重特征值、rank 1 都落在这里，但幂零 shift 有时落在有时期不落在。
