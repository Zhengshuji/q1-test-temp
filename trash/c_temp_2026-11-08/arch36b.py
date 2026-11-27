import io, os, shutil
src = 'workspace/for_expert/36_rp_argument - answer.md'
dst = 'workspace/for_expert/archive/36_rp_argument-answer.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('36 号答复已归档')
p = 'workspace/for_expert/README.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
for k, l in enumerate(lines):
    if l.startswith('| **36** |'):
        lines[k] = l.rstrip(' |').rstrip() + (' **Reviewed**: $\\\\mathrm{DEC}\\\\in\\\\mathrm{RP}$ is **not proved**. Concrete corrections: the Bézout system has '
            '$2\\\\omega$ equations (not $2\\\\omega-1$); the "all maximal minors of $[M|b]$ vanish" characterisation is **false** '
            '(use the rank-stratified description); the degree bound is $2\\\\omega^2$ in $R$ and $4\\\\omega^2$ in $(U,V,Z)$; the rank '
            'factorisation needs **three** factors, $H=UV^{\\\\mathsf T}$ and $H_A=ZV^{\\\\mathsf T}$; the sampler does **not** respect the '
            'fixed first $r$ rows, so sampling is justified only for $r=0$; the correct conditional statement is a **per-chart** '
            'one-sided test, and if RP were established then NP-hardness would give $\\\\mathrm{NP}=\\\\mathrm{RP}$. Six-item verification '
            'priority list, with **L7 first** |')
        print('已标注 36 号裁决')
        break
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))
