import io
MAP = 'tools/lean/STATEMENT_MAP.md'
m = io.open(MAP, encoding='utf-8').read().rstrip('\n')
block = ('\n\n### B24L4.lean —— L4：(12) 的集合层（$\\ker Q$ 与 $\\ker P_K$ 的纤维关系）\n\n'
 '- `l4_ker_fiber` —— $\\ker(T-\\lambda L)\\cap K=K\\cap L^{-1}(\\ker(\\Phi-\\lambda\\,\\mathrm{id}))$，'
 '条件是 $\\Phi(Lv)=Tv$（$v\\in K$）。**出处**：B.24 的 (12)（[proof/B.24](../proof/B.24/README.md)）与专家第六轮 §6.1。'
 '**意义**：把"$v$ 是 $Q_{\\mathcal L}$ 在 $\\lambda$ 处的核向量"精确化为"$Lv$ 是 $\\Phi$ 的 $\\lambda$-特征向量"，'
 '这是 Theorem A 判据的集合层内容。\n'
 '- `l4_finrank` —— 两边的 $\\dim$ 相等（随集合层）。**出处**：同上。**意义**：维数版的 (12) 的左半。\n\n'
 '> 说明：**(12) 的"$\\dim\\ker Q=\\dim D+\\dim\\ker P_K$"** 中"$+\\dim D$"这一步由 $v\\mapsto Lv$ 的秩-零化度给出，'
 '本模块只形式化了集合层；该加法仍在纸面（B.24 直接证明）。\n')
if 'B24L4.lean' not in m:
    io.open(MAP, 'w', encoding='utf-8', newline='\n').write(m + block)
    print('STATEMENT_MAP 已登记 L4')
