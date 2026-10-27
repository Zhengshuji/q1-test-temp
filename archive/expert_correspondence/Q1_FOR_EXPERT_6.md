# MIN-ROWS：已证结果、反例、核心猜想与具体问题（第二版）

> 本版按专家审阅意见修正：撤回原定理 6、定理 9；为原定理 2 补假设；采纳恒等式 $\operatorname{rank}(L_0N)=r-c_0$；把核心缺口定位为单一命题 $\rho=d$。

## 0. 问题

给定 $A\in\mathbb C^{n\times n}$、$C\in\mathbb C^{p\times n}$（$\operatorname{rank}C=p$）、$L_0\in\mathbb C^{r\times n}$（$\operatorname{rank}L_0=r$）。**求未知矩阵 $R$**，令

$$L=\binom{L_0}{R},\quad q=\operatorname{rank}L,\quad\mathcal V=\operatorname{row}(L),\quad\mathcal J=\operatorname{row}[C;CA],\quad j=\dim\mathcal J,\quad d=n-j,$$

满足

$$\text{(5a)}\ \operatorname{rank}[\mathcal LA;\mathcal L;CA;C]=\operatorname{rank}[\mathcal L;CA;C],\qquad \text{(5b)}\ \operatorname{rank}[\lambda\mathcal L-\mathcal LA;CA;C]=\operatorname{rank}[\mathcal L;CA;C]\ \forall\lambda\in\mathbb C,$$

并使 $q$ 最小。记

$$c=\dim(\mathcal V\cap\mathcal J),\quad c_0=\dim(\operatorname{row}(L_0)\cap\mathcal J),\quad \rho=\operatorname{rank}(\mathcal VN)\ (N\ \text{为}\ \ker[C;CA]\ \text{的基}).$$

---

## 1. 已证

**定理 1.** 定义 $F_\lambda=\{v\in\mathbb C^{1\times n}:v(\lambda I-A)\in\mathcal J\}$（线性映射 $v\mapsto v(\lambda I-A)$ 对 $\mathcal J$ 的**原像**，不假定 $\lambda I-A$ 可逆）。则

$$(\lambda I-A)\mathcal V\cap\mathcal J=(\lambda I-A)(\mathcal V\cap F_\lambda),$$

从而

$$(5b)\iff\dim(\mathcal V\cap F_\lambda)=\dim(\mathcal V\cap\mathcal J)\quad\forall\lambda\in\mathbb C .$$

*证明*：包含关系两个方向由定义直接得到。维数：$v\mapsto v(\lambda I-A)$ 在 $\mathcal V$ 上的核为 $\mathcal V\cap E_\lambda^{\mathrm L}$，维数 $e_\lambda$，故 $\dim((\lambda I-A)\mathcal V)=q-e_\lambda$；同一映射限制在 $\mathcal V\cap F_\lambda$ 上核仍是 $\mathcal V\cap E_\lambda^{\mathrm L}$，故

$$\dim\big((\lambda I-A)\mathcal V\cap\mathcal J\big)=\dim(\mathcal V\cap F_\lambda)-e_\lambda,$$

$$\dim\big((\lambda I-A)\mathcal V+\mathcal J\big)=(q-e_\lambda)+j-\big(\dim(\mathcal V\cap F_\lambda)-e_\lambda\big)=q+j-\dim(\mathcal V\cap F_\lambda),$$

与 $\dim(\mathcal V+\mathcal J)=q+j-\dim(\mathcal V\cap\mathcal J)$ 相等即得。$\square$

**定理 2.** 若 $A$ 在 $\mathbb C$ 上可对角化，$f_1,\dots,f_n$ 为左特征向量基，则在 $\lambda\notin\sigma(A)$ 时

$$F_\lambda=\mathcal J D_\lambda,\qquad D_\lambda=\operatorname{diag}\big((\lambda-\lambda_i)^{-1}\big).$$

