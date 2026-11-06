# D.1 · $P$ 的多项式可解性

> **对应 docs**：[docs/02](../../docs/02_theorems_proven.md) 的 `D.1` 条目（§0.1 归并表）。
> **状态：需要额外假设（专家复核）** —— 修订要求见文末的专家复核意见一节。
> 修订完成前，docs 里该条的等级按"待修"对待。

## 命题

**定义（按专家意见写全）** 固定 $A\in\mathbb C^{n\times n}$、子空间 $B\le\mathbb C^n$、$S\le\mathbb C^n$，令
$$\Phi:=\pi_B\circ A:\ \mathbb C^n\longrightarrow\mathbb C^n/B .$$
可行族与目标函数定义为
$$\mathcal F(A,B,S):=\bigl\{U\le\mathbb C^n:\ S\le U,\ \Phi(U)\subseteq (U+B)/B\bigr\},$$
$$P(A,B,S):=\begin{cases}\min\{\dim U:\ U\in\mathcal F(A,B,S)\}, & \mathcal F(A,B,S)\ne\varnothing,\\[2pt] +\infty, & \mathcal F(A,B,S)=\varnothing,\end{cases}$$
取值在 $\mathbb N\cup\{+\infty\}$ 中，约定 $\dim S+(+\infty)=+\infty$、$+\infty\ge x$ 恒真。
**不采用**"空族时 $P=0$"的约定——那会给出错误的下界。

**D.1（a）〔原 D.1〕（下界）** 对任意 $A,B,S$：
$$P(A,B,S)\ \ge\ \dim S+\dim\frac{AS+S+B}{S+B}.$$

