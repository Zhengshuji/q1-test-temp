import io, os, shutil
src = 'workspace/for_expert/44_dimension_question.md'
dst = 'workspace/for_expert/archive/44_dimension_question.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('44 号报告已归档')
p = 'workspace/for_expert/README.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
row = ('| **45** | **[45_rank_only_refuted_and_mismatch.md](45_rank_only_refuted_and_mismatch.md)** | '
       'One refutation, one shape, one mismatch. **The rank-only conjecture fails at $\\omega\\ge2$**: at $\\omega=2$, $q=3$, $k=2$, '
       'inside the single invariant class $(\\operatorname{rank}U,\\operatorname{rank}G,\\operatorname{rank}[U\\ G],'
       '\\operatorname{rank}[U;G])=(2,2,3,2)$ there are 464 feasible and 112 infeasible choices, with an explicit pair differing in one '
       'entry ($G_a$ gives gcd $1$, $G_b$ gives $\\lambda+2$). **Shape**: at $\\omega=2$ the $\\omega$-minors are one quadratic in '
       '$\\lambda$ plus $(q-2)$ linears, and their coefficients contain products $g_{ij}g_{kl}$, i.e. are quadratic in $R$. '
       '**Mismatch**: the reachable set is **linear** while the bad condition is **quadratic**, so the problem becomes "given a linear '
       'subspace of pencils, does it contain a regular one?". Four questions: is that problem known; which side to attack at '
       '$\\omega=2$; does the evidence now favour hardness; stage 2 or stage 4 next |\n')
out = []
for ln in lines:
    if ln.startswith('| **44** |'):
        out.append(ln.replace('](44_dimension_question.md)', '](archive/44_dimension_question.md)'))
        out.append(row.rstrip('\n'))
        continue
    out.append(ln)
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('README 已更新为 45 号')
