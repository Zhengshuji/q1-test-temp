import io
p = r'tools\verification\exp_c_bad_component.py'
s = io.open(p, encoding='utf-8').read()
s = s.replace("    n, p = 5, 1\n    C = [[F(1), F(0), F(0), F(0), F(0)]]",
              "    n, p = 4, 1\n    C = [[F(1), F(0), F(0), F(0)]]")
s = s.replace("        A = [[F(0), F(1), F(0), F(0), F(0)]]\n        for i in range(1, n):",
              "        A = [[F(0), F(0), F(0), F(1)]]   # 第一行 = e4，使 CA = e4^T、K = <e2,e3>\n        for i in range(1, n):")
s = s.replace("（k=2, omega=1, q=2, r=1, L0=e_i, n=5；A 随机、仅取 k=2 者）",
              "（k=2, omega=1, q=2, r=1, L0=e_i, n=4；A 随机）")
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('patched: n=4')
