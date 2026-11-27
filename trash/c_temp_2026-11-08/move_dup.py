import io, os
# 把重复的"答复"改名，避免被误当专家答复归档
src = 'workspace/for_expert/30_conventions_and_open_questions - answer.md'
dst = 'trash/30_report_self_copy.md'
if os.path.exists(src):
    os.replace(src, dst)
    print('已把"答复"（实为报告副本，MD5 相同）移入 trash')
# trash 登记
p = 'trash/README.md'
s = io.open(p, encoding='utf-8').read()
if '30_report_self_copy' not in s:
    row = ('| 2026-11-07 | `30_report_self_copy.md` | `workspace/for_expert/` | '
           '名为 `30_... - answer.md` 的文件，实际内容与 `30_conventions_and_open_questions.md` **逐字节相同**'
           '（MD5 一致，136 行），不含任何专家答复内容；移入以防误当答复归档 |\n')
    lines = s.split('\n')
    idx = max(i for i, l in enumerate(lines) if l.startswith('| 2026-11-07 | `c_temp'))
    lines.insert(idx + 1, row.rstrip('\n'))
    io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))
    print('trash/README.md 已登记')