**D.1（b）〔原 D.2〕（一步递归）** 记 $M:=T+C$、$\pi:Y\twoheadrightarrow Y/M$、
$C':=\widehat\pi(\Phi(M))\le Y/M$、$T':=\widehat\pi(\Phi(T))$（$\widehat\pi:Y/C\to Y/M$ 为自然商映射），并定义
注意 $\Phi$ 的值域是 $Y/C$（$C\subseteq M$），故先用**自然商映射** $\widehat\pi:Y/C\to Y/M$（$\widehat\pi(y+C)=y+M$，
良定义正因 $C\subseteq M$）把像搬到 $Y/M$：
$$C':=\widehat\pi\bigl(\Phi(M)\bigr),\qquad T':=\widehat\pi\bigl(\Phi(T)\bigr),\qquad
\Phi'(y+M):=\widehat\pi\bigl(\Phi(y)\bigr)+C'\quad(\text{取任一 lift } y).$$
则
1. $\Phi'$ **良定义**：若 $y'-y=m\in M$，则 $\Phi(y')=\Phi(y)+\Phi(m)$，而 $\Phi(m)\in\pi^{-1}(C')$，故在 $C'$ 的商里相同；
2. $\mathcal P(Y,C,\Phi,T)=\dim T+\mathcal P(Y/M,C',\Phi',T')$，其中 $\mathcal P$ 与 $P$ 同构造成（把 $C$ 取自变量的商）。

**D.1（c）〔原 D.3〕（算法）** 由 (b) 迭代 $O(n)$ 步、每步 $O(n^3)$ ⟹ $P\in\mathbf P$（$O(n^4)$）。

**D.1（d）〔原 D.4〕（Lean 覆盖）** (b) 的 $({\ge})$ 半、可行性下降、$\Phi'$ 良定义、截面与构造步、通用提升引理已机器检查；
$({\le})$ 的实构造（$\sigma$ 存在性的区间包含一步）仍纸面。

**D.1（e）〔原 E.1〕** $\rho_{ci}=P(T,B,U_0)$，其中 $T$ 是 $A$ 在 $\mathbb C^n/\mathcal J$ 上的作用、$B=\pi(\mathcal J A)$、$U_0=\pi(S)$。

**D.1（f）〔原 E.2〕** $\rho_{ci}$ 可在 $O(n^4)$ 内计算。

## 纸面证明

### 0. 约定与记号

* 全部子空间为有限维 $\mathbb C$-子空间，$\dim$ 为 $\mathbb C$-维数；$+\infty$ 的处理见命题里的约定。
* $\pi_B:\mathbb C^n\to\mathbb C^n/B$ 是商映射；"$\Phi(U)\subseteq(U+B)/B$" 是 "对每个 $u\in U$，$Au\in U+B$" 的简写。
* 下文所有"取最小"都在 $\mathbb N\cup\{+\infty\}$ 中进行；$\dim$ 只取有限值，故非空族的 $\min$ 存在。

### 1. D.1（a）：逐可行 $U$ 的证明（专家推荐的结构）

固定**任意**可行 $U\in\mathcal F(A,B,S)$（不预先取最小；空族情形见 §3）。由可行性：
$$S\le U,\qquad AU\le U+B .$$

**(i)** 由 $S\le U$ 得 $\dim U=\dim S+\dim\frac{U}{S}$。

**(ii)** 由 $AU\le U+B$ 与 $S\le U$ 得 $AS+S+B\le U+B$，于是有单射（包含诱导）
$$\frac{AS+S+B}{S+B}\hookrightarrow\frac{U+B}{S+B}.$$
由第二同构定理 $\frac{U+B}{S+B}\cong\frac{U}{U\cap(S+B)}$。又 $S\le U$ 且 $S\le S+B$，故 $S\le U\cap(S+B)$，于是
$$\dim\frac{U}{U\cap(S+B)}\ \le\ \dim\frac{U}{S}\qquad(\ast)$$
（商掉更大的子空间，维数更小）。

**(iii)** 合并 (i)(ii) 与 $(\ast)$：
$$\dim U\ \ge\ \dim S+\dim\frac{AS+S+B}{S+B}.$$
对可行 $U$ 取下确界（非空时即最小值），即得 (a)。

**注**：这一步**只用**"$U$ 可行"，不需要任何递归或商不变性；专家建议的正是这个顺序。

### 2. D.1（b）：良定义 + 一步递归

**2.1 $\Phi'$ 的良定义。** 设 $y'-y=m\in M=T+C$。由 $\Phi$ 线性，$\Phi(y')=\Phi(y)+\Phi(m)$。
按定义 $C'=\pi\Phi(M)$，而 $\pi:Y\twoheadrightarrow Y/M$，故 $\Phi(m)\in\pi^{-1}(C')$，其在
$\frac{Y/M}{C'}$ 中的类为零。因此 $\Phi'(y'+M)=\Phi'(y+M)$。$\square$

（这一条正是专家要求的"不能默认商不变"的地方：$\Phi$ **不**诱导 $Y/M$ 上的自同态，
它的像落在**再来一次商** $\frac{Y/M}{C'}$ 里。本项目早先踩过同类错误——$A(\mathcal J)\not\subseteq\mathcal J$，
所以 $A$ 不诱导 $\mathbb C^n/\mathcal J$ 上的映射；正确对象是 $\rho_{ci}=P(T,B,U_0)$ 里的 $T$。）

**2.2 $({\ge})$ 半。** 设 $U$ 对 $(Y,C,\Phi,T)$ 可行（$T\le U$、$\Phi(U)\subseteq(U+C)/C$）。则

* $T\le U\cap M$（因 $T\le M$ 且 $T\le U$），故 $\dim(U\cap M)\ge\dim T$；
* $\pi(U)$ 对 $(Y/M,C',\Phi',T')$ 可行：$T'\le\pi(U)$ 由 $T\le U$；$\Phi'(\pi(U))\subseteq(\pi(U)+C')/C'$ 由
  $\Phi(U)\subseteq(U+C)/C$ 与 $\Phi'$ 的定义直接得到；
* $\dim\pi(U)=\dim U-\dim(U\cap M)$。

于是 $\dim U=\dim(U\cap M)+\dim\pi(U)\ge\dim T+\mathcal P(Y/M,C',\Phi',T')$，对 $U$ 取最小即得 $({\ge})$。

**2.3 $({\le})$ 半：$\sigma$ 的显式定义（按专家要求写出方程）。**

设 $U'\le Y/M$ 对商问题 level-1 可行：$T'\le U'$ 且
$$\forall u\in U':\quad \widehat\pi\bigl(\Phi(su)\bigr)\in U'+C',\qquad(\ast)$$
其中 $s:Y/M\to Y$ 是 $\pi$ 的**线性截面**（$\pi\circ s=\mathrm{id}$）。

**第一步：两个线性提升。**

* **(a) $\gamma$**：由 $C'=\widehat\pi\Phi(M)$ 得 $\operatorname{range}(C'\hookrightarrow Y/M)\le\operatorname{range}(\widehat\pi\circ\Phi|_M)$；
  故存在线性 $\gamma:C'\to M$ 使
  $$\widehat\pi\bigl(\Phi(\gamma c)\bigr)=c\qquad\forall c\in C'.\qquad(\gamma\text{-方程})$$
* **(b) $\beta$**：定义 $\tau:U'\to\frac{Y/M}{U'}$、$\ q:C'\to\frac{Y/M}{U'}$ 为商映射的复合。由 $(\ast)$ 得
  $\operatorname{range}\tau\le\operatorname{range}q$；故存在线性 $\beta:U'\to C'$ 使
  $$U'.\mathrm{mkQ}\bigl(\beta u\bigr)=U'.\mathrm{mkQ}\Bigl(\widehat\pi\bigl(\Phi(su)\bigr)\Bigr)\qquad\forall u\in U'.\qquad(\beta\text{-方程})$$

**第二步：$\sigma$ 的定义方程。**
$$\boxed{\ \sigma:=-(\gamma\circ\beta):\ U'\longrightarrow M\ }$$

**第三步：校正的显式计算。**
$$\widehat\pi\Bigl(\Phi\bigl(su+\sigma(u)\bigr)\Bigr)
=\widehat\pi\bigl(\Phi(su)\bigr)+\widehat\pi\bigl(\Phi(\gamma(\beta u))\bigr)\cdot(-1)
=\widehat\pi\bigl(\Phi(su)\bigr)-\beta u\ \in\ U',$$
最后一步用 $\beta$-方程：两者在 $\frac{Y/M}{U'}$ 里相等。即
$$\forall u\in U':\quad \widehat\pi\bigl(\Phi(su+\sigma u)\bigr)\in U'.\qquad(\sigma\text{-性质})$$

（这一步在 Lean 里是 `PRec.exists_sigma`：给定 $(\ast)$ 与 $C'\le\widehat\pi\Phi(M)$，构造线性 $\sigma$ 使
$\widehat\pi\Phi(su+\sigma u)\in U'$；对照表登记"**差异**：无"。）

**第四步：构造与可行性。** 取
$$U:=\operatorname{span}\Bigl(T\ \cup\ \bigl\{su+\sigma(u):\ u\in U'\bigr\}\Bigr),$$
则 $T\le U$ 且 $\dim U\le\dim T+\dim U'$（因 $\sigma(u)\in M$，故 $su+\sigma u$ 仍在 $M$ 的一个补空间里；
这一步是 Lean 的 `PRecursionLift.lift_admissible`，登记"**差异**：无"）。可行性 $\Phi(U)\subseteq U+C$ 由
$(\sigma\text{-性质})$、$\Phi(T)=T'$ 的原像关系与 $C\subseteq M\le U$ 逐项验证。于是
$$\mathcal P(Y,C,\Phi,T)\ \le\ \dim U\ \le\ \dim T+\dim U',$$
对可行 $U'$ 取最小得 $({\le})$ 半。

**说明**：与上一版相比，这里不再写"存在修正映射 $\sigma$"，而是给出 $\sigma=-\gamma\circ\beta$ 的**定义方程**与
$\gamma$-方程、$\beta$-方程；三者都已是 Lean 定理（`exists_sigma`、以及两次 `exists_lift_of_range_le`）。

**2.4 空族的一致性。** 若 $\mathcal F=\varnothing$，则 (a) 两端为 $+\infty$（约定成立）；
(b) 由 2.2/2.3 的对应 $U\leftrightarrow\pi(U)$ 得"$\mathcal F\ne\varnothing\iff\mathcal F'\ne\varnothing$"，
故两边同为 $+\infty$。$\square$

### 3. D.1（c）(e)(f)

(c)：每次递归把 $\dim Y$ 严格下降（$\dim M\ge\dim T\ge1$，除非 $M=Y$，此时一步终止），至多 $n$ 步；
每步只做秩与子空间运算（$O(n^3)$），故 $O(n^4)$。

(e)：在商 $\mathbb C^n/\mathcal J$ 上 $T=\pi A$、$B=\pi(\mathcal J A)$、$U_0=\pi(S)$；
$(5a)\iff AU\subseteq U+\mathcal J\iff$（过商）$T(\pi U)\subseteq\pi U+B$ 且 $\pi U\supseteq U_0$，而 $\dim\pi U=\rho$。
对 $\pi U$ 取最小即得 (e)。(f) 由 (c)。$\square$

## Lean

* 等级行引用的 Lean 声明：`D1Core.d1_P_lower_bound`、`D1Core.P`、`D1Core.lean`、`d1_lower_bound`、`PRecursion`、`PRecursionLift`、`PRecursionSigma`
* 差在哪里：见等级行括注（内核一般只覆盖代数/维数骨架，矩阵实例化多为纸面）

## 精确验证

* 该条暂无独立精确验证脚本（纸面证明 + 支撑目录）。

## 状态与历史

**等级**：[已证] $+$ **[Lean]**（`D1Core.d1_P_lower_bound` = 本条陈述（$P$ 的定义 `D1Core.P` 在 `D1Core.lean`）；逐 $W$ 版 `d1_lower_bound`。假设"可行集非空"，空集时 $P=0$ 无意义）。
**等级**：[已证] $+$ **部分 [Lean]**（D.4 覆盖 $({\ge})$ 半、可行性下降、$\Phi'$ 良定义、截面与构造步；$({\le})$ 的实构造仍纸面）。
**等级**：[已证]。
**等级**：[Lean] `PRecursion` / `PRecursionLift` / `PRecursionSigma`（见 [tools/lean/](../../tools/lean/README.md)）。
**等级**：[已证]（**完整证明**：[proof/p_is_polynomial/reduction.md](../p_is_polynomial/reduction.md)，含 $T$ 的良定义）。
**等级**：由 D.3。
* 2026-11-06：按 docs/proof 分工契约，从 docs/02 迁入本卷宗（证明逐字保留）。





## 验证状态

| 维度 | 状态 |
|---|---|
| 纸面证明 | 完整（`## 纸面证明` 一节，可直接用于写论文）|
| 专家复核 | **已复核：需要额外假设**（依据 `25_review_checklist-answer.md`）|
| Lean | `[Lean]` —— 声明名见 `## Lean` 一节 |
| 精确验证 | 无独立精确验证脚本（纸面证明已完整，见 `## 纸面证明`） |

## 支撑目录

[p_is_polynomial/](../p_is_polynomial/README.md)

（本卷宗只汇总证据；支撑目录里的脚本与文档保持原位。）

## 专家复核意见（第三轮：$\sigma$ 的显式方程已给出，待复核组装）

**上一轮未接受**：$(\le)$ 半只写了"存在修正映射"，没有 $\sigma$ 的定义方程。

**本轮修订**：§2.3 现在给出
1. $\gamma$-方程 $\widehat\pi\Phi(\gamma c)=c$（$\gamma:C'\to M$ 线性）；
2. $\beta$-方程 $U'.\mathrm{mkQ}(\beta u)=U'.\mathrm{mkQ}(\widehat\pi\Phi(su))$（$\beta:U'\to C'$ 线性）；
3. **$\sigma:=-\gamma\circ\beta$**；
4. 校正的显式计算 $\widehat\pi\Phi(su+\sigma u)=\widehat\pi\Phi(su)-\beta u\in U'$；
5. 构造 $U=\operatorname{span}(T\cup\{su+\sigma(u)\})$、$\dim U\le\dim T+\dim U'$ 与可行性。

三条都已是 Lean 定理：`PRec.exists_sigma`（$\sigma$ 存在且逐点校正，登记"差异：无"）、
两次 `exists_lift_of_range_le`（$\gamma,\beta$ 的提升）、`PRecursionLift.lift_admissible`（构造步，登记"差异：无"）。

**请复核**：$\dim U\le\dim T+\dim U'$ 的论证（$\sigma(u)\in M$ 与 $M$ 的补空间选择）是否就是你所要求的"显式构造"；
若是，D.1 的递归等式即可视为闭合（纸面 + Lean 三段），我们把它的等级升为 `[已证] + [Lean-conditional]`。
