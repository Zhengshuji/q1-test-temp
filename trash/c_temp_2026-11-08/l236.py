import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## Lean 里程碑 L2/L3/L6 已形式化（`B37Domain.lean`，exit=0）

| 里程碑 | 陈述 | Lean 声明 |
|---|---|---|
| **L2** | $\ker(L|_K)\le\ker(T|_K)$ ⟹ $T|_K$ 沿 $L|_K$ 因子化：$\exists\Phi:K/\ker(L|_K)\to F$，$\Phi([v])=Tv$ | `l2_factor` |
| **L3** | 该 $\Phi$ **唯一** ⟹ 与 $\Lambda$ 的选法无关 | `l3_unique` |
| **L6** | $\dim(LK)=\dim K-\dim\ker(L|_K)$ | `l6_finrank` |

差异：L2 给的是**商形式**（$K/\ker(L|_K)$），与"像 $W_K=LK$"的同一化仍用纸面（商 ≅ 像，标准同构）。

L1（$(5a)\iff\exists(\Lambda,G_0,G_1)$）仍是纸面：需要"沿满射因子化 + 把映射延拓到整个乘积空间"的
线性代数引理，未形式化。L4、L7 仍未做。
'''
if 'Lean 里程碑 L2/L3/L6 已形式化' not in s:
    k = s.find('## L5 已被否证')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录 L2/L3/L6')
