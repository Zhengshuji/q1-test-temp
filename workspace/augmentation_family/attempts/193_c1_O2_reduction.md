# O2：$\dim W_L>1$ 的消元——化成“有限内点 + 开集”

> 2026-11-08。190 的 O2 是 $L\in\mathbb P(W_L)$ 连续。本文件把它化成：
> “$L\subseteq D$”是 $\mathbb P(W_L)$ 的**射影线性子空间**（有限/低维，用 182/183 处理），
> 其余是**开集**，可行性是开条件（找到见证或证明结构恒坏）。状态：**M2**。

## 目标

把 $c=1$、$\dim W_L=d>1$ 的连续族 $L\in\mathbb P(W_L)$ 的判定，化成一个有限部分 + 一个开条件。

## 设想与理由

$v(a)=\sum a_iw_i$（$w_i$ 为 $W_L$ 的基）。$Av(a)\in K_0$ 是 $a$ 的**线性**条件：
$$Av(a)\in K_0\iff \pi(Av(a))=0\ \text{in}\ \mathcal X/K_0,$$
即 $a$ 落在一个线性子空间 $U\subseteq\mathbb C^d$。于是
$$\mathbb P(W_L\cap D)=\mathbb P(U)\subseteq\mathbb P(W_L)$$
是射影线性子空间；其补是开集。

## 做法

### 1. 内点：$L\subseteq D$

$L\subseteq D$ 即 $Av\in K_0$。由 182：
- 若 $Av\notin\operatorname{span}(v)$（非特征线）⇒ 不可行；
- 若 $Av=\lambda v$（特征线）⇒ 算 $\varphi$；$\varphi\ne0$ ⇒ 不可行（183）。

特征线由 $\det[v,Av]=0$ 给出（$\mathbb P(U)$ 上的齐次二次方程），至多 2 条/每个二维子空间；
对一般 $d$ 是有限个（若方程非恒零）。恒零分支（$A|_{\mathbb P(U)}=\lambda I$）单独处理。

### 2. 外点：$L\not\subseteq D$

188：可容许条件真空。可行性 = 秩条件 + 铅笔条件，两者在 $(v,H,\text{提升})$ 上都是**开条件**
（秩 $\omega$、gcd 常数）。所以外点集合上的可行集是开集：
- **非空** ⇒ 存在见证（可取有理点，精确验证）；
- **空** ⇒ 铅笔在开集上结构恒坏（如 189 的 $B_*=0$ 族），需要结构证明。

### 3. 消元结论

$$\mathbb P(W_L)=\underbrace{\mathbb P(U)}_{\text{内点：182/183 有限处理}}\ \cup\ \underbrace{\mathbb P(W_L)\setminus\mathbb P(U)}_{\text{外点：开条件}}.$$
- 内点：有限步线性代数（特征线 + $\varphi$）；
- 外点：找到见证即“可行”；找不到则需证明结构恒坏（当前是开放部分）。

## 进展

* O2 从“连续族”化为“射影线性子空间 + 开集”；
* 内点由 182/183 处理；
* 外点是开条件，见证/结构恒坏的二分明确；
* 没有完全消除外点的符号判定（仍需“空/非空”的证明）。

## 最终结论

* O2 的“消元”在结构上完成：连续族 = 内点（有限）∪ 外点（开）；
* 内点已闭合；外点的非空性需要见证或结构恒坏证明；
* 这是 $c=1$、$\dim W_L>1$ 的当前最好归约。

## 放弃原因

* 未给出外点“结构恒坏”的一般判据；
* 未处理恒零分支；
* 未 Lean 化。

## 残留价值

* O2 的清晰归约；
* 把连续问题变成“有限 + 开条件”。

## 相关文件

* [attempts/190](190_c1_decision_tree.md)（O2）
* [attempts/182](182_c1_infeasibility_lemma.md)、[183](183_c1_eigenlines.md)
* [attempts/188](188_c1_outside_D.md)、[191](191_c1_pencil_criterion.md)

## 状态

* 归约：**[已证-纸面，M2]**。
* 外点恒坏判据：**[开放]**。
