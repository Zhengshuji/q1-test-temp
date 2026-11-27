import io, os, shutil
src = 'workspace/for_expert/32_constructibility_and_strata.md'
dst = 'workspace/for_expert/archive/32_constructibility_and_strata.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('32 号报告已归档')

p = 'workspace/for_expert/README.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
row = ('| **33** | **[33_q1_next_direction.md](33_q1_next_direction.md)** | '
       'Written for one purpose: to advance $q1$, not to produce a paper; it says so explicitly. '
       'Part I: $\\mathrm{DEC}(q)$ as the formal object; what the literature settles. '
       'Part II: the $q1$-relevant facts — (i) the obstruction is a quadratic projective set in '
       '$\\mathbb P(W_K)$ with fibre dimension $k-\\omega$ and no $\\mathbb P^1$; (ii) fixed candidates are decided by the gcd of '
       '$\\binom{q}{\\omega}$ minors (a single binomial); (iii) feasibility is a **constructible** union of at most $n+1$ strata; '
       '(iv) the three remaining gaps: no reduction, no algorithm, charts versus strata; (v) an explicit statement of what the '
       'structure does and does not give. Part III: four questions — which route to pursue (hardness / algorithm / barrier), '
       'whether a reduction from bounded-order static output feedback is known, the complete description of the smallest family, '
       'and which single computation would most cheaply falsify a bet on the answer |\n')
out = []
for ln in lines:
    if ln.startswith('| **32** |'):
        out.append(ln.replace('](32_constructibility_and_strata.md)', '](archive/32_constructibility_and_strata.md)'))
        out.append(row.rstrip('\n'))
        continue
    out.append(ln)
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('README 已更新为 33 号')
