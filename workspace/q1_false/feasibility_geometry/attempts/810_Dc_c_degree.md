# 810 $D_c$ 的 $c$-次数界：$\deg_c D_c\le d'$

## 目标

补上 Theorem 8/19 中 $D_c=\operatorname{Res}_\lambda(f,g_c)$ 关于常数组合系数 $c$ 的次数界：
$\deg_c D_c\le d'$，从而与 [809](809_generic_combination.md) 的非零见证、Lean 的
`Probability.lean` 概率计数组装成完整的单侧随机判定。

## 设想与理由

$D_c$ 是 Sylvester 矩阵的行列式。Sylvester 矩阵中：

- 与 $f$ 的系数有关的行有 $\deg_\lambda g_c$ 行（$f$ 固定，关于 $c$ 是常数）；
- 与 $g_c$ 的系数有关的行有 $\deg_\lambda f$ 行（$g_c=\sum c_i g_i$ 的系数关于 $c$ 线性）。

行列式按 Leibniz 公式是 $N!$ 个单项之和，每项从每一行取一个 entry。一个单项中来自
$g_c$ 行的 entry 至多 $\deg_\lambda f$ 个，每个关于 $c$ 至多一次，所以单项关于 $c$ 的次数
至多 $\deg_\lambda f\le d'$。这就是界。

## 做法

设 $m=\deg_\lambda f$，$n=\deg_\lambda g_c$（在 $c$ 的一般点上；若 $g_c$ 次数下降，用
Sylvester 的固定阶 $m,n$ 或取 $n\le d'$ 的上界即可）。Sylvester 矩阵 $\mathrm{Syl}(f,g_c)$
的阶为 $m+n$，其行分为：

- $n$ 行：$f$ 的系数，关于 $c$ 常数；
- $m$ 行：$g_c$ 的系数，关于 $c$ 线性（每个 entry 是某个 $\sum_i c_i\,\mathrm{coeff}_{i,k}$）。

行列式展开：
$$D_c=\sum_{\sigma\in S_{m+n}}\operatorname{sgn}(\sigma)\prod_{j=1}^{m+n} M_{\sigma(j),j}.$$
每个单项 $\prod_j M_{\sigma(j),j}$ 中，来自后 $m$ 行（$g_c$ 行）的因子至多 $m$ 个，每个
关于 $c$ 的次数 $\le1$；其余因子关于 $c$ 次数 $0$。故单项的 $c$-次数 $\le m\le d'$。
有限和保持次数上界，得 $\deg_c D_c\le d'$。

**注**：这是齐次性论证的弱形式；它不需要 $D_c$ 关于 $c$ 齐次，只需要"每行至多线性"。
若 $g_c$ 的 $\lambda$-次数在特殊 $c$ 处下降，Sylvester 矩阵的阶按固定 $m,n$ 取，界不变。

## 进展

- 纸面证明完成：[已证-纸面]。
- 与 809 合并：可行纤维存在 $c$ 使 $D_c\not\equiv0$，且 $\deg_c D_c\le d'$。
- 与 `Probability.lean` 的 Schwartz–Zippel 计数合并即可得到单侧随机判定的错误概率界
  （采样域大小 $>d'$ 时失败概率 $\le d'/|S|$）。
- Lean 侧目前只有 `MvDetDegree.totalDegree_det_le`（弱界 $\le 2d'$，按矩阵阶）；精确的
  $d'$ 界需要"按行计数"的齐次性，尚未 Lean 化。

## 最终结论

$\deg_c D_c\le d'$ 成立；Theorem 8/19 的 $D_c$ 非零性与次数界在纸面上闭合，概率部分已有
Lean 内核。A 路线的代数门槛已过。

## 放弃原因

不适用（本路线未失败）。

## 残留价值

- 给出了一个不依赖齐次性理论的初等行计数证明；
- 明确了 Lean 化的两个层次：弱界 `MvDetDegree` 已有，精确 $d'$ 界需要按行/齐次性；
- 与 809 一起构成 $D_c$ 的"非零 + 次数"完整纸面链条。

## 相关文件

- [809](809_generic_combination.md)（非零见证）；
- [807](807_theorem13_audit.md)（Theorem 13 审计）；
- artifact：`Q1Paper/PaperV/MvDetDegree.lean`、`ResultantBound.lean`、`ResultantSoundness.lean`、`Probability.lean`。
