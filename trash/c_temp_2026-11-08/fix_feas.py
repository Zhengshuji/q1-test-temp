import io
p = r'tools\verification\stage2_feasible_instance.py'
s = io.open(p, encoding='utf-8').read()
s = s.replace("""$$A=\\begin{pmatrix}0&0&0&1\\\\ 0&2&0&0\\\\ 0&0&1&0\\\\ 0&0&0&0\\end{pmatrix}$$""",
              """$$A=\\begin{pmatrix}0&0&0&1\\\\ 0&1&0&0\\\\ 0&0&0&0\\\\ 0&1&0&0\\end{pmatrix}$$""")
s = s.replace("""    A = sp.Matrix([[0, 0, 0, 1],
                   [0, 2, 0, 0],
                   [0, 0, 1, 0],
                   [0, 0, 0, 0]])""",
              """    A = sp.Matrix([[0, 0, 0, 1],
                   [0, 1, 0, 0],
                   [0, 0, 0, 0],
                   [0, 1, 0, 0]])""")
s = s.replace("""$$H(R)=\\begin{pmatrix}1&0\\\\ r_2&r_3\\end{pmatrix},\\qquad H_A(R)=\\begin{pmatrix}2&0\\\\ r_2&r_3\\end{pmatrix}.$$""",
              """$$H(R)=\\begin{pmatrix}1&0\\\\ r_2&r_3\\end{pmatrix},\\qquad H_A(R)=\\begin{pmatrix}1&0\\\\ r_2+r_4&r_3\\end{pmatrix}.$$""")
s = s.replace("非不变条件：$\\det\\begin{pmatrix}1&2\\\\ r_2&r_2\\end{pmatrix}=r_2(1-2)=-r_2$，故 $r_2\\ne0$。",
              "非不变条件：$\\det\\begin{pmatrix}1&1\\\\ r_2&r_2+r_4\\end{pmatrix}=r_4$，故 $r_4\\ne0$。")
s = s.replace("⟹ **可行集 = $\\{r_3=0,\\ r_2\\ne0\\}$**", "⟹ **可行集 = $\\{r_3=0,\\ r_4\\ne0\\}$**")
s = s.replace("""    assert sp.simplify(HA[0, 0] - 2) == 0 and sp.simplify(HA[0, 1]) == 0, 'H_A 第一行应为 (2,0)'
    print('断言通过：det H = r3；H_A 第一行 = (2,0)')""",
              """    assert sp.simplify(HA[0, 0] - 1) == 0 and sp.simplify(HA[0, 1]) == 0, 'H_A 第一行应为 (1,0)'
    print('断言通过：det H = r3；H_A 第一行 = (1,0)')""")
s = s.replace("""    assert sp.simplify(det2 + r[1]) == 0, '非不变行列式应为 -r2'
    print('断言通过：非不变行列式 = -r2 ⟹ 可行集 = {r3=0, r2≠0}')""",
              """    assert sp.simplify(det2 - r[3]) == 0, '非不变行列式应为 r4'
    print('断言通过：非不变行列式 = r4 ⟹ 可行集 = {r3=0, r4≠0}')""")
s = s.replace("""    for trial in [(0, 1, 0, 0),      # 预测：可行（r2=1 ≠ 0）
                  (0, 0, 0, 0),      # 预测：不可行（r2=0，w 与 Phi(w) 平行）
                  (0, 1, 1, 0),      # 预测：不可行（r3=1 ⟹ ω=2）
                  (5, 1, 0, 0)]:     # 预测：可行（r1 无关）
        Rr = sp.Matrix([[sp.Integer(t) for t in trial]])
        verdict = '可行' if (trial[2] == 0 and trial[1] != 0) else '不可行'""",
              """    for trial in [(0, 1, 0, 1),      # 预测：可行（r3=0, r4=1 ≠ 0）
                  (0, 1, 0, 0),      # 预测：不可行（r4=0 ⟹ 平行）
                  (0, 1, 1, 1),      # 预测：不可行（r3=1 ⟹ ω=2）
                  (5, 0, 0, 3)]:     # 预测：可行（r1,r2 无关）
        Rr = sp.Matrix([[sp.Integer(t) for t in trial]])
        verdict = '可行' if (trial[2] == 0 and trial[3] != 0) else '不可行'""")
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('patched instance')
