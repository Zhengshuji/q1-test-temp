import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
### 更正（第 10 次自我更正）：**不要**把 "$Z$ 在 $\operatorname{im}H$ 上无不变线" 误读成"$Z|_{\operatorname{im}H}$ 无特征值"

我在本轮口头推理中写过"$\omega=1$ 时 $\operatorname{im}H$ 是 1 维 ⟹ $Z$ 必有特征向量 ⟹ 必坏"——**错**。

原因：$Z$ 把 $\operatorname{im}H$ **映入 $\mathbb C^q$**（$q>\omega$ 时不是自映射），
故"$Zy=\lambda y$"**不是**自动的：它要求 $Zy$ 与 $y$ **共线**。

$\omega=1$ 时的正确判据：$H=uv^{\mathsf T}$、$H_A=gv^{\mathsf T}$，$P(\lambda)=(\lambda u-g)v^{\mathsf T}$，故
$$\text{坏}\iff\exists\lambda:\ \lambda u=g\iff g\in\operatorname{span}\{u\}\iff\operatorname{rank}[H\ H_A]=1,$$
即**专家定理** $(5b)\iff\operatorname{rank}[H\ H_A]=2$ ✓ **自洽**。

**由此得到一条正确的推论**（而不是我先前那条错的）：
$$\omega=1\ \text{时}\quad\text{坏}\iff g\parallel u;\qquad\text{可行}\iff\exists R\ \text{使}\ g\not\parallel u .$$
实验 1 的 12 组"全坏"正是"可容许性**迫使** $g\parallel u$"的情形（Stage 2 已用 $(5a)\Rightarrow r_2=0$ 独立验证）。

**教训**：这类"$\dim=1$ ⟹ 必有特征值"的直觉只在**自映射**上成立；本例中 $Z$ 是**跨空间**的。
已并入 §10.1 的禁区清单（"跨空间用自映射的谱直觉"）。
'''
if '更正（第 10 次自我更正）：**不要**把' not in s:
    k = s.find('## 定理 A（逐分量二分')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录第 10 次更正')
