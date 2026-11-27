import io, os, shutil
# 1) 目录改名 B.35 → B.37
if os.path.isdir('proof/B.35') and not os.path.isdir('proof/B.37'):
    shutil.move('proof/B.35', 'proof/B.37')
    print('卷宗目录 → proof/B.37')

# 2) 卷宗内容里的编号
p = 'proof/B.37/README.md'
s = io.open(p, encoding='utf-8').read()
s = s.replace('B.35', 'B.37')
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('卷宗内编号已改 B.37')

# 3) docs：条目与别名行
D = 'docs/02_theorems_proven.md'
d = io.open(D, encoding='utf-8').read()
d = d.replace('### B.35 · 谱可行性的统一刻画（统一定理）', '### B.37 · 谱可行性的统一刻画（统一定理）')
d = d.replace('**B.35（四等价）**', '**B.37（四等价）**')
d = d.replace('[proof/B.35/](../proof/B.35/README.md)', '[proof/B.37/](../proof/B.37/README.md)')
d = d.replace('| B.35 | B.35 · 谱可行性的统一刻画 | — |', '| B.37 | B.37 · 谱可行性的统一刻画 | — |')
io.open(D, 'w', encoding='utf-8', newline='\n').write(d)
print('docs 编号已改 B.37')

# 4) 索引行
p = 'proof/README.md'
s = io.open(p, encoding='utf-8').read()
s = s.replace('| B.35 · 谱可行性的统一刻画 | [B.35/](B.35/README.md) |', '| B.37 · 谱可行性的统一刻画 | [B.37/](B.37/README.md) |')
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('索引行已改 B.37')

# 5) 覆盖表：删掉我加的那行（B.35 旧行保留原样），另加 B.37 行
COV = 'proof/lean_coverage.md'
lines = io.open(COV, encoding='utf-8').read().split('\n')
out = []
for ln in lines:
    if ln.startswith('| B.35 |') and '谱可行性的统一刻画' in ln:
        continue  # 删掉误加的 B.35 新行
    out.append(ln)
# 在 B.36 行后插入 B.37
res = []
for ln in out:
    res.append(ln)
    if ln.startswith('| B.36 |'):
        res.append('| B.37 | 谱可行性的统一刻画（四等价）| [Paper proof] | ✗ | 组装型：组分 B.1/B.17/B.24 有内核、B.8 纸面；'
                   '两处识别（(ii)⟺B.17 的 $\\ker=S$；(iii)⟺(iv) 即 B.8 取 $h=\\rho$）未形式化 |')
io.open(COV, 'w', encoding='utf-8', newline='\n').write('\n'.join(res))
print('覆盖表已加 B.37 行、删掉误加的 B.35 行')
