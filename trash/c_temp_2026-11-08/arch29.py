import io, os, shutil
# 归档 28 号报告（答复已归档），29 号放顶层
if os.path.exists('workspace/for_expert/28_open_items_and_requests.md'):
    shutil.move('workspace/for_expert/28_open_items_and_requests.md',
                'workspace/for_expert/archive/28_open_items_and_requests.md')
    print('28 号报告已归档')

p = 'workspace/for_expert/README.md'
s = io.open(p, encoding='utf-8').read()
s = s.replace('| **28** | **[28_open_items_and_requests.md](28_open_items_and_requests.md)**',
              '| **28** | **[28_open_items_and_requests.md](archive/28_open_items_and_requests.md)**')
row = ('| **29** | **[29_status_and_requests.md](29_status_and_requests.md)** | 自包含：**项目现状 + 缺口 + 请求**。'
       'Part I 原始问题（$q1$）、记号、三个等价形式、文献已解决的部分；'
       'Part II 已做的工作（按角色分七组：阶序结构与下界 / 铅笔与谱条件 / 必要条件与终端区 / 统一商铅笔定理 / '
       '内蕴谱刻画 / 入射簇与覆盖判据 / 算术与复杂度），每条给陈述 + 证明思路 + 等级（纸面 / Lean 字面 / Lean 内核 / 复核）；'
       '含 B.4 的对偶 vs 右特征向量更正（3962/3962 与 117 反例）与已撤回路线清单；'
       'Part III 卡点（无归约、无多项式算法、瓶颈 = 带约束的 regular subpencil / AVOID）、'
       '两条互斥思路（A 硬度用秩屏障或覆盖判据做否定接口；B 易解用内蕴刻画消掉图卡枚举）、'
       '五问（文献定位 / 归约起点 / 图卡是否真障碍 / 统一描述是否完整 / 哪些是真正的新结果）|\n')
lines = s.split('\n')
out = []
for ln in lines:
    out.append(ln)
    if ln.startswith('| **28** |'):
        out.append(row.rstrip('\n'))
io.open(p, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print('README 已更新为 29 号')
