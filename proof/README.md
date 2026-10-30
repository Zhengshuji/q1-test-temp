# proof/ — 按命题组织

> 每个命题一个目录：`README.md`（陈述/状态/复现）+ 证明 + 可选复核脚本（`verify.py`，或早期归档里叫 `scripts/verify_*.py`；**精确算术复核不等于证明**）。
> 严谨内容在 [docs/](../docs/README.md)；本目录负责"证明本身 + 可复跑的复核"。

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

