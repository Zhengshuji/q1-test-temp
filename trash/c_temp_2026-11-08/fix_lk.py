import io
p = r'tools\verification\lk_vs_vik.py'
s = io.open(p, encoding='utf-8').read()
s = s.replace("        Vcols = [[row[i] for row in rows] for i in range(n)]             # 列：每列是一行的转置",
              "        Vcols = [[row[i] for i in range(n)] for row in rows]            # 每行转成一个列向量（长 n）")
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('patched Vcols')
