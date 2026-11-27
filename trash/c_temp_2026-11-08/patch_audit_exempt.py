import io, re
p = r'tools\hygiene\audit_lean_statements.py'
s = io.open(p, encoding='utf-8').read()

# 1) 增加两层子目录的扫描模式
s = s.replace("""        for pat in ('*.lean', os.path.join('*', '*.lean'), os.path.join('*', 'lean', 'MyProof', '*.lean')):""",
              """        for pat in ('*.lean', os.path.join('*', '*.lean'), os.path.join('*', 'lean', 'MyProof', '*.lean'),
                    os.path.join('MyProof', '*', '*.lean')):""")

# 2) 读豁免清单
anchor = "def lean_files():"
add = '''EXEMPT = os.path.join('tools', 'lean', 'EXEMPT_AUXILIARY.md')


def exempt_files():
    """从 EXEMPT_AUXILIARY.md 读出被豁免的文件（相对 VCS 的路径片段）。"""
    if not os.path.exists(EXEMPT):
        return set()
    out = set()
    for ln in io.open(EXEMPT, encoding='utf-8'):
        m = re.match(r'^\\|\\s*`([^`]+)`', ln.strip())
        if m:
            out.add(m.group(1))
    return out


'''
s = s.replace(anchor, add + anchor, 1)

# 3) 在主循环里跳过豁免文件，并检查豁免文件真实存在
s = s.replace("""    for f in lean_files():
        s = io.open(f, encoding='utf-8', errors='replace').read()""",
              """    ex = exempt_files()
    for frag in ex:
        if not os.path.exists(os.path.join('tools', 'lean', 'MyProof', frag)):
            issues.append(f'[statements] 豁免清单里的文件不存在：{frag}')
    for f in lean_files():
        rel = os.path.relpath(f, os.path.join('tools', 'lean', 'MyProof'))
        if rel.replace(os.sep, '/') in ex:
            continue
        s = io.open(f, encoding='utf-8', errors='replace').read()""")
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('audit_lean_statements.py 已支持两层子目录 + 文件级豁免')
