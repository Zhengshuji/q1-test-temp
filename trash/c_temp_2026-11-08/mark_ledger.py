import io
p = r'tools\verification\kronecker_ledger.py'
s = io.open(p, encoding='utf-8').read()
s = s.replace('"""核对 Kronecker 记账恒等式',
 '"""【结论：**未定论**】核对 Kronecker 记账恒等式')
s = s.replace('精确有理算术；有限实例检验。',
 ('精确有理算术；有限实例检验。\n\n'
  '**首轮运行结果（不可用）**：对 n=4 的**方阵**铅笔（q+2p=4）得到 d_fin=2、d_inf=4，\n'
  '而正则 4×4 一次铅笔应有 d_fin+d_inf=4 —— 6 ≠ 4，说明**反转铅笔的构造或 Smith 实现的约定至少有一处不对**。\n'
  '在修正之前，本脚本的输出不能用来判定会计恒等式；`spectral_gcd` 也未返回 `fail` 键（判据未被调用）。\n'
  '**待办**：先用一个已知的 2×2 例子（如 diag(λ,1) 与 [λ 1]）标定两处实现，再回到随机实例。'))
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('脚本头已标注"未定论"与首轮症状')
