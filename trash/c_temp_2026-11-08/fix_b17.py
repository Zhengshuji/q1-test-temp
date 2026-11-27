import io
p = 'proof/B.17/README.md'
s = io.open(p, encoding='utf-8').read()
old = '1. **永久核**：$S\\subseteq\\ker N_{\\mathcal Z}(\\lambda)$ 对**一切** $\\lambda$ 成立；'
new = ('1. **永久核（两种精确写法，勿混淆）**：'
       '① 公共核 $S\\subseteq\\bigcap_{\\lambda\\in\\mathbb C}\\ker N_{\\mathcal Z}(\\lambda)$'
       '（等式需 $(5a)$ + 可容许性，见专家 §2.1）；'
       '② 多项式零模 $\\ker_{\\mathbb C[\\lambda]}N_{\\mathcal Z}(\\lambda)\\supseteq S\\otimes_{\\mathbb C}\\mathbb C[\\lambda]$。'
       '两者是**不同**断言：前者是逐点交，后者是 $\\mathbb C[\\lambda]$-模；正文分别陈述；')
if old in s:
    s = s.replace(old, new, 1)
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.17 永久核已精确化（两种写法）')
else:
    print('未匹配，打印该行：')
    for l in s.split('\n')[:14]:
        if '永久核' in l:
            print(repr(l[:160]))
