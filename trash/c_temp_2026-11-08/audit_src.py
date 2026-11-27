import io
p = r'tools\hygiene\audit_lean_statements.py'
s = io.open(p, encoding='utf-8').read()
old = """        for ln, line in occ:
            if '对应' not in line:
                issues.append(f'[lean] 第 {ln} 行的条目缺 "对应" 说明: {line.strip()[:60]}')
            if '差异' not in line:
                issues.append(f'[lean] 第 {ln} 行的条目缺 "差异" 说明: {line.strip()[:60]}')"""
new = """        for ln, line in occ:
            # 2026-11-07 新规则：只需"出处"（链接 / 文献 / 命题编号），"意义"与"差异"均不强制
            src = ('对应' in line) or ('](' in line) or ('arXiv' in line) or ('文献' in line) \\
                or re.search(r'\\b[A-K]\\.\\d', line) is not None
            if not src:
                issues.append(f'[lean] 第 {ln} 行的条目缺"出处"（链接/文献/命题编号）: {line.strip()[:60]}')"""
assert old in s
s = s.replace(old, new, 1)
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('审计已改为检查"出处"（不再强制 对应+差异）')
