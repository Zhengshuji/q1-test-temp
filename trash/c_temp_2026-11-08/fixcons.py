import io
p = r'tools\verification\exp_c_constrained_k3w2.py'
s = io.open(p, encoding='utf-8').read()
old = s[s.find("    for _ in range(trials):"):s.find("        nadm += 1")]
new = '''    for _ in range(trials):
        # 让 rank H = 2 **按构造**：H 的第 3 行 = α*第1行 + β*第2行
        v2 = sp.Matrix([F(rng.randrange(-2, 3)) for _ in range(3)])
        al, be = F(rng.randrange(-2, 3)), F(rng.randrange(-2, 3))
        v3 = al * top_H + be * v2.T
        B1 = sp.Matrix.vstack(v2.T, v3.T)
        c1 = sp.Matrix([F(rng.randrange(-2, 3)), F(rng.randrange(-2, 3))])
        B2 = sp.zeros(2, 3)
        B2[:, 0] = c1
        B2[:, 1] = B1[:, 2]
        B2[:, 2] = B1[:, 1]
        H = top_H.col_join(B1)
        HA = top_HA.col_join(B2)
        if H.rank() != 2:
            continue
        if sp.Matrix.vstack(H, HA).rank() != 2:   # ker H ⊆ ker H_A
            continue
'''
s = s.replace(old, new)
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('patched: rank-2 by construction')
