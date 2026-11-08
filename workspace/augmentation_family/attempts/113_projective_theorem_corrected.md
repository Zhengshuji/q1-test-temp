# $k=\omega+1$ 投影约束定理（修正版，按专家 52 号）

> 2026-11-08。按专家 52 号的裁决重写 attempts/107：admissibility 用精确等式 (4.2)，
> 底空间是 $\mathbb P((E+F_0)^\perp)$，genericity 作用在**总 incidence 空间**的不可约分量上。
> 状态：**M2（纸面草稿）**；分量分解作为算法假设（$k=3$ 的表见 attempts/112）。

## 目标

固定数据 $(A,C,L_0)$，$q=\omega+1$，$k=\omega+1$，$m=q-r$，$E=U_0$，$F_0=V_0$，$e=\dim E$。
目标是下面的定理（修正版）：

> **定理**：令 $\mathcal B=\mathbb P((E+F_0)^\perp)=\{[\sigma]:\sigma|_{E+F_0}=0\}$。对 $\sigma\in\mathcal B$，
> $S=\ker\sigma$，$B$ 为基，$P=B^\top Z_1$，$Q=B^\top Z_2$，$X_S=\{a:aP\in\operatorname{row}Q\}$。
> 定义**总 incidence 空间**
> $$\mathcal A=\{(\sigma,(x_i,y_i)_{i=1}^m):\ x_i,y_i\in S,\ x_iZ_1+y_iZ_2=0,\ 
> \operatorname{rank}H=\omega,\ \ker H\subseteq\ker H_A,\ E+X_S=S,\ m\ge\omega-e,\ 
> \text{存在满行秩 lift}\}.$$
> 按 $(\operatorname{rank}Q,\operatorname{rank}[P;Q],t=\dim(E\cap X_S),\operatorname{rank}H)$ 分层。
> 每个常秩层上，坏集
> $$\mathcal B_{\mathcal A}=\{(\sigma,x,y):\exists\lambda,\ \operatorname{rank}(\lambda H-H_A)<\omega\}$$
> 在层中**闭**。每个不可约分量 $X$ 上，要么 $X\subseteq\mathcal B_{\mathcal A}$（全坏），要么
> $X\setminus\mathcal B_{\mathcal A}$ 非空 Zariski 开稠密（好点开稠密）；由 $\mathbb C(X)$ 上
> $\omega$-子式的 **generic determinant divisor** $\Delta_X(\lambda)$ 判定：非常数 $\iff$ 全坏；单位 $\iff$ 好点开稠密。

## 设想与理由

* 专家 52 号：$X_S\not\subseteq E$ **不是** admissibility；精确条件是
  $$e+\dim X_S-\dim(E\cap X_S)=\omega,$$
  再加 $E+F_0\subseteq S$ 与 $m\ge\omega-e$。
* 底空间不是整个 $\mathbb P^{k-1}$，而是 $\mathbb P((E+F_0)^\perp)$：固定行必须落在 $S$ 里。
* 谱铅笔依赖兼容对 $(x_i,y_i)$，不只依赖 $S$；所以 genericity 必须作用在**总 incidence 空间**上，
  不能只对底空间 $\sigma$ 施加（$d=1$ 例的纤维维数跳变正是证据）。
* 全行秩 lift 是独立条件：兼容性只保证 $K$ 与 $AK$ 上的限制一致，不保证 $L=[L_0;R]$ 满行秩。

## 做法

**1. 底空间与 $\dim X_S$。** 由 108 的秩公式，
$$\dim X_S=\omega-\big(\operatorname{rank}[P;Q]-\operatorname{rank}Q\big).$$
（证明：$a\mapsto aP\bmod\operatorname{row}Q$ 的像是
$(\operatorname{row}P+\operatorname{row}Q)/\operatorname{row}Q$，秩-零化度。）

**2. 精确 admissibility。** $E\subseteq S$ 且 $X_S\subseteq S$，故
$$\dim(E+X_S)=e+\dim X_S-\dim(E\cap X_S).$$
于是 $E+X_S=S\iff e+\dim X_S-\dim(E\cap X_S)=\omega$。按 $t=\dim(E\cap X_S)$ 细分；
$t$ 是秩条件（局部闭），每片上 $e+\dim X_S-t$ 常值。另需 $m\ge\omega-e$（底部 $m$ 行要张成 $S/E$）。

**3. 总 incidence 空间。** $\mathcal A$ 的坐标是 $(\sigma,(x_i,y_i))$；$x_i=a_iB^\top$、$y_i=b_iB^\top$，
兼容 $a_iP+b_iQ=0$ 是线性方程；$\operatorname{rank}H=\omega$、$\ker H\subseteq\ker H_A$ 是多项式条件；
$E+X_S=S$ 与 $m\ge\omega-e$ 只依赖 $\sigma$；满行秩 lift 是开条件（见 7）。
把这些条件按秩分层，得到有限个局部闭层（秩只取有限个值）。

