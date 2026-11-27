import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 命题：上述实例的秩-2 可容许层**整个都是坏的**（单位缩放论证）

设该实例的可容许层由两个"射线族"组成（Grassmann 判据给出 2 个 $S$），每个族有标量自由度 $t$：
$$B_1(t)=t\,B_1^{(1)},\quad B_2(t)=t\,B_2^{(1)},\qquad t\ne0 .$$
（$t=0$ 时 $\operatorname{rank}H=1$，不在秩-2 层上。）

由 $RN_K=B_1$、$RAN_K=B_2$ 的**线性性**，$R(t)=t\,R(1)$；而顶部块与 $t$ 无关，故
$$H(t)=\begin{bmatrix}E\\ tB_1^{(1)}\end{bmatrix},\qquad
H_A(t)=\begin{bmatrix}0\\ tB_2^{(1)}\end{bmatrix},\qquad
P(t,\lambda)=\lambda H(t)-H_A(t)=\begin{bmatrix}\lambda E\\ t\bigl(\lambda B_1^{(1)}-B_2^{(1)}\bigr)\end{bmatrix}.$$

于是 $P$ 的每个 $\omega$ 阶子式都等于 $t^{s}$（$s\in\{0,1,2\}$）乘以 $t=1$ 时对应子式。在**函数域** $\mathbb Q(t)$ 中
$t$ 是**单位**，故
$$\boxed{\gcd_{\mathbb Q(t)[\lambda]}\{\text{子式 of }P(t,\cdot)\}\ \text{的 }\lambda\text{-次数}\ =\ t=1\ \text{时的次数}}$$
而 $t=1$ 时已算出该次数 $=2>0$ ⟹ **整族（除退化点 $t=0$）都是坏的** ✓

**结论（严格）**：
$$\boxed{\text{该实例在 }\omega=2\text{ 的整个可容许层都是坏的} \Longrightarrow \omega=2\ \text{层不可行}}$$

**限定**：这只说明 $\omega=2$ 层不可行；该实例在 $q=3$ 是否可行还要看 $\omega\in\{0,1\}$ 两层
（$\omega=1$ 时判据是 $\operatorname{rank}[H\ H_A]=2$，可另算）。

**意义**：这是**第一个"可容许层非空但全坏"的严格例子**（$k=3>\omega=2$）——
即专家所说"坏的可容许分量"这一硬度靶子的第一个真实实例；且证明只用了**单位缩放**，很短。
'''
if '命题：上述实例的秩-2 可容许层**整个都是坏的**' not in s:
    k = s.find('## Grassmann 判据 → $R$ 回代')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录单位缩放论证')
