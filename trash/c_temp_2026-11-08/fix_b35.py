import io, re
# 1) 卷宗：## 证明 → ## 纸面证明
p = 'proof/B.35/README.md'
s = io.open(p, encoding='utf-8').read()
s = s.replace('\n## 证明\n', '\n## 纸面证明\n', 1)
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('B.35 小节已改名')

# 2) 索引行：避免 [X/]( 形式（会被当成登记）
p = 'proof/README.md'
s = io.open(p, encoding='utf-8').read()
bad = '| B.35 · 谱可行性的统一刻画 | [B.35/](B.35/README.md) | [B.17/](B.17/README.md)、[B.24/](B.24/README.md)、[B.8/](B.8/README.md)、[B.1/](B.1/README.md) |'
good = '| B.35 · 谱可行性的统一刻画 | [B.35/](B.35/README.md) | B.17、B.24、B.8、B.1（见 `proof/B.35/README.md` 的支撑目录一节）|'
assert bad in s
s = s.replace(bad, good, 1)
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('索引行已避免重复登记')

# 3) 覆盖表：确认 B.35 行是否存在
COV = 'proof/lean_coverage.md'
c = io.open(COV, encoding='utf-8').read()
print('覆盖表含 B.35:', '| B.35 |' in c)
