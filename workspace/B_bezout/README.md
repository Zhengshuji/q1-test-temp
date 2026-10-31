# B_bezout/ —— 不依赖系数判据的 A3 编码（分支 2）

> **任务**：B-1（Bézout 证书 + 次数界）→ B-2（显式 $\exists S\exists U\exists\{g_{ij}\}$）→ B-3（constructibility）。
> **为什么独立**：这条路只用 **minors 的 gcd 判据**（`feasible_by_minors`，§27 已验证的正确判据），
> 不碰已撤回的系数判据（A2 §38）。

## 1. 数学基础

$$U\cap I_\lambda=0\ \ \forall\lambda\in\mathbb C
\iff \operatorname{rank}[U\mid P(\lambda)]=r+t\ \ \forall\lambda
\iff \gcd(f_1,\dots,f_N)\in\mathbb C^\times,$$

其中 $f_i$ 是 $[U\mid P(\lambda)]$ 的全部 $(r+t)$ 阶极大子式，$N=\binom{m}{r+t}$，$\deg f_i\le t$。

**Bézout 证书**：$\gcd=\text{unit}\iff\exists g_i(\lambda)$：
$$\sum_i g_i(\lambda)f_i(\lambda)=1 .$$

## 2. B-1 的验收

| 检查 | 标准 |
|---|---|
| 证书恒等式 | $\sum g_if_i=1$ **精确成立**（有理算术）|
| 与直接判据一致 | 证书存在 $\iff$ `feasible_by_minors` 判可行 |
| 次数界 | 实测 $\deg g_i\le(N-1)\cdot\max\deg f_i$ |
| 非平凡性 | 至少一个实例 $N>1$（否则证书退化成单多项式）|

## 3. 进展

### 2026-11-01：B-1 开始

模块：`tools/verification/bezout_cert.py`（`minors_of`、`gcd_and_certificate`、`degree_bound`、`analyse`）。
脚本：`scripts/b1_certificate.py`（本目录）。

**待记录**：结果表。
