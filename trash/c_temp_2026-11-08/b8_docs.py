import io
D = 'docs/02_theorems_proven.md'
d = io.open(D, encoding='utf-8').read()
k = d.find('[proof/B.8/](../proof/B.8/README.md)')
assert k > 0
eol = d.find('\n', k)
add = (r'*第三接口（专家第五轮 Q3）*：$(5b)\iff\Delta_h(\lambda)\in\mathbb C^\times$ —— **精确**判据，'
       r'不需要 $\mathcal B=\varnothing$（对比 B.13c 只充分、F.1 只必要）；'
       r'Bézout 形式 $\sum_i u_i p_i=1$ 给出更适合 $\exists\mathbb R$ 编码的有限系数方程组。'
       r'与 $d_{\rm fin}=0$ 的等价待按 Kronecker 记账恒等式核（B.6/B.8b/专家 §3.1 三处尚未在本文记号下对齐）。')
if '第三接口（专家第五轮 Q3）' not in d[eol:eol + 400]:
    d = d[:eol + 1] + '\n' + add + d[eol + 1:]
    io.open(D, 'w', encoding='utf-8', newline='\n').write(d)
    print('docs B.8 已补第三接口一行')
