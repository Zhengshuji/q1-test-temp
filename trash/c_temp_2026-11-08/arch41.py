import io, os, shutil
src = 'workspace/for_expert/40_fixed_rows_corrected.md'
dst = 'workspace/for_expert/archive/40_fixed_rows_corrected.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('40 号报告已归档')
p = 'workspace/for_expert/README.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
row = ('| **41** | **[41_certificate_and_cover.md](41_certificate_and_cover.md)** | '
       'The left-inverse certificate and the one remaining structural question. Part II: the certificate '
       '$XP=I_\\omega$ with $\\deg X\\le2\\omega-2$ makes the encoding **polynomial-size** ($(2\\omega-1)\\omega q$ unknowns) '
       'and lowers the degree of the bad locus from $2\\omega^2$ to $2\\omega$; the earlier $\\binom{m}{h}\\binom{n}{h}$ '
       'obstruction belonged only to the minor-based encoding. Part III: six items settled (reduced criterion, closedness '
       'and the open-or-empty dichotomy, the $2\\omega$-equation system, the exact fixed-row image and the linear '
       'compatibility space, the stratified target, the polynomial-size encoding) and three not settled (the **cover**, '
       'real points, complexity). Part IV: three questions — can the cover be removed by a chart-free constant-rank '
       'factorisation $\\lambda H-H_A=P_1R$ with $XP_1=I_\\omega$; if not, is the number of charts polynomially bounded on a '
       'stratum; and is the split "all $(\\omega+1)$-minors vanish identically" plus "the $\\omega$-minors have no common root" '
       'preferable |\n')
out = []
for ln in lines:
    if ln.startswith('| **40** |'):
        out.append(ln.replace('](40_fixed_rows_corrected.md)', '](archive/40_fixed_rows_corrected.md)'))
        out.append(row.rstrip('\n'))
        continue
    out.append(ln)
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('README 已更新为 41 号')
