import io
# 1) ledger 脚本：记录"输出可疑（各实例相同）+ 反转路线暂不可信"，并把结论降级
p = r'tools\verification\kronecker_ledger.py'
s = io.open(p, encoding='utf-8').read()
if '各实例输出完全相同' not in s:
    s = s.replace('**结论**：本脚本在改用齐次化之前，其 $d_{\\rm inf}$ 列不可用。',
                  ('**结论**：本脚本在改用齐次化之前，其 $d_{\\rm inf}$ 列不可用。\n\n'
                   '**附加疑点（未解决）**：首轮打印的 8 行**完全相同**（$h=4$、$d_{\\rm fin}=2$、$d_{\\rm inf}=4$），\n'
                   '这在随机实例上不合理，提示脚本里还有别的 bug（很可能是 `pencil()` 的行块顺序或\n'
                   '`smith_invariants` 对矩形输入的处理）。**在修好之前不要引用本脚本的任何数字。**'))
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('ledger 已加"输出可疑"说明')

# 2) B.8 的核对条补一句
p2 = 'proof/B.8/README.md'
t = io.open(p2, encoding='utf-8').read()
if '各实例输出完全相同' not in t:
    t = t.replace('在该项完成前，$d_{\\rm fin}$ 一侧仍只采用 $\\Delta_h$ 形式（B.8 的精确判据）。',
                  ('在该项完成前，$d_{\\rm fin}$ 一侧仍只采用 $\\Delta_h$ 形式（B.8 的精确判据）。\n'
                   '另：首轮打印的各实例数值**完全相同**，提示脚本还有别的 bug（行块顺序或矩形 Smith 处理），'
                   '修好前不引用其数字。'))
    io.open(p2, 'w', encoding='utf-8', newline='\n').write(t)
    print('B.8 已补"输出可疑"')
