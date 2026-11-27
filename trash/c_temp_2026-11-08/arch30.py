import io, os, shutil
if os.path.exists('workspace/for_expert/29_status_and_requests.md'):
    shutil.move('workspace/for_expert/29_status_and_requests.md',
                'workspace/for_expert/archive/29_status_and_requests.md')
    print('29 号已归档')

p = 'workspace/for_expert/README.md'
s = io.open(p, encoding='utf-8').read()
s = s.replace('| **29** | **[29_status_and_requests.md](29_status_and_requests.md)**',
              '| **29** | **[29_status_and_requests.md](archive/29_status_and_requests.md)**')
row = ('| **30** | **[30_conventions_and_open_questions.md](30_conventions_and_open_questions.md)** | '
       'Self-contained, in English. Part I: problem, column-convention notation, status (30 propositions, '
       '22 with Lean kernels, four review rounds). Part II: the **convention problem** for the partial map '
       '— two readings of $\\Phi(x\\mathcal L)=x\\Lambda$ versus $\\Phi(w)=\\Lambda w$; the identity '
       '$\\Lambda\\mathcal Lv=\\mathcal LAv$ for $v\\in V\\cap\\ker[C;CA]$; where $(5a)$ enters; '
       'and the question whether the domain is $W=\\mathcal LV$ or $W_0=\\mathcal L(V\\cap\\ker[C;CA])$. '
       'Part III: seven outstanding questions (third necessary-and-computable interface for AVOID; improving the '
       'lower bound; degenerate cases to treat; novelty assessment of the four-way statement; '
       'publishing with an open problem). Part IV: what we will do with the answers |\n')
lines = s.split('\n')
out = []
for ln in lines:
    out.append(ln)
    if ln.startswith('| **29** |'):
        out.append(row.rstrip('\n'))
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('README 已更新为 30 号')
