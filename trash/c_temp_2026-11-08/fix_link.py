import io
p = 'tools/lean/STATEMENT_MAP.md'
s = io.open(p, encoding='utf-8').read()
s = s.replace('(../proof/B.24/README.md)', '(../../proof/B.24/README.md)')
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('链接层级已修正')
