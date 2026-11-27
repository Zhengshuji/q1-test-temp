import io
p = r'tools\verification\check_realizability.py'
s = io.open(p, encoding='utf-8').read()
old = s[s.find('    A = [['):s.find('    CA = LQ.mul(C, A)')]
new = '''    # A 按列定义：e1->e5, e2->e6（K 的像落在 ker C = <e1,e2,e5,e6> 内），
    # e5->e3, e6->e4（使 CA 在 e5,e6 上满秩 2），e3,e4->0
    A = [[F(0), F(0), F(0), F(0), F(0), F(0)],   # row1
         [F(0), F(0), F(0), F(0), F(0), F(0)],   # row2
         [F(0), F(0), F(0), F(0), F(1), F(0)],   # row3: e5 -> e3
         [F(0), F(0), F(0), F(0), F(0), F(1)],   # row4: e6 -> e4
         [F(1), F(0), F(0), F(0), F(0), F(0)],   # row5: e1 -> e5
         [F(0), F(1), F(0), F(0), F(0), F(0)]]   # row6: e2 -> e6
'''
s = s.replace(old, new)
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('patched A')
