import io
# 在 docs/README 或 B.24 记一条登记策略
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
if '登记策略（文件级豁免）' not in s:
    add = r'''
## 登记策略（文件级豁免，2026-11-07）

`tools/lean/MyProof/Theorems/`（16 文件 / 78 声明）是早期会话的辅助内核，按
`tools/lean/EXEMPT_AUXILIARY.md` 做**文件级豁免**：

* 豁免文件的声明**仍被收集**（用于"对照表条目必须真实存在"的检查），但**不要求逐条登记**；
* 豁免文件里若有**命题级**声明，必须在 `EXEMPT_AUXILIARY.md` 点名并在 `STATEMENT_MAP` 单列；
* 现有唯一命题级声明：`decomp_iff_ker`（$=$ L1）；
* `audit_lean_statements.py` 现在扫两层子目录、识别 `public` 前缀、并校验豁免清单里的文件真实存在。

**效果**：声明总数从 222 涨到 **289**（含豁免内的 67 条），条目 212，**0 问题**——
即"已证但未登记"的盲区被收口，同时不需要为 78 条工具声明写 78 行文档。
'''
    k = s.find('## L1 已存在（WSL 树中，未登记）')
    assert k > 0
    s = s[:k] + add + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已加登记策略')
