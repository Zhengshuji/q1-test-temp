import io, os, shutil
src = 'workspace/for_expert/47_formulations_and_plan.md'
dst = 'workspace/for_expert/archive/47_formulations_and_plan.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('47 号报告已归档')
p = 'workspace/for_expert/README.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
row = ('| **48** | **[48_block_criterion_and_status.md](48_block_criterion_and_status.md)** | '
       'Four proved results and a closing summary. **Theorem A**, the componentwise dichotomy (independently of the special '
       'identity). **The block criterion**: with $Z=\\binom{A}{B}$ on $\\operatorname{im}H$ and $W\'$ a complement, badness is '
       'equivalent to the existence of $0\\ne y\\in\\ker B$ with $Ay$ parallel to $y$; consequences: the square case $q=\\omega$ is '
       'never feasible (a second proof), $q\\ge2\\omega$ with $\\ker B=0$ suffices for feasibility, and $\\omega=1$ reduces to '
       '$g\\parallel u$. **The $q=\\omega+1$ case**: badness is the existence of a one-dimensional eigenspace inside the hyperplane '
       '$\\ker B$; for $\\omega=2,q=3$ this is $\\det[w,Aw]\\ne0$. **A complete obstruction instance** ($q_{\\min}=+\\infty$) with a '
       'reusable obstruction: a $C$- and $CA$-invisible eigenvector blocks every invertible augmentation. Part III withdraws the '
       'earlier $q_{\\min}=2$ claim and states its cause. Part IV lists the open items in the order we will attack them |\n')
out = []
for ln in lines:
    if ln.startswith('| **47** |'):
        out.append(ln.replace('](47_formulations_and_plan.md)', '](archive/47_formulations_and_plan.md)'))
        out.append(row.rstrip('\n'))
        continue
    out.append(ln)
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('README 已更新为 48 号')
