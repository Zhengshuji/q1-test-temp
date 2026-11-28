# 811 商空间最大秩的锐化形式：$\max_\sigma\operatorname{rank}=\min(q,a+r)$

## 目标

把 [806](806_rho_criterion_not_necessary.md) 的商空间最大秩定理从"$q\ge a+r$ 时达到 $a+r$"
锐化为对所有 $q$ 成立的
$$\max_{\sigma\in S^q}\operatorname{rank}(p_i-\sigma_i)=\min(q,\ a+r),$$
其中 $a=\dim S$，$r=\operatorname{rank}(\pi_S p_i)$。

## 设想与理由

原证明只用 $\ker M$（维数 $q-r$）到 $S$ 的**满射**构造，因此要求 $q-r\ge a$，即 $q\ge a+r$。
当 $q<a+r$ 时，秩的上界是 $q$（只有 $q$ 行），应当可以达到：只要让 $\ker M$ 的 $q-r$ 个独立
方向在 $S$ 中的分量也独立即可（需要 $q-r\le a$，正是 $q\le a+r$）。

## 做法

记 $P_i=p_i-\sigma_i$，$\pi=\pi_S$。

**上界**：$\operatorname{rank}P\le q$；又 $P_i\equiv p_i\pmod S$，故
$\operatorname{rank}P\le a+\operatorname{rank}(\pi p_i)=a+r$。于是 $\le\min(q,a+r)$。

**下界**：

- 若 $q\ge a+r$：用 806 的构造，取 $\ker M$ 中 $a$ 个独立向量，选 $\sigma$ 使 $S$-分量
  满射，得秩 $a+r=\min(q,a+r)$。
- 若 $q\le a+r$：取 $p$ 的 $r$ 行使其 $\pi$-像独立；$\ker M$ 的维数为 $q-r\le a$。取
  $\ker M$ 的一组基 $c^1,\dots,c^{q-r}$，记 $s(c)=\sum_i c_i p_i\in S$（因 $c\in\ker M$）。
  选择 $\sigma_i\in S$，使
  $$\sum_i c^j_i\sigma_i=s(c^j)+e^j\qquad(j=1,\dots,q-r),$$
  其中 $e^1,\dots,e^{q-r}\in S$ 线性无关。这是 $S^q\to S^{q-r}$ 的满射（$q-r\le a$，
  逐 $S$ 坐标解方程即可）。于是 $P$ 的行空间投影到 $V/S$ 的维数为 $r$，其核经
  $c\mapsto\sum c_i(p_i-\sigma_i)$ 的像含独立向量 $e^j$，故核维数 $q-r$，
  $\operatorname{rank}P=r+(q-r)=q=\min(q,a+r)$。

## 进展

- 纸面证明完成：[已证-纸面]。
- 与 806 的关系：806 的定理是 $q\ge a+r$ 的特例；应用场景（$r<d'-a$、$q>d'$）恒满足
  $q\ge a+r$，所以 806 的判据不受影响，但一般线性代数陈述应写成 $\min$。
- Lean：`QuotientRank.lean` 目前只有 `exists_rank_row_eq`（$q\ge a+r$）；$q<a+r$ 的
  "入射构造"尚未 Lean 化，是下一步的小目标。

## 最终结论

$$\boxed{\max_{\sigma\in S^q}\operatorname{rank}(p_i-\sigma_i)=\min(q,a+r).}$$

## 放弃原因

不适用。

## 残留价值

- 修正了 806 定理的一般形式（虽然应用不受影响）；
- 给出两个对偶构造：$q\ge a+r$ 用满射，$q\le a+r$ 用单射；
- 为外层薄层分析提供一个更锐的线性代数工具。

## 相关文件

- [806](806_rho_criterion_not_necessary.md)（原定理与 $\rho$ 反例）；
- artifact：`Q1Paper/PaperV/QuotientRank.lean`。
