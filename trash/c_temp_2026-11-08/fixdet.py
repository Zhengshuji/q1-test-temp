import io
p = r'tools\verification\grassmann_recover_and_test.py'
s = io.open(p, encoding='utf-8').read()
start = s.find("        minors = []")
end = s.find("        g = None")
assert start > 0 and end > start
new = '''        minors = []
        for rr in itertools.combinations(range(3), 2):
            for cc in itertools.combinations(range(3), 2):
                p = [F(0)] * 3
                # det_{rr,cc} (λH − H_A) = λ²·det H[rr,cc] − λ·(混合项) + det H_A[rr,cc]
                h = [[H[i][j] for j in cc] for i in rr]
                hA = [[HA[i][j] for j in cc] for i in rr]
                detH = h[0][0] * h[1][1] - h[0][1] * h[1][0]
                detHA = hA[0][0] * hA[1][1] - hA[0][1] * hA[1][0]
                mix = (h[0][0] * hA[1][1] + hA[0][0] * h[1][1]
                       - h[0][1] * hA[1][0] - hA[0][1] * h[1][0])
                p[2] = detH
                p[1] = -mix
                p[0] = detHA
                minors.append(ptrim(p))
'''
s = s[:start] + new + s[end:]
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('patched minors (all column pairs)')
