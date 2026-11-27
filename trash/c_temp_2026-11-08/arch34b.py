import io, os, shutil
src = 'workspace/for_expert/34_open_or_empty_dichotomy - answer.md'
dst = 'workspace/for_expert/archive/34_open_or_empty_dichotomy-answer.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('34 号答复已归档')
p = 'workspace/for_expert/README.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
for k, l in enumerate(lines):
    if l.startswith('| **34** |'):
        lines[k] = l.rstrip(' |').rstrip() + (' **Reviewed**: the dichotomous idea is sound and **strengthened** — the bad locus is '
            '**Zariski closed** (homogenise to $\\mathbb P^1$; the full-column-rank leading coefficient excludes infinity, and the '
            'projection is proper); **key correction**: feasibility $\\iff E\\ne(0)$ for the elimination ideal $E=J\\cap A$, **not** '
            '"$E$ proper" (three cases $E=(0)$ / $0\\ne E\\ne A$ / $E=A$); the dichotomy is **componentwise** and the chart must sit '
            'inside the $(5a)$-admissible locus; **Proposition C** — over the function field $F=\\mathbb C(U)$, '
            '$\\deg\\gcd$ of the maximal minors $>0\\iff$ the whole component is bad, so the family question becomes one univariate '
            'gcd over $F$; do not enumerate minors — use the **maximal determinantal divisor** via Smith/Popov form; complex $\\ne$ '
            'real (need real Zariski density); corrected $q_{\\min}$ formula with real points and irreducible components; '
            'priorities 1–4 |')
        print('已标注 34 号裁决')
        break
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))
