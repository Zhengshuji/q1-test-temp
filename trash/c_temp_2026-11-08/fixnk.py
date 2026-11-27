import io
p = r'tools\verification\grassmann_recover_and_test.py'
s = io.open(p, encoding='utf-8').read()
old = """    NK = [[F(1), F(0), F(0)],           # e2
          [F(0), F(1), F(0)],           # e3
          [F(0), F(0), F(1)],           # e4
          [F(0), F(0), F(0)],
          [F(0), F(0), F(0)]]"""
new = """    # N_K 的**列**是 K 的基（e2,e3,e4）⟹ n×k，行是坐标分量
    NK = [[F(0), F(0), F(0)],
          [F(1), F(0), F(0)],           # e2
          [F(0), F(1), F(0)],           # e3
          [F(0), F(0), F(1)],           # e4
          [F(0), F(0), F(0)]]"""
assert old in s
s = s.replace(old, new)
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('patched NK columns')
