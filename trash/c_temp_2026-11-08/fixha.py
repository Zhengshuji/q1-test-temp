import io
p = r'tools\verification\grassmann_recover_and_test.py'
s = io.open(p, encoding='utf-8').read()
s = s.replace("        HA = [list(r) for r in F0rows] + B2",
              "        HA = [list(r) for r in F0rows] + B2\n        while len(HA) < 3:            # 顶部行 (L0 A N_K = 0) 仍是**零行**\n            HA = [[F(0)] * 3] + HA")
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('patched HA rows')
