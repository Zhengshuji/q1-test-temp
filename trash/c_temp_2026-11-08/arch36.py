import io, os, shutil
src = 'workspace/for_expert/35_reduction_to_aze.md'
dst = 'workspace/for_expert/archive/35_reduction_to_aze.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('35 号报告已归档')
p = 'workspace/for_expert/README.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
row = ('| **36** | **[36_rp_argument.md](36_rp_argument.md)** | '
       'Part II: **verification audit** — seven statements machine-checked (including the new identity '
       '$(5a)\\iff\\ker H\\subseteq\\ker H_A$), nine paper-only items listed for review. '
       'Part III: the **RP argument** with the degree bound that was missing — the bounded-degree Bézout lemma turns '
       '"$\\gcd$ is a unit" into a linear system $M(R)u=b$ with $M$ linear in $R$, so $\\mathcal B=$ "all '
       '$(2\\omega-1)$-minors of $[M|b]$ vanish", degree $\\le2\\omega-1$ in $R$ and $\\le2\\omega(2\\omega-1)$ in the rank '
       'parameterisation; with sampling inside the chart this gives a one-sided test and hence '
       '$\\mathrm{DEC}\\in\\mathrm{RP}$ (complex version), so $q1$ is false unless $\\mathrm{NP}\\subseteq\\mathrm{RP}$. '
       'Part IV: five questions — is the set identity exact; is the degree bound and the use of Schwartz–Zippel correct; '
       'what is the weakest true formulation; how should the answer to $q1$ then be phrased; which paper-only item is riskiest |\n')
out = []
for ln in lines:
    if ln.startswith('| **35** |'):
        out.append(ln.replace('](35_reduction_to_aze.md)', '](archive/35_reduction_to_aze.md)'))
        out.append(row.rstrip('\n'))
        continue
    out.append(ln)
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('README 已更新为 36 号')
