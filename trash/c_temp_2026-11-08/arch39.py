import io, os, shutil
src = 'workspace/for_expert/38_reduced_bezout.md'
dst = 'workspace/for_expert/archive/38_reduced_bezout.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('38 号报告已归档')
p = 'workspace/for_expert/README.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
row = ('| **39** | **[39_fixed_rows_and_raze.md](39_fixed_rows_and_raze.md)** | '
       'Two items for verification. **Lemma 1** (fixed rows): $\\operatorname{im}\\Psi_{L_0}$ is exactly the set of pairs '
       'whose top $r$ blocks equal $L_0N_K$ and $L_0AN_K$, **iff** $K\\cap AK=0$; the proof splits the equations by row '
       'blocks and then invokes the unrestricted case, and the converse produces the linear relation from a nonzero '
       'element of $K\\cap AK$. **Theorem 2**: $\\mathrm{DEC}(q)\\iff\\mathrm{RAZE}$, with $\\omega=0$ included, together '
       'with the dependency list and the two directions spelled out. Three questions: is the converse of Lemma 1 exact '
       '(one relation per element, image cut out linearly); is the $(\\Leftarrow)$ direction of Theorem 2 legitimate at '
       '$\\omega=0$; and what is the minimum defensible statement for the per-layer complexity item |\n')
out = []
for ln in lines:
    if ln.startswith('| **38** |'):
        out.append(ln.replace('](38_reduced_bezout.md)', '](archive/38_reduced_bezout.md)'))
        out.append(row.rstrip('\n'))
        continue
    out.append(ln)
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('README 已更新为 39 号')
