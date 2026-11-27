import io
p = r'tools\verification\stage2_q2_prevalence.py'
s = io.open(p, encoding='utf-8').read()
s = s.replace("""    total = 0
    found = 0
    dimK_counter = {}""",
"""    total = 0
    found = 0
    by_k = {}      # k -> [found, total]""")
s = s.replace("""            total += 1
            ok_any = False""",
"""            total += 1
            # dim K = n - rank[C;CA]
            import linalg_q as LQ
            M = C + LQ.mul(C, A)
            k = 3 - LQ.rank(M)
            by_k.setdefault(k, [0, 0])
            by_k[k][1] += 1
            ok_any = False""")
s = s.replace("""            if ok_any:
                found += 1""",
"""            if ok_any:
                found += 1
                by_k[k][0] += 1""")
s = s.replace("""    for A, L0, R in examples:""",
"""    print('按 dim K 分解（found/total）：')
    for k in sorted(by_k):
        f, t = by_k[k]
        print(f'  dim K={k}: {f}/{t}')
    for A, L0, R in examples:""")
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('patched: by-dim-K split')
