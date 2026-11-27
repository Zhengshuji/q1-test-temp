import io, os, shutil
src = 'workspace/for_expert/34_open_or_empty_dichotomy.md'
dst = 'workspace/for_expert/archive/34_open_or_empty_dichotomy.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('34 号报告已归档')

p = 'workspace/for_expert/README.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
row = ('| **35** | **[35_reduction_to_aze.md](35_reduction_to_aze.md)** | '
       '$q1$ only. Part I: setting. Part II: (1) the quantified set is an **affine linear section** of pencil pairs; '
       '(2) the **realizability lemma** — if $K\\cap AK=0$ then every pair $(H,H_A)$ is realized, so the family is not thin; '
       '(3) that condition is compatible with $K=\\ker[C;CA]$ exactly when $n-p\\ge 2k$, with an **explicit verified construction** '
       'at $n=6,p=2,k=2$ ($\\operatorname{rank}[C;CA]=4$, $\\dim K=2$, $K\\cap AK=0$, 20/20 target pairs solvable); '
       '(4) hence in that region **AZE-hard $\\Rightarrow$ DEC-hard**, and the complement is a thin section; '
       '(5) two recorded corrections (row-vs-column construction; $k\\le n/2$ replaced by $n-p\\ge 2k$, with the small instance '
       '$n=4,p=1,k=2$ now outside the region). Part III: three questions — is fixing the first $r$ rows legitimate; does the '
       'reduction need to control all strata and charts; and **if the results are sound, references on the complexity of AZE** '
       '(affine pencil zero exclusion / generic rank drop), or confirmation that it is open |\n')
out = []
for ln in lines:
    if ln.startswith('| **34** |'):
        out.append(ln.replace('](34_open_or_empty_dichotomy.md)', '](archive/34_open_or_empty_dichotomy.md)'))
        out.append(row.rstrip('\n'))
        continue
    out.append(ln)
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('README 已更新为 35 号')
