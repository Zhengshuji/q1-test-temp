import io, os, shutil
# 归档 29 号答复
src = 'workspace/for_expert/29_status_and_requests - answer.md'
dst = 'workspace/for_expert/archive/29_status_and_requests-answer.md'
if os.path.exists(src):
    shutil.move(src, dst); print('29 号答复已归档')
# README 标注
p = 'workspace/for_expert/README.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
for k, l in enumerate(lines):
    if l.startswith('| **29** |'):
        lines[k] = l.rstrip(' |').rstrip() + (' **Reviewed**: B.23–B.24 is the key advance; B.17 and B.23–B.24 are complementary '
            '(4-layer unified theorem proposed); Approach B preferred but chart elimination ≠ polynomial algorithm; '
            'B.13c base-locus hypothesis intrinsic, replace by coverage relative to the admissible locus; '
            'fixed-candidate test is polynomial (rectangular pencil $\\lambda\\iota-\\Phi$, gcd of maximal minors), '
            'minimal-polynomial proposal withdrawn; audit items: B.8 field $\\mathbb Q\\to\\mathbb C$, B.22 vs B.24, '
            'B.17 permanent kernel (common kernel vs polynomial null module), B.32 terminal order $n_0$, G.1 encoding |')
        print('已标注 29 号裁决')
        break
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))
