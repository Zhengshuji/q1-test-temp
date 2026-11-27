import io, os, shutil
src = 'workspace/for_expert/36_rp_argument.md'
dst = 'workspace/for_expert/archive/36_rp_argument.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('36 号报告已归档')
p = 'workspace/for_expert/README.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
row = ('| **37** | **[37_three_proofs.md](37_three_proofs.md)** | '
       'Three standalone proofs written in the requested form, plus three questions. '
       '**Thm 1** (reduced criterion): under $\\ker H\\subseteq\\ker H_A$ one has $H_A=ZH$, hence '
       '$P=(\\lambda I-Z)H$, the normal rank is $\\omega$, and $(5b)\\iff$ the $\\omega$-minors have no common root; '
       'the obstruction is "$Z$ has an eigenvector in $\\operatorname{im}H$". '
       '**Thm 2** (closedness): homogenise to $\\mathbb P^1$; there is no common zero at infinity because '
       '$\\operatorname{rank}H=\\omega$; the projection is proper, so the bad locus is closed; the elimination '
       'trichotomy follows, with feasibility $\\iff E\\ne(0)$. '
       '**Thm 3** (corrected Bézout system): $2\\omega$ equations, $N\\omega$ unknowns, inconsistency is the rank '
       'comparison, the all-maximal-minors description is explicitly refuted, and the degree bounds are $2\\omega^2$ '
       'in $R$ and $4\\omega^2$ in $(U,V,Z)$. Questions: are the three correct; is square $Z$ the right form; '
       'which of the three is most likely to hide an error |\n')
out = []
for ln in lines:
    if ln.startswith('| **36** |'):
        out.append(ln.replace('](36_rp_argument.md)', '](archive/36_rp_argument.md)'))
        out.append(row.rstrip('\n'))
        continue
    out.append(ln)
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('README 已更新为 37 号')
