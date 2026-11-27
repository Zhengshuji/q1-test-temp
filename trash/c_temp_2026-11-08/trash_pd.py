import io, os, shutil
# 移入 trash 并登记
trash = 'trash'
for f in ('DEGENERATE_CASES.md', 'ARCHITECTURE.md'):
    src = os.path.join('workspace', 'paper_draft', f)
    dst = os.path.join(trash, f'paper_draft_{f}')
    if os.path.exists(src):
        shutil.move(src, dst)
        print('moved', src, '->', dst)
p = 'trash/README.md'
s = io.open(p, encoding='utf-8').read()
if 'paper_draft_DEGENERATE_CASES' not in s:
    row1 = ('| 2026-11-07 | `paper_draft_DEGENERATE_CASES.md` | `workspace/paper_draft/` | '
            '内容已并入 `docs/04_structure.md` §4.5（退化与边界情形）；按"docs 负责项目级整理"的规定移出 workspace |\n')
    row2 = ('| 2026-11-07 | `paper_draft_ARCHITECTURE.md` | `workspace/paper_draft/` | '
            '内容已并入 `docs/05_open_questions.md` 的 Q7（论文架构/投稿条件/研究路线）；同上 |\n')
    lines = s.split('\n')
    idx = max(i for i, l in enumerate(lines) if l.startswith('| 2026-11-07 |'))
    lines.insert(idx + 1, row2.rstrip('\n'))
    lines.insert(idx + 1, row1.rstrip('\n'))
    io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))
    print('trash/README.md 已登记两条')
