"""一致性检查：所有**已撤回**的结论，在文档里每次出现都必须带"撤回/作废/不成立"之类的标记。

动机：本会话有 9 次撤回，分布在多个文件里。若某一处残留"正面引用"，以后就会有人（包括我自己）
把它当成已证结论。这个脚本把那种情况找出来。

用法：python tools/hygiene/audit_retractions.py
退出码：0 = 全部带标记；1 = 有正面引用残留。
"""
import io
import os
import re
import sys

# (名字, 匹配模式, 允许/要求的标记词)
CLAIMS = [
    ('定理 8（层级别 iff）', r'定理\s*8', ['撤回', '作废', '不要引用', '错', '失效', '降级', '阅读警告']),
    ('定理 13（层级别 iff）', r'定理\s*13', ['撤回', '作废', '不要引用', '错', '失效', '降级', '阅读警告', '待重述']),
    ('c.i. 交封闭 / 最小元', r'交封闭|最小元|推论\s*15', ['撤回', '作废', '错', '不成立', '反例', '失效']),
    ('引理 37.1', r'引理\s*37\.1|37\.1（', ['撤回', '作废', '错', '不成立', '反例', '失效']),
    ('定理 37.2', r'定理\s*37\.2', ['撤回', '作废', '错', '失效', '依赖']),
    ('§43 的 232/232', r'232/232', ['不可信', '撤回', '不成立', '未验', '作废']),
]

ROOTS = ['docs', 'proof', 'archive/paper_drafts', 'archive/expert_correspondence', '.']
EXTS = ('.md',)


def iter_md():
    seen = set()
    for root in ROOTS:
        for dirpath, _, files in os.walk(root):
            if 'trash' in dirpath.replace('\\', '/').split('/'):
                continue
            for f in files:
                if f.endswith(EXTS):
                    p = os.path.normpath(os.path.join(dirpath, f))
                    if p in seen:
                        continue
                    seen.add(p)
                    yield p


def main():
    issues = []
    checked = 0
    for path in iter_md():
        try:
            text = io.open(path, encoding='utf-8').read()
        except Exception:
            continue
        lines = text.split('\n')
        for name, pat, markers in CLAIMS:
            for i, ln in enumerate(lines):
                if not re.search(pat, ln):
                    continue
                checked += 1
                # 上下文 = 所属小节的标题（最近的上方 ## 行）+ 前后 3 行
                head = ''
                for k in range(i, max(-1, i - 400), -1):
                    if lines[k].startswith('## '):
                        head = lines[k]
                        break
                ctx = head + '\n' + '\n'.join(lines[max(0, i - 3):i + 4])
                if any(m in ctx for m in markers):
                    continue
                issues.append((path, i + 1, name, ln.strip()[:90]))
    print('=' * 76)
    print(f'audit_retractions: 检查了 {checked} 处提及，{len(issues)} 处可能缺少撤回标记')
    print('=' * 76)
    for p, n, name, line in issues[:20]:
        print(f'  [{name}] {p}:{n}')
        print(f'      {line}')
    if issues:
        print(f'\n共 {len(issues)} 处。若确认这些不是"正面引用"，请在附近加上撤回/作废标记。')
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
