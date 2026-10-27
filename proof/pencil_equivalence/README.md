# 命题：$(5b)$ 的商铅笔形式

$$(5b)\iff \operatorname{rank}Q_{\mathcal V}(\lambda)=\rho\quad\forall\lambda,\qquad
Q_{\mathcal V}(\lambda)=\lambda\,\pi(\mathcal L)-\pi(\mathcal LA)\in\mathbb C^{q\times d},\ \ \rho=\dim\pi(\mathcal V).$$

## 证明

$[\lambda\mathcal L-\mathcal LA;CA;C]$ 的行空间 = $\operatorname{row}(\lambda\mathcal L-\mathcal LA)+\mathcal J$；
对 $\mathcal J$ 取商，秩条件即 $\operatorname{rank}(\lambda\pi(\mathcal L)-\pi(\mathcal LA))=\dim\pi(\mathcal V)$。$\square$

## 等级与验证

| 项 | 值 |
|---|---|
| 等级 | [已证] |
| 验证 | `python proof/pencil_equivalence/verify.py` → **15/15** |
| 覆盖 | 8 个随机可行解（可观测堆叠）+ 7 个证书解；$\lambda\in\{0,\pm1,2\}$ |
| 等价判定 | 对每个解比较 `cond5b`（原始子式 gcd 判据）与"所有 $\lambda$ 处秩 $=\rho$"，两者一致 |

## 用途

- 顶层（$\rho=d$）时退化为可观测性判据（[proof/top_layer_observability/](../top_layer_observability/README.md)）；
- $q1$ 的"层判定"全部以它为出发点（[docs/05](../../docs/05_open_questions.md) Q1）。
