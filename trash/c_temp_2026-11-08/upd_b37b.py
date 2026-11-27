import io
# docs B.37 条目补一行
D = 'docs/02_theorems_proven.md'
d = io.open(D, encoding='utf-8').read()
key = 'Cauchy–Binet 给出 $\\Delta_Q=\\det P$'
k = d.find(key)
if k > 0:
    eol = d.find('\n', k)
    add = (r'*参数化结构（Task 2 第一步）*：$(5a)$ 的等价形式 $\mathcal LA=\Lambda\mathcal L+G_0C+G_1CA$ 关于 '
           r'$R$ 与 $(\Lambda,G_0,G_1)$ 分别线性；固定 $R$ 时是仿射线性方程组，故 $\Lambda$、$\Phi_R$ 是 $R$ 的有理函数，'
           r'可容许集是**构造集**（秩条件）。这与 G.1 的 $\exists\mathbb R$ 编码一致，但构造性不等于可判定性。')
    if '参数化结构（Task 2' not in d[eol:eol + 300]:
        d = d[:eol + 1] + '\n' + add + d[eol + 1:]
        io.open(D, 'w', encoding='utf-8', newline='\n').write(d)
        print('docs B.37 已补 Task 2 一行')
