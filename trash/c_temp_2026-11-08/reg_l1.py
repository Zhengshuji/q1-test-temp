import io
MAP = 'tools/lean/STATEMENT_MAP.md'
m = io.open(MAP, encoding='utf-8').read().rstrip('\n')
block = ('\n\n### Theorems/Factor.lean —— $(5a)$ 的因子化（L1；命题级）\n\n'
 '- `decomp_iff_ker` —— $(\\exists\\Lambda,G_0,G_1:\\ LA=\\Lambda L+G_0C+G_1CA)\\iff\\ker(L,C,CA)\\subseteq\\ker(LA)$。'
 '**对应**：$(5a)$ 的 $\\Lambda$-分解形式（B.17 的 $(\\ast)$）与专家第五轮里程碑 **L1**。'
 '**差异**：无（矩阵实例化由 `alpha_matrix_rank_row` 等在纸面完成）。\n'
 '- `ker_tuple_le_of_decomp` / `decomp_of_ker_tuple_le` —— 两个方向（后者用 `exists_comp_eq_of_ker_le`，'
 '即专家建议的 factor-and-extend 引理）。**对应**：同上，拆分版。**差异**：无。\n\n'
 '> 该文件其余 5 条声明为工具（`tuple`、`inj1/2/3`、`tuple_eq`），按 '
 '`tools/lean/EXEMPT_AUXILIARY.md` 文件级豁免，不逐条登记。\n')
if 'Theorems/Factor.lean' not in m:
    io.open(MAP, 'w', encoding='utf-8', newline='\n').write(m + block)
    print('STATEMENT_MAP 已登记 decomp_iff_ker（并说明豁免）')
