import io
p = 'proof/B.37/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## Task 2 的第一步：参数化结构（$R\mapsto\Phi_R$ 的代数依赖）

设 $\mathcal L=\begin{bmatrix}L_0\\R\end{bmatrix}$。项目里 $(5a)$ 的标准等价形式是存在
$\Lambda\in\mathbb C^{q\times q}$、$G_0,G_1\in\mathbb C^{q\times p}$ 使
$$\mathcal LA=\Lambda\mathcal L+G_0C+G_1CA.\qquad(\ast)$$

**引理 1（$(\ast)$ 是双线性的）.** $(\ast)$ 关于 $R$ 与 $(\Lambda,G_0,G_1)$ **分别线性**：
左端含 $RA$（$R$ 的一次项），右端的 $\Lambda\mathcal L=\Lambda\begin{bmatrix}L_0\\R\end{bmatrix}$ 含 $\Lambda R$（双线性项），
其余项各自线性。因此：

* **固定 $R$** 时，$(\ast)$ 是 $(\Lambda,G_0,G_1)$ 的**仿射线性方程组**（系数含 $R$）；
  其解集是仿射子空间，$\Lambda$ 在其中唯一到"零化 $\mathcal L$ 的映射"为止；诱导到 $W=\mathcal LV$ 上的 $\Phi$ 唯一到"零化 $W$ 的映射"为止；
* **固定 $(\Lambda,G_0,G_1)$** 时，$(\ast)$ 是 $R$ 的线性方程组。

**引理 2（可容许集是构造集）.** 设 $R$ 变化。$(\ast)$ 的可解性是增广矩阵的秩条件，故
$$\mathcal A:=\{R:\ (\ast)\ \text{可解}\}$$
是 $\mathbb C^{(q-r)\times n}$ 中的**构造集**（有限个秩条件的并交；秩 $=k$ 是局部闭的）。
由项目已知的等价（B.28(a)/B.10 的 $\Lambda$-分解），$\mathcal A$ 恰是满足 $(5a)$ 的 $R$ 的集合。

**引理 3（$\Phi_R$ 的代数依赖）.** 在 $\mathcal A$ 上，$\Lambda$ 由 $(\ast)$ 解得（取任一广义逆），故 $\Lambda$ 的条目是 $R$ 的**有理函数**；
$\Phi_R=\Lambda|_W$ 亦然。于是 $P_{\Phi_R}(\lambda)=\lambda\iota_R-\Phi_R$ 的条目是 $(\lambda,R)$ 的有理函数，
其极大子式的 $\gcd$ 的系数是 $R$ 的有理函数，"$\deg\Delta=0$"是 $\mathcal A$ 上的**构造条件**。

**推论（与 G.1 一致）.** 上述构造性说明 $\{R:\ (5b)\ \text{成立}\}$ 是构造集，故
$\mathrm{DEC}\in\exists\mathbb R$ 的编码与这里的代数结构相符；但构造性**不等于**可判定性，
选候选的复杂度仍开放（专家第四轮 §5.5、§9.1 优先级 2）。

**由此得到的参数化问题（Task 2 本体，未解）.** 令
$$\Delta_R(\lambda):=\gcd\{\text{全部 }\rho\times\rho\text{ 极大子式 of }P_{\Phi_R}(\lambda)\},$$
把 $\Delta_R$ 的系数看成 $R$ 的有理映射的像，问：
1. 像空间与"常数 gcd 轨迹"能否用一个**显式的代数条件**（而非 $\exists\Theta$）刻画？
2. 若 $\Phi_R$ 只经由某个低维不变量（例如 $\Lambda$ 在 $W$ 上的限制 + 商上的作用）依赖 $R$，
   能否把参数化降到该不变量上（专家 Task 2 的"内蕴参数空间"）？

'''
if 'Task 2 的第一步' not in s:
    k = s.find('## 待办（按专家 §9.1 优先级 1）')
    assert k > 0
    s = s[:k] + SEC + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.37 卷宗已加 Task 2 第一步（参数化结构）')
