import io
p = r'tools\verification\stage2_constrained_probe.py'
s = io.open(p, encoding='utf-8').read()
old = s[s.find("    # A: 第一行 e4"):s.find("    # 检查：CA 应为 e4^T")]
new = '''    # A 的行：row1 = e4（使 CA=e4）；row2 = e3 位置使 A e3 = e2；row3 = e2 位置使 A e2 = e3；row4 = 0
    A = [[F(0), F(0), F(0), F(1)],
         [F(0), F(0), F(1), F(0)],
         [F(0), F(1), F(0), F(0)],
         [F(0), F(0), F(0), F(0)]]
'''
s = s.replace(old, new)
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('patched A')
