# 806 $\rho$ 判据只是充分条件：802/803 的谱形式必要性被反例否定

## 目标

审计 [802](802_thin_two_extremes.md) 与 [803](803_thin_feas_problem.md) 的 $\rho$ 判据：

$$\text{802/803：}\quad U\ \text{坏}\iff\exists\lambda_0\in\operatorname{spec}(Z''):\ \rho(\lambda_0)<d',
\qquad \rho(\lambda)=\dim\operatorname{span}\bigl(T\cap U,\{\lambda H_i-H_iZ''\}\bigr).$$

本文给出一个 [精确验证] 的反例，说明 **$\Leftarrow$ 成立、$\Rightarrow$ 不成立**；因此
802 的"可行 $\iff\deg g_\rho=0$"与 803 的谱形式/交数判据都不能作为充要判据。

## 反例

取 $k=4$、$q=3$、$d'=2$、$t=2$、$T=\operatorname{span}\{e_1,e_2\}$、$Z''=\operatorname{diag}(0,0,1,0)$，

$$H=\begin{pmatrix}e_1\\ e_2+e_3\\ e_1+e_2+e_3\end{pmatrix},\qquad U=\operatorname{row}H=\operatorname{span}\{e_1,e_2+e_3\}.$$

- $a=\dim(U\cap T)=1$，且 $d'+t-k=0<a=1<2=d'$：**严格薄层**。
- **相容**：$UZ''=\mathbb Ce_3\subseteq U+T=\operatorname{span}\{e_1,e_2,e_3\}$。
- **纤维**（`fibre.py` 精确求解）：$G'$ 的行形如
  $$(c_1,0,0,0),\quad(c_2,1,0,0),\quad(c_3,1,0,0).$$
- **坏**：在 $\lambda=1$ 处 $P(1)=H-HZ''-G'$ 的三行都落在 $\mathbb Ce_1$，故
  $\operatorname{rank}P(1)=1<d'=2$ 对**每个** $G'$ 成立；$2$-阶子式的 gcd 是 $\lambda-1$。
- **$\rho$ 判据失效**：$T\cap U=\mathbb Ce_1$，
  $$\rho(0)=\dim\operatorname{span}\{e_1,e_3\}=2,\qquad
    \rho(1)=\dim\operatorname{span}\{e_1,e_2\}=2,$$
  没有 $\rho<d'$。按 802/803 的判据，$U$ 应"可行"；实际 $U$ 坏。

证书：[thin_rho_gap.py](../thin_rho_gap.py)（断言相容、纤维、$\gcd=\lambda-1$、$\rho(0)=\rho(1)=2$）。

## 为什么 $\rho$ 判据会漏掉坏性

$\rho$ 只看 $T\cap U$ 与 $H(\lambda I-Z'')$ 的和空间，**丢掉了每个纤维行
$G_i'\in T\cap(U-H_iZ'')$ 可以沿 $T$ 平移的方向**。在反例里，$G_i'$ 的 $e_2$ 分量恰好抵消
$H_i(1-Z'')$ 的 $e_2$ 分量，使整行落进 $\mathbb Ce_1$；这个方向不在 $T\cap U=\mathbb Ce_1$ 里，
所以 $\rho$ 看不到。

正确的对象是 Paper V 的纤维函数域 gcd（对所有 $G'$ 同时取子式 gcd），它在反例中给出 $\lambda-1$，
与坏性一致；802 的 $g_\rho$ 只用了 $[T\cap U;\lambda H-HZ'']$，是**更弱**的对象。

## 同一个反例也推翻 803 的幂等充要条件

803 声称：$Z''=P$ 幂等时（$a=1,d'=2$），

$$U\ \text{坏}\iff \operatorname{row}(UP)\subseteq S\ \text{或}\ \operatorname{row}(U(I-P))\subseteq S,
\qquad S=T\cap U.$$

取 806 的实例：$P=\operatorname{diag}(0,0,1,0)$ 幂等，$U=\operatorname{span}\{e_1,e_2+e_3\}$，
$S=\mathbb Ce_1$。则

$$UP=\mathbb Ce_3\not\subseteq S,\qquad U(I-P)=\operatorname{span}\{e_1,e_2\}\not\subseteq S,$$

