import io
p = r'tools\hygiene\audit_lean_statements.py'
s = io.open(p, encoding='utf-8').read()
s = s.replace("DECL_RE = re.compile(r'^(?:theorem|lemma)\\s+([A-Za-z_][A-Za-z0-9_.\\']*)', re.M)",
              "DECL_RE = re.compile(r'^(?:public\\s+)?(?:theorem|lemma)\\s+([A-Za-z_][A-Za-z0-9_.\\']*)', re.M)")
s = s.replace("DEF_RE = re.compile(r'^(?:noncomputable\\s+)?def\\s+([A-Za-z_][A-Za-z0-9_.\\']*)', re.M)",
              "DEF_RE = re.compile(r'^(?:public\\s+)?(?:noncomputable\\s+)?def\\s+([A-Za-z_][A-Za-z0-9_.\\']*)', re.M)")
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('正则已支持 public 前缀')
