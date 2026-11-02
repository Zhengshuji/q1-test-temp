# proof/ — 按命题组织

> 每个命题一个目录：`README.md`（陈述/状态/复现）+ 证明 + 可选复核脚本（`verify.py`，或早期归档里叫 `scripts/verify_*.py`；**精确算术复核不等于证明**）。
> 严谨内容在 [docs/](../docs/README.md)；本目录负责"证明本身 + 可复跑的复核"。
> **每个子目录只对自己的命题负责**；命题之间的联系与对 $q1$ 的意义记在下面的"命题关系"一节。

## 命题关系（快速了解谁支撑谁、谁解决 $q1$ 的哪一块）

| 命题 | 一句话 | 关键联系 | 对 $q1$ 的意义 |
|---|---|---|---|
| [pencil_equivalence/](pencil_equivalence/README.md) | $(5b)\iff\operatorname{rank}Q_{\mathcal V}(\lambda)=\rho$ | 把原始秩条件翻成**铅笔**语言；[5b_upper_bound](5b_upper_bound/README.md) 与 [dec_q_existsR](dec_q_existsR/README.md) 都建立在它上面 | 提供唯一可分析的判据 |
| [5b_upper_bound/](5b_upper_bound/README.md) | $\operatorname{rank}P(\lambda)\le\operatorname{rank}H$（由 $(5a)$ **免费**）| 铅笔恒等式 $P=(\lambda I-\Lambda)H$ | **无谱信息** ⟹ 对 $q1$ 无直接贡献 |
| [dec_q_existsR/](dec_q_existsR/README.md) | 下界 $=\ h$ 的判定复杂度 $\in\exists\mathbb R$ | 用 [5b_upper_bound](5b_upper_bound/README.md) 的另一半 + 左逆证书 | **$q1$ 的上界**（不是答案）|
| [spectral_locus/](spectral_locus/README.md) | 同一上界的 Smith 证书版（引理 1–3）| 被 [dec_q_existsR](dec_q_existsR/README.md) 的 chart-free 版取代 | 旧路线；Smith 次数界未证 |
| [h_bound/](h_bound/README.md) | $(S)$ 的结构：互补障碍（Thm A）、顶层定律（B）、薄层部分定理（C）、$q>t$（D）、横截（E）| 解释 [dec_q_existsR](dec_q_existsR/README.md) 的必要条件 $q>t$ | 说明**不能只用整数条件**判定 $\mathrm{DEC}(q)$ |
| [refuted/](refuted/README.md) | 被推翻的命题（含 **R17**）| R17 推翻阶谱猜想 | 判定必须处理**连续参数** ⟹ 支持 $\exists\mathbb R$ 而非纯组合 |
| [p_is_polynomial/](p_is_polynomial/README.md) | $P(A,B,S)$ 多项式可算（递归定理 + $O(n^4)$）| 喂给 [lower_bound](lower_bound/README.md) | 若层判定可多项式化 ⟹ $q1$ 假 |
| [lower_bound/](lower_bound/README.md) | $q_{\min}\ge\max(r+\varepsilon,\rho+\max(c_0,1))$ | 用 [p_is_polynomial](p_is_polynomial/README.md) 的 $P$ | 下界（不是复杂度下界）|
| [l0_reduction/](l0_reduction/README.md) | $L_0$ 中 $\operatorname{row}C$ 的行可去掉 | 使 P2 的"$L$ 独立于 $C$"假设可用 | [dec_q_existsR](dec_q_existsR/README.md) 的编码前提 |

**一句话总结**：$q1$ = 判定 $\mathrm{DEC}(q)$ 的复杂度；[dec_q_existsR](dec_q_existsR/README.md) 给出**上界**（$\in\exists\mathbb R$），
[h_bound](h_bound/README.md)+[refuted](refuted/README.md) 说明它**不能化简为整数条件**，而下界（$\exists\mathbb R$-hard）或多项式算法**仍未知**。

## 目录一览

