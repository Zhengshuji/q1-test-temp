import io
MAP = 'tools/lean/STATEMENT_MAP.md'
m = io.open(MAP, encoding='utf-8').read().rstrip('\n')
block = ('\n\n### B36FiveA.lean —— 专家恒等式：$(5a)$ 的核形式\n\n'
 '- `ker_inf_le_iff_restrict` —— $K\\cap\\ker L\\le\\ker T\\iff\\ker(L|_K)\\le\\ker(T|_K)$。'
 '**出处**：专家第九轮答复 §3 的恒等式 $(5a)\\iff\\ker H\\subseteq\\ker H_A$（[proof/B.24](../../proof/B.24/README.md)）。'
 '**意义**：把 $(5a)$ 化成"限制映射的核包含"，是 RAZE 归约里把 $(5a)$ 写成 $\\ker H\\subseteq\\ker H_A$ 的依据。\n'
 '- `ker_inf_le_of_injective` —— $L|_K$ 单射 ⟹ 中介条件自动成立（即 $H$ 满列秩 ⟹ $(5a)$ 自动）。'
 '**出处**：同上 §3 的推论 1。**意义**：说明满秩层上 $(5a)$ 免费。\n')
if 'B36FiveA.lean' not in m:
    io.open(MAP, 'w', encoding='utf-8', newline='\n').write(m + block)
    print('STATEMENT_MAP 已登记 B36FiveA')
