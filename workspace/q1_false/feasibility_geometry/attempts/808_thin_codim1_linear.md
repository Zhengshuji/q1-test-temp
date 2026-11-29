# 808 薄层余维 1（$a=d'-1$）：坏性线性化，硬度只能来自余维 $\ge2$

> **2026-11-29 注（过强表述）**：标题与"推论"里的"硬度只能来自 $a\le d'-2$"不能由本文推出——
> 本文只把**固定 $U$** 的坏性化为关于 $\lambda$ 的线性方程组；外层 $\exists U$、以及 $U$ 与 $G$
> 的耦合都未解决。稳妥说法：余维 1 的**固定纤维**判据线性可解；THIN-FEAS 在该层的复杂度仍开放。

## 目标

用 806 的商空间秩判据与 Paper V Theorem 13，分析薄层中 $a=d'-1$ 的情形，给出一个
比一般 $a$ 更简单的坏性判据，并据此缩小 THIN-FEAS 可能承载硬度的范围。

## 设定

$U\subseteq V=\mathbb C^k$，$d'=\dim U$，$S=U\cap T$，$a=\dim S=d'-1$，$\pi_S:V\to V/S$。
纤维 $\mathcal F_U=G_0+S^q$，$P_G(\lambda)=\lambda H-HZ''-G$。

由 806 的商空间最大秩定理（$d'-a=1$）：

$$\forall G\in\mathcal F_U,\ \operatorname{rank}P_G(\lambda)<d'
\iff \operatorname{rank}\bigl(\pi_S P_0(\lambda)\bigr)<1
\iff \pi_S P_0(\lambda)=0.$$

而 $\pi_S P_G(\lambda)=\pi_S P_0(\lambda)$（$G-G_0\in S^q$），所以固定 $\lambda$ 时：

- 若 $\pi_S P_0(\lambda)=0$，则**所有** $G$ 都坏（秩 $\le a<d'$）；
- 若 $\pi_S P_0(\lambda)\ne0$，则**至少有一个** $G$ 不坏（秩 $\ge d'$），但个别 $G$ 仍可能秩 $\le a$ 而坏。

因此"逐点坏"不能直接压成"固定 $\lambda$ 所有 $G$ 坏"；这一步正是 Theorem 13 的内容。

## 命题（$a=d'-1$ 的坏性判据）

假设 Paper V Theorem 13（固定谱因子）成立，$q>d'$。则

$$U\ \text{坏}\iff\exists\lambda\in\mathbb C:\quad
\pi_S\bigl(\lambda H-HZ''-G_0\bigr)=0 .$$

即：存在 $\lambda$ 使每一行
$$\lambda\,\pi_S(H_i)=\pi_S(H_iZ''+G_{0,i})$$
成立（$\pi_S(H_i)=0$ 的行要求右端为 $0$）。

**证明.** 固定 $\lambda$ 时，$\pi_S P_0(\lambda)=0$ $\Rightarrow$ 所有 $G$ 秩 $\le a<d'$。
反过来，逐点坏意味着每个 $G$ 都有某个 $\lambda_G$ 使 $\operatorname{rank}P_G(\lambda_G)<d'$；
Paper V Theorem 13（$q>d'$、共同纤维方向）把逐点坏提升为存在一个固定 $\lambda$ 使**所有** $G$
都坏；由 806 的等价式，这等价于 $\pi_S P_0(\lambda)=0$。$\square$

## 推论：余维 1 的 THIN-FEAS 是“线性方程组的可解性”

- 对固定 $U$，判据是一组关于**单个标量 $\lambda$** 的线性方程：每条非零行给出 $\lambda$ 的
  一个候选值，要求所有候选值一致；零行给出齐次条件。
- 因此 $a=d'-1$ 的坏性不是一般的行列式条件，而是“这些行向量是否共线于同一个 $\lambda$”的
  低次条件（至多二次的 cross-ratio 条件）。
- **硬度不可能来自 $a=d'-1$ 这一层**（至少不是来自一般的 determinantal 复杂性）；若要找
  THIN-FEAS 的 NP-hard 归约，应集中在 $a\le d'-2$，即商空间维数 $\ge2$ 的层。

## 限制与待办

- 本命题**条件于 Theorem 13**；后者仍是纸面证明（807 已审读，补了 $k\ge1$ 的隐含步骤）。
- 本命题只处理固定 $a=d'-1$ 的层；THIN-FEAS 还要对所有 $a$ 量词化，外层 Grassmannian
  结构未解决。
- 下一步：把上述判据写成 $C_a$ 上的显式线性/二次条件，研究其判定复杂度；或对
  $a\le d'-2$ 寻找真正的 determinantal 硬度来源。

## 相关文件

- [806](806_rho_criterion_not_necessary.md)（商空间最大秩判据）；
- [807](807_theorem13_audit.md)（Theorem 13 审计）；
- [805](805_thin_generic_point_gap.md)（$S_a$ 一般点论证撤回）。
