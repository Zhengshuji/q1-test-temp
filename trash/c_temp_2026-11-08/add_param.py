import io
# 1) parametrization 目录 README
io.open('workspace/parametrization/README.md', 'w', encoding='utf-8', newline='\n').write(
'# parametrization —— $\Phi_R$ 的参数化与不变量\n\n'
'> 目标（专家 Task 2）：把"选候选"从 $R\\in\\mathbb C^{(q-r)\\times n}$ 降到更低维的对象，\n'
'> 或证明这样的降维不存在。\n\n'
'## 内容\n\n'
'| 文件 | 内容 |\n|---|---|\n'
'| `attempts/01_phi_invariant.md` | 低维不变量的尝试：三条引理（双线性/构造集/有理依赖）、维数记账、'
'为什么手算小例不可靠 |\n\n'
'## 现状\n\n'
'* 已证：$(5a)$ 的等价形式 $\\mathcal LA=\\Lambda\\mathcal L+G_0C+G_1CA$ 关于 $R$ 与 $(\\Lambda,G_0,G_1)$ 分别线性；\n'
'  可容许集是构造集；$\\Phi_R$ 的条目是 $R$ 的有理函数（详见 `proof/B.37/README.md`）。\n'
'* 未定：是否存在**规范**低维不变量。判定它需要可靠的实例生成（`tools/verification/consistency_checks.py`）。\n')
print('parametrization/README.md 已写')

# 2) ATTEMPTS.md 加一行
p = 'ATTEMPTS.md'
s = io.open(p, encoding='utf-8').read()
row = ('| P1 | $\\Phi_R$ 的低维不变量（Task 2 第 2 问）| '
       '[workspace/parametrization/attempts/01_phi_invariant.md](workspace/parametrization/attempts/01_phi_invariant.md) | '
       '进行中 | 三条引理已证（双线性/构造集/有理依赖）；**未找到**规范不变量；'
       '手算小例不可靠，下一步须用带校验的实例生成 |\n')
lines = s.split('\n')
last = max(i for i, l in enumerate(lines) if l.startswith('| ') and not set(l.replace('|','').replace('-','').strip()) <= set())
lines.insert(last + 1, row.rstrip('\n'))
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))
print('ATTEMPTS.md 已加一行')
