import io
p = r'tools\hygiene\audit_lean_statements.py'
s = io.open(p, encoding='utf-8').read()

# 修改：豁免文件仍收集声明（供"条目存在性"检查），但登记在 exempt_decls，
# "未登记"检查跳过它们。
s = s.replace("""    for f in lean_files():
        rel = os.path.relpath(f, os.path.join('tools', 'lean', 'MyProof'))
        if rel.replace(os.sep, '/') in ex:
            continue
        s = io.open(f, encoding='utf-8', errors='replace').read()
        for name in DECL_RE.findall(s):
            decls.setdefault(name, []).append(os.path.relpath(f, ROOT).replace('\\\\', '/'))
        for name in DEF_RE.findall(s):
            defs.add(name)""",
"""    exempt_decls = set()
    for f in lean_files():
        rel = os.path.relpath(f, os.path.join('tools', 'lean', 'MyProof'))
        is_exempt = rel.replace(os.sep, '/') in ex
        s = io.open(f, encoding='utf-8', errors='replace').read()
        for name in DECL_RE.findall(s):
            decls.setdefault(name, []).append(os.path.relpath(f, ROOT).replace('\\\\', '/'))
            if is_exempt:
                exempt_decls.add(name)
        for name in DEF_RE.findall(s):
            defs.add(name)""")

# "未登记"检查跳过豁免声明
s = s.replace("""    for name, files in sorted(decls.items()):
        if name not in mentioned:""",
"""    for name, files in sorted(decls.items()):
        if name in exempt_decls:
            continue
        if name not in mentioned:""")
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('audit 已改为：豁免文件的声明仍收集，但不要求登记')