| 目录 | 命题 | 状态 | 复核 |
|---|---|---|---|
| [p_is_polynomial/](p_is_polynomial/README.md) | $P(A,B,S)$ 多项式可算（递归定理 + $O(n^4)$）| [已证] + 部分 [Lean] | `tools/p_algorithm/c195_P_q.py`、`c197_P_witness.py` |
| [lower_bound/](lower_bound/README.md) | $q_{\min}\ge\max(r+\varepsilon,\rho+\max(c_0,1))$ | [已证] | `verify.py`（19/19）|
| [pencil_equivalence/](pencil_equivalence/README.md) | $(5b)\iff\operatorname{rank}Q_{\mathcal V}(\lambda)=\rho$ | [已证] | `verify.py`（15/15）|
| [top_layer_observability/](top_layer_observability/README.md) | 顶层 $\rho=d$：$(5b)\iff$ 可观测；$V=\mathbb C^n$ 的可行性判据 | [已证] | `verify.py`（12/12）+ `tools/certificates/c191_pbh.py`（65/65）|
| [controllability_equivalence/](controllability_equivalence/README.md) | Q5："可控性"提法 | **已否决**（输入算子 $\beta|_{\mathcal H}\subseteq B$ 恒为零）| `tools/layer_search/c200_q5_probe.py` |
| [layer_program/](layer_program/README.md) | $c=1$ 一支的**总览**（T1–T11 与唯一缺口）| 见文档 | — |
| [rho1_layer/](rho1_layer/README.md) | $\rho=d_0{+}1$ 层（$(2,1)$）：铅笔子式 $\gcd$ 判据 | [精确验证]（旧"可控性"路线已否决）| `tools/layer_search/c192_reduced_search.py`（46/47）|
| [rho0_layer/](rho0_layer/README.md) | $\rho=0$ 层：$\mathcal V\subseteq\mathcal J$，$(5b)$ 自动 | [已证] | `verify.py`（10/10）|
| [5a_archive/](5a_archive/README.md) | $(5a)$ 的 $A$-桥形式（早期，Lean）| [Lean] | `lean/ABridge.lean`、`Factor.lean` |
| [5b_upper_bound/](5b_upper_bound/README.md) | $(5b)$ 的上界构造（早期）| 部分 [Lean] + [已证] | `scripts/verify_upper_bound.py` |
| [s_j_family/](s_j_family/README.md) | $S=\mathcal J$ 族：$q_{\min}=n$（杀死 R1/R3）| [已证] | `tools/certificates/c190_invariant_family.py` |
| [l0_reduction/](l0_reduction/README.md) | $L_0$ 中 $\operatorname{row}C$ 的行可去掉（$q_{\min}$ 减 1）—— 对接 P2 的"$L$ 独立于 $C$"假设 | [已证-纸面] | `verify.py`（100/100）|
| [rank_barrier/](rank_barrier/README.md) | **秩屏障**：层可行 $\Rightarrow\rho\le r(\lambda):=\dim\pi(\mathbb C^n(\lambda I-A))$；推论：$\min_\lambda r<\rho_{ci}\Rightarrow$ 无解 | [已证-纸面] | `verify.py`（1484 检查 + 113 定向）|
| [refuted/](refuted/README.md) | 四个被推翻的闭式 | **推翻**（有反例）| `certificates/` |

## 复核一键跑

```bash
python proof/lower_bound/verify.py
python proof/pencil_equivalence/verify.py
python proof/rho0_layer/verify.py
python proof/top_layer_observability/verify.py
python tools/certificates/c191_pbh.py
python tools/certificates/c190_invariant_family.py
python tools/p_algorithm/c195_P_q.py
python tools/p_algorithm/c197_P_witness.py --n 5
```

> 这些数字只说明"实现与证明一致"，**不构成证明**。证明在各自的 `README.md` / `theorem.md` 里。

## 其余命题目录（按字母；上面表格未列的）

| 目录 | 命题 | 对 $q1$ 的意义 |
|---|---|---|
| [b4_full_space/](b4_full_space/README.md) | $\mathcal V=\mathbb C^n$ 时 $(5b)$ 的判据（B.4）| 顶层特例 |
| [base_family/](base_family/README.md) | A3：基族 $\mathcal B_{s,k}$ 与 $S$ 的选择 | 层程序的输入 |
| [bivector_r2/](bivector_r2/README.md) | $r=2$ 的双向量问题（可分解性，K.1–K.3）| 中间层的非线性门槛 |
| [cyclic_vector_criterion/](cyclic_vector_criterion/README.md) | $c_0=1,\rho=d$：循环向量判据（B.5）| 层判据 |
| [d0_boundary/](d0_boundary/README.md) | $d=0$ 边界（H.3）| 边界情形 |
| [descriptor_reduction/](descriptor_reduction/README.md) | 左指标 $=$ 约化 descriptor 铅笔的右指标 | $(5b)$ 的离散化 |
| [global_incidence/](global_incidence/README.md) | 全局入射空间 $\mathcal X_{s,k,\ell}$（QA21 里程碑 1）| 层程序几何 |
| [h2_dim_arithmetic/](h2_dim_arithmetic/README.md) | H.2 维数算术（$w_m\times(r+t)$ 的书账）| 判据矩阵的形状 |
| [incidence_strata/](incidence_strata/README.md) | A2：固定 $S$ 的纤维上的谱可行性 | 层程序 |
| [kron_null_module/](kron_null_module/README.md) | $(5a)\Rightarrow$ 右最小指标全 $0$（B.6）| $(5b)$ 的离散化 |
| [layer_31_theorems/](layer_31_theorems/README.md) | $(3,1)$ 层格子级定理包（C.1–C.5）| 单格子判据 |
| [observability_chain/](observability_chain/README.md) | 可观性链：$(5b)$ 恒成立、$(5a)$ 需链闭合 | 可行族 |
| [PCC/](PCC/README.md) | 参数化共同补空间问题（QA22 Q4）| 层程序几何 |
| [quotient_equivalence/](quotient_equivalence/README.md) | 商等价定理 Theorem Q（H.1）| 判据的商形式 |
| [t4b_infinite_divisors/](t4b_infinite_divisors/README.md) | 无穷初等因子全 1 次（B.7）| $(5b)$ 的离散化 |
| [xw_decomposition/](xw_decomposition/README.md) | $E=W\oplus J$ 的投影与压缩（工具）| 记号与工具 |

> **完整命题清单（含 docs/02、docs/03、ATTEMPTS）**见 `workspace/inventory/claims.tsv`，
> 由 `python tools/hygiene/claim_index.py` 生成；检索用 `claim_index.py --grep <关键词>`。
> **开工前先 grep 形状**（见 [CLAUDE.md](../CLAUDE.md) §7 第 22 条）。

