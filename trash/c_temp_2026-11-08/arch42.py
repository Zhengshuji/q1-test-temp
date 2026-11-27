import io, os, shutil
src = 'workspace/for_expert/41_certificate_and_cover.md'
dst = 'workspace/for_expert/archive/41_certificate_and_cover.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('41 号报告已归档')
p = 'workspace/for_expert/README.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
row = ('| **42** | **[42_central_theorem.md](42_central_theorem.md)** | '
       'The theorem proposed in the last audit, stated and proved. With $H=UV$, $H_A=GV$, $JU=I_\\omega$, $VZ=I_\\omega$ '
       'and $PYP=P$ with $\\deg Y\\le2\\omega-2$, all over $\\mathbb R$: for $\\omega\\ge1$, a real $R$ with $(5a)$, $(5b)$ and '
       '$\\operatorname{rank}H=\\omega$ exists **iff** the system has a real solution. Forward: factorise $H_A=G_0H$ and use the '
       'constructive generalized inverse. Reverse: the four steps give the rank, $(5a)$, the normal rank and $(5b)$. '
       'What it removes: chart selection, minor enumeration, and the real-point-density question. What remains: the '
       '**decision complexity** of a real system of degree two and polynomial size. Four questions, including the '
       'real-gcd step, which is the kind of step that has failed before |\n')
out = []
for ln in lines:
    if ln.startswith('| **41** |'):
        out.append(ln.replace('](41_certificate_and_cover.md)', '](archive/41_certificate_and_cover.md)'))
        out.append(row.rstrip('\n'))
        continue
    out.append(ln)
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('README 已更新为 42 号')
