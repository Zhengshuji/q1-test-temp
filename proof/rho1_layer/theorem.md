# $\rho=d_0{+}1$ 层（首个中间层）：精确陈述与证明现状

> 对应 [docs/04](../../docs/04_structure.md) §4.3 的那一行、[docs/05](../../docs/05_open_questions.md) Q1/Q5。
> **2026-10-27 更正（重要）**：本文原先走"可控性"桥（Q5），而 **Q5 已被否决**——
> $\beta(\mathcal H)\subseteq B$ 恒成立，放到 $(\mathcal U+B)/B$ 上输入恒为零（见 [../controllability_equivalence/theorem.md](../controllability_equivalence/theorem.md) §8）。
> 因此 **定理 4.1 撤回**，本文件保留作"失败路线的记录"，正确的路线见 §9。

## 1. 精确定设（约化坐标）

沿用 [docs/01](../../docs/01_notation.md) 与 [proof/p_is_polynomial/reduction.md](../p_is_polynomial/reduction.md)：
$X=\mathbb C^n/\mathcal J$、$B=\pi(\mathcal J A)\subseteq X$、$T:X\to X/B$、$U_0=\pi(S)$。

任何解由三元组 $(\mathcal U,\mathcal H,\tau)$ 给出：
$$\mathcal V=(s+\tau)(\mathcal U)\oplus\mathcal H,\qquad \mathcal U\subseteq X\ (\dim\rho),\quad \mathcal H\subseteq\mathcal J\ (\dim c),\quad \tau:\mathcal U\to\mathcal J ,$$
其中 $s:\mathcal U\to\mathbb C^n$ 是截面。两个条件化为
$$(5a)\iff \beta(\mathcal H)\subseteq\mathcal U\ \text{且}\ T(\mathcal U)\subseteq\mathcal U+B,\qquad
(5b)\iff (S_\tau,\ \beta|_{\mathcal H})\ \text{可控},$$
$S_\tau:=(T+\beta\tau)|_{\mathcal U}:\mathcal U\to\mathcal U$（模 $B$）。

> 第二条（$(5b)\iff$ 可控）**已否决**（见 [proof/controllability_equivalence/](../controllability_equivalence/theorem.md) §8）。**本文以下沿用它只是历史记录；正确路线见 §9。**
> 本文的定理 4.1 会把它作为显式假设。

## 2. 本层的特化：$\rho=2$、$c=1$

设 $\dim\mathcal U=2$、$\mathcal H=\langle h\rangle$、$b:=\beta(h)\in X$（即 $\beta|_{\mathcal H}$ 的像，单个向量）。于是
$$(S_\tau,\beta|_{\mathcal H})\ \text{可控}\iff \operatorname{span}\{b,\ S_\tau b\}=\mathcal U\iff \det[b;\ S_\tau b]\ne0 .$$

**引理 2.1**（$\dim\mathcal U=2$、单输入）$(S_\tau,b)$ 可控 $\iff\det[b;S_\tau b]\ne0$。
*证明*：Krylov 判据：$\dim\mathcal U=2$ 时可控 $\iff\{b,S_\tau b\}$ 线性无关 $\iff$ 以它们为行的 $2\times2$ 矩阵行列式非零。$\square$

**引理 2.2**（$\tau$ 的线性性）把 $\tau$ 看作 $\dim\mathcal U\cdot\dim\mathcal J$ 个自由参数，则
$$\tau\longmapsto\det[b;\ S_\tau b]$$
是 $\tau$ 的**一次**函数（不是二次的）。
*证明*：$S_\tau=T+\beta\tau$ 关于 $\tau$ 仿射（线性项 $\beta\tau$ + 常数 $T$）；$S_\tau b=Tb+\beta(\tau b)$ 关于 $\tau$ 仿射；二阶行列式 $\det[b;\,\cdot\,]$ 关于第二个变量**线性**。故复合是一次函数。$\square$

> **更正**：本目录早先写成"二次型"——那是不对的，$\tau$ 只出现一次（$b$ 与 $\tau$ 无关）。这不影响可判定性（线性更简单），但影响"如何求见证"：线性情形下**非恒零之点可直接解出**，不需要解二次方程。

## 3. 可容许集是仿射空间

固定 $(\mathcal U,\mathcal H)$，把 $(5a)$ 与"$s$ 的相容性"写成 $\tau$ 的线性方程（与 [c192](../../tools/layer_search/c192_reduced_search.py) 的 (A)(B) 两式一致）：

- **(A)** 对每个 $q\in\mathcal U^\perp$：$\langle q,T(u_i)\rangle+\sum_k\tau_{ik}\langle q,\beta(J_k)\rangle=0$；
- **(B)** 对每个 $s\in S$、每个 $q\in\mathcal H^\perp$：$\langle q,\mathrm{jcomp}(s)\rangle-\sum_i\mathrm{co}_i(s)\langle q,\tau_i\rangle=0$。

**引理 3.1** 上述方程组的解集 $\mathcal A(\mathcal U,\mathcal H)\subseteq\mathbb C^{\dim\mathcal U\cdot j}$ 是**仿射子空间**（可能为空）。
*证明*：方程关于 $\tau$ 是线性的（系数只依赖 $A,C,\mathcal U,\mathcal H$）。$\square$

## 4. 主定理（条件性）——**已撤回**（依赖的 Q5 已被否决）

