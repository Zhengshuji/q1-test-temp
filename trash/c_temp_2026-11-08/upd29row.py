import io
p = 'workspace/for_expert/README.md'
s = io.open(p, encoding='utf-8').read()
import re
# 替换 29 号那一行（中文描述 → 英文件说明）
lines = s.split('\n')
out = []
for ln in lines:
    if ln.startswith('| **29** |'):
        out.append('| **29** | **[29_status_and_requests.md](29_status_and_requests.md)** | '
                   'Self-contained, **in English**: project status, gaps and requests. '
                   'Part I: the $q1$ problem, notation, three equivalent forms, and the part settled by the literature. '
                   'Part II: results in seven groups (order structure and lower bounds; pencils and the spectral condition; '
                   'necessary condition and terminal region; unified quotient-pencil theorem; intrinsic spectral '
                   'characterisation; incidence variety and coverage criterion; arithmetic and complexity), each with statement, '
                   'proof idea and verification level, including the B.4 right-eigenvector versus dual correction '
                   '(3962/3962 and 117 counterexamples) and the list of withdrawn results. '
                   'Part III: obstacles (no reduction, no polynomial algorithm, constrained regular subpencil / AVOID), '
                   'two approaches (hardness via the rank barrier or the coverage criterion; tractability via the intrinsic '
                   'characterisation), and five questions (placement in the literature, starting point for a reduction, '
                   'whether chart enumeration is the real obstruction, completeness of the unified description, '
                   'and which results are genuinely new |')
    else:
        out.append(ln)
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('README 29 号行已更新')
