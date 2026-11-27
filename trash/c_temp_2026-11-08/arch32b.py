import io, os, shutil
src = 'workspace/for_expert/32_constructibility_and_strata - answer.md'
dst = 'workspace/for_expert/archive/32_constructibility_and_strata-answer.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('32 号答复已归档')

p = 'workspace/for_expert/README.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
for k, l in enumerate(lines):
    if l.startswith('| **32** |'):
        lines[k] = l.rstrip(' |').rstrip() + (' **Reviewed**: constructibility argument sound **once** the degree bound is justified; '
            'explicit bound $D=k-1$ **provided with proof**; strata must be restricted to **(5a)-admissible** locus '
            '($\\operatorname{nrank}Q=\\operatorname{rank}B$ holds only under $(5a)$); keep **real and complex** augmentation '
            'separate (NP-hardness stays a valid target; $\\exists\\mathbb C$-hardness for the complex variant); '
            'size criterion **corrected** to $\\min(h,m-h)=O(1)$ and $\\min(h,n-h)=O(1)$; do **not** restrict to constant-$k$ strata; '
            'Theorem package 1–3 and a concrete request (verify the Bézout lemma, then the constructibility theorem on admissible strata) |')
        print('已标注 32 号裁决')
        break
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))