**定理 4.1**（假设 Q5）固定 $(\mathcal U,\mathcal H)$，$\dim\mathcal U=2$、$\dim\mathcal H=1$。则该 $(\mathcal U,\mathcal H)$ 能被补成可行解 $\iff$
$$\mathcal A(\mathcal U,\mathcal H)\ne\varnothing\quad\text{且}\quad \det[b;S_\tau b]\not\equiv0\ \text{在}\ \mathcal A(\mathcal U,\mathcal H)\ \text{上}.$$
且此判定是多项式的：$\mathcal A$ 由线性方程组给出，$\det[b;S_\tau b]$ 是 $\tau$ 的一次函数，故
$$\exists\tau\in\mathcal A:\ \det[b;S_\tau b]\ne0\iff \text{该一次函数在 }\mathcal A\text{ 的方向空间上不恒为零},$$
一次函数在仿射空间上是否恒零，一次线性代数即可判定（把方向空间的一组基代入即可）。

*证明*：$(\Rightarrow)$ 若 $(\mathcal U,\mathcal H)$ 可补成解，则存在 $\tau\in\mathcal A$ 使 $(5b)$ 成立；由 Q5 得 $(S_\tau,b)$ 可控；由引理 2.1 得 $\det[b;S_\tau b]\ne0$。
$(\Leftarrow)$ 若 $\mathcal A\ne\varnothing$ 且存在 $\tau\in\mathcal A$ 使 $\det\ne0$，则由引理 2.1，$(S_\tau,b)$ 可控，再由 Q5 得 $(5b)$ ✓；而 $\tau\in\mathcal A$ 保证 $(5a)$ ✓。$\square$

**推论 4.2** 在 $(2,1)$ 层上，层可行性是一个**线性代数问题**，$O(d^3)$ 级；无需搜索、无需解二次方程。

## 5. 现状与缺口（诚实；§4 已撤回）

| 项 | 状态 |
|---|---|
| 引理 2.1（$2\times2$ 可控判据）| [已证] |
| 引理 2.2（$\tau$ 的一次性）| [已证]（并**更正**了早先"二次型"的说法）|
| 引理 3.1（可容许集仿射）| [已证] |
| 定理 4.1 | **[已证·条件性]**：依赖 **Q5**（未证）|
| Q5 本身 | [精确验证 16276/16276]，无证明；见 [docs/05](../../docs/05_open_questions.md) Q5 |
| 数值 | `c192` 的 46/47（$\mathbb F_5$、$n{=}5$、$\rho=2$）：0 误报、1 漏报——漏报是 $c=2$ 形状，超出本文的 $(2,1)$ 设定 |

**所以本层的"完整证明"缺的只有一块：Q5。**

> 2026-10-27 更新：Q5 已在 $B\subseteq\mathcal U$ 情形证明（[proof/controllability_equivalence/](../controllability_equivalence/theorem.md) 推论 3.2），
> 一般情形只剩一个附加条件。因此本定理在 $B\subseteq\mathcal U$ 时是**无条件**定理。 一旦 Q5 成立，$(2,1)$ 层就彻底解决；$(2,1)$ 的论证模板可原样推广到 $(\rho,c)=(k,1)$：只需把引理 2.1 换成 $k\times k$ 的 Krylov 行列式（仍是 $\tau$ 的一次函数，因为只有最后一列含 $\tau$）。

## 6. 与主线的关系

若对每个 $\rho$ 层都能证明"可行性 $=$ 某线性/多项式函数在仿射空间上非恒零"，则层判定多项式 ⟹ $q1$ = 假。
本文把 $(\rho,c)=(2,1)$ 做到了**只差 Q5**；$(k,1)$ 的推广是同一模板（Krylov 行列式取代 $2\times2$ 行列式）。

## 7. 复核

- 穷举对照：`python tools/layer_search/c192_reduced_search.py --n 5 --k 2`（枚举全部 $\rho=2$ 子空间）；
- 定量实验：`python tools/layer_search/c194_layer2.py`；
- 本文的判据**尚未**写成自包含 `verify.py`（需要把 $\mathcal A(\mathcal U,\mathcal H)$ 的解与一次函数的不恒零检查单独实现）——记在 [docs/05](../../docs/05_open_questions.md) 的待办里。

## 9. 更正后的路线（不依赖 Q5）

**该层的正确刻画**（[docs/02](../../docs/02_theorems_proven.md) B.1，[已证]）：固定 $(\mathcal U,\mathcal H)$ 与 $	au\in\mathcal A(\mathcal U,\mathcal H)$，
$$(5b)\iff \operatorname{rank}Q_{\mathcal V}(\lambda)=2\quadorall\lambda,$$
即铅笔的三个 $2	imes2$ 子式 $p_{12}(\lambda),p_{13}(\lambda),p_{23}(\lambda)\in\mathbb C[\lambda]$ 没有公共复根。

**要做的**（未做）：把这组子式的 $\gcd$ 看成 $	au$ 的函数。$	au$ 只以**一次**方式进入 $Q_{\mathcal V}$ 的某些行，
所以每个子式是 $(\lambda,	au)$ 的双次多项式；"$\gcd_{\mathbb C[\lambda]}(p_{ij})=1$" 是 $	au$ 的**多项式条件**，
其"在 $\mathcal A$ 上是否存在"正是 Q1 需要的形状。具体要做两件事：

1. 证明 $\gcd$ 的次数 ≤ 某个只依赖 $(n,d)$ 的常数（一次进入 ⟹ 次数可控）；
2. 把"$\gcd=1$"写成系数不全为零的线性/多项式方程，再在仿射集 $\mathcal A$ 上判定可满足性。

**这是 $(2,1)$ 层的下一步**，也是 [docs/05](../../docs/05_open_questions.md) Q1 的最小样本。
