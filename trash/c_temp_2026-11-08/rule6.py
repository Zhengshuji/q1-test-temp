import io
p = 'CLAUDE.md'
s = io.open(p, encoding='utf-8').read()
old = '''6. **`[Lean]` 必须可追溯到声明名**：写 `[Lean]` 时必须给出 [`tools/lean/STATEMENT_MAP.md`](tools/lean/STATEMENT_MAP.md)
   里登记的**声明名**（只写文件名不算）；新增 Lean 声明必须在该表登记"对应命题 + 差异"，
   否则 `audit_lean_statements.py` 报错。**Lean 证的是"内核"时，只能写 `[Lean 内核]` 并写明差在哪**，
   不许把弱于命题的东西标成整条命题的 `[Lean]`。'''
new = '''6. **`[Lean]` 必须可追溯到声明名；登记只写"框架 + 出处"**（2026-11-07 用户修订）：
   写 `[Lean]` 时必须给出 [`tools/lean/STATEMENT_MAP.md`](tools/lean/STATEMENT_MAP.md) 里登记的**声明名**
   （只写文件名不算）。该表的**目的**是给出**证明框架**——它以命题为节点、以"支撑关系"为边，
   **只关注命题之间的联系，不关注具体证明**。因此：

   * **必填：出处**。要么引用参考文献（作者/年份/arXiv 编号），要么链接到本项目**已证明的命题**
     （`docs/` 或 `proof/` 的链接都行，也可只写命题编号如 `B.9(a)`）。
   * **选填：意义**。该声明在框架中的作用是什么（此前要求的"差异"一节**已取消**：
     它原是研究方向发散时用来强制各命题保持区别的，现按用户指示改为"意义"且不强制登记）。
     历史条目里的"差异"保留不动，但不再是必须项。
   * **粒度：以"命题级声明"为准**。工具/辅助声明可按
     [`tools/lean/EXEMPT_AUXILIARY.md`](tools/lean/EXEMPT_AUXILIARY.md) 做**文件级豁免**；
     豁免文件里的命题级声明仍必须点名并登记。
   * 新增声明未登记 ⟹ `audit_lean_statements.py` 报错。**Lean 证的是"内核"时，只能写 `[Lean 内核]`
     并写明差在哪**，不许把弱于命题的东西标成整条命题的 `[Lean]`。
   * **严谨性不减**：出处必须真实、可点开；宁可少登记，不许登记查不到的东西。'''
if old in s:
    s = s.replace(old, new, 1)
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('CLAUDE §4 硬规则 6 已重写')
else:
    print('未匹配旧规则 6')
