import io
p = 'STATUS.md'
s = io.open(p, encoding='utf-8').read()
if '## 文档/证明收口（2026-11-07）' in s and s.count('## 文档/证明收口') == 1:
    s = s.replace('> ## 文档/证明收口（2026-11-07）', '> ## 文档/证明收口（2026-11-07，作为上一阶段的收尾）', 1)
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('已标注旧收口')
