import io
p = 'tools/lean/STATEMENT_MAP.md'
s = io.open(p, encoding='utf-8').read()
s = s.replace('- `l4_finrank` —— 两边的 $\\dim$ 相等（随集合层）。**出处**：同上。',
              '- `l4_finrank` —— 两边的 $\\dim$ 相等（随集合层）。**出处**：B.24 的 (12)（[proof/B.24](../proof/B.24/README.md)）。')
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('l4_finrank 的出处已补全')
