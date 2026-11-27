import io
p = r'tools\verification\exp_c_constrained_k3w2.py'
s = io.open(p, encoding='utf-8').read()
s = s.replace("        B1 = sp.Matrix.vstack(v2.T, v3.T)", "        B1 = sp.Matrix.vstack(v2.T, v3)")
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('patched shape')
