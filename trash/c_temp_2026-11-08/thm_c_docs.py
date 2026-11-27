import io
D = 'docs/02_theorems_proven.md'
d = io.open(D, encoding='utf-8').read()
k = d.find('[proof/B.13/](../proof/B.13/README.md)')
assert k > 0
eol = d.find('\n', k)
add = (r'*B.13d（Theorem C，专家第六轮 §4）*：固定候选的谱障碍是射影集 '
       r'$\mathcal E_K=\{[w]\in\mathbb P(W_K):\Phi_K(w)\in\mathbb Cw\}$（齐次二次方程，故为射影代数集），'
       r'$(5b)\iff\mathcal E_K=\varnothing$。投影 $\pi:\mathbb P(K)\setminus\mathbb P(D)\to\mathbb P(W_K)$、'
       r'$[v]\mapsto[\mathcal Lv]$ 的**纤维维数 $=d=k-\omega$**（$D=K\cap\ker\mathcal L$）。'
       r'因此旧覆盖估计**不能**把 $k$ 换成 $\omega$，须重推（族内 $\omega$ 可能跳变，需分层）。')
if 'B.13d（Theorem C' not in d[eol:eol + 500]:
    d = d[:eol + 1] + '\n' + add + d[eol + 1:]
    io.open(D, 'w', encoding='utf-8', newline='\n').write(d)
    print('docs B.13 已补 B.13d 一行')
