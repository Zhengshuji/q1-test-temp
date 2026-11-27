import io
p = 'proof/B.8/README.md'
s = io.open(p, encoding='utf-8').read()
note = r'''
**核对进展（`tools/verification/kronecker_ledger.py`，结论：未定论）**：首轮在 $n=4$、$q+2p=4$ 的**方阵**铅笔上得到
$d_{\rm fin}=2$、$d_{\rm inf}=4$，而正则 $4\times4$ 一次铅笔应有 $d_{\rm fin}+d_{\rm inf}=4$——$6\ne4$，
说明**反转铅笔构造或 Smith 实现约定至少有一处不对**。在用一个已知小例（$\operatorname{diag}(\lambda,1)$ 与 $[\lambda\ 1]$）
标定两处实现之前，该脚本输出**不能**用于判定 $h=\sum\varepsilon+d_{\rm fin}+d_\infty$ 或 $(5b)\iff d_{\rm fin}=0$。
'''
if '核对进展（`tools/verification/kronecker_ledger.py`' not in s:
    k = s.find('### (iii) Bézout 证书')
    assert k > 0
    s = s[:k] + note + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.8 已记录核对未定论与症状')
