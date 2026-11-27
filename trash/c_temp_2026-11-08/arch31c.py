import io, os, shutil
# 归档答复
src = 'workspace/for_expert/31_progress_and_open_issues - answer.md'
dst = 'workspace/for_expert/archive/31_progress_and_open_issues-answer.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('31 号答复已归档')

# README 标注
p = 'workspace/for_expert/README.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
for k, l in enumerate(lines):
    if l.startswith('| **31** |'):
        lines[k] = l.rstrip(' |').rstrip() + (' **Reviewed**: accounting identity must include **left** minimal indices '
            '($h=\\sum\\varepsilon+\\sum\\eta+d_{\\rm fin}+d_\\infty$); reversal $Q_1+\\mu Q_0$ is the chart at infinity '
            '(homogenisation is the framework, not a rival); L1 via a reusable **factor-and-extend lemma**; '
            'comparison of $\\overline N_{\\mathcal Z}$ and $P_K$ must be a **constant intertwining diagram** '
            '$b\\overline N=P_Ka$, not an assumed identification; fixed-candidate incidence on $\\mathbb P(W_K)$ with '
            'fibre dimension $k-\\omega$; **structural-first** order of work and a minimal publishable package '
            '(Theorem A/B/C); a **direct proof** of the criterion via $\\dim\\ker Q=\\dim D+\\dim\\ker P_K$ that avoids '
            'the Kronecker ledger; profile inequality direction corrected; Bézout encoding needs a degree bound and a '
            'size estimate $\\binom{m}{h}\\binom{n}{h}$ |')
        print('已标注 31 号裁决')
        break
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))
