import io
MAP = 'tools/lean/STATEMENT_MAP.md'
m = io.open(MAP, encoding='utf-8').read().rstrip('\n')
block = ('\n\n### B37Domain.lean —— 专家第五轮里程碑 L2/L3/L6（域 $W_K$ 的代数内核）\n\n'
 '- `l2_factor` —— $\\ker(L|_{K})\\le\\ker(T|_{K})$ ⟹ $T|_K$ 沿 $L|_K$ 因子化：'
 '存在 $\\Phi:K/\\ker(L|_K)\\to F$ 使 $\\Phi([v])=Tv$。**对应**：L2（$\\Phi_K$ 良定义，商形式）。'
 '**差异**：与 $\\operatorname{range}(L|_K)=W_K$ 的同一化仍用纸面（商 vs 像）。\n'
 '- `l3_unique` —— 该 $\\Phi$ 唯一。**对应**：L3（与 $\\Lambda$ 选法无关）。**差异**：无。\n'
 '- `l6_finrank` —— $\\dim(LK)=\\dim K-\\dim\\ker(L|_K)$。**对应**：L6（维数公式）。**差异**：无。\n')
if 'B37Domain.lean' not in m:
    io.open(MAP, 'w', encoding='utf-8', newline='\n').write(m + block)
    print('STATEMENT_MAP 已登记 B37Domain')
