import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## L1 已存在（WSL 树中，未登记）—— 修正 L1–L7 的状态

查找既有代码时发现：**L1 早已形式化**，在 WSL 树的 `MyProof/Theorems/Factor.lean`（命名空间
`QProofFactor.Decomp`）。关键声明：

| 声明 | 陈述 |
|---|---|
| `decomp_iff_ker` | $\bigl(\exists\Lambda,G_0,G_1:\ L\circ A=\Lambda\circ L+G_0\circ C+G_1\circ(CA)\bigr)\iff\ker(L,C,CA)\subseteq\ker(LA)$ |
| `ker_tuple_le_of_decomp` | $(\Leftarrow)$ 方向 |
| `decomp_of_ker_tuple_le` | $(\Rightarrow)$ 方向，用 `exists_comp_eq_of_ker_le`（**正是专家建议的 factor-and-extend 引理**）|
| `tuple_eq` | $\Theta=\iota_1L+\iota_2C+\iota_3(CA)$ 的拆分 |

**所以 L1 的数学内容是 $(5a)\iff\exists(\Lambda,G_0,G_1)$ 的完整双向证明，已有机器检查。**

**但**：该文件在 `MyProof/Theorems/` 子目录，**不在** `tools/lean/MyProof/` 的登记范围内
（我们的 `audit_lean_statements.py` 只扫顶层），故 **STATEMENT_MAP 里没有它**。这是登记缺口，不是证明缺口。

**L1–L7 的最新状态**

| 里程碑 | 状态 |
|---|---|
| L1 | ✅ **已形式化**（`QProofFactor.Decomp.decomp_iff_ker`），但**未登记** |
| L2 | ✅ `B37Domain.l2_factor` |
| L3 | ✅ `B37Domain.l3_unique` |
| L4 | ⬜ 未做（核 ↔ 部分特征向量，模永久核）|
| L5 | ❌ **已否证**（$\mathcal LK\ne\mathcal L(V\cap K)$，反例 + 382/382 扫描）|
| L6 | ✅ `B37Domain.l6_finrank` |
| L7 | ⬜ 未做（修正铅笔的行列式因子判据）|

**待办**：把 `Theorems/Factor.lean`（及其子目录）纳入 `tools/lean/MyProof/` 的登记范围，
或在 `audit_lean_statements.py` 里增加子目录扫描——否则同类"已证但未登记"会继续出现。
'''
if 'L1 已存在（WSL 树中，未登记）' not in s:
    k = s.find('## Lean 里程碑 L2/L3/L6 已形式化')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录 L1 已存在（未登记）')
