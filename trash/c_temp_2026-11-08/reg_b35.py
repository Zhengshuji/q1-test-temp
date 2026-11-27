import io
# 1) proof/README.md 索引加 B.35
p = 'proof/README.md'
s = io.open(p, encoding='utf-8').read()
old = '| B.32 · 终端唯一区 | [B.32/](B.32/README.md) |'
if old in s:
    new = (old + '\n| B.35 · 谱可行性的统一刻画 | [B.35/](B.35/README.md) | '
           '[B.17/](B.17/README.md)、[B.24/](B.24/README.md)、[B.8/](B.8/README.md)、[B.1/](B.1/README.md) |')
    s = s.replace(old, new, 1)
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('proof/README.md 已加 B.35 行')
else:
    print('未找到 B.32 索引行；打印相关行：')
    for l in s.split('\n'):
        if 'B.32' in l:
            print(repr(l[:100]))

# 2) 覆盖表加 B.35 行
COV = 'proof/lean_coverage.md'
c = io.open(COV, encoding='utf-8').read()
if '| B.35 |' not in c:
    row = ('| B.35 | 谱可行性的统一刻画（四等价）| [Paper proof] | ✗ | 组装型命题：四个组分 B.1/B.17/B.24/B.8 各有内核或纸面；'
           '两处识别（(ii)⟺B.17 的 $\\ker=S$；(iii)⟺(iv) 即 B.8 取 $h=\\rho$）未形式化 |\n')
    # 插在覆盖表末尾（最后一行 | 之前）
    lines = c.split('\n')
    last = max(i for i, l in enumerate(lines) if l.startswith('| '))
    lines.insert(last + 1, row.rstrip('\n'))
    io.open(COV, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))
    print('覆盖表已加 B.35 行')
