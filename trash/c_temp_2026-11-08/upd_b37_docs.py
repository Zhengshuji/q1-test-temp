import io
# docs/02 的 B.37 条目补一行
D = 'docs/02_theorems_proven.md'
d = io.open(D, encoding='utf-8').read()
key = '[proof/B.37/](../proof/B.37/README.md)'
k = d.find(key)
assert k > 0
eol = d.find('\n', k)
add = (r'*Task 1 的部分结果（等号情形）*：块因子化 $Q=PH$（$P$ 方阵、$H$ 行满秩）下，'
       r'Cauchy–Binet 给出 $\Delta_Q=\det P$（相差非零常数）；故 $h=q+r_1$ 时'
       r'$\Delta_{Q_{\mathcal L}}=\det(\lambda I_q-K_1)$——即 B.8 的 $\Delta_h$。一般情形待证。')
if 'Cauchy–Binet' not in d[eol:eol + 400]:
    d = d[:eol + 1] + '\n' + add + d[eol + 1:]
    io.open(D, 'w', encoding='utf-8', newline='\n').write(d)
    print('docs B.37 条目已补')
