import io
p = r'tools\verification\stage2_family.py'
s = io.open(p, encoding='utf-8').read()

s = s.replace("""    sol = sp.solve(sp.Eq(detH, 0), r[n - 1])
    if not sol:
        return f'{tag}: det H={detH}，无法解出参数'
    sub = {r[n - 1]: sol[0]}""",
"""    vs = [v for v in r if detH.has(v)]
    if not vs:
        return f'{tag}: det H={detH} 为常数，退化'
    var = vs[-1]
    sol = sp.solve(sp.Eq(detH, 0), var)
    if not sol:
        return f'{tag}: det H={detH}，无法解出参数'
    sub = {var: sol[0]}""")

s = s.replace("""    if sp.simplify(noninv) == 0:""",
"""    const_bad = any(c.is_number and sp.simplify(c) != 0 for c in adm_conds)
    if const_bad:
        verdict = '不可行（$(5a)$ 在 $\\\\det H=0$ 上无解：条件是某个非零常数）'
    elif sp.simplify(noninv) == 0:""")
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('patched')
