import io, os, shutil
src = 'workspace/for_expert/30_conventions_and_open_questions.md'
dst = 'workspace/for_expert/archive/30_conventions_and_open_questions.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('30 号已归档')

p = 'workspace/for_expert/README.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
row = ('| **31** | **[31_progress_and_open_issues.md](31_progress_and_open_issues.md)** | '
       'Self-contained, in English. Part I: problem, column-convention notation, status (30 propositions, '
       '22 with Lean kernels, five review rounds). Part II: (i) domain settled at $W_K=\\mathcal LK$ with '
       'well-definedness, intrinsicality, criterion and $\\dim W_K$; (ii) the equality '
       '$\\mathcal LK=\\mathcal L(V\\cap K)$ is **refuted** (explicit admissible instance with '
       '$\\dim K=2$, $\\dim(V\\cap K)=1$, plus a 382/382 sweep); (iii) milestones L2/L3/L6 machine-checked; '
       '(iv) third AVOID interface (determinantal divisor, exact) and its Bézout form; (v) the lower bound as a '
       'joint profile; (vi) twelve degenerate cases. Part III: five unresolved items with questions — the Kronecker '
       'accounting identity (script unusable, Smith implementation calibrated), L1 not formalised, the relation between '
       '$\\overline N_{\\mathcal Z}$ and $P_K$, whether the incidence construction should move to $\\mathbb P(W_K)$, '
       'and what to prioritise |')
out = []
for ln in lines:
    if ln.startswith('| **30** |'):
        out.append(ln.replace('](30_conventions_and_open_questions.md)',
                              '](archive/30_conventions_and_open_questions.md)'))
        out.append(row.rstrip('\n'))
        continue
    out.append(ln)
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('README 已更新为 31 号')
