import io, os, shutil
src = 'workspace/for_expert/45_rank_only_refuted_and_mismatch.md'
dst = 'workspace/for_expert/archive/45_rank_only_refuted_and_mismatch.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('45 号报告已归档')
p = 'workspace/for_expert/README.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
row = ('| **46** | **[46_experiments_review.md](46_experiments_review.md)** | '
       'The experimental programme in full: method, results, and the three methodological failures. '
       '**Successes**: at $k=2,\\omega=1$ (32 instances: 16 empty, **12 all-bad**, 2 all-good, 2 mixed) and at '
       '$k=3,\\omega=2$ in the **free regime** ($n=9,p=3$: 200 constructions, **125 good / 75 bad**). '
       '**Failures with diagnoses**: random sampling misses a codimension-one stratum; $n=6,p=2$ lies in the constrained region '
       '($\\dim(AK\\cap K)\\ge2k-(n-p)$ forces $n-p\\ge2k$); for $L_0=e_2^{\\mathsf T}$ the rank-two stratum is **empty** '
       '(structural argument); and the constrained-region script crashed twice inside a symbolic routine. '
       'The three lessons: do not sample a positive-codimension set, check the dimension condition, check top-block compatibility. '
       'Also restates the consolidated structural position and the decided regions. Four questions: are the successes sound as '
       'one-sided evidence; is there a general criterion for which $L_0$ empties the stratum; is the proposed protocol for the '
       'constrained region complete; and which of the three next moves to take |\n')
out = []
for ln in lines:
    if ln.startswith('| **45** |'):
        out.append(ln.replace('](45_rank_only_refuted_and_mismatch.md)', '](archive/45_rank_only_refuted_and_mismatch.md)'))
        out.append(row.rstrip('\n'))
        continue
    out.append(ln)
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('README 已更新为 46 号')
