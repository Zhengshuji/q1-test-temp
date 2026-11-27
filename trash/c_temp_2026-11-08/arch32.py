import io, os, shutil
src = 'workspace/for_expert/31_progress_and_open_issues.md'
dst = 'workspace/for_expert/archive/31_progress_and_open_issues.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('31 号报告已归档')

p = 'workspace/for_expert/README.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
row = ('| **32** | **[32_constructibility_and_strata.md](32_constructibility_and_strata.md)** | '
       'Self-contained, in English. Part I: problem and notation. Part II: four results — '
       '(1) the spectral obstruction is a subset of $\\mathbb P(W_K)$ cut by quadratics, **no $\\mathbb P^1$ needed**, '
       'with $\\dim\\pi^{-1}(\\mathcal E_K)=\\dim\\mathcal E_K+(k-\\omega)$; (2) size audit of the Bézout encoding '
       '($\\binom{m}{h}\\binom{n}{h}$ polynomial exactly when $\\min(h,n-h,m-h)$ is bounded, exponential in the middle); '
       '(3) stratification by the normal rank ($\\le n+1$ constructible strata, fixed-size criterion per stratum, '
       'recovers the $\\exists\\mathbb R$ bound modularly); (4) the **constructibility claim** — on a stratum, '
       '"$\\Delta_k$ is a nonzero constant" is solvability of a Bézout linear system, hence a rank condition, hence '
       'constructible, with the four caveats. Part III: five questions (is the argument correct; complex or real domain; '
       'which hardness target; restrict to constant-$k$ strata; what to prioritise) |\n')
out = []
for ln in lines:
    if ln.startswith('| **31** |'):
        out.append(ln.replace('](31_progress_and_open_issues.md)', '](archive/31_progress_and_open_issues.md)'))
        out.append(row.rstrip('\n'))
        continue
    out.append(ln)
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('README 已更新为 32 号')