$\lambda\in\sigma(A)$ 时公式不适用，须回到原像定义（此时 $\dim F_\lambda$ 可能大于 $j$）。

*说明*：$\{D_\lambda\}$ 是**一维参数曲线**，不是整个对角环面轨道。

**定理 3.** 可行 $\mathcal V$ 满足

$$\rho\le d,\qquad c\ge1,\qquad q\le d+c .$$

*证明*：由定理 1，$c=\dim(\mathcal V\cap F_\lambda)$；$F_\lambda$ 为 $j$ 维，故 $c\ge\max(0,q+j-n)=\max(0,q-d)$。$\square$

**定理 4.** $q\ge\rho+1$。

*证明*：若 $q=\rho$，则 $\mathcal V\cap\mathcal J=0$，$A$ 诱导 $\varphi:\mathcal V\to\mathcal V$；其特征值 $\lambda$ 与特征向量 $v$ 给 $(\lambda I-A)v\in\mathcal J$，故 $\dim((\lambda I-A)\mathcal V+\mathcal J)\le(q-1)+j<q+j$，与 $(5b)$ 矛盾。$\square$

**定理 5.** $q\ge\rho+\max(c_0,1)$。

*证明*：$\operatorname{rank}(\mathcal VN)\le\operatorname{rank}(L_0N)+\operatorname{rank}(RN)\le r_0+(q-r)$，其中 $r_0=\operatorname{rank}(L_0N)$。而 $\ker(L_0N)=\operatorname{row}(L_0)\cap\mathcal J$，故 $r_0=r-c_0$，代入得 $q\ge\rho+c_0$。与定理 4 合并即得。$\square$

**定理 6.** 若 $q=d$ 且 $c=0$（$\mathcal V$ 是 $\mathcal J$ 的补空间），则 $\mathcal V$ 不可行。

*证明*：此时 $\pi:\mathbb C^n\to\mathbb C^n/\mathcal J$ 限制在 $\mathcal V$ 上是同构，$T_\lambda=\pi\circ(\lambda I-A)\circ\iota$ 是 $d\times d$ 铅笔，$\det T_\lambda=\det(\pi|_{\mathcal V})\cdot\det(\lambda I_{\mathcal V}-\Lambda_{\mathcal V})$ 是首一多项式，必有根，故存在 $\lambda$ 使 $\dim(\mathcal V\cap F_\lambda)>0=c$。$\square$

---

## 2. 一个精确反例

$$q_{\min}=\max(r,\rho^*+1)\quad\textbf{为假}$$

**反例**：$n=5$、$p=2$、$r=2$、$d=1$、$c_0=2$（$L_0\subseteq\mathcal J$）：

$$A=\begin{pmatrix}5&3&5&4&2\\0&1&3&0&6\\2&5&6&2&2\\3&6&4&0&6\\0&6&5&3&1\end{pmatrix},\quad
C=\begin{pmatrix}5&5&1&3&6\\6&0&4&4&1\end{pmatrix},\quad
L_0=\begin{pmatrix}1&0&0&0&-\frac{9869}{14034}\\0&1&0&0&\frac{2040}{2339}\end{pmatrix}.$$

$$q_{\min}=3,\qquad\rho^*=1,\qquad\max(r,\rho^*+1)=2 .$$

该反例中 $\operatorname{rank}(L_0N)=0<r$，故旧公式**违反定理 5**——其失败是必然的。

---

## 3. 已撤回的论断

