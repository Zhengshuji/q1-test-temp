import io, os, shutil
src = 'workspace/for_expert/43_standard_form_and_literature.md'
dst = 'workspace/for_expert/archive/43_standard_form_and_literature.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('43 号报告已归档')
p = 'workspace/for_expert/README.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
row = ('| **44** | **[44_dimension_question.md](44_dimension_question.md)** | '
       'A failed attempt, its diagnosis, and an inventory. Part II: the codimension pullback argument would prove '
       'feasibility whenever $q>\\omega$, but the twelve-instance batch refutes it; the flaw is that the bound concerns the whole '
       'reachable space, whereas feasibility is defined on the subset where $(5a)$ holds, which $(5a)$ can collapse drastically. '
       'The corrected question: is $\\dim(\\text{bad}\\cap\\{(5a)\\})<\\dim\\{(5a)\\}$ always? Part III: **inventory** — eleven '
       'recommendations done, Stage 2 attempted with only negative results, Stages 3–4 not started, Lean for the reduced '
       'criterion not done, comparison table not done. Part IV: what we believe (the difficulty is not of the rare-feasible-set '
       'kind) and what would change our mind. Three questions |\n')
out = []
for ln in lines:
    if ln.startswith('| **43** |'):
        out.append(ln.replace('](43_standard_form_and_literature.md)', '](archive/43_standard_form_and_literature.md)'))
        out.append(row.rstrip('\n'))
        continue
    out.append(ln)
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('README 已更新为 44 号')
