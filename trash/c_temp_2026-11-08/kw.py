import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 定理（$k=\omega$ 的仿射族）：可行性 $\iff$ 非空 + generic gcd 为常数 —— 并给出算法

**设定**：$k=\omega$（即 $\ker H=0$、$H$ 满列秩）。此时 $R$ 跑遍仿射空间 $V=\mathbb C^{m\times n}$，
$H:V\to\mathbb C^{q\times k}$、$H_A:V\to\mathbb C^{q\times k}$ **仿射线性**。
记 $m_I(R,\lambda)$（$|I|=k$）为 $P(R,\lambda)=\lambda H(R)-H_A(R)$ 的极大子式，$\mathcal U=\{R:\operatorname{rank}H(R)=k\}$，
$\mathcal B=\{R\in V:\exists\lambda,\ \text{全部 }m_I(R,\lambda)=0\}$（**坏集**）。

**定理**：设 $\mathcal U\ne\varnothing$。则
$$\exists R\in\mathcal U\ \text{好}\quad\Longleftrightarrow\quad
\deg_\lambda\ \gcd_{\mathbb C(V)[\lambda]}\{m_I\}=0 .$$
且若成立，好集在 $\mathcal U$ 中**非空 Zariski 开稠密**；若不成立，则 $\mathcal B=V$（处处坏）。

**证明**（四步）

1. **$(5a)$ 自动成立**：$\operatorname{rank}H=k$ ⟹ $\ker H=0$ ⟹ $\ker H\subseteq\ker H_A$ ✓；故 $\mathcal U$ 就是秩 $k$ 可容许集。

2. **坏集 $\mathcal B$ 是 Zariski 闭**：$\mathcal B$ 是关联集
   $\mathcal I=\{(R,\lambda):\ \text{全部 }m_I(R,\lambda)=0\}\subseteq V\times\mathbb A^1$
   的投影；用齐次化到 $V\times\mathbb P^1$（$[1:0]$ 处由 $\operatorname{rank}H=k$ 排除：$\lambda\to\infty$ 时
   $P\sim\lambda H$ 的极大子式有非零首项），投影从 $V\times\mathbb P^1$ 出发是**真映射** ⟹ 投影像闭 ✓
   （与专家核验的闭性定理同型，这里 $k=\omega$ 使"无穷远处"处理更简单）。

3. **generic 判据**：$F:=\mathbb C(V)$。因 $\mathcal B$ 闭，$\mathcal B=V\iff$ 一般点 $R_{\rm gen}$ 落在 $\mathcal B$
   $\iff$ 在 $\overline F$ 上存在 $\lambda$ 使全部 $m_I(R_{\rm gen},\lambda)=0$ $\iff$
   $\gcd_{F[\lambda]}\{m_I\}\notin F^\times$ ✓。（代数闭域上"有公共根 $\iff$ gcd 非常数"。）

4. **两端结论**：
   * 若 $\deg_\lambda\gcd=0$：$\mathcal B\ne V$，故 $V\setminus\mathcal B$ 非空开；又 $\mathcal U$ 非空开（秩 $k$ 是开条件），
     $V$ 不可约 ⟹ $\mathcal U\cap(V\setminus\mathcal B)\ne\varnothing$ ✓ 且开稠密 ✓
   * 若 $\deg_\lambda\gcd>0$：$\mathcal B=V$ ⟹ 每个 $R$ 都坏 ⟹ 不可行 ✓

**算法**（因此 $k=\omega$ 时 $\mathrm{DEC}\in\mathbf P$）：
1. 算 $\operatorname{rank}_{\mathbb C(V)}H$（一般秩；$<k$ ⟹ 不可行）；
2. 在 $F=\mathbb C(V)$ 上算 $\gcd_\lambda\{m_I\}$（一元 Euclid，系数为有理函数）；
3. 判 $\deg_\lambda\gcd=0$。
两步都是有理函数域上的精确线性代数，规模 $O(\binom{q}{k}^2)$ 次一元 Euclid，次数与 $R$-次数 $O(k)$。

**边界情形都吻合**：
* $q=k$（方阵）：只有一个子式 $=\det(\lambda H-H_A)$，$H$ 可逆 ⟹ 次数 $k>0$ ⟹ $\mathcal B=V$ ⟹ 不可行 ✓（专家定理）；
* $\omega=0$：单列，条件退化为 $\mathcal B$ 是否满，与既有结论一致。

**与专家的判断一致**：这正是他 §8 Workstream B 与 §10 Theorem C 所要求的"$k=\omega$ 仿射族可解性定理"。
'''
if '定理（$k=\\omega$ 的仿射族）：可行性' not in s:
    k = s.find('## 专家第二十一轮')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已写入 k=omega 定理')
