import io
p = 'proof/B.37/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## Task 1 的部分结果：块因子化 → 行列式因子（Cauchy–Binet 桥）

专家列的 Task 1 是"把 $\Delta_{P_\Phi}$ 与 B.17 的 Kronecker 不变量接起来"。等号情形（$h=q+r_1$）下可以完全做到，
并且这正好是 B.22 行列式论证的一般化。

**引理（块因子化的极大子式）** 设 $Q=P\,H$，其中 $P$ 为 $h\times h$、$H$ 为 $h\times n$ 且**行满秩**。
则对任意行子集 $I$（$|I|=h$）与列子集 $J$（$|J|=h$），
$$\det Q[I,J]=\det P\cdot\det H[I,J],$$
故 $Q$ 的全部 $h\times h$ 极大子式的 $\gcd$ 为
$$\Delta_Q=\det P\cdot\gcd\{\det H[I,J]\}_{I,J}=\det P\ \ \text{（相差非零常数）},$$
因为 $H$ 行满秩 ⟹ 存在 $I,J$ 使 $\det H[I,J]\ne0$（常数多项式），其 $\gcd$ 是非零常数。

*证明*：Cauchy–Binet。$Q[I,J]=(PH)[I,J]=P\cdot H[I,J]$（$P$ 是 $h\times h$，乘积的第 $I$ 行块
$=P\cdot H[I,\cdot]$ 的相应行），故行列式相乘。$\gcd$ 的结论由"常数族的 gcd 是非零常数（只要有一个非零）"得到。$\square$

**推论（等号情形的行列式因子）** 当 $h=q+r_1$ 时，B.22 给出 $Q_{\mathcal L}=P(\lambda)H_0$，
$P(\lambda)=\begin{pmatrix}\lambda I_q-K_1&-K_2\\0&I_{r_1}\end{pmatrix}$、$H_0=[\mathcal L;B]$ 行满秩。于是
$$\Delta_{Q_{\mathcal L}}(\lambda)=\det P(\lambda)=\det(\lambda I_q-K_1).$$
这解释了 B.22 里"方块行列式 $=\det(\lambda I_q-K_1)$"为何就是极大子式的 gcd——
即 B.8 的 $\Delta_h$，也即 $(5b)$ 失败的判别式。

**一般情形（$h<q+r_1$）仍是 Task 1 的未完成部分**：此时 $Q_{\mathcal L}$ 不能写成"方阵 × 行满秩"的形式，
$\Delta_{Q_{\mathcal L}}$ 与 $P(\lambda)$ 的关系需要更细的 Kronecker 分析（专家列的 Task 1 本体）。
本卷宗记录：**等号情形已闭合；一般情形待证**。

'''
if 'Cauchy–Binet 桥' not in s:
    k = s.find('## 待办（按专家 §9.1 优先级 1）')
    assert k > 0
    s = s[:k] + SEC + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.37 卷宗已加 Cauchy–Binet 桥（等号情形）')
