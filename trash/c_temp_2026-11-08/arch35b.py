import io, os, shutil
src = 'workspace/for_expert/35_reduction_to_aze - answer.md'
dst = 'workspace/for_expert/archive/35_reduction_to_aze-answer.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('35 号答复已归档')
p = 'workspace/for_expert/README.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
for k, l in enumerate(lines):
    if l.startswith('| **35** |'):
        lines[k] = l.rstrip(' |').rstrip() + (' **Reviewed**: realizability lemma **correct** (cleaner form: $\\Psi$ surjective $\\\\iff$ '
            '$(v,w)\\\\mapsto v+Aw$ injective $\\\\iff K\\\\cap AK=0$); $n-p\\\\ge 2k$ **correct**; but the fixed-block issue needs an explicit '
            'reduction (both $H$ and $H_A$ top blocks are prescribed) and — decisive — the **rank-stratum gap**: AZE needs '
            '$\\\\operatorname{rank}H=k$ while the observer problem admits $\\\\omega<k$, so a rank-deficient candidate can make DEC a '
            'yes-instance even when AZE is a no-instance; hardness transfer **not established**. New identity: $(5a)\\\\iff\\\\ker H\\\\subseteq\\\\ker H_A$. '
            'New theorem: AZE $\\\\iff$ the generic gcd over $\\\\mathbb C(t)[\\\\lambda]$ is a unit, hence AZE is a **generic** property '
            '(square case $q=k$ always NO; nontrivial only $q>k$). No hardness result located; AZE may well be tractable '
            '(one-sided randomised test). Five Smith-form references provided. Four-step recommendation |')
        print('已标注 35 号裁决')
        break
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))
