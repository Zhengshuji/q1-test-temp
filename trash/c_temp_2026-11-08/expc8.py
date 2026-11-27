import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
OLD = '## 实验 C（约束区域，$L_0=e_4$ 版）：脚本报 sympy 错误，**未得出结论**'
i = s.find(OLD)
assert i > 0
j = s.find('\n## ', i + 5)
ADD = r'''
### 追加：换成自写 `my_rank`（精确有理高斯消元）后**仍然崩溃**

已把全部 `linalg_q.rank` 调用换成脚本内的 `my_rank`（Fraction 高斯消元），
崩溃**依旧**出现在 sympy 的 `strongly_connected_components`（`NonSquareMatrixError`），
故**不是** `rank` 的问题，而在另一条 sympy 路径（候选：`sp.gcd` 对含 `lam` 表达式、
或 `sp.Matrix` 的 `det` 在某些输入上）。**未定位。**

**结论**：约束区域的实验在本会话内**未能完成**（6 次尝试：随机采样、$n{=}6$、$n{=}9$ 自由区成功、
$L_0{=}e_2$ 空层、$L_0{=}e_4$ 崩溃 ×2）。
**修法**：彻底去掉 sympy——用 `sympy` 只做符号表示，gcd 用自写 Euclid（Fraction 系数），
或直接用项目的 `poly_smith`／`spectral_gcd` 工具。

**已固化的三条实验教训**（都对以后有用）：
1. **薄集不采样**（余维 $\ge1$ 的层，随机命不中）；
2. **区域要对**（自由区需 $n-p\ge2k$）；
3. **顶部块要相容**（否则该 $\omega$ 层为空）。
'''
s = s[:i] + s[i:j] + ADD + s[j:]
io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
print('B.24 已记录第二次崩溃与三条教训')
