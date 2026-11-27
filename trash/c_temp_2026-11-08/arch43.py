import io, os, shutil
src = 'workspace/for_expert/42_central_theorem.md'
dst = 'workspace/for_expert/archive/42_central_theorem.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('42 号报告已归档')
p = 'workspace/for_expert/README.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
row = ('| **43** | **[43_standard_form_and_literature.md](43_standard_form_and_literature.md)** | '
       'The standard formulation, the literature found by shape, and one sharp question. Part I: $\\mathrm{REAL\\text{-}AUG}(q)$ as a '
       'disjunction over $\\omega$, each branch a **bilinear** real system of polynomial size; a table locating the problem between '
       'linear feasibility (P) and BMI feasibility (NP-hard, Toker–Özbay) and QES ($\\exists\\mathbb R$-complete). '
       'Part II: the bad set is a one-parameter family of **affine subspaces** $A(\\lambda)=\\{R:L(\\lambda)R=b(\\lambda)\\}$; the '
       'dimension bound $\\dim\\bigcup_\\lambda A(\\lambda)\\le\\max\\dim A(\\lambda)+1$ decides the cases $\\le N-2$ (feasible) and '
       '$=N$ (infeasible) in polynomial time, leaving exactly the **critical case** $\\max\\dim A(\\lambda)=N-1$. '
       'Part III: literature located (Toker–Özbay; Blum–Shub–Smale; Schaefer–Cardinal–Miltzow compendium; Löfberg; Fernando) and five '
       'questions — is the critical covering property finitely decidable; does the rigid pencil shape help; references on parametric '
       'linear solvability / bilinear equalities / one-dimensional parametric rank problems / observer existence as a decision '
       'problem; which route to attempt; and any literature we missed by searching by shape |\n')
out = []
for ln in lines:
    if ln.startswith('| **42** |'):
        out.append(ln.replace('](42_central_theorem.md)', '](archive/42_central_theorem.md)'))
        out.append(row.rstrip('\n'))
        continue
    out.append(ln)
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('README 已更新为 43 号')
