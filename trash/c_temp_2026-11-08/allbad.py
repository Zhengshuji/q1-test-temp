import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 命题：$q=3$ 的 $\omega=2$ 层**整层全坏**（结构证明）⟹ $q_{\min}\ge4$

扫描（`q3_w2_good_point.py`）显示 496 个非奇异 $B_1$ 取法**全坏**。这不是偶然——有严格原因：

**关键恒等式**：在该层上 $Z_2=I$、$Z_1=\begin{pmatrix}0&-1\\-1&0\end{pmatrix}$，且
$$F_0=(1,0)=-E\,Z_1\qquad(\text{直接验算：}E=(0,1),\ EZ_1=(-1,0)).$$
于是对**任意**可达对（约束 $B_1Z_1+B_2Z_2=0$、$Z_2=I$ ⟹ $B_2=-B_1Z_1$）：
$$H_A=\begin{bmatrix}F_0\\B_2\end{bmatrix}=\begin{bmatrix}-EZ_1\\-B_1Z_1\end{bmatrix}
=-H\,Z_1 .$$
故铅笔
$$P(\lambda)=\lambda H-H_A=H\bigl(\lambda I+Z_1\bigr).$$
而 $Z_1$ 的特征值是 $\pm1$，故 $\lambda=1$ 时 $I+Z_1$ **奇异** ⟹
$$\operatorname{rank}P(1)\le\operatorname{rank}H-\dim\ker(I+Z_1)<\omega=2 .$$
$$\boxed{\text{该层上每一个可容许点都是坏的}\ \Longrightarrow\ q=3\ \text{的}\ \omega=2\ \text{层不可行}}$$

**与 $q=2$ 的结论合并**（$q=2$ 三层皆不可行，前面已证）：
$$\boxed{q_{\min}\ \ge\ 4\ \ \text{（该实例，结构证明）}}$$

**注**：扫描的 $496/496$ 全坏正是这条恒等式的表现（$H_A\equiv-HZ_1$ 与 $B_1$ 无关）。
**这是本项目第一个**"整层全坏"的**证明**（此前只有单位缩放论证的射线族版本与网格证据）。
'''
if '命题：$q=3$ 的 $\\omega=2$ 层**整层全坏**' not in s:
    k = s.find('## $q=3$ 的 $\\omega=2$ 层：**非空**')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录整层全坏的结构证明')
