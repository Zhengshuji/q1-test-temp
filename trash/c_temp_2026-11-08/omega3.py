import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 专家第七轮的**结构性推论**：$\omega=q$ 自动不可行（已验证）

专家在 33 号答复 §4.2–§4.4 指出三条按 $\omega=\dim W_K$ 分的情形。本条照录并核验：

**命题（$\omega=q$ ⟹ $(5b)$ 必失败）** 若 $\omega=q>0$，则 $P_K(\lambda)=\lambda\iota_K-\Phi_K$ 是**方阵**；
$\Phi_K$ 是 $\mathbb C^q$ 上的自同态，在 $\mathbb C$ 上必有特征向量 ⟹ 存在 $0\ne w\in W_K$ 与 $\lambda$ 使
$\Phi_K(w)=\lambda w$ ⟹ 由 B.24 判据 $(5b)$ 失败。
**推论（必要条件）** 可行（$(5b)$ 成立）必须 $\omega<q$ 或 $\omega=0$。**本项目的 $q_{\min}$ 因此**：
在 $\omega=q$ 的层上不可能可行——这类层可**直接排除**，不必算行列式因子。
*证明要点*：代数闭域上任意非零方阵有特征值（特征多项式有根）✓。

**命题（$\omega=0$ ⟹ $(5b)$ 成立）** $W_K=0$ 无 $0\ne w$，判据空洞 ⟹ 成立（与 B.24 的"推论 2"一致）。
**注意**：这不推出 $(5a)$；$(5a)$ 仍须单独满足。

**命题（$\omega=1$ 的判据退化为单个非零条件）** $W_K=\langle w\rangle$ 时，
$$(5b)\ \text{失败}\iff\Phi_K(w)\in\mathbb Cw\iff\det\bigl[\,w\ \ \Phi_K(w)\,\bigr]=0\quad(\text{在固定坐标下})$$
即 $\omega=1$ 的谱条件**不是**一堆多项式不等式，而是**一个非零判定**。

**为什么重要**：这三条把 $\omega$ 的**三个可能值全部显式化**，并且给出
* $\omega=q$：**自动排除**（$q_{\min}$ 的可达集立刻缩小）；
* $\omega=0$：**自动可行**（剩下只需 $(5a)$）；
* $\omega=1$：**单个行列式**（最容易算，也是最小案例的主情形）。

### 更正记录（专家 §0 指出）

33 号报告里把 $(5b)$ 写成 $\lambda\mathcal L-\lambda\mathcal LA$（**错**）：正确的观测器铅笔是
$$Q_{\mathcal L}(\lambda)=\begin{bmatrix}\lambda\mathcal L-\mathcal LA\\ CA\\ C\end{bmatrix}.$$
前者是 $\lambda(\mathcal L-\mathcal LA)$ 的标量倍，谱性质完全不同。本条更正**已记入卷宗**，
并在下一份报告中显式改正（33 号已归档，按"归档只读"规则不改原文件）。
同理 $n=4,p=1,q=2,r=1$ 时 $R\in\mathbb R^{(q-r)\times n}=\mathbb R^{1\times 4}$（33 号误写为 $2\times4$）。
'''
if '专家第七轮的**结构性推论**' not in s:
    k = s.find('## L7：修正铅笔')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已加 omega=q/0/1 三条与更正记录')
