"""audit_proof_map.py —— `proof/` 与 `docs/02` 的**命题对照**闸门

用户的规则：`docs/` 只收**准确无误、经过完整验证**的引理；`proof/` 存各类命题的证明与复核。
2026-11-06 的归并把 `docs/02` 合成 **30 条主条目**；本脚本保证 `proof/` 与之一致：

**阻塞项**（退出码 1）：
1. `proof/` 下每个目录必须**恰好出现一次**在 `proof/README.md` 的索引表里；
2. 每个目录的 `README.md` 必须含一行 `对应 docs 条目`；
3. 索引里出现的目录必须真实存在。

**报告项**（只打印，不阻塞）：
4. `docs/02` 的主条目里，哪些**没有**对应的 `proof/` 目录（其证明目前只有 docs 内联版）。

用法：python tools/hygiene/audit_proof_map.py
"""

import io
import os
import re
import sys

INDEX = os.path.join('proof', 'README.md')
DOCS = os.path.join('docs', '02_theorems_proven.md')

LINK_RE = re.compile(r'\[([A-Za-z0-9_.\-]+)/\]\(')
MAIN_RE = re.compile(r'^###\s+([A-K]\.\d+[a-z]?)\s+·')


def main():
    issues = []
    if not os.path.exists(INDEX):
        print(f'[proof_map] 缺 {INDEX}')
        return 1
    idx = io.open(INDEX, encoding='utf-8').read()
    listed = LINK_RE.findall(idx)
    dirs = sorted(d for d in os.listdir('proof')
                  if os.path.isdir(os.path.join('proof', d)))

    # 1) 每个目录恰好一次
    for d in dirs:
        n = listed.count(d)
        if n == 0:
            issues.append(f'[proof_map] 目录未登记进 proof/README.md：{d}')
        elif n > 1:
            issues.append(f'[proof_map] 目录在索引里出现 {n} 次：{d}')
    # 3) 索引里的目录必须存在
    for d in set(listed):
        if not os.path.isdir(os.path.join('proof', d)):
            issues.append(f'[proof_map] 索引指向不存在的目录：{d}')
    # 2) 每个目录的 README 要有对照行
    for d in dirs:
        rd = os.path.join('proof', d, 'README.md')
        if not os.path.exists(rd):
            issues.append(f'[proof_map] 缺 README.md：{d}')
            continue
        s = io.open(rd, encoding='utf-8', errors='ignore').read()
        if '对应 docs 条目' not in s:
            issues.append(f'[proof_map] README 缺"对应 docs 条目"一行：{d}')

    # 4) 报告：docs 主条目缺 proof 目录
    mains = []
    if os.path.exists(DOCS):
        for ln in io.open(DOCS, encoding='utf-8'):
            m = MAIN_RE.match(ln)
            if m:
                mains.append(m.group(1))
    covered = set()
    for d in listed:
        rd = os.path.join('proof', d, 'README.md')
        if not os.path.exists(rd):
            continue
        s = io.open(rd, encoding='utf-8', errors='ignore').read()
        m = re.search(r'对应 docs 条目\*\*：([A-K]\.\d+[a-z]?)', s)
        if m:
            covered.add(m.group(1))
    missing = [m for m in mains if m not in covered]

    for x in issues:
        print(x)
    print(f'[proof_map] proof 目录 {len(dirs)} 个；索引登记 {len(set(listed))} 个；'
          f'docs 主条目 {len(mains)} 条；映射到 proof 目录的 {len(covered)} 条')
    if missing:
        print('[proof_map] 报告（不阻塞）：以下 docs 主条目没有独立 proof 目录，'
              '其证明目前只有 docs 内联版：' + ', '.join(missing))
    print(f'[proof_map] 问题 {len(issues)} 处')
    return 0 if not issues else 1


if __name__ == '__main__':
    sys.exit(main())
