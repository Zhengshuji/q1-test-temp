# proof/ — 按命题组织

> 每个命题一个目录：`README.md`（陈述/状态/复现）+ 证明 + 可选复核脚本。
> **精确算术复核不等于证明**（见 CLAUDE §4）；严谨结论登记在 [docs/02](../docs/02_theorems_proven.md)。
> 本索引与 `docs/02` 的 **30 条主条目**对齐（2026-11-06 归并后）；每个目录的 README 顶部都有
> `> **对应 docs 条目**：…` 一行，`tools/hygiene/audit_proof_map.py` 会检查两边一致。

## 一句话总结

$q1$ = 判定 $\mathrm{DEC}(q)$ 的复杂度；`dec_q_existsR` 给出**上界**（$\in\exists\mathbb R$），
`h_bound` + `refuted` 说明它**不能化简为整数条件**；下界（$\exists\mathbb R$-hard）或多项式算法**仍未知**。

---

## A.1 · 维数分解与下界

| proof 目录 | 状态 | 复核 |
|---|---|---|
| [lower_bound/](lower_bound/README.md) | [已证] | verify.py（19/19） |
| [base_family/](base_family/README.md) | [已证-纸面] | — |

## B.1 · 商铅笔等价

| proof 目录 | 状态 | 复核 |
|---|---|---|
| [pencil_equivalence/](pencil_equivalence/README.md) | [已证] | verify.py（15/15） |

## B.2 · 顶层可观测与 PBH

| proof 目录 | 状态 | 复核 |
|---|---|---|
| [top_layer_observability/](top_layer_observability/README.md) | [已证] | verify.py（12/12）+ tools/certificates/c191_pbh.py（65/65） |
| [xw_decomposition/](xw_decomposition/README.md) | 工具（投影与压缩） | Lean: ProjW.lean |
| [cyclic_vector_criterion/](cyclic_vector_criterion/README.md) | [已证] | Lean: CyclicVector.lean |
| [controllability_equivalence/](controllability_equivalence/README.md) | **已否决**（"可控性"提法） | tools/layer_search/c200_q5_probe.py |

## B.3 · $\rho=0$ 层

| proof 目录 | 状态 | 复核 |
|---|---|---|
| [rho0_layer/](rho0_layer/README.md) | [已证] | verify.py（10/10） |

## B.4 · $V=\mathbb C^n$ 的判据

| proof 目录 | 状态 | 复核 |
|---|---|---|
| [b4_full_space/](b4_full_space/README.md) | [已证] | Lean: B4FullSpace.lean |

## B.6 · 右最小指标与无穷初等因子

| proof 目录 | 状态 | 复核 |
|---|---|---|
| [kron_null_module/](kron_null_module/README.md) | [已证-纸面] | Lean: KronCoeff.lean |
| [t4b_infinite_divisors/](t4b_infinite_divisors/README.md) | [已证-纸面] | — |
| [descriptor_reduction/](descriptor_reduction/README.md) | [已证-纸面] | Lean: KronFactor.lean |
| [left_index_count/](left_index_count/README.md) | [已证-纸面] | — |
| [toeplitz_criterion/](toeplitz_criterion/README.md) | [精确验证] | tools/verification/toeplitz*.py |

## B.8 · 铅笔的 Smith/Kronecker 结构

| proof 目录 | 状态 | 复核 |
|---|---|---|
| [5a_archive/](5a_archive/README.md) | 历史（早期 $(5a)$ 形式，Lean） | lean/ABridge.lean、Factor.lean |
| [5b_upper_bound/](5b_upper_bound/README.md) | 历史（早期 $(5b)$ 上界） | scripts/verify_upper_bound.py |

## B.9 · 边界与等号结构

| proof 目录 | 状态 | 复核 |
|---|---|---|
| [h_formula/](h_formula/README.md) | [已证-纸面] | — |
| [h_bound/](h_bound/README.md) | [已证-纸面]（含宽矩阵数据） | — |
| [l0_reduction/](l0_reduction/README.md) | [已证-纸面] | verify.py（100/100） |
| [fernando_2gap/](fernando_2gap/README.md) | 实例复现（两阶差） | verify.py |

## B.13 · 计数判据族

| proof 目录 | 状态 | 复核 |
|---|---|---|
| [spectral_locus/](spectral_locus/README.md) | 谱障碍的几何（已被 chart-free 版取代） | — |
| [eigenvalue_confinement/](eigenvalue_confinement/README.md) | [已证-纸面] | — |
| [incidence_strata/](incidence_strata/README.md) | 入射分层（A2） | — |
| [global_incidence/](global_incidence/README.md) | 全局入射空间（QA21 里程碑 1） | — |
| [observability_chain/](observability_chain/README.md) | 可观性链 | — |
| [PCC/](PCC/README.md) | 参数化共同补空间问题（(3,1) 层工具） | — |
| [type3_second_example/](type3_second_example/README.md) | 整族 Type III 反例（阶差 2）| 见目录 |

## B.31 · 可行性的必要条件

| proof 目录 | 状态 | 复核 |
|---|---|---|
| [delta1_feasible/](delta1_feasible/README.md) | 中间层可行的显式证书 | tools/verification/certificate_delta1.py |

## C.1 · 特殊族的精确值

| proof 目录 | 状态 | 复核 |
|---|---|---|
| [s_j_family/](s_j_family/README.md) | [已证] | tools/certificates/c190_invariant_family.py |
| [layer_31_theorems/](layer_31_theorems/README.md) | `(3,1)` 层格子级定理包 | 见目录 |
| [layer_program/](layer_program/README.md) | 层程序（$c=1$ 部分）总览 | — |
| [rho1_layer/](rho1_layer/README.md) | [精确验证]（旧"可控性"路线已否决） | tools/layer_search/c192_reduced_search.py（46/47） |

## D.1 · $P$ 的多项式可解性

| proof 目录 | 状态 | 复核 |
|---|---|---|
| [p_is_polynomial/](p_is_polynomial/README.md) | [已证] + 部分 [Lean] | tools/p_algorithm/c195_P_q.py、c197_P_witness.py |

## F.1 · 秩屏障

| proof 目录 | 状态 | 复核 |
|---|---|---|
| [rank_barrier/](rank_barrier/README.md) | [已证-纸面] | verify.py（1484 检查 + 113 定向） |

## G.1 · 复杂度上界与编码

| proof 目录 | 状态 | 复核 |
|---|---|---|
| [dec_q_existsR/](dec_q_existsR/README.md) | 上界 $\in\exists\mathbb R$ | 见目录 |

## H.1 · 商等价、方阵条件与 $d=0$ 边界

| proof 目录 | 状态 | 复核 |
|---|---|---|
| [quotient_equivalence/](quotient_equivalence/README.md) | Theorem Q | 见目录 |
| [h2_dim_arithmetic/](h2_dim_arithmetic/README.md) | 维数算术 | Lean: DimArithmetic.lean |
| [d0_boundary/](d0_boundary/README.md) | $d=0$ 边界 | Lean: D0Boundary.lean |

## K.1 · 双向量可分解性

| proof 目录 | 状态 | 复核 |
|---|---|---|
| [bivector_r2/](bivector_r2/README.md) | $r=2$ 的可分解性 | — |

## — · 反例库（不属任何主条目）

| proof 目录 | 状态 | 复核 |
|---|---|---|
| [refuted/](refuted/README.md) | 被推翻的命题 + 反例证书 | 见目录 |
