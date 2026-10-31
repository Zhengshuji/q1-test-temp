import io

p = 'proof/h_bound/README.md'
s = io.open(p, encoding='utf-8').read()
lines = s.split('\n')
targets = [23, 94, 185, 191, 206, 223, 229]   # 1-based
BS = chr(92)
for ln in sorted(targets, reverse=True):
    i = ln - 1
    if i < 1 or i >= len(lines):
        continue
    cur = lines[i]
    if cur[:1] in ('e', 'u') and len(cur) > 1:
        lines[i - 1] = lines[i - 1] + BS + 'n' + cur
        del lines[i]
s = '\n'.join(lines)
io.open(p, 'w', encoding='utf-8').write(s)
lines = s.split('\n')
bad = [(i + 1, l[:50]) for i, l in enumerate(lines) if l[:1] in ('e', 'u') and len(l) > 2]
print('remaining suspicious:', bad[:8])
