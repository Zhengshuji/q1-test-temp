import io
# 1) 退化情形 → docs/04_structure.md 末尾新增 4.5
src = io.open('workspace/paper_draft/DEGENERATE_CASES.md', encoding='utf-8').read()
# 去掉文件头（第一行标题 + 引言块），改成 4.5 节
body = src.split('---', 1)[1] if '---' in src else src
body = body.replace('## 1.', '### 4.5.1').replace('## 2.', '### 4.5.2').replace('## 3.', '### 4.5.3')
body = body.replace('## 4.', '### 4.5.4').replace('## 5.', '### 4.5.5')
sec = '\n\n## 4.5 退化与边界情形（论文"Degenerate and boundary cases"一节的底稿）\n' + body

p = 'docs/04_structure.md'
d = io.open(p, encoding='utf-8').read()
if '## 4.5 退化与边界情形' not in d:
    io.open(p, 'w', encoding='utf-8', newline='\n').write(d.rstrip('\n') + sec)
    print('docs/04 已加 §4.5 退化情形')

# 2) 论文架构 → docs/05_open_questions.md 末尾（作为"研究路线与发表条件"）
src2 = io.open('workspace/paper_draft/ARCHITECTURE.md', encoding='utf-8').read()
body2 = src2.split('## 中央定理', 1)
mid = body2[1] if len(body2) > 1 else src2
sec2 = ('\n\n## Q7 · 论文架构、投稿条件与研究路线（专家第四/五轮建议的固化）\n\n'
        '> 本节把专家的建议固定下来，供写作与后续会话对照；结果本身见 `02` 与 `08`。\n\n'
        '## 中央定理' + mid)
p2 = 'docs/05_open_questions.md'
t = io.open(p2, encoding='utf-8').read()
if 'Q7 · 论文架构' not in t:
    io.open(p2, 'w', encoding='utf-8', newline='\n').write(t.rstrip('\n') + '\n' + sec2)
    print('docs/05 已加 Q7（论文架构与路线）')
