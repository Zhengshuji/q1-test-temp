# Guide —— Kronecker 线（给不读 Lean 的读者）

本目录的完整叙述版在 [PINNED_OVERVIEW](../../PINNED_OVERVIEW.md)，逐节证明在
[PINNED_MAIN_THEOREM](../../PINNED_MAIN_THEOREM.md)。本文件只给一页纸导读。

## 一句话

在 Paper II 的行对模型上，**DEC / OPT / FIND 都有确定性多项式位时间算法**
（候选结论 $q1\in P$）：

* DEC：判定给定总阶 $q$ 是否存在可行 $\mathcal L$；
* OPT：求最小阶 $q_{\min}$；
* FIND：输出最小阶与有理自由行 $R$，并给出 $(5a)/(5b)$ 的验证证书。

## 为什么难

$(5a)/(5b)$ 是"对所有 $\lambda$"的秩条件；可行自由行是全频率下的列选择问题。
本条线把它化成有限对象：右块上的固定分裂型 + Hall 条件 + 一个动态规划。

## 证明链（§2–§7）

1. **§2**：任何可行 $W$ 都在右块与 $W_{\max}=\rho(\mathcal O)$ 中；
2. **§3**：$W$ 的对偶给出 $E\to F$，核丛 $\mathcal K=\bigoplus\mathcal O(e_j)$，
   $\dim W=a_\Sigma+b-\sum(e_j+1)$；
3. **§4**：固定分裂型可行 ⟺ 逐点 Hall + 最大紧集 $B$ 的固定列处处独立；
4. **§5**：前缀条件 + $D_{\det}$ 的 DP，最大末项压缩；
5. **§6**：拟阵交 + gcd 分支 + 模 Schur + 超平面限缩，得到 DEC/OPT/FIND；
6. **§7**：阶数区间 $r_0+w-s_0\le q\le w+\kappa$。

## 证据在哪

| 想要 | 看 |
|---|---|
| **论文提纲（中文，当前维护）** | [paper/OUTLINE.zh.md](../../paper/OUTLINE.zh.md) |
| 主定理陈述 | [PINNED_MAIN_THEOREM](../../PINNED_MAIN_THEOREM.md) §1 |
| 逐条结论 | [CLAIMS](CLAIMS.md) |
| 命题 ↔ Lean/脚本 | [PROOF_MAP](PROOF_MAP.md) |
| Lean 覆盖范围 | [FORMALIZATION_SCOPE](../architecture/FORMALIZATION_SCOPE.md) |
| 剩余缺口 | [PINNED_FINAL_AUDIT](../../PINNED_FINAL_AUDIT.md) |
