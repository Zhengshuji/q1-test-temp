# 845 外层参数化：$\mathcal C_a$ 是 Grassmannian 上的仿射丛

## 目标

按 2026-11-30 的外层计划（审读建议），把
$$\mathcal C_a=\{U:\dim U=d',\ \dim(U\cap T)=a,\ UZ''\subseteq U+T\}$$
参数化为 $(S,E,\phi)$，证明相容性等价于一个**线性方程**，并给出纤维维数公式。
这一步把"Grassmannian 上的非线性搜索"变成"底空间 + 仿射纤维"，也为后续秩分层提供载体。

## 设定

$V=\mathbb C^k$，$T\le V$（$\dim t$），$\pi:V\to\bar V=V/T$，$Z'':V\to V$。
$U\le V$，$d'=\dim U$，$S=U\cap T$（$\dim a$），$E=\pi(U)$（$\dim b=d'-a$，即 $r=b$）。
取线性截面 $\sigma:\bar V\to V$（$\pi\sigma=\mathrm{id}$），于是 $V=T\oplus\sigma(\bar V)$。

## 命题 1（双射）

对固定 $(S,E)$，
$$\{U:\ \dim U=d',\ U\cap T=S,\ \pi(U)=E\}\ \longleftrightarrow\ \operatorname{Hom}(E,T/S).$$
$U$ 由 $\phi\in\operatorname{Hom}(E,T/S)$ 给出：
$$U=S\oplus\{\sigma(e)+t_e:\ e\in E,\ t_e\in T\ \text{是}\ \phi(e)\ \text{的任一提升}\}.$$

**证明.** 给定 $U$，对 $e\in E$ 取 $u_e\in U$ 使 $\pi(u_e)=e$，写 $u_e=\sigma(e)+t_e$；
换一个 $u_e'$ 只差 $U\cap T=S$，故 $t_e\bmod S$ 与选择无关，定义为 $\phi(e)$。
反之给定 $(S,E,\phi)$，上式定义子空间；$\pi(U)=E$、$U\cap T=S$（若 $\sigma(e)+t_e\in T$ 则 $\sigma(e)\in T$，故 $e=0$）。
两个方向互逆。$\square$

## 命题 2（相容性 = 线性方程）

令 $A_T=\pi Z''|_T:T\to\bar V$，$A_Q=\pi Z''\sigma|_E:E\to\bar V$。
若 $A_T(S)\subseteq E$，记 $\bar A_T:T/S\to\bar V/E$、$\bar A_Q:E\to\bar V/E$ 为诱导映射。则
$$UZ''\subseteq U+T\iff A_T(S)\subseteq E\ \text{且}\ \bar A_T\circ\phi=-\bar A_Q|_E. \tag{A}$$

**证明.** $U+T=\pi^{-1}(E)$，故相容 $\iff\pi(UZ'')\subseteq E$。
对 $u=s+\sigma(e)+t_e$：$\pi(uZ'')=A_T(s)+A_Q(e)+A_T(t_e)$。
先要对所有 $s\in S$ 有 $A_T(s)\in E$，即 $A_T(S)\subseteq E$；在此条件下模 $E$ 即得 (A)。$\square$

## 命题 3（可解性与纤维维数）

设 $A_T(S)\subseteq E$，记 $\Phi:\operatorname{Hom}(E,T/S)\to\operatorname{Hom}(E,\bar V/E)$，$\phi\mapsto\bar A_T\circ\phi$，
$\rho=\operatorname{rank}\bar A_T$。则

1. (A) 可解 $\iff\bar A_Q(E)\subseteq\operatorname{im}\bar A_T$；
2. 可解时解空间是仿射空间，维数
$$\dim\{\phi\}=b\,(t-a-\rho).$$

**证明.** $\operatorname{im}\Phi=\operatorname{Hom}(E,\operatorname{im}\bar A_T)$，故可解性即 $\bar A_Q(E)\subseteq\operatorname{im}\bar A_T$。
$\ker\Phi=\operatorname{Hom}(E,\ker\bar A_T)$，维数 $b\cdot\dim\ker\bar A_T=b(t-a-\rho)$。$\square$

## 推论（$\mathcal C_a$ 的丛结构）

令底空间
$$\mathcal B_a=\{(S,E):\ S\in\mathrm{Gr}(a,T),\ E\in\mathrm{Gr}(b,\bar V),\ A_T(S)\subseteq E,\ \bar A_Q(E)\subseteq\operatorname{im}\bar A_T\}.$$
则 $\mathcal C_a\to\mathcal B_a$ 的纤维是上述仿射空间，维数 $b(t-a-\rho)$（$\rho$ 在秩层上为常数）。因此

- $\mathcal C_a$ 的不可约分支与 $\mathcal B_a$ 的分支一一对应（纤维不可约）；
- $\dim\mathcal C_a=\dim\mathcal B_a+b(t-a-\rho)$（在 $\rho$ 常值的层上）。

**两个特例.**

- $Z''=0$：$A_T=A_Q=0$，$\mathcal B_a=\mathrm{Gr}(a,T)\times\mathrm{Gr}(b,\bar V)$ 不可约，故 $\mathcal C_a$ 不可约——回到 818。
- $Z''(T)\subseteq T$：$A_T=0$，条件退化为 $\bar A_Q(E)=0$，即 $\delta(E)\subseteq E$（$\delta=Z''|_{\bar V}$）。
  故 $\mathcal B_a=\{S\}\times\{\delta\text{-不变 }E\}$，分支由 $E$ 的不变子空间给出，
  个数 $\binom{k-t}{b}$（特征值互异）——回到 836 的分量计数（那里 $b=r$）。

## 秩分层（下一步的载体）

$\mathcal B_a$ 上可用的分层参数：$\rho=\operatorname{rank}\bar A_T$（$0\le\rho\le\min(t-a,b)$？实际 $\bar A_T$ 是 $t\to\bar V/E$，$\rho\le\min(t-a,\,k-t-b)$）与
$\operatorname{rank}\bar A_Q$、$\dim(A_T(S)\cap E)$ 等。在每个 $\rho$-层上，$\bar A_Q(E)\subseteq\operatorname{im}\bar A_T$ 是 $E$ 的闭条件，$\mathcal B_a$ 是 Grassmannian 乘积中的闭子集。

需要回答的两个问题：

1. $\mathcal B_a$ 的分支数是否被 $k,t,a,b$ 的多项式界住？
2. 每个分支是否有有理参数化（或至少可计算的一般点）？

## 验证

[verify_parametrization.py](../verify_parametrization.py)：固定 $k=5,t=2,a=1,b=2$、$S=\mathbb Ce_1$、$E=\operatorname{span}\{f_1,f_2\}$，
对 15 个随机整数 $Z''$ 核对：

- 由 $(S,E,\phi)$ 构造的 $U$ 满足 $\dim U=3$、$\dim(U\cap T)=1$、$\dim\pi(U)=2$；
- "$(A_T(S)\subseteq E)\wedge(A)$"与直接计算 $UZ''\subseteq U+T$ 完全一致；
- 纤维维数公式 $b(t-a-\rho)$ 的数值。

覆盖范围仅此一组 $(S,E)$ 与 15 个 $Z''$；命题本身是纸面证明。

## 最终结论

$$\boxed{\mathcal C_a\ \text{是}\ \mathcal B_a\ \text{上的仿射丛，纤维维数}\ b\,(t-a-\rho).}$$
外层的不可约性/分支问题完全转移到 $\mathcal B_a$；$\mathcal B_a$ 由 $A_T(S)\subseteq E$（Schubert 型）与
$\bar A_Q(E)\subseteq\operatorname{im}\bar A_T$（秩条件）定义。

## 放弃原因

不适用（正面结构定理，第一步）。

## 残留价值

- 把外层从"Grassmannian 非线性约束"降为"底空间 + 仿射纤维"；
- 统一解释了 818（$Z''=0$ 不可约）与 836（$T$-不变时的 $\binom{k-t}{b}$ 分支）；
- 给出后续秩分层与参数化研究的明确对象 $\mathcal B_a$。

## 相关文件

- [836](836_outer_ca_ba_zneq0.md)（分量与 no-go）、[818](818_Z0_irreducible.md)（$Z''=0$）、[805](805_thin_generic_point_gap.md)（分支一般点）；
- [verify_parametrization.py](../verify_parametrization.py)；
- [THIN_STRATUM_SUMMARY.md](../THIN_STRATUM_SUMMARY.md)。
