# 786 $q>d'$ 时整族坏必为固定谱因子——(U″) 在"共享方向"下被证明

> 2026-11-28。784/785 的问题：整族坏时公共因子是否与纤维参数无关？ChatGPT 指出 (U″) 在**抽象**模型里是假的（各行方向空间不同时可以移动根），但若各行共享同一个右因子就能证。本文核对：**本问题的纤维恰好是共享的**（每行的方向空间都是 $U\cap T$），于是定理成立。
> 状态：**[已证-纸面]**（维数论证）+ **[精确验证]**（24 个坏例全为统一型，见 784）。

## 先看抽象模型为什么 (U″) 假

ChatGPT 给的反例（$q=4,d'=3,a=2$）：$X=\begin{bmatrix}1&0&0\\0&1&0\\1&1&0\\0&0&1\end{bmatrix}$、$B_0=0$、扰动 $D(y)$ 每行两个方向但各行方向空间不同。取 $v=e_3$：

$$P(y,\lambda)e_3=(0,0,0,\lambda-y_{41})^{\mathsf T}\ \Longrightarrow\ \lambda=y_{41}\ \text{恒为秩亏点},\qquad g=\lambda-y_{41}.$$

**移动根存在**，因为第 4 行的参数 $y_{41}$ 单独决定根的位置，而 $v=e_3$ 对其余行的扰动"不可见"。

## 本问题的纤维是**共享**的

761 给出 $\mathcal F_U=\prod_i\bigl(T\cap(U-H_iZ'')\bigr)$，每个 $F_i$ 是 $U\cap T$ 的**同一个**仿射空间 $\bigl(U\cap T\bigr)$ 的陪集。于是

$$G'=G'_0+Y,\qquad Y\in\bigl(U\cap T\bigr)^q=\bigl\{Y'B_T:\ Y'\in\mathbb C^{q\times a}\bigr\},$$

其中 $B_T$ 是 $U\cap T$ 的 $a\times k$ 基矩阵。下沉到 779 的铅笔 $\lambda X-B$（$B=KV^+$、$K=HZ''+G'$）：

$$B=B_0+Y'M,\qquad M:=B_TV^+\in\mathbb C^{a\times d'}.$$

**关键：$M$ 与行无关**——所有行的参数都通过同一个 $M$ 进来。这正是"共享右因子"。

## 定理

设 $X\in\mathbb C^{q\times d'}$ 列满秩、$B_0\in\mathbb C^{q\times d'}$、$M\in\mathbb C^{a\times d'}$、$Y\in\mathbb C^{q\times a}$，$P(Y,\lambda)=\lambda X-B_0-YM$，$q>d'$，$g=\gcd_{\mathbb C(Y)[\lambda]}$（全部 $d'$-子式）。则

$$\boxed{\text{整族坏（}\deg_\lambda g\ge1\text{）}\ \Longrightarrow\ g\in\mathbb C[\lambda].}$$

### 证明（incidence 维数）

记 $\mathcal I=\{(Y,\alpha,[v]):\ (\alpha X-B_0-YM)v=0\}\subseteq\mathbb C^{qa}\times\mathbb P^1\times\mathbb P^{d'-1}$。

固定 $(\alpha,[v])$ 且 $Mv\ne0$：方程按行分解为

$$Y_i\,(Mv)=\bigl((\alpha X-B_0)_i\bigr)v\quad(i=1,\dots,q),$$

每个是 $Y_i\in\mathbb C^a$ 上的**非平凡**线性方程（$Mv\ne0$），且各行变量互不相交 ⟹ 解集维数是 $qa-q$。故

$$\dim\mathcal I\ \le\ (qa-q)+\underbrace{1}_{[\alpha]}+\underbrace{(d'-1)}_{[v]}=qa-q+d'\ <\ qa\quad(\text{因 }q>d').$$

于是 $\mathcal I$ 投影到 $\mathbb C^{qa}$ 的像含于真闭子集；对**开稠密**的 $Y$，不存在 $Mv\ne0$ 的公共根。

若整族坏，则对这些 $Y$ 必存在公共根，它只能满足 $Mv=0$，于是方程退化为 $(\alpha X-B_0)v=0$——**不含 $Y$**。故存在固定的 $\alpha$（即 $\operatorname{rank}(\alpha X-B_0)<d'$ 的那些点）承担全部公共根；$g$ 的根都在这组固定点里，$g\in\mathbb C[\lambda]$。$\square$

## 推论（对本问题）

纤维是共享的（$M=B_TV^+$），故

$$\boxed{q>d'\ \text{且纤维整族坏}\ \Longrightarrow\ \text{公共因子与纤维参数无关（统一 }\lambda_0\text{）}.}$$

这与 784 的 24/24 数据一致，并把那条经验观察升级为定理；785 的"$a\ge2$ 无坏例"也就不再是反例威胁。

### 算法形式（不用符号 gcd）

由定理，"坏 $\iff$ $\exists\lambda_0$ 使公因子 $\lambda-\lambda_0$ 整除全部 $d'$-子式"。而这里 $g\in\mathbb C[\lambda]$，所以等价于

$$\boxed{\text{整族坏}\iff\exists\lambda_0:\ \text{全部 }d'\text{-子式在 }\lambda_0\text{ 处对**所有** }y\text{ 为零}}$$

即"每个 $d'$-子式作为 $y$ 的多项式在 $\lambda_0$ 处恒零"。逐项检查系数是否恒零（有限多个 $\lambda_0$ 由这些系数多项式的公共根给出）——**不需要在 $\mathbb C(y)[\lambda]$ 上算 gcd**，也不吃随机化。

这给出一条可执行路径：对每个候选 $U$，(i) 对每个 $\lambda_0$ 检查"全部子式恒零"；(ii) 若有这样的 $\lambda_0$ 则该 $U$ 不可行；否则用 773 的判据（此时 $g=1$）确认可行。

## 边界与限制

- $q=d'$ 不在定理范围（此时 $qa-q+d'=qa$，维数论证失效）；784 的移动根反例正是 $q=d'$ ✓ 不矛盾。
- 定理说的是"坏 ⟹ 统一"，**没有**说"统一 ⟹ 坏"；后者要靠 783 的列依赖判定。
- 共享性依赖 761 的纤维公式；若将来换成别的参数化（例如允许各行独立选方向），共享性会失效，定理不适用。这一点必须写进论文的假设里。

## 相关文件

- [784](784_uniformity_conjecture.md)、[785](785_a2_test.md)、[783](783_column_drop_criterion.md)、[779](779_g1_refuted.md)、[761](761_fixed_U_existence.md)

## 状态

- 定理：**[已证-纸面]**（维数论证，ChatGPT 先给；我核对了"每题一行、变量不交、$Mv\ne0$ 时约束非平凡"三点）；
- 与数据一致：784 的 24/24、785 的 21 例；
- 未做：把"统一 ⟹ 坏"（783 的列依赖）也严格化，从而得到"整族坏 ⟺ 固定 $\lambda_0$ 的列依赖"的完整等价。
