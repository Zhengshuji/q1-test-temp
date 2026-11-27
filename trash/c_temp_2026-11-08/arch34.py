import io, os, shutil
src = 'workspace/for_expert/33_q1_next_direction.md'
dst = 'workspace/for_expert/archive/33_q1_next_direction.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('33 号已归档')

p = 'workspace/for_expert/README.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
row = ('| **34** | **[34_open_or_empty_dichotomy.md](34_open_or_empty_dichotomy.md)** | '
       'The $q1$ programme only. Part I: problem, notation. Part II: (1) the criterion in correct **rectangular** form '
       '(gcd of the $\\binom{q}{\\omega}$ minors of $\\lambda H-H_A$), verified on explicit data; (2) a **retraction** — '
       '"$\\omega=\\min(q,k)\\Rightarrow$ infeasible" is false for $k<q$ (8748 counterexamples; only the square case survives); '
       '(3) two repairs (charts by columns, gcd not a single determinant); (4) the **dichotomy**: the bad set is closed, hence '
       'each chart is either entirely infeasible or has a Zariski-open dense feasible locus, so feasibility is an '
       'ideal-theoretic question and a single witness certifies it; (5) our family is a proper subfamily of affine pencil '
       'zero exclusion and of left-prime completion; $q_{\\min}$ = least order where an elimination ideal is proper. '
       'Part III: three questions (is the bad set really closed; is "properness of an elimination ideal of a parametric pencil" '
       'of known complexity; should the attack target charts, strata, or the whole decision problem) |\n')
out = []
for ln in lines:
    if ln.startswith('| **33** |'):
        out.append(ln.replace('](33_q1_next_direction.md)', '](archive/33_q1_next_direction.md)'))
        out.append(row.rstrip('\n'))
        continue
    out.append(ln)
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('README 已更新为 34 号')
