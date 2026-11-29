# 807 Theorem 13 证明审计：一个隐含步骤与术语修正

## 目标

逐条审读 Paper V Theorem 13（fixed spectral factor）的证明，重点检查量词、维数计算和
"本原代表"这一步；给出可落地的更正，并列出仍需独立复核/无法 Lean 化的部分。

## 结论

证明在标准代数几何事实（constructible 像的闭包维数不超过源、$\mathbb C^{qa}$ 不可约）
之下是**成立**的；本次审读发现并修正了一处**隐含步骤**和一处**术语不准确**：

1. **隐含步骤 $k\ge1$**：证明用"$G(Y,\cdot)/D$ 的根落在 $A$"来构造覆盖，但先要保证 $g$
   有正次数。原文没有显式说明；理由是：若 $k=0$，则 $\deg g=0$，由 Theorem 4（纤维 gcd 判据）
   存在一个可行纤维点，与"$U$ 坏"矛盾。已在正文补上这句。
2. **"primitive representative" 术语**：$G=Dg$ 只是清分母的代表，未必本原；证明实际只用
   $\operatorname{lc}_\lambda G=D$ 和 $G\mid Df_j$，不需要本原性。已改为
   "representative with denominator $D$; no primitivity is needed"。

## 逐步核对

| 步骤 | 检查 |
|---|---|
| 约化到 $P(Y,\lambda)=\lambda X-B_0-YM$，Cauchy--Binet | 需要 $X$ 列满秩、$M$ 为共同方向；成立。 |
| 固定 $(\alpha,[v])$、$Mv\ne0$ 时 $Y$ 的解空间维数 $qa-q$ | 每行一个非零线性方程、未知量互不重叠；成立。 |
| $I^\circ$ 到 $\mathbb A^1\times\mathbb P^{d'-1}$ 的纤维维数 $qa-q$，总维数 $\le qa-q+d'$ | 基维数 $1+(d'-1)=d'$；成立。 |
| $q>d'\Rightarrow qa-q+d'<qa$ | 等价于 $d'<q$；成立。 |
| $Z=\overline{\pi(I^\circ)}$ 真闭 | 维数 $<qa$；成立。 |
| $Y\notin Z$ 时公共根满足 $Mv=0$ | 否则 $(Y,\alpha,[v])\in I^\circ$ 落在 $Z$ 外；成立。 |
| $A$ 有限、非空 | 取 $\det X_I\ne0$ 的 $d'$ 阶子式；非空由 $Z$ 外有公共根；成立。 |
| $G/D$ 的根在 $A$、整除 $\varphi$ | $G/D$ 是 $g(Y)$，整除每个子式，故其根是公共根；成立（需 $k\ge1$）。 |
| 有限个 monic 因子 $\Rightarrow$ 系数在稠密开集上常数 | 稠密开集在 $\mathbb C^{qa}$ 中不可约；成立。 |
| $O\subseteq\bigcup E_\alpha$、$E_\alpha$ 闭、$\mathbb C^{qa}$ 不可约 | 有限闭覆盖不可约空间 $\Rightarrow$ 一个 $E_{\alpha_0}$ 为全体；成立。 |
| $\alpha_0$ 杀死所有子式 $\Rightarrow$ 固定谱因子 | 成立。 |

## 仍需独立复核 / 无法 Lean 化的部分

> **Lean 进展（2026-11-29）**：`Q1Paper/PaperV/IncidenceFiberDim.lean` 的
> `finrank_ker_rowEval` 已机器验证"$w\ne0$ 时 $q\times a$ 矩阵满足 $Yw=0$ 的空间维数为
> $q(a-1)$"，即入射纤维维数 $qa-q$ 的线性代数内核；`finite_closed_cover_irreducible`
> 不需要新证——Mathlib 的 `isIrreducible_iff_sUnion_isClosed` 已是这个引理。
> 剩余不可 Lean 的只有 constructible 像的闭包维数与 $\mathbb C^{qa}$ 的 Zariski 不可约性。

- **constructible 像的闭包维数不超过源**：标准但 Mathlib 无现成的簇/构造集维数理论。
- **$\mathbb C^{qa}$ 的不可约性**（Zariski 拓扑）：Mathlib 有拓扑不可约性，但要把
  $\mathbb C^{qa}$ 的 Zariski 拓扑实例化，成本高。
- **$I^\circ$ 的维数**：需要入射簇/纤维维数的代数几何语言，不能只用线性代数替代。

## 本次论文修改

- 在 $g$ 定义之后补："Since $U$ is bad, $k\ge1$: if $k=0$ then Theorem 4 gives a feasible
  fibre point, contradicting badness."
- 把 "primitive representative" 改为 "representative with denominator $D$; no primitivity is
  needed."

## 2026-11-29 二次审读（与 ChatGPT 交互）：商的分母清除

上面的审读漏了一步：$g\mid f_j$ 是在分式域 $F[\lambda]$ 中，清 $g$ 的分母得到 $G=Dg$，
但商 $h_j=f_j/g$ 的分母没有清，不能直接把 $G\mid Df_j$ 合法地特化。

**补丁**：对每个 minor $f_j$，取非零 $E_j\in\mathbb C[Y]$ 使 $E_jh_j\in\mathbb C[Y][\lambda]$；
令 $E_0=\prod_j E_j\ne0$。则
$$E_0D\,f_j=G\,H_j,\qquad H_j\in\mathbb C[Y][\lambda].$$
在 $D(Y)E_0(Y)\ne0$ 的稠密开集上，$G(Y,\cdot)\mid f_j(Y,\cdot)$；又
$\operatorname{lc}_\lambda G(Y,\cdot)=D(Y)\ne0$，故 $G(Y,\cdot)/D(Y)$ 是 monic 次数 $k$ 的
公因子。后面的 $A$、$\varphi$、有限值论证不变；开集改为 $D E_0\ne0$。

**与 ChatGPT 的往返**：它起初认为必须对 $G$ 取本原部分并用 Gauss 引理；我用上面的
"清商的分母"论证追问后，它核对并**撤回**了该主张，确认无需本原性。论文已按此补段。

## 等级

- 审读结论：**[审读]**，不是新定理；它确认 Theorem 13 的纸面证明在标准 AG 事实下可用，
  并修正一处隐含步骤。
- 仍未 Lean 化；若要形式化，按 ChatGPT 建议先拆
  `incidence_fiber_dim`（线性代数）与 `finite_closed_cover_irreducible`（拓扑），
  维数部分保留纸面接口。

## 相关文件

- Paper V `paper/paper_V_fibre.tex`（Theorem 13 证明）；
- [806](806_rho_criterion_not_necessary.md)（薄层判据更正）；
- [805](805_thin_generic_point_gap.md)（一般点论证撤回）。
