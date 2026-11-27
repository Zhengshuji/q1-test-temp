import io
p = 'ATTEMPTS.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
out = [l for l in lines if not l.startswith('| P1 | $\\Phi_R$ 的低维不变量')]
s = '\n'.join(out).rstrip('\n')
s += ('\n\n## 参数化（parametrization，2026-11-07 新增）\n\n'
      '| # | 路线 | 文件 | 状态 | 一句话结论 |\n|---|---|---|---|---|\n'
      '| P1 | $\\Phi_R$ 的低维不变量（专家 Task 2 第 2 问）| '
      '[workspace/parametrization/attempts/01_phi_invariant.md](workspace/parametrization/attempts/01_phi_invariant.md) | '
      '进行中 | 三条引理已证（$\\mathcal LA=\\Lambda\\mathcal L+G_0C+G_1CA$ 的双线性 / 可容许集为构造集 / '
      '$\\Phi_R$ 为 $R$ 的有理函数）；**未找到**规范低维不变量；手算小例不可靠，下一步须用 '
      '`consistency_checks` 生成并校验实例 |\n')
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('ATTEMPTS.md 已重排（P1 单独成节）')
