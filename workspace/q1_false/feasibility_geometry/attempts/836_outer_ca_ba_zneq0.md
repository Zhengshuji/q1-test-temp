# 836 外层：$Z''\ne0$ 时 $\mathcal C_a$ 的分量分类（否决"不可约"）

## 目标

[818](818_Z0_irreducible.md) 已证 $Z''=0$ 时 $\mathcal C_a$ 不可约。本文处理 $Z''\ne0$，回答：

> **Q1.** $Z''\ne0$ 时 $\mathcal C_a=\{U:\dim(U\cap T)=a,\ UZ''\subseteq U+T\}$ 是否不可约？

**答案是否定的**：只要 $Z''(T)\subseteq T$ 且 $Z''$ 在 $V/T$ 上的诱导算子有 $\ge2$ 个不同特征值，
$\mathcal C_a$ 就有多个分量；分量恰好由该算子的不变子空间分类，个数可以是
$\binom{k-t}{d'-a}$（指数级）。[815](815_component_count_exponential.md) 的
$\binom{t}{a}$ 是错的，但"分量数可指数"这个结论在修正后**仍然成立**。

另有两个参数无关的 no-go：

- **$a=0$ 时整层坏**（任意 $q,d',Z''$），故 THIN-FEAS 只需 $a\ge1$；
- **$Z''(T)\subseteq T$ 时整层坏**（任意 $q,d'$，$a<d'$），故剩下的只有
  $Z''(T)\not\subseteq T$ **且** $a\ge1$。

两者是同一个 **PBH 商空间谱障碍**（$(A,B)$ 不可控 ⇒ 整层坏）的特例；加上 $(A,B)$ 可控这一层后，
剩余区域收缩为 $a\ge1$、$Z''(T)\not\subseteq T$、$(A,B)$ 可控。

$r=d'-a=1$ 这一层已**完整解决**：存在 good 纤维点 $\iff B=F_U|_S\ne0$ 且 $q>d'$，
且 good 参数是纤维参数空间的非空 Zariski 开稠密集。更强地，**任意 $r$** 下固定 $U$ 的纤维可行性
都有同一判据：good $\iff(A,B)$ 可控且 $q>d'$（见下文"固定 $U$ 的完整分类"）。

## 先前工作与核对

- [818](818_Z0_irreducible.md)：$Z''=0$ 时 $\mathcal C_a=\mathcal S_a\setminus\mathcal S_{a+1}$ 不可约；
  本文的命题在 $\delta=0$ 时退化为它，因此与 818 相容。
- [805](805_thin_generic_point_gap.md)：一般点须取 $\mathcal C_a$ 的不可约分支；判定依赖 $\mathcal B_a$ 闭。
- [803](803_thin_feas_problem.md) 引 Paper V 推论 12：$\mathcal B_a$ 在固定 $a$ 层上闭；804 只否定全局闭性。
- [814](814_a_dminus2_decision_plan.md)/[816](816_constructible_not_generic.md) 的"$\mathcal B_a$ 非闭、一般点不足"已撤回。
- [815](815_component_count_exponential.md) 的计数已撤回（纤维指标数，不是分量数）。
- [806](806_rho_criterion_not_necessary.md)：不存在单点 $\rho<d'$ 的必要判据。
- [802](802_thin_two_extremes.md)：$UZ''\subseteq T\cap U$ 且 $a<d'$ $\Rightarrow$ $\lambda=0$ 处整层坏（可证的整层坏机制）。

## 命题（$Z''(T)\subseteq T$ 的分量分类）

设 $Z''(T)\subseteq T$，令 $q:V\to V/T$，$\delta:V/T\to V/T$ 为 $Z''$ 的诱导算子。
对 $U$ 记 $W'=q(U)\le V/T$（$\dim W'=d'-a$）。则

$$UZ''\subseteq U+T\quad\Longleftrightarrow\quad \delta(W')\subseteq W'.$$

**证明.** （$\Rightarrow$）$q(UZ'')=q(U)\delta$（因为 $Z''(T)\subseteq T$，$q$ 与 $Z''$ 可交换），
而 $UZ''\subseteq U+T$ 给出 $q(UZ'')\subseteq q(U)+q(T)=W'$，故 $\delta(W')=W'\delta\subseteq W'$。

（$\Leftarrow$）若 $\delta(W')\subseteq W'$，则 $q^{-1}(W')$ 包含 $U$（因为 $q(U)=W'$）与 $T$，
且 $\dim q^{-1}(W')=t+\dim W'=t+d'-a=\dim(U+T)$；所以 $q^{-1}(W')=U+T$。
对 $u\in U$，$q(uZ'')=\delta(q(u))\in\delta(W')\subseteq W'$，故 $uZ''\in q^{-1}(W')=U+T$。$\square$

**分量.** 固定 $\delta$-不变的 $W'\le V/T$（$\dim W'=d'-a$），令
$$X_{W'}=\{U\in\mathrm{Gr}(d',V):\ q(U)=W',\ \dim(U\cap T)=a\}.$$
记 $E=q^{-1}(W')$（$\dim E=t+d'-a$）。$\dim(U\cap T)=a$ 在 $U+T=E$ 时自动成立
（$d'+t-\dim E=a$），故
$$X_{W'}=\{U\in\mathrm{Gr}(d',E):\ U+T=E\},$$
是 $\mathrm{Gr}(d',E)$ 的**开**子集（$U+T\subseteq E$ 恒成立，$U+T=E$ 是开条件），
因而**不可约**，维数 $d'(t-a)$。
由命题，$\mathcal C_a=\bigsqcup_{W'\in I_r(\delta)}X_{W'}$，$I_r(\delta)=\{W'\in\mathrm{Gr}(r,V/T):\delta(W')\subseteq W'\}$，
且不同的 $W'$ 给出不交的 $X_{W'}$（$U$ 决定 $q(U)$）。

> **分支的准确说法.** $I_r(\delta)$ 本身是闭子簇，可以可约、可以是正维的
> （$\delta=\lambda I$ 时 $I_r=\mathrm{Gr}(r,V/T)$；$\delta$ 为单个 Jordan 块时每个 $r$ 至多一个点）。
> $q$ 把 $\mathcal C_a$ 纤维化到 $I_r(\delta)$ 上，纤维 $X_{W'}$ 不可约。因此
> $\mathcal C_a$ 的分支对应 $I_r(\delta)$ 的分支，**前提是各分支的预像不可约**
> （$I_r$ 有限或光滑时成立；一般奇异情形需要平坦性，本文不声称）。
> 只有 $I_r(\delta)$ 有限时才是"每个不变子空间一个分支"。
> （此点经 ChatGPT 2026-11-30 核对后修正。）

**推论（计数）.** 若 $\delta$ 在 $\mathbb C$ 上可对角化且特征值互异，则
$$\#\{\text{分支}\}=\binom{k-t}{d'-a}.$$
特别地 $t=0,a=0$ 给 $\binom{k}{d'}$（正是 805 的 $T=0$ 例）；$\delta=0$（含 $Z''=0$）
给唯一分支，回到 818；$\delta$ 为数量算子也给唯一分支（所有子空间不变）。

## 例子（[精确验证]）

[verify_ca_components.py](../verify_ca_components.py)：

| 参数 | $\delta$ | 预测分支数 | 结果 |
|---|---|---|---|
| $k=4,t=2,d'=2,a=1$，$Z''=\operatorname{diag}(1,2,3,4)$ | $\operatorname{diag}(3,4)$ | $\binom21=2$ | 等价性 590 个随机 $U$ 全部一致；两支各有相容代表；非不变 $W'$ 失败 |
| $k=5,t=2,d'=3,a=1$，$Z''=\operatorname{diag}(1,2,3,4,5)$ | $\operatorname{diag}(3,4,5)$ | $\binom32=3$ | 同上 |

覆盖范围：只这两组矩阵；命题本身是纸面证明。

## 定理：$Z''(T)\subseteq T$ $\Rightarrow$ 整层坏

> **命题.** 设 $Z''(T)\subseteq T$ 且 $a<d'$。则每个相容 $U$ 都 bad，即 $\mathcal C_a\subseteq\mathcal B_a$。

**证明.** 取 $W'=q(U)$（$\delta$-不变，$\dim r=d'-a$），$\lambda_0$ 为 $\delta|_{W'}$ 的复特征值，
$R(\lambda)=\lambda I-\delta|_{W'}$。对任意行组合 $c\in\mathbb C^q$，
$$q\bigl(cP(\lambda)\bigr)=\lambda q(cH)-q(cHZ'')=R(\lambda)\bigl(q(cH)\bigr),$$
这里用了 $cG\in T$ 与 $Z''(T)\subseteq T$。又
$$cP(\lambda)=\lambda cH-(cHZ''+cG)\in U,$$
因为每行 $h_iZ''+G_i\in U$（纤维关系），求和仍在 $U$。故
$$\operatorname{im}P(\lambda)\subseteq U\cap q^{-1}\bigl(R(W')\bigr),$$
后者维数 $=a+\operatorname{rank}R(\lambda)$（$q|_U$ 的核是 $S=U\cap T$，$\dim a$）。
在 $\lambda_0$ 处 $R$ 奇异，$\operatorname{rank}R\le r-1$，于是
$$\operatorname{rank}P(\lambda_0)\le a+r-1=d'-1<d'. \qquad\square$$

**推论.** $T$-不变（$Z''(T)\subseteq T$）的薄层数据一律 NO：$\mathcal C_a\subseteq\mathcal B_a$。
这与 818（$Z''=0$ 时 $\mathcal C_a$ 不可约）相容——不可约不等于可行；$Z''=0$ 时 $P(0)$ 的行全在 $S$ 中，
秩 $\le a<d'$。

**验证**：[verify_tinv_all_bad.py](../verify_tinv_all_bad.py) 在四个 $T$-不变数据上
（806 例、$e_3\mapsto e_1$、$\operatorname{diag}(1,\dots,4)$、$\operatorname{diag}(1,\dots,5)$）
随机 $U$ 与纤维参数的 gcd 次数都 $\ge1$。

**边界**：证明只用了 $Z''(T)\subseteq T$。若 $Z''(T)\not\subseteq T$，$q\circ Z''\ne\delta\circ q$，
上面的包含失效——这正是剩下的开放区域（配合 $a\ge1$）。

## $a=0$ 时整层坏（定理）

> **命题.** 设 $a=\dim(U\cap T)=0$ 且 $U$ 相容（$UZ''\subseteq U+T$）。则 $U$ 是 bad 的，
> 即 $\mathcal C_0\subseteq\mathcal B_0$。对任意 $q,d',Z'',T$ 成立。

**证明.** 由 $U\cap T=0$，分解 $hZ''=\varphi(h)+\tau(h)$（$\varphi(h)\in U$、$\tau(h)\in T$）唯一。
纤维点 $G\in T$ 满足 $hZ''+G\in U$，即 $\tau(h)+G=0$，故 $G=-\tau(h)$ 唯一确定（$a=0$ 时纤维本就是单点）。
于是
$$P(\lambda)h=\lambda h-hZ''-G=\lambda h-\varphi(h)=(\lambda I-\varphi)(h).$$
$\operatorname{row}(H)=U$（行是生成元即可，$q>d'$ 时不必是基），故
$\operatorname{rank}P(\lambda)=\operatorname{rank}(\lambda I-\varphi)$。
$\varphi:U\to U$ 是复线性算子，必有特征值 $\lambda^\ast$，于是 $\operatorname{rank}P(\lambda^\ast)<d'$，
即存在 $\lambda$ 使秩下降。$\square$

**推论.** 薄层里 $a=0$（即 $d'+t<k$）的情形**自动整层坏**，THIN-FEAS 只需考虑 $a\ge1$。
这也把 [715](715_d1_U_in_T.md) 的 $d'=1$ 结论（可行 ⇒ $U\subseteq T$）推广到任意 $d'$。

**验证**：[verify_qd_a0.py](../verify_qd_a0.py) 在 $q=d'=2$、$q=3>d'=2$、$q=2,d'=1$ 三组上
（$a=0$，不同 $Z''$）都得到 gcd 次数 $\ge1$。

## 统一判据：PBH 商空间谱障碍（2026-11-30 审读提出，已核对）

前两个定理其实是同一个结构的两个特例。设 $a<d'$、$\pi:V\to V/T$、$W=\pi(U)$（$\dim r=d'-a$），
$$\pi_U=\pi|_U:U\to W\ (\ker=S,\ \dim a),\qquad F_U(u)=\pi(uZ'').$$
相容性保证 $F_U$ 有定义（$uZ''\in U+T$）。令 $L_\lambda=\lambda\pi_U-F_U:U\to W$。

**引理 1（秩界）.** 对任意纤维点 $G$ 与任意 $\lambda$，
$$\operatorname{rank}P_G(\lambda)\le a+\operatorname{rank}L_\lambda.$$
证明：$cP(\lambda)\in U$（逐行纤维关系求和），且 $\pi(cP(\lambda))=L_\lambda(cH)$（用 $cG\in T$）。
故 $\operatorname{row}P(\lambda)\subseteq\pi_U^{-1}(\operatorname{im}L_\lambda)$，维数 $a+\operatorname{rank}L_\lambda$。

**引理 2（PBH 形式）.** 取截面 $\sigma:W\to U$（$\pi_U\sigma=I$），令
$A=F_U\sigma:W\to W$、$B=F_U|_S:S\to W$。则
$$\operatorname{im}L_\lambda=\operatorname{im}(\lambda I-A)+\operatorname{im}B.$$
换截面 $\sigma'=\sigma+\iota X$ 时 $A'=A+BX$、$B'=B$，可控性不变（$A+BX$ 与 $A$ 有同一可控子空间）。

**定理.** 若 $(A,B)$ **不可控**，则存在 $\lambda_0$ 使 $\operatorname{rank}L_{\lambda_0}<r$，
从而对**每个**纤维点 $G$ 都有 $\operatorname{rank}P_G(\lambda_0)\le a+r-1=d'-1$。即 $U$ bad。

**推论（前两个定理是特例）.**
- $a=0$：$S=0\Rightarrow B=0$，$(A,0)$ 不可控（$r\ge1$）——命题 A；
- $Z''(T)\subseteq T$：$F_U(S)=\pi(Z''(S))=0\Rightarrow B=0$，同样不可控——定理 B。

**边界（不可控是必要不充分）.** $q=d'$ 时 $R$ 为方阵，$\det(\lambda R-M)$ 次数 $d'$ 必有根，
故恒 bad（[665](665_template_theorem.md)），即使 $(A,B)$ 可控。审读给的两个例子：
- $V=\mathbb C^3,T=\mathbb Ce_1,U=\operatorname{span}\{e_1,e_2\},e_1Z''=e_2$，$q=d'=2$：
  $A=0,B$ 满射（可控），但 $\det P=\lambda^2-t\lambda-s$ 必有根 ⇒ bad；
- 同上但 $H=(e_1;e_2;e_1+e_2)$、$G=(0;0;e_1)$：$q=3>d'$，$\operatorname{rank}P(\lambda)=2$ 对所有 $\lambda$ ⇒ good。

对**任意** $r$，下一节证明加上 $q>d'$ 后可控变为**充分**（且一般纤维点 good）；
所以"可控不充分"只发生在 $q=d'$。

验证：[verify_pbh_bound.py](../verify_pbh_bound.py)（例 1 的 $2$ 次行列式、例 2 的五个 $\lambda$、以及一个
$Z''(T)\not\subseteq T$ 实例上的秩界）。

**剩余区域.** 只有同时满足
$$a\ge1,\qquad Z''(T)\not\subseteq T,\qquad (A,B)\ \text{可控}$$
的 $U$ 才可能 good。下面的定理进一步说：只要可控且 $q>d'$，纤维点就是**一般 good**，
不需要再算 $\gcd_I\det(\lambda R-M)_I$。

### 固定 $U$ 的完整分类（任意 $r$）

> **定理.** 设 $a=\dim(U\cap T)<d'$、$q\ge d'$，$L_\lambda=\lambda\pi_U-F_U$。则
> $$\exists G\in\mathcal F_U:\ \operatorname{rank}P_G(\lambda)=d'\ \ \forall\lambda
> \iff (A,B)\ \text{可控}\ \Bigl(\iff\operatorname{rank}L_\lambda=r\ \forall\lambda\Bigr)\ \text{且}\ q>d'.$$
> 条件成立时，good 纤维点构成纤维（仿射空间 $\dim qa$）的**非空 Zariski 开稠密集**；
> bad 参数闭包的余维至少 $q-d'$。

**证明.** （必要性）若存在 $\lambda_0$ 使 $\operatorname{rank}L_{\lambda_0}<r$，由秩界
$\operatorname{rank}P_G(\lambda_0)\le a+\operatorname{rank}L_{\lambda_0}\le d'-1$，任意 $G$ 都 bad。
若 $q=d'$：取 $U$ 的坐标后 $P_G(\lambda)=\lambda X-Y_D$ 是方阵（$X$ 满列秩、$q=d'$），
$\det$ 是次数 $d'$、首项 $\det X\ne0$ 的多项式，必有复根，任意 $G$ 都 bad。

（充分性）设可控且 $q>d'$。取截面 $\sigma:W\to U$，$U=S\oplus\sigma(W)$；写
$H_U=(X_S\mid X_W)$（$q\times(a+r)$，满列秩），并令
$$Y_\lambda:=L_\lambda H_U\in\mathbb C^{q\times r},\qquad
\operatorname{rank}Y_\lambda=\operatorname{rank}L_\lambda=r.$$
在 $U$ 的坐标下
$$P_G(\lambda)=\bigl[\,Y_\lambda\ \big|\ \lambda X_S-D\,\bigr]\in\mathbb C^{q\times(a+r)},$$
其中 $X_S\in\mathbb C^{q\times a}$ 是 $H$ 各行的 $S$-坐标，$D\in\mathbb C^{q\times a}$ **自由**（纤维方向 $S^q$，
$\sigma_i\mapsto p_i+\sigma_i$）。固定 $\lambda$，$\operatorname{rank}Y_\lambda=r$。于是
$$\operatorname{rank}P_G(\lambda)<r+a\iff \operatorname{rank}\bigl((\lambda X_S-D)\bmod\operatorname{col}Y_\lambda\bigr)\le a-1.$$
$D\mapsto(\lambda X_S-D)\bmod\operatorname{col}Y_\lambda$ 是满射仿射映射，目标是 $(q-r)\times a$ 矩阵；
秩 $\le a-1$ 的簇余维 $(q-r-a+1)(a-a+1)=q-d'+1$。故坏关联簇
$\mathfrak Z\subset\mathbb A^1\times\mathbb C^{q\times a}$ 满足
$$\dim\mathfrak Z\le qa+1-(q-d'+1)=qa-(q-d')<qa\qquad(q>d').$$
投影 $\mathfrak Z\to\mathbb C^{q\times a}$ 不是满射，故存在非空 Zariski 开集，其中每个 $D$ 对所有 $\lambda$ 满秩。$\square$

### 外层判据：不存在相容的余维一子空间（2026-11-30 审读提出，已核对）

> **命题.** 设 $U\in\mathcal C_a$，$S=U\cap T$，$d'=\dim U$，$r=d'-a$。则
> $$(A_U,B_U)\ \text{不可控}\iff\exists U':\ S\subseteq U'\subsetneq U,\ \ \dim U'=d'-1,\ \ U'Z''\subseteq U'+T.$$
> 即：**可控 $\iff$ 不存在与 $U$ 同交空间、且自身相容的余维一子空间。**

**证明.** （$\Leftarrow$）取 $K=\pi(U')\subset W$（超平面，$\dim r-1$）。$U'Z''\subseteq U'+T$ 等价于
$F_U(U')\subseteq K$，即 $B(S)+A(K)\subseteq K$。于是可控子空间
$\mathcal R=\sum_jA^j(\operatorname{im}B)\subseteq K\subsetneq W$，不可控。

（$\Rightarrow$）不可控时 $\mathcal R\subsetneq W$ 是 $A$-不变真子空间，含 $\operatorname{im}B$。
在 $W/\mathcal R$ 上取左特征向量（复域存在），其核给出 $W$ 中含 $\mathcal R$ 的 $A$-不变超平面 $K$。
令 $U'=\pi_U^{-1}(K)$，则 $S\subseteq U'$、$\dim U'=d'-1$、$U'Z''\subseteq U'+T$。$\square$

**推论.** $r=1$ 时唯一的 $U'$ 是 $S$，故可控 $\iff SZ''\not\subseteq T$（即 $B=F_U|_S\ne0$）。

**开性.** 在 $\mathcal C_a$ 上取相对超平面丛
$\mathfrak H=\{(U,U'):U'\subset U,\ S_U\subseteq U',\ \dim U'=d'-1\}$（纤维 $\mathrm{Gr}(r-1,W)$，proper）。
相容条件 $U'Z''\subseteq U'+T$ 是闭条件，故其像是闭集，即**不可控集闭、可控集开**。
于是若 $\mathcal C_a$ 不可约且含一个可控点，则一般点可控 ⇒ 在 $q>d'$ 下 THIN-FEAS = YES；
$\mathcal C_a$ 可约时只能逐分支断言。

（good 集本身是开集也可直接看出：把 $\lambda$ 齐次化到 $\mathbb P^1$，$\operatorname{rank}(sX-tM_D)<d'$
是闭条件，$[1:0]$ 处 $sX-tM_D=X$ 满列秩，故坏集是闭集的 proper 像，good 集开。）

验证：[verify_hyperplane_criterion.py](../verify_hyperplane_criterion.py)：$r=2$ 可控实例的有理网格上不存在相容 $U'$；
$B=0$ 的 806 例中 $U'=S$ 就是相容的余维一子空间。

### 特例 $r=1$：$\ell(\lambda)\ne0$ 与"共线"判据

$r=1$ 时 $L_\lambda:U\to W$ 是一维值域，可控 $\iff L_\lambda\ne0\ \forall\lambda$；把 $L_\lambda$ 写成标量
$\ell_i(\lambda)=\lambda t_i-q_i$（行）与 $S$-分量 $S_i(\lambda)=\lambda s_i-p_i-\sigma_i$，则
$$\operatorname{rank}P(\lambda)=\dim\operatorname{span}\{(\ell_i(\lambda),S_i(\lambda))\}_i\le a+1.$$
- $a=1$：$(\ell_i,S_i)\in\mathbb C^2$，bad $\iff\exists\lambda$ 全共线；
- $a>1$：bad 只是"张成维数 $\le a$"，全共线仅为充分条件（$a=2$ 的反例：$U=V=\mathbb C^3$、
  $T=\operatorname{span}\{e_1,e_2\}$、$e_1Z''=e_0$，$H=(e_0;e_1;e_2;e_0+e_1+e_2)$、$G=(e_1;0;0;e_1)$
  在 $\lambda=0$ 处秩 $2<3$，但行只张成 $\operatorname{span}\{e_0,e_1\}$）。

**恒等式.** 设 $F_U(u_0)=\alpha w$、$F_U(s)=\beta(s)w$。由 $q_i=\beta(s_i)+\alpha t_i$ 得
$$\ell(\lambda)=(\lambda-\alpha)t-X_Sb,$$
$b$ 为 $\beta$ 的坐标。$X=(t\mid X_S)$ 满列秩，故 $B\ne0\iff b\ne0$ 推出
$\ell(\lambda)\ne0\ \forall\lambda$——这正是定理中可控性在 $r=1$ 的显式形式。

验证：[verify_general_classification.py](../verify_general_classification.py) 在一个
$a=1,d'=3,q=4,r=2$ 的可控实例上得到 19/20 个随机纤维点 good，且 $q=d'=3$ 与 $B=0$ 各 10 组全 bad；
[verify_r1_classification.py](../verify_r1_classification.py) 在 $a=1$ 上核对 $B\ne0,q=3$ 有 good、
$B=0$ 与 $q=d'=2$ 全 bad；[verify_r1_pairs.py](../verify_r1_pairs.py) 核对秩等式（150 组）。

> **对 836 早期结论的影响**：审读中的"PBH 可控不充分"由 $q=d'$ 的例子造成；加入 $q>d'$ 后可控变成**充分**。
> 于是固定 $U$ 的纤维可行性有一个**无需 gcd** 的判据；Paper V 的 gcd 判据仍是等价的另一种写法。

## 一个失败的尝试：$a=0$ 的"变化"反例不成立

原本想用 $k=4,T=\mathbb Ce_1,d'=1,a=0,Z''=\operatorname{diag}(1,2,3,4)$、
$W'=\mathbb Ce_3$ 构造"同一分支一好一坏"：$U=\mathbb Ce_3$ 显然 bad（$P=(\lambda-3)e_3$），
而 $U=\operatorname{span}\{e_3+e_1\}$ 一度被算成 good。**这个 good 是错的**：

$a=0$ 时纤维点是方程 $hZ''+G\in U$、$G\in T$ 的**联立解**，不是"取 $hZ''$ 的 $T$-分量再取负"。
对 $h=e_3+e_1$，正确解是 $G=2e_1$（此时 $hZ''+G=3(e_3+e_1)\in U$），于是
$$P(\lambda)=\lambda(e_3+e_1)-(3e_3+e_1)-2e_1=(\lambda-3)(e_3+e_1),$$
gcd 仍是 $\lambda-3$，**两个点都 bad**。

错误解 $G=-e_1$ 会给出 $P=[\lambda,0,\lambda-3,0]$、gcd $=1$ ——但它不满足 $hZ''+G\in U$
（$hZ''-e_1=3e_3\notin\operatorname{span}\{e_3+e_1\}$）。证书与负对照：
[verify_badness_a0.py](../verify_badness_a0.py)（含"$G=-e_1$ 不是纤维点"的断言）。

**结论**：这一例**没有**推翻"badness 在分支上为常数"；该问题仍然开放。
教训：$a=0$ 的纤维不是自由参数，必须解联立方程，不能只按 $T$-投影消去。

## 含义

- **"$Z''\ne0$ 时不可约"是假的**；但分量结构比一般分量分解简单得多：它只依赖**一个算子**
  $\delta=Z''|_{V/T}$ 的不变子空间簇 $I_r(\delta)$，而不是 $\mathcal C_a$ 的抽象分解。
- 因此"分量枚举"在最坏情形确实可能指数（$\binom{k-t}{d'-a}$），但它现在是**可计算、可参数化**的：
  每个分支是一族 $U$（$\mathrm{Gr}(d',q^{-1}(W'))$ 的开集）。
- 对 THIN-FEAS：分支已经**显式**（每个 $X_{W'}$ 是 $\mathrm{Gr}(d',q^{-1}(W'))$ 的开集）。
  "badness 在分支上是否常数"**仍开放**（$a=0$ 的反例尝试失败）；若常数，判定只需每支一个点；
  若非常数，NO 侧要在一般点上做函数域 gcd，随机点不够。
- 815 的错误计数被替换为正确的 $\binom{k-t}{d'-a}$；这也解释了为什么 805 的 $T=0$ 例给 $\binom{k}{d'}$。

## 下一步

1. **外层：$\mathcal C_a$ 上可控性的可达性**。固定 $U$ 已解决；用子空间判据，
   剩下的是
   $$\exists U\in\mathcal C_a:\ \text{不存在相容的}\ S\subseteq U'\subsetneq U,\ \dim U'=d'-1.$$
   不可控集是闭集（相对超平面丛的 proper 像），故若 $\mathcal C_a$ 不可约且含一个可控点，
   则一般点可控 ⇒ THIN-FEAS = YES；$\mathcal C_a$ 可约时逐分支判。
   外层已参数化为 $\mathcal B_a$ 上的仿射丛，见 [845](845_outer_parametrization.md)。
2. **一般 $Z''$ 的 $\mathcal C_a$ 分量结构**：$Z''(T)\not\subseteq T$ 时不再是 $\delta$-不变子空间的并；
   若 $\mathcal C_a$ 可约，需逐支判可控性。
3. 与 [802](802_thin_two_extremes.md) 的 $\lambda=0$ 机制对接：$UZ''\subseteq T\cap U$ 对应
   $W'=0$ 且 $q(UZ'')=0$，是 $X_0$ 这一支的整支坏。

## 最终结论

$$\boxed{\ Z''(T)\subseteq T:\quad \mathcal C_a\ \text{的分支}\ \leftrightarrow\ I_r(\delta)\ \text{的分支},\ \ I_r(\delta)=\{W':\delta(W')\subseteq W'\};\ }
$$
特征值互异时 $I_r(\delta)$ 有限、分支数为 $\binom{k-t}{d'-a}$（可指数）。所以"分量 + 一般点"路线在一般情形
不能靠"$\mathcal C_a$ 不可约"来消去枚举；"badness 在分支上是否常数"仍开放（$a=0$ 的尝试失败）。

另有 $a=0$ 的整层坏定理（任意 $q,d',Z''$）与 $Z''(T)\subseteq T$ 的整层坏定理（任意 $q,d'$）；
两者是同一个 **PBH 商空间判据**的特例。更强的结论是：**固定 $U$ 的纤维可行性有完整分类**——
good $\iff(A,B)$ 可控且 $q>d'$，且一般纤维点 good（任意 $r$）。
于是外层只剩一个问题：**$\mathcal C_a$ 中是否存在 $(A,B)$ 可控的 $U$**（$q>d'$ 是全局条件）。
这个条件还可写成纯子空间形式：不存在相容的 $S\subseteq U'\subsetneq U$、$\dim U'=d'-1$；
不可控集闭、可控集开，故不可约 $\mathcal C_a$ 上只需一个可控点。

## 放弃原因

不适用（正面分类 + 反例）。

## 残留价值

- 给出 $\mathcal C_a$ 在 $Z''(T)\subseteq T$ 时的完整分量描述与正确计数，替换 815 的错误结论。
- 把"不可约性"这个开放问题在 $T$-不变情形完全解决（答案：否）。
- 把两个孤立 no-go 统一为 $(A,B)$ 可控性判据：不可控 ⇒ 整层坏；可控只是必要条件，
  剩余区域为 $a\ge1$、$Z''(T)\not\subseteq T$、$(A,B)$ 可控。
- **固定 $U$ 的完整纤维分类（任意 $r$）**：good $\iff(A,B)$ 可控且 $q>d'$；条件成立时 good 参数是
  Zariski 开稠密集，bad 闭包余维 $\ge q-d'$。这把内层从 gcd 判据降为可控性判据。
- $r=1$ 的显式形式：$\ell(\lambda)=(\lambda-\alpha)t-X_Sb$，$B\ne0\iff\ell\ne0\ \forall\lambda$。
- 为 THIN-FEAS 提供一个更小的枚举对象（$\delta$ 的不变子空间）。

## 相关文件

- [818](818_Z0_irreducible.md)、[805](805_thin_generic_point_gap.md)、[803](803_thin_feas_problem.md)、
  [806](806_rho_criterion_not_necessary.md)、[802](802_thin_two_extremes.md)；
- 外层参数化：[845](845_outer_parametrization.md)（$\mathcal C_a$ 是 $\mathcal B_a$ 上的仿射丛）；
- 撤回记录：[814](814_a_dminus2_decision_plan.md)、[815](815_component_count_exponential.md)、
  [816](816_constructible_not_generic.md)；
- 精确验证：[verify_ca_components.py](../verify_ca_components.py)、[verify_badness_a0.py](../verify_badness_a0.py)、
  [verify_tinv_all_bad.py](../verify_tinv_all_bad.py)、[verify_qd_a0.py](../verify_qd_a0.py)、
  [verify_pbh_bound.py](../verify_pbh_bound.py)、[verify_r1_pairs.py](../verify_r1_pairs.py)、
  [verify_r1_classification.py](../verify_r1_classification.py)、
  [verify_general_classification.py](../verify_general_classification.py)、
  [verify_hyperplane_criterion.py](../verify_hyperplane_criterion.py)；
- 综述：[THIN_STRATUM_SUMMARY.md](../THIN_STRATUM_SUMMARY.md)。
