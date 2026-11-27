import io, os, shutil
src = 'workspace/for_expert/46_experiments_review.md'
dst = 'workspace/for_expert/archive/46_experiments_review.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('46 号报告已归档')
p = 'workspace/for_expert/README.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
row = ('| **47** | **[47_formulations_and_plan.md](47_formulations_and_plan.md)** | '
       'Three formulations and four results, plus a request for a plan. Part I: $\\mathrm{DEC}(q)$, $\\mathrm{OPT}$ (compute $q_{\\min}$) and '
       '$\\mathrm{FIND}$ (output the design) are separated; $\\mathrm{FIND}\\ge\\mathrm{OPT}\\equiv\\mathrm{DEC}$ by binary search, and '
       '$\\mathrm{OPT}\\Rightarrow\\mathrm{FIND}$ needs a constructive decision procedure; two burdens specific to $\\mathrm{FIND}$ '
       '(output field and bit length; a real witness need not be rational) are stated. Part II: the Grassmannian criterion implemented '
       '(exactly two admissible $S$ for the test instance); an all-bad stratum proved by a unit-scaling argument; the correction that a '
       'bad stratum does **not** make the instance infeasible (the rank-one stratum is feasible, $q_{\\min}=2$); and a first provable lower '
       'bound $q_{\\min}\\ge4$, obtained from the identity $H_A\\equiv-HZ_1$ together with the singularity of $I+Z_1$. Part III: four '
       'questions — is the three-way formulation right and is the output-field gap worth tracking; is the rigid pattern "empty, or bad via '
       'an identity $H_A\\equiv-HZ$" plausible in general (this decides algorithm versus hardness); which of the three components to attack '
       'first; and whether to change strategy towards a conditional result or a small settled case |\n')
out = []
for ln in lines:
    if ln.startswith('| **46** |'):
        out.append(ln.replace('](46_experiments_review.md)', '](archive/46_experiments_review.md)'))
        out.append(row.rstrip('\n'))
        continue
    out.append(ln)
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('README 已更新为 47 号')