按 803 的条件 $U$ 应"不坏"；但 806 已算出 $U$ 坏（$P(1)$ 的秩为 $1<2$）。
因此**幂等充要条件也被同一反例否定**（ChatGPT 2026-11-29 核对确认）。

## 正确的替代对象（ChatGPT 建议，待 Lean 化）

$\rho$ 的问题是把每行的可选取值压成了和空间。正确的对象应保留**逐行仿射选择**：
对固定 $U,\lambda$，令

$$V_i(U)=U\cap(H_iZ''+T),\qquad
r_U(\lambda)=\max_{K_i\in V_i(U)}\operatorname{rank}\begin{pmatrix}\lambda H_1-K_1\\ \vdots\\ \lambda H_q-K_q\end{pmatrix}.$$

则（定义直接给出）固定 $\lambda$ 的整纤维坏 $\iff r_U(\lambda)<d'$。
若 Paper V 的固定谱因子定理（$q>d'$ 时逐点坏 $\Rightarrow$ 一致坏）成立，则

$$U\ \text{坏}\iff\exists\lambda\in\operatorname{spec}(Z''):\ r_U(\lambda)<d'.$$

这保留了有限谱点结构，但把 $\rho$ 的"和空间维数"换成了"逐行仿射最大秩"；反例中
$r_U(1)=1<2$ 而 $\rho(1)=2$。**注意**：这一步依赖固定谱因子定理（纸面，尚未 Lean 化），
所以目前只能作为修复路线，不能作为已验证判据；在 Lean 化之前，固定 $U$ 的可靠判据仍是
Paper V 的纤维函数域 gcd（`CriterionNecessity.lean`）。

## 商空间最大秩定理（[已证-纸面] + [Lean]）

把 ChatGPT 的 $r_U$ 写成可证明的形式。设 $q>d'$，$S=U\cap T$，$a=\dim S$，
纤维 $\mathcal F=G_0+S^q$（逐行 coset；非空时成立）。对固定 $\lambda$，令
$P_G(\lambda)=\lambda H-HZ''-G$，$\pi_S:V\to V/S$，$P_0=P_{G_0}(\lambda)$。

> **定理.** $\displaystyle \max_{G\in\mathcal F}\operatorname{rank}P_G(\lambda)
> = a+\operatorname{rank}\bigl(\pi_S P_0(\lambda)\bigr)$，且最大值可达到。
> 因此 $\forall G\in\mathcal F,\ \operatorname{rank}P_G(\lambda)<d'
> \iff \operatorname{rank}\bigl(\pi_S P_0(\lambda)\bigr)<d'-a$。

> **锐化（[811](811_max_rank_min_form.md)）**：对任意 $q$，最大值应为
> $\min\bigl(q,\ a+\operatorname{rank}(\pi_S P_0(\lambda))\bigr)$；本节的 $q\ge a+r$ 是其特例。
> 应用场景（$r<d'-a$、$q>d'$）恒满足 $q\ge a+r$，故下面的判据不变。

**证明.** 记 $r=\operatorname{rank}(\pi_S P_0)$。

*上界*：$P_G\equiv P_0\pmod S$（逐行差在 $S$ 中），故 $\operatorname{rank}P_G
\le \dim S+\operatorname{rank}(\pi_S P_G)=a+r$。

*下界*：取 $P_0$ 的 $r$ 行使其像在 $V/S$ 中独立；把它们排成 $r\times q$ 的系数矩阵 $M$
（作用在行组合上），$\ker M\subseteq\mathbb C^q$ 的维数是 $q-r$。因 $r\le d'-a$ 且 $q>d'$，
$$\dim\ker M=q-r\ge q-(d'-a)=(q-d')+a>a .$$
取 $a$ 个线性无关的 $c^1,\dots,c^a\in\ker M$。对 $c\in\ker M$，组合
$\sum_i c_iP_{0,i}$ 落在 $S$ 中（模 $S$ 为零），记其 $S$-分量为 $L(c)$。
选择 $\sigma_i\in S$ 使 $a\times a$ 矩阵 $\bigl(\sum_i c^j_i\sigma_i\bigr)_{j}$ 可逆：
这是 $S^q\to S^a$ 的满射（系数矩阵 $C=(c^j_i)$ 行满秩 $a$，逐 $S$ 坐标解线性方程即可）。
令 $G=G_0+\sigma$，则 $P_G$ 的行空间投影到 $V/S$ 的维数是 $r$，其核经 $L_\sigma$ 映满 $S$
（维数 $a$），故 $\operatorname{rank}P_G=r+a$。$\square$

