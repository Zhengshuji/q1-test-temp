# 817 Theorem 13 形式化路线：参数域 trdeg + 代数相关性内核

## 目标

与 ChatGPT 研究 Theorem 13 的 Lean 形式化路线，避开一般代数几何维数理论：
用 incidence 图表的有理参数化证明投影像不是整个 $\mathbb A^{qa}$，从而得到非零消失多项式 $F(Y)$。

## 设想与理由

Theorem 13 的纸面证明用 incidence 簇的维数：
$\dim I^\circ\le qa-q+d'<qa$，故投影闭包 $Z$ 真闭。
Mathlib 没有现成的簇/构造集维数理论，但可以用**代数相关性**替代：

- incidence 图表由 $N=qa-q+d'$ 个参数有理参数化；
- 像坐标 $Y$ 的 $qa$ 个分量落在参数函数域 $K(t_1,\dots,t_N)$ 中；
- 若 $qa>N$，这 $qa$ 个元素代数相关，存在非零 $F(Y)$ 在像上消失；
- 于是 $Z\subseteq\{F=0\}$ 真闭。

这只需要：参数多项式环的分式域、trdeg、`Algebra.adjoin`、以及分式恒等式的特化引理。

## 做法（ChatGPT 给出的 Lean 级链条）

1. `ParamField.lean`：$K[t_1,\dots,t_N]$ 的分式域 trdeg $=N$。
2. `ChartParam.lean`：固定射影图表 $v_j\ne0$ 与 pivot $(Mv)_\ell\ne0$，解出
   $Y_{i\ell}$ 的有理表达式；参数数 $N=1+(d'-1)+q(a-1)$。
3. `ImageCoordRing.lean`：$R_{\mathrm{im}}=\operatorname{adjoin}_K(\operatorname{range} y)$，
   $K[Y]\twoheadrightarrow R_{\mathrm{im}}$（`Algebra.adjoin_range_eq_range_aeval`）。
4. `Dependence.lean`：由 trdeg $<qa$ 与 `exists_aeval_eq_zero_of_card_gt_trdeg`
   得非零 $F$。
5. `Specialize.lean`：把分式域恒等式清分母，特化到每个 pivot 非零的参数点。
6. `FiniteCharts.lean`：有限图表覆盖，乘积非零。

## 进展

已编译（artifact 仓库，三条标准公理）：

- `ParamField.lean`：`paramFrac_trdeg : Algebra.trdeg ℂ (ParamFrac ℂ N) = N`。
- `AlgebraicDependence.lean`：
  `exists_aeval_eq_zero_of_card_gt_trdeg`：若 $\#\iota>\operatorname{trdeg}_K L$，
  则存在非零 $p$ 使 $\operatorname{aeval} x\,p=0$。
- `ChartParam.lean`：`pivotSolve` / `chartParam`——在域上给定 $w_l\ne0$，行方程
  $\sum_r y_r w_r=c$ 可用自由坐标解出 $y_l=(c-\sum_{r\ne l}y_rw_r)/w_l$，
  并证明解满足方程；进一步有矩阵形式
  `chartParam_row_identity : (αX-B0)v = Y(Mv)` 与 `chartParam_incidence`。
- `ImageCoordRing.lean`（完成）：定义 `imageCoordRing = Algebra.adjoin K (Set.range y)`、
  `imageCoordEval = codRestrict (aeval y)`；证明 `imageCoordEval_surjective` 与
  `trdeg_imageCoordRing_le`（三条公理）。
- `Dependence.lean`：`paramCount q a d'=qa-q+d'<qa`（需 $q>d'$、$a\le d'$、$a\ge1$）；
  `exists_dependence_of_chart` 把这些参数代入 `exists_aeval_eq_zero_of_card_gt_trdeg`，
  得到非零 $F(Y)$ 使 `aeval y F=0`。
- `ChartIndex.lean`：`ChartParams = Unit ⊕ Fin(d'-1) ⊕ (Fin q × Fin(a-1))`；
  `card_chartParams` 证明其基数 $=qa-q+d'$（需 $a\ge1$、$a\le d'$）；
  `chartEquiv : ChartParams ≃ Fin(paramCount)` 与 `chartVar`（参数变量）。

这两个是 ChatGPT 建议先做的两个编译测试中的第一个；它确认了
`IsTranscendenceBasis.mvPolynomial` + `algebraMap_comp` 在 pinned Mathlib 下可用，
并且 `Algebra.IsAlgebraic (Param) (ParamFrac)` 可以显式构造。

## 最终结论

路线可行，但只完成了参数域与代数相关性两个内核；图表的线性代数参数化、像坐标环满射、
分式特化、有限图表覆盖仍未实现。没有声称 Theorem 13 已 Lean 化。

## 放弃原因

不适用（路线仍活，但下一步是主要工作量）。

## 残留价值

- 把 Theorem 13 的 AG 维数替换成“参数域 trdeg + 代数相关性”的纯代数路线；
- 两个可复用的 Lean 内核；
- 明确的文件拆分与判死条件：若 `ChartParam` 的有理参数化无法在 pinned Mathlib 中写出，
  或 `Specialize` 的清分母接口成本过高，则退回纸面证明。

## 相关文件

- artifact：`Q1Paper/PaperV/ParamField.lean`、`AlgebraicDependence.lean`；
- [807](807_theorem13_audit.md)（Theorem 13 纸面审读与清商分母补丁）；
- ChatGPT 讨论：incidence 图表参数化 + trdeg + `Algebra.adjoin` + 特化。
