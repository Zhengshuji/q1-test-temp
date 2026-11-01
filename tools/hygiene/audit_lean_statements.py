r"""audit_lean_statements.py —— Lean 声明与"命题对照表"的一致性闸门。

**为什么要它**：`[Lean]` 只说明"某条 Lean 定理被机器检查"，不说明它与论文里的那句话是同一句话。
[tools/lean/STATEMENT_MAP.md](../lean/STATEMENT_MAP.md) 逐条登记"声明 → 对应命题 → 差异"；
本脚本保证**两边不脱节**：

1. 每个 Lean 声明（`theorem`/`lemma`）都在对照表里出现过（否则是"没登记的 Lean"）；
2. 对照表里以 `- \`名字\`` 开头的条目都对应真实声明（否则是"过时的条目"）；
3. 每个条目行里必须有 `对应` 与 `差异` 两个词（否则是"只登记了名字、没说清差在哪"）。

退出码 0 = 干净；1 = 有问题（逐条打印）。

用法：python tools/hygiene/audit_lean_statements.py
"""
import glob
import io
import os
import re
import sys

ROOT = '.'
MAP = os.path.join('tools', 'lean', 'STATEMENT_MAP.md')
DIRS = [os.path.join('tools', 'lean', 'MyProof'), os.path.join('tools', 'lean'),
        os.path.join('proof')]
DECL_RE = re.compile(r'^(?:theorem|lemma)\s+([A-Za-z_][A-Za-z0-9_.\']*)', re.M)
DEF_RE = re.compile(r'^(?:noncomputable\s+)?def\s+([A-Za-z_][A-Za-z0-9_.\']*)', re.M)
ENTRY_RE = re.compile(r'^-\s+`([A-Za-z_][A-Za-z0-9_.\']*)`')
BACKTICK_RE = re.compile(r'`([A-Za-z_][A-Za-z0-9_.\']*)`')


def lean_files():
    out = []
    for d in DIRS:
        for pat in ('*.lean', os.path.join('*', '*.lean'), os.path.join('*', 'lean', 'MyProof', '*.lean')):
            for f in glob.glob(os.path.join(d, pat)):
                out.append(f)
    return sorted(set(out))


def main():
    issues = []
    decls = {}
    defs = set()
    for f in lean_files():
        s = io.open(f, encoding='utf-8', errors='replace').read()
        for name in DECL_RE.findall(s):
            decls.setdefault(name, []).append(os.path.relpath(f, ROOT).replace('\\', '/'))
        for name in DEF_RE.findall(s):
            defs.add(name)
    if not os.path.exists(MAP):
        print(f'[lean] 缺对照表: {MAP}')
        return 1
    text = io.open(MAP, encoding='utf-8', errors='replace').read()
    mentioned = set(BACKTICK_RE.findall(text))
    entries = {}          # name -> line
    for ln, line in enumerate(text.splitlines(), 1):
        m = ENTRY_RE.match(line.strip())
        if m:
            entries.setdefault(m.group(1), []).append((ln, line))
    # 1) 未登记的声明
    for name, files in sorted(decls.items()):
        if name not in mentioned:
            issues.append(f'[lean] 声明未登记进 STATEMENT_MAP.md: {name}（{files[0]}）')
    # 2) 过时的条目（条目必须是真实存在的 theorem/lemma，或 def —— 定义不必登记，但登记了就要真实存在）
    for name, occ in sorted(entries.items()):
        if name not in decls and name not in defs:
            issues.append(f'[lean] 对照表条目找不到同名声明: {name}（第 {occ[0][0]} 行）')
        for ln, line in occ:
            if '对应' not in line:
                issues.append(f'[lean] 第 {ln} 行的条目缺 "对应" 说明: {line.strip()[:60]}')
            if '差异' not in line:
                issues.append(f'[lean] 第 {ln} 行的条目缺 "差异" 说明: {line.strip()[:60]}')
    # 3) 统计
    print(f'Lean 声明 {len(decls)} 个（{len(lean_files())} 个文件）；'
          f'对照表条目 {len(entries)} 个；问题 {len(issues)} 处')
    for i in issues:
        print('  ' + i)
    return 0 if not issues else 1


if __name__ == '__main__':
    sys.exit(main())
