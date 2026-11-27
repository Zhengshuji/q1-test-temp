import io
p = r'tools\verification\exp_c_constrained_k3w2.py'
s = io.open(p, encoding='utf-8').read()
s = s.replace("    L0[0, 1] = 1", "    L0[0, 3] = 1   # L0 = e4^T（顶部块相容）")
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('patched L0=e4')
