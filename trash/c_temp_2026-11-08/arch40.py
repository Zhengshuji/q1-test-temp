import io, os, shutil
src = 'workspace/for_expert/39_fixed_rows_and_raze.md'
dst = 'workspace/for_expert/archive/39_fixed_rows_and_raze.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('39 号报告已归档')
p = 'workspace/for_expert/README.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
row = ('| **40** | **[40_fixed_rows_corrected.md](40_fixed_rows_corrected.md)** | '
       'Corrects the refuted lemma and records a self-audit. **Prop 1**: $\\Theta$ surjective $\\iff$ $T(v,w)=v+Aw$ injective '
       '$\\iff$ $\\ker(A|_K)=0$ **and** $K\\cap AK=0$ (the counterexample $A=0,K\\ne0$ is recorded). '
       '**Prop 2**: for arbitrary $A,K$, $\\operatorname{im}\\Theta=\\{(B_1,B_2):B_1v+B_2w=0$ whenever $v+Aw=0\\}$, with '
       '$\\dim\\ker T=\\dim(K\\cap A^{-1}K)$ and $\\dim\\operatorname{im}\\Theta=m(2k-\\dim(K\\cap A^{-1}K))$. '
       'Part II: self-audit of every statement, classified into counting errors, missing hypotheses and '
       'square/rectangular confusion, with a residual-risk column and two points that must be stated explicitly. '
       'Part III: three questions on the **input model** (rational data in binary, $q$ in unary, $R$ over $\\mathbb Q$, '
       '$\\forall\\lambda\\in\\mathbb C$), on the smallest meaningful stratum-level statements, and on whether the '
       'compatibility relations can be made part of the input so that the fixed-row discussion disappears |\n')
out = []
for ln in lines:
    if ln.startswith('| **39** |'):
        out.append(ln.replace('](39_fixed_rows_and_raze.md)', '](archive/39_fixed_rows_and_raze.md)'))
        out.append(row.rstrip('\n'))
        continue
    out.append(ln)
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('README 已更新为 40 号')
