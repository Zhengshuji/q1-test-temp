# 809 generic combination：$D_c$ 非零见证的代数证明

## 目标

补上 Theorem 8/19 中 $D_c\not\equiv0$ 的代数门槛：从"纤维可行"（子式族 gcd $=1$）出发，
构造常数系数 $c$ 使 $f$ 与 $g_c=\sum_i c_i g_i$ 互素，从而
$D_c=\operatorname{Res}_\lambda(f,g_c)\not\equiv0$。

本文给出**纸面证明**，并标出可以 Lean 化的线性代数内核。

## 引理（generic combination，$K=\mathbb C$）

设 $f\in\mathbb C[\lambda]$ 非零，$g_1,\dots,g_m\in\mathbb C[\lambda]$，且
$$\gcd(f,g_1,\dots,g_m)=1 .$$
则存在 $c\in\mathbb C^m$，使
$$\gcd\bigl(f,\ \textstyle\sum_i c_i g_i\bigr)=1 .$$

**证明.**

1. 若 $f$ 是非零常数，则对任意 $c$，$\gcd(f,\sum c_i g_i)=1$（$f$ 是单位）。
2. 否则设 $f$ 的互异根为 $\lambda_1,\dots,\lambda_s\in\mathbb C$（$\mathbb C$ 代数闭）。
3. 对每个 $j$，不能所有 $g_i(\lambda_j)=0$：否则 $\lambda_j$ 是 $f$ 与全部 $g_i$ 的公共根，
   与 $\gcd(f,g_1,\dots,g_m)=1$ 矛盾。于是线性型
   $$\ell_j(c)=\sum_i c_i\,g_i(\lambda_j)$$
   非零。
4. 乘积 $P(c)=\prod_{j=1}^s \ell_j(c)$ 是 $\mathbb C[c_1,\dots,c_m]$ 中的非零多项式
   （非零线性型之积，整环）。
5. $\mathbb C$ 无限，故存在 $c$ 使 $P(c)\ne0$（非零多项式不能在所有点上为零）。
6. 取这样的 $c$，则 $h_c=\sum c_i g_i$ 在每个根 $\lambda_j$ 处非零，故 $f$ 与 $h_c$ 无公共根；
   在代数闭域上即 $\gcd(f,h_c)=1$。$\square$

**备注.** 第 5 步只需 $\mathbb C$ 无限；第 3 步用到"代数闭域上无公共根 $\iff$ 互素"。
若 $f$ 有重根，取互异根即可（公共根只看集合）。

## 推论（$D_c$ 非零见证）

设 $U$ 是一个可行的纤维点（$\mathcal F_U\ne\varnothing$），即存在 $y_0$ 使子式族
$\{f_I(y_0,\cdot)\}$ 的 gcd 为 $1$。取其中一个非零子式 $f=f_{I_0}$，其余为 $g_1,\dots,g_m$。
由引理，存在 $c$ 使 $f(y_0,\cdot)$ 与 $g_c(y_0,\cdot)$ 互素；于是
$$D_c(y_0)=\operatorname{Res}_\lambda\bigl(f(y_0,\cdot),g_c(y_0,\cdot)\bigr)\ne0,$$
故 $D_c\not\equiv0\in\mathbb C[y]$。

结合 artifact 仓库的 `Q1Paper/PaperV/ResultantSoundness.lean`
（坏纤维 $\Rightarrow D_c=0$），得到单侧性：坏纤维永不被报成可行，而可行纤维存在一个
$c$ 使 $D_c\ne0$。

## 等级与待办

- 本引理与推论：**[已证-纸面]**（上面的证明完整；未用采样）。
- **Lean 化目标**：
  1. 线性型版本：有限个非零线性型 $\ell_j:(\mathrm{Fin}\,m\to\mathbb C)\to_{\mathbb C}\mathbb C$，
     存在 $c$ 使所有 $\ell_j(c)\ne0$（非零多项式在 $\mathbb C^m$ 上有非零点，可复用
     `UnionZeros.exists_forall_eval_ne_zero`）。
  2. 根集版本：需要 `Polynomial.roots` 与"gcd=1 ⇒ 每个根处不全为零"；这部分较重。
- 如果 Lean 化根集版本成本过高，至少把线性型内核 Lean 化，并在论文中标明"根集步骤纸面"。

## 相关文件

- [806](806_rho_criterion_not_necessary.md)（薄层判据更正）；
- [807](807_theorem13_audit.md)（Theorem 13 审计）；
- artifact：`ResultantBound.lean`、`ResultantSoundness.lean`、`Probability.lean`。
