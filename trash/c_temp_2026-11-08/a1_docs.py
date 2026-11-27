import io
# docs A.1 条目补一行
D = 'docs/02_theorems_proven.md'
d = io.open(D, encoding='utf-8').read()
k = d.find('[proof/A.1/](../proof/A.1/README.md)')
assert k > 0
eol = d.find('\n', k)
add = (r'*下界的联合剖面改进*：$q_{\min}=\min_{(\rho,c)\in\mathfrak P}(\rho+c)$，且'
       r'$q_{\min}\ge\min_\rho\{\rho+c_{\min}(\rho)\}$（$c_{\min}(\rho)=\min\{c:(\rho,c)\in\mathfrak P_{\rm spec}\}$)；'
       r'由 F.1 可再加 $\rho\le r_*=\min_\lambda r(\lambda)$。加法界仍成立但可能不紧——'
       r'当"$\rho$ 最小"与"$c$ 最小"不可同时达到时严格弱于剖面界。')
if '联合剖面改进' not in d[eol:eol + 400]:
    d = d[:eol + 1] + '\n' + add + d[eol + 1:]
    io.open(D, 'w', encoding='utf-8', newline='\n').write(d)
    print('docs A.1 已补剖面一行')
