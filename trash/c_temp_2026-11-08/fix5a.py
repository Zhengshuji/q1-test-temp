import io
p = 'tools/lean/STATEMENT_MAP.md'
s = io.open(p, encoding='utf-8').read()
s = s.replace('**出处**：同上 §3 的推论 1。', '**出处**：B.24 的 $(5a)$ 恒等式推论（专家第九轮 §3，[proof/B.24](../../proof/B.24/README.md)）。')
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('出处已补全')