**推论（固定 $\lambda$ 的整纤维坏性）**：
$$\forall G\in\mathcal F,\ \operatorname{rank}P_G(\lambda)<d'
\iff \operatorname{rank}\bigl(\pi_S P_0(\lambda)\bigr)<d'-a .$$
这一步只用有限维线性代数，不依赖 Theorem 13；再加上 Paper V 的固定谱因子定理，才得到
$U$ 坏 $\iff\exists\lambda\in\operatorname{spec}(Z''):\operatorname{rank}(\pi_S P_0(\lambda))<d'-a$。

> **Lean 证书（2026-11-29）**：artifact 仓库 `Q1Paper/PaperV/QuotientRank.lean` 机器验证了
> 上述抽象形式：`rank_row_le`（上界）、`exists_rank_row_eq`（$q\ge a+r$ 时达到 $a+r$）、
> `forall_rank_row_lt_iff`（$a+r\le d'$、$q\ge a+r$ 时整纤维坏 $\iff r<d'-a$）；
> exit 0，三条标准公理。**未做的**：把这个抽象定理实例化到矩阵 $P_G(\lambda)$ 与
> $S=U\cap T$（目前是“纸面实例化 + Lean 内核”），以及固定谱因子定理的 Lean 化。

## 结论

- **坏 $\Rightarrow\exists\lambda:\rho<d'$**：**假**（本反例），这是本文确认的部分。
- **$\rho<d'$ $\Rightarrow$ 坏**：802 的证明把 $G'$ 的行当作落在 $S=T\cap U$ 里；一般纤维中
  $G'$ 还可以有 $T/S$ 方向的分量，因此这个方向也**没有**被证明。本文不声称它成立。
- 因此 802 的"可行 $\iff\deg g_\rho=0$"、803 的谱形式与交数判据都**不能**当充要判据；
  依赖它们的"整层坏/整层可行"分类需要重新审计。

## 受影响的下游

- [THIN_STRATUM_SUMMARY.md](../THIN_STRATUM_SUMMARY.md) 的"谱形式（已证）"、"幂等充要"、
  "坐标投影族谓词"等行都建立在谱形式上，需逐条重查；本文只否定必要性，不否定那些行本身的
  数据/充分方向。
- [805](805_thin_generic_point_gap.md) 的 $C_a$ 结构、$S_a$ 一般点论证不依赖 $\rho$ 的必要性，
  不受影响；但"坏性只依赖 $U\cap T$"之类的说法若出现，必须撤回。
- Paper V 的 Theorem 4 判据用的是纤维函数域 gcd，不是 $g_\rho$，不受本反例影响。

## 等级与后续

- 反例：**[精确验证]**（`thin_rho_gap.py`）+ **[Lean]**（artifact 仓库
  `Q1Paper/PaperV/RhoCounterexample.lean`：`rank_P_lt_two`、`rho_zero = rho_one = 2`、
  `rho_criterion_necessity_fails`；exit 0，三条标准公理）。
  Lean 版用 `{0,1}` 作为谱的替身（`spec(Z)={0,1}` 只在 docstring），gcd 未形式化。
- 待办：按 806 重写 802/803 的判据为"充分条件（待重审）+ 正确判据（纤维 gcd / 仿射最大秩 $r_U$）"；
  若要采用 $r_U$，需先 Lean 化它依赖的固定谱因子定理。

## 相关文件

- [802](802_thin_two_extremes.md)、[803](803_thin_feas_problem.md)、[805](805_thin_generic_point_gap.md)；
- 证书：[thin_rho_gap.py](../thin_rho_gap.py)；Lean：artifact `Q1Paper/PaperV/RhoCounterexample.lean`；
- Paper V 的正确判据：`Q1Paper/PaperV/CriterionNecessity.lean`、`Gauss.lean`。
