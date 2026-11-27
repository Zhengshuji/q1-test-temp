import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 实验 C（约束区域，$L_0=e_4$ 版）：脚本报 sympy 错误，**未得出结论**

按上一节教训把 $L_0$ 换成 $e_4^{\mathsf T}$（顶部块 $(0,0,1)$ 与 $(0,0,0)$ 相容）后重跑，
脚本在 sympy 的 `strongly_connected_components`（`rank` 内部）抛出 `NonSquareMatrixError`，**崩溃**。

**未解决的原因**：疑在 `H.rank()`/`sp.Matrix.vstack(H,HA).rank()` 于非方阵上触发了 sympy 的某条路径
（也可能是 `v3` 的构造使 `B1` 形状异常）。**未定位到底**（本轮预算用尽）。

**正确做法（下次）**：
1. 不再依赖 sympy 的 `rank`，改用项目自己的 `linalg_q.rank`（精确有理、已在别处稳定使用）；
2. 判据也用项目自己的 gcd 工具，而不是 sympy 的 `gcd`/`degree`；
3. 并**显式 assert** 形状（$H$ 是 $3\times3$、$B_1$ 是 $2\times3$），避免 sympy 静默走别的路径。

**状态**：约束区域的实验**仍未完成**（5 次尝试：随机采样、$n{=}6$、$n{=}9$ 自由区、$L_0{=}e_2$ 空层、
$L_0{=}e_4$ 脚本崩溃）。前三次的教训都已固化（薄集不采样、$n-p\ge2k$、顶部块相容性）。
'''
if '实验 C（约束区域，$L_0=e_4$ 版）' not in s:
    k = s.find('## 实验 C（约束区域）：探针**再次空集**')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录脚本崩溃')