| 原论断 | 撤回原因 |
|---|---|
| $q_{\min}\le d+\max(c_0,1)$（"一般位置"构造）| 一般位置只控制单个固定子空间的交维数，不能同时控制整条参数族；$\lambda\in\sigma(A)$ 时 $\dim F_\lambda$ 跳变。且无可行性假设时结论为假（$A=0$、$\operatorname{row}(L_0)\not\subseteq\mathcal J$ 时无可行解）|
| $c_0=0\Rightarrow q_{\min}=d+1$ | $c=0$ 只排除 $q=d$，未排除 $q<d$；$c\ge1$ 时 $q\ge\rho+1$ 推不出 $q\ge d+1$ |
| 定理 2 的"整个对角环面轨道"表述 | $\{D_\lambda\}$ 只是一维参数曲线 |
| $q=d$ 且 $c\ge1$ 时 $(5b)$ 必然失败 | $T_\lambda$ 是 $d\times d$、目标秩 $d-c<d$，恒定的非满秩完全可以出现（如 $\begin{pmatrix}\lambda&1\\0&0\end{pmatrix}$）|

---

## 4. 候选公式与它的真实地位

$$q_{\min}\overset{?}{=}d+\max(c_0,1)$$

| 实例 | $d$ | $c_0$ | 公式 | 实测 |
|---|---|---|---|---|
| 上述反例 | 1 | 2 | 3 | 3 |
| $n{=}4,p{=}1,r{=}1$ | 2 | 0 | 3 | 3（多数）|
| $n{=}4,p{=}1,r{=}1$ | 2 | 1 | 3 | 3 |
| $n{=}5,p{=}1,r{=}1$ | 3 | 0 | 4 | 4 |

**上下界都没有证明**。已知的只有定理 5 的下界 $q\ge\rho+\max(c_0,1)$。

$$\boxed{\ \text{若 }\rho=d\text{ 对每个可行 }\mathcal V\text{ 成立，则定理 5 立即给出 }q\ge d+\max(c_0,1)\ }$$

---

## 5. 核心命题

$$\boxed{\ \textbf{核心命题：}\ \text{每个满足 }(5a)(5b)\text{ 的 }\mathcal V\ \text{都满足}\ \rho=\operatorname{rank}(\mathcal VN)=d\ }$$

等价形式：$c=\dim(\mathcal V\cap\mathcal J)=\max(0,q-d)$——即**与 $\mathcal J$ 的交总是最小可能的**。

**已知**：$\rho\le d$（定理 3），方向相反。**数据**：所有已检查的可行实例都给出 $\rho=d$，但可行集可能是薄集，随机采样不能证明它。

**若成立**：$q_{\min}\ge d+\max(c_0,1)$ 得证，还差匹配的上界。
**若不成立**：找到一个可行且 $\rho<d$ 的实例，就否定"新公式蕴含 $\rho^*=d$"这条路线，需要另找公式。

---

## 6. 具体问题

**Q1** 定理 1 的证明（本版按原像形式重写）是否已无漏洞？

**Q2** 定理 2 的"一维参数曲线"描述是否准确？若 $A$ 不可对角化，正确的替代是什么——$F_\lambda$ 的 Jordan 链描述，还是直接用 $T_\lambda$ 的 Kronecker 形？

**Q3** 如何证明核心命题 $\rho=d$？已知 $\ker(L_0N)=\operatorname{row}(L_0)\cap\mathcal J$ 给出 $\operatorname{rank}(L_0N)=r-c_0$，但这只给下界 $q\ge\rho+c_0$，不能定出 $\rho$。

**Q4** $q=d$、$c\ge1$ 时是否存在可实现 $\operatorname{rank}T_\lambda=d-c$ 恒定的结构？专家指出一般矩阵铅笔允许（$\begin{pmatrix}\lambda&1\\0&0\end{pmatrix}$），需要判断这种 Kronecker 形能否由 $(A,\mathcal J,\mathcal V)$ 实现。

**Q5** 若核心命题成立，还需要"匹配的上界"才能得到公式。上界 $\le d+\max(c_0,1)$ 的构造应当怎么做？（原"一般位置"论证已被否，需要控制整条参数族。）

**Q6** 公式 $d+\max(c_0,1)$ 是否已以其他形式出现在"最小阶功能观测器 / 未知输入观测器"文献中？需要逐条比对定义（全部状态 vs 指定线性函数、动态阶数 vs $\operatorname{rank}L$）。
