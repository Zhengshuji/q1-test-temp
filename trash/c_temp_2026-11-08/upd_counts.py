import io
# proof/README.md 摘要：完成度 29→30
p = 'proof/README.md'
s = io.open(p, encoding='utf-8').read()
s = s.replace('**29/29 完成**', '**30/30 完成**')
s = s.replace('**22 条有 Lean 覆盖**', '**22 条有 Lean 覆盖**')
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
# UNFINISHED.md 总览
u = 'proof/UNFINISHED.md'
t = io.open(u, encoding='utf-8').read()
t = t.replace('$$\\text{完成}\\ \\mathbf{29/29}\\qquad\\text{未完成}\\ \\mathbf{0}$$',
              '$$\\text{完成}\\ \\mathbf{30/30}\\qquad\\text{未完成}\\ \\mathbf{0}$$')
t = t.replace('| docs/02 主条目 | 29 |', '| docs/02 主条目 | 30 |')
t = t.replace('全部 29 条主条目均达 M3', '全部 30 条主条目均达 M3')
io.open(u, 'w', encoding='utf-8', newline='\n').write(t)
# docs/02 §0.1 标题里的"29 条"若有
print('done')
