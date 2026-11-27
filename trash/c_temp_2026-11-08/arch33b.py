import io, os, shutil
src = 'workspace/for_expert/33_q1_next_direction - answer.md'
dst = 'workspace/for_expert/archive/33_q1_next_direction-answer.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('33 号答复已归档')

p = 'workspace/for_expert/README.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
for k, l in enumerate(lines):
    if l.startswith('| **33** |'):
        lines[k] = l.rstrip(' |').rstrip() + (' **Reviewed**: route **(c) equivalence/barrier first**, then targeted (a), defer (b); '
            '**corrections**: $(5b)$ must read $\\lambda\\mathcal L-\\mathcal LA$ (report had an extra $\\lambda$), and '
            '$R\\in\\mathbb R^{1\\times4}$ for the small case; **new structural facts**: $\\omega=q>0\\Rightarrow(5b)$ fails '
            '(square endomorphism has an eigenvector), $\\omega=0\\Rightarrow(5b)$ holds, $\\omega=1$ reduces to one determinant; '
            '$\\binom{q}{\\omega}$ is a **chartwise** count, the family encoding needs rank strata plus charts; '
            'Löfberg does **not** transfer directly (different spectral predicate); four-stage plan '
            '(close the formulation, small-case exact geometry, equivalence search, complexity) |')
        print('已标注 33 号裁决')
        break
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))
