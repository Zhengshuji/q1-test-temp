import io, os, shutil
# 归档答复
src = 'workspace/for_expert/30_conventions_and_open_questions - answer.md'
dst = 'workspace/for_expert/archive/30_conventions_and_open_questions-answer.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('30 号答复已归档')

# README 标注
p = 'workspace/for_expert/README.md'
lines = io.open(p, encoding='utf-8').read().split('\n')
for k, l in enumerate(lines):
    if l.startswith('| **30** |'):
        lines[k] = l.rstrip(' |').rstrip() + (' **Reviewed**: Q1 → primary domain is $W_K=\\mathcal L K$ '
            '(kernel equation does not force $v\\in V$); the equality $\\mathcal LK=\\mathcal L(V\\cap K)$ is left as the '
            'first task (prove or counterexample) before rerunning dependent Lean proofs; Q2 yes, $(\\ast)\\iff(5a)$, '
            '$\\Lambda|_{\\mathcal LK}$ unique; Q3 third interface = finite elementary divisors / determinantal divisor, '
            'plus bounded Bézout certificate; Q4 improve via joint $(\\rho,c)$ profile; Q5 twelve degenerate cases '
            '(incl. $K=0\\Rightarrow(5b)$ automatic, $d_\\infty=h-\\operatorname{rank}\\mathcal L$); '
            'Q6 structural contribution, not new order characterization; Q7 publish structural paper first, '
            'with L1–L7 as Lean milestones |')
        print('已标注 30 号裁决')
        break
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))

# ARCHITECTURE：追加第五轮路线图
q = 'workspace/paper_draft/ARCHITECTURE.md'
s = io.open(q, encoding='utf-8').read()
add = ('\n## 第五轮修订后的路线图（专家 30 号答复 §9）\n\n'
       '1. **先定域**：证或反证 $\\mathcal LK=\\mathcal L(V\\cap K)$；不成立则以 $W_K=\\mathcal LK$ 为准。\n'
       '2. 证内在偏映射定理（$\\Phi_K$、与 $(5b)$ 的精确等价，用永久核定理）。\n'
       '3. 调和两个铅笔表示：B.17 的商铅笔 vs $\\lambda\\iota_K-\\Phi_K$。\n'
       '4. 重核行列式因子结果（维数、极大子式、次数界）。\n'
       '5. 完成不可行理论：F.1 + B.13 + B.22 + B.31 + 有限初等因子判据。\n'
       '6. 复杂度：参数化行列式因子 + 可容许偏铅笔的实现问题。\n\n'
       '**发表条件（专家 §8.3 五条）**：域定死；永久核陈述精确；与 Fernando 两篇逐条比较；系数域与退化情形约定；'
       '把机检部分与纸面部分分开。\n\n'
       '**Q3 新增接口**：$(5b)\\iff d_{\\rm fin}=0\\iff\\Delta_h$ 常数；并有**有界 Bézout 证书**'
       '$\\sum_i u_i(\\lambda)p_i(\\lambda;R)=1$（$u_i$ 次数可多项式界定）。\n\n'
       '**Q4 下界改进**：用联合剖面 $q_{\\min}=\\min_{(\\rho,c)\\in\\mathfrak P_{\\rm spec}}(\\rho+c)$，'
       '并定义 $c_{\\min}(\\rho)$；F.1 再加 $\\rho\\le r_*=\\min_\\lambda r(\\lambda)$。\n')
if '第五轮修订后的路线图' not in s:
    io.open(q, 'w', encoding='utf-8', newline='\n').write(s.rstrip('\n') + '\n' + add)
    print('ARCHITECTURE.md 已追加第五轮路线图')
