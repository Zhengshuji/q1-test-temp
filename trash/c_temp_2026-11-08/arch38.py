import io, os, shutil
src = 'workspace/for_expert/37_three_proofs.md'
dst = 'workspace/for_expert/archive/37_three_proofs.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('37 号报告已归档')
p = 'workspace/for_expert/README.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
row = ('| **38** | **[38_reduced_bezout.md](38_reduced_bezout.md)** | '
       'One deliverable only: the **reduced-pencil Bézout theorem**, explicit in all six respects requested. '
       'Rectangular factorisation $H=UV^{\\mathsf T}$, $H_A=GV^{\\mathsf T}$ (so $P=(\\lambda U-G)V^{\\mathsf T}$); '
       'reduced pencil $P_{\\mathrm{red}}=\\lambda U-G\\in\\mathbb C[\\lambda]^{q\\times\\omega}$ with exactly '
       '$N=\\binom q\\omega$ maximal minors; four equivalent conditions (pointwise full rank / unit gcd / bounded-degree '
       'Bézout multipliers / solvability of the displayed $2\\omega\\times N\\omega$ coefficient system); the exact '
       'rank-comparison identity for the bad locus and its rank-stratified constructible form, with the '
       'all-maximal-minors description explicitly excluded; degree bounds $2\\omega^2$ in $R$ and $4\\omega^2$ in '
       '$(U,V,G)$ under the affine-entry hypothesis. Also records the three clarifications requested: the square '
       'extension $Z$ is not unique and $\\operatorname{im}H$ need not be $Z$-invariant (invariant-line, not '
       'endomorphism, obstruction); algebraic dependence and localisation hypotheses for the closedness corollary; '
       'and the minor count $\\binom q\\omega\\binom k\\omega$ for the **unreduced** pencil. One question |\n')
out = []
for ln in lines:
    if ln.startswith('| **37** |'):
        out.append(ln.replace('](37_three_proofs.md)', '](archive/37_three_proofs.md)'))
        out.append(row.rstrip('\n'))
        continue
    out.append(ln)
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('README 已更新为 38 号')
