import io
p = r'tools\verification\kronecker_ledger.py'
s = io.open(p, encoding='utf-8').read()
s = s.replace('**待办**：先用一个已知的 2×2 例子（如 diag(λ,1) 与 [λ 1]）标定两处实现，再回到随机实例。',
 ('**标定结果（`tools/verification/smith_calibrate.py`）**：Smith 实现在两个已知例上**通过**\n'
  '（diag(λ,1) → $d_{\\rm fin}=1$、$d_{\\rm inf}=1$；[λ 1] → $d_{\\rm fin}=0$）。\n'
  '所以偏差**不在 Smith 实现**，而在"反转铅笔"这一步：对**行块次数不一致**的铅笔，\n'
  '$\\mu Q(1/\\mu)$ 型的反转不保持 $d_{\\rm fin}+d_\\infty=h$；正确做法须用**齐次化**\n'
  '$Q(\\alpha,\\beta)=\\alpha Q_1+\\beta Q_0$ 并在 $\\mathbb P^1$ 上算不变因子。\n'
  '**结论**：本脚本在改用齐次化之前，其 $d_{\\rm inf}$ 列不可用。'))
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('ledger 脚本已更新标定结论')

p2 = 'proof/B.8/README.md'
t = io.open(p2, encoding='utf-8').read()
old = ('**核对进展（`tools/verification/kronecker_ledger.py`，结论：未定论）**：首轮在 $n=4$、$q+2p=4$ 的**方阵**铅笔上得到\n'
       '$d_{\\rm fin}=2$、$d_{\\rm inf}=4$，而正则 $4\\times4$ 一次铅笔应有 $d_{\\rm fin}+d_{\\rm inf}=4$——$6\\ne4$，\n'
       '说明**反转铅笔构造或 Smith 实现约定至少有一处不对**。在用一个已知小例（$\\operatorname{diag}(\\lambda,1)$ 与 $[\\lambda\\ 1]$）\n'
       '标定两处实现之前，该脚本输出**不能**用于判定 $h=\\sum\\varepsilon+d_{\\rm fin}+d_\\infty$ 或 $(5b)\\iff d_{\\rm fin}=0$。')
new = ('**核对进展（结论：未定论，但已定位）**：\n'
       '1. 首轮在 $n=4$、$q+2p=4$ 的方阵铅笔上得 $d_{\\rm fin}=2$、$d_{\\rm inf}=4$，与 $d_{\\rm fin}+d_\\infty=h=4$ 冲突；\n'
       '2. 用已知小例**标定 Smith 实现**（`smith_calibrate.py`）：$\\operatorname{diag}(\\lambda,1)$ 给 $d_{\\rm fin}=1,d_{\\rm inf}=1$；\n'
       '   $[\\lambda\\ 1]$ 给 $d_{\\rm fin}=0$ —— **实现正确**；\n'
       '3. 因此偏差在**反转约定**：对行块次数不一致的铅笔，$\\mu Q(1/\\mu)$ 型反转**不保持** $d_{\\rm fin}+d_\\infty=h$；\n'
       '   正确做法是**齐次化** $Q(\\alpha,\\beta)=\\alpha Q_1+\\beta Q_0$ 并在 $\\mathbb P^1$ 上算不变因子。\n'
       '在该项完成前，$d_{\\rm fin}$ 一侧仍只采用 $\\Delta_h$ 形式（B.8 的精确判据）。')
if old in t:
    t = t.replace(old, new, 1)
    io.open(p2, 'w', encoding='utf-8', newline='\n').write(t)
    print('B.8 已更新为"已定位：反转约定"')
else:
    print('未匹配 B.8 段落')