**4. 闭性。** 固定常秩层 $Z$。把 $\lambda$ 齐次化到 $\mathbb P^1$，考虑
$$\mathcal W=\{(\sigma,x,y,[\lambda_0:\lambda_1])\in Z\times\mathbb P^1:\ 
\text{全部 }\omega\text{-子式 of }(\lambda_0H-\lambda_1H_A)\text{ 为零}\}.$$
$\mathcal W$ 闭。在 $\lambda_1=0$ 处，$\lambda_0H-\lambda_1H_A=\lambda_0H$ 的秩
$=\operatorname{rank}H=\omega$，故 $\mathcal W$ 不与无穷远纤维相交。投影
$\pi:\mathcal W\to Z$ 是紧合映射（$\mathbb P^1$ 紧合）的复合，故像 $\mathcal B_{\mathcal A}$ 闭。$\square$

**5. 二分。** 设 $Z$ 不可约。闭集 $\mathcal B_{\mathcal A}$ 要么 $=Z$，要么是真闭子集；后者补集非空
Zariski 开稠密。$\square$

**6. 判定。** 在 $\mathbb C(Z)$ 上，$\Delta_Z(\lambda)=\gcd$ 全部 $\omega$-子式；
$\Delta_Z$ 非常数 $\iff$ 一般点有公共根 $\iff Z\subseteq\mathcal B_{\mathcal A}$；
$\Delta_Z$ 是单位 $\iff$ 一般点无公共根 $\iff$ 好点开稠密。$\square$

**7. 满行秩 lift。** 给定兼容的 $(H,H_A)$，解线性系统 $RN_K=H[1:]$、$RAN_K=H_A[1:]$ 得 $R$ 的仿射空间；
$\operatorname{rank}[L_0;R]=q$ 是开条件。需要一条 lifting 引理刻画该仿射空间何时含满行秩的 $R$；
在本组的 $k=3$ 例子里，112 的表已对好点回代验证（lift=1）。

## 进展

* 修正版定理的陈述与五步证明骨架已完成（底空间、$\dim X_S$、精确 admissibility、总 incidence、闭性/二分/gcd、lift）。
* $k=3,\omega=2,q=3$ 的秩层表（attempts/112）：$d=1$ 例外层好 + lift、开层全坏；$d=2$ 可容许层全坏；
  $\dim X_S=1$ 层被 (4.2) 正确排除。
* **未做**：不可约分量分解（本定理把它作为算法假设）；一般 $k$；实点；一般 lifting 引理。

## 最终结论

* 修正版定理把专家指出的两个问题都改掉了：
  (i) admissibility 用 (4.2)，不再用 $X_S\not\subseteq E$；
  (ii) 底空间是 $\mathbb P((E+F_0)^\perp)$，genericity 作用在总 incidence 空间。
* 定理的**结构部分**（闭性/二分/gcd）是 B.24 的逐层化；新内容是精确 admissibility 与总 incidence 空间。
* 定理的**算法部分**仍未完成：不可约分量枚举、每层 generic gcd、一般 lifting。

## 放弃原因

* 没有做不可约分量分解；112 的表是秩层表，不是分量表。
* 没有证一般 lifting 引理；只有 $k=3$ 实例的回代验证。
* 一般 $k>\omega+1$ 与实点未处理。

## 残留价值

* 一条按专家裁决修正过的、可寄的定理陈述；把 (4.2)、$\mathbb P((E+F_0)^\perp)$、总 incidence 空间写进了正式框架。
* 与 112 的表配套：$k=3$ 的秩层数据可直接代入。
* 为论文包的“投影约束定理”一节提供了正确版本。

## 相关文件

* [attempts/107](107_projective_constrained_theorem_v2.md)（旧稿；本文件修正其 admissibility 与底空间）
* [attempts/108](108_layer_constancy.md)（$\dim X_S$ 与 (4.2)）
* [attempts/112](112_incidence_table.md)（$k=3$ 的秩层表）
* [attempts/110](110_d2_all_bad_example.md)（$d=2,U_0=0$ 全坏）
* [proof/B.24/README.md](../../../proof/B.24/README.md)（闭性、定理 A）

## 状态

* 定理：**[草稿，M2]**；按专家 52 号修正；结构部分依赖 B.24（M3）。
* 实例：112 的表（$k=3$）。
* 未做：不可约分量、一般 $k$、实点、一般 lifting。
