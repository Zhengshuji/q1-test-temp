import io
p = r'tools\verification\q3_w2_good_point.py'
s = io.open(p, encoding='utf-8').read()
add = '''

def scan():
    """扫描 B_1 的两行（小整数），看是否存在**好点**（gcd 的次数 = 0）。"""
    E = [[F(0), F(1)]]
    F0 = [[F(1), F(0)]]
    Z1 = [[F(0), F(-1)], [F(-1), F(0)]]
    Z2 = [[F(1), F(0)], [F(0), F(1)]]
    good, bad = [], []
    for a1 in range(-2, 3):
        for b1 in range(-2, 3):
            for a2 in range(-2, 3):
                for b2 in range(-2, 3):
                    B1 = [[F(a1), F(b1)], [F(a2), F(b2)]]
                    if rank(B1) < 2:
                        continue
                    B2 = [[-v for v in row] for row in matmul(B1, Z1)]
                    H = E + B1
                    HA = F0 + B2
                    if rank(H) != 2 or rank(H + HA) != 2:
                        continue
                    minors = []
                    for rr in itertools.combinations(range(3), 2):
                        h = [H[rr[0]], H[rr[1]]]
                        hA = [HA[rr[0]], HA[rr[1]]]
                        detH = h[0][0] * h[1][1] - h[0][1] * h[1][0]
                        detHA = hA[0][0] * hA[1][1] - hA[0][1] * hA[1][0]
                        mix = (h[0][0] * hA[1][1] + hA[0][0] * h[1][1]
                               - h[0][1] * hA[1][0] - hA[0][1] * h[1][0])
                        minors.append([detHA, -mix, detH])
                    g = None
                    for p in minors:
                        if pdeg(list(p)) >= 0:
                            g = list(p) if g is None else pgcd(g, list(p))
                    ok = (g is not None and pdeg(g) == 0)
                    (good if ok else bad).append(((a1, b1, a2, b2), pdeg(g) if g else None))
    print(f'扫描：好 {len(good)} 个，坏 {len(bad)} 个（B1 的非奇异小整数取法）')
    for t in good[:5]:
        print('  好点：(a1,b1,a2,b2) =', t[0])
    if good:
        print('⟹ 该层**存在好点** ⟹ q_min = 3')
    else:
        print('⟹ 扫描范围内**全坏**（提示：该层可能整层坏 ⟹ q_min >= 4，但需证明）')
'''
s = s.replace("if __name__ == '__main__':\n    main()", add + "\n\nif __name__ == '__main__':\n    main()\n    scan()")
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('patched: scan')
