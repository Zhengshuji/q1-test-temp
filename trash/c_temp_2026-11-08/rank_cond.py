import io
p = 'proof/B.8/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 常法秩层上的可行性是不是**秩条件**？（$q1$ 的分水岭，本轮给出答案的雏形）

问题：$\{R\in\mathcal S_k:\ \mathcal E_K(R)=\varnothing\}$ 是不是构造集（即由秩条件定义）？

**关键的观察**（直接来自 Bézout 形式）：对固定的 $R\in\mathcal S_k$，把全部 $k\times k$ 子式记为
$p_1(\lambda;R),\dots,p_N(\lambda;R)$（$N=\binom{q+2p}{k}\binom{n}{k}$、$\deg\le k$）。则
$$\Delta_k\ \text{是非零常数}\iff \exists u_1,\dots,u_N\in\mathbb C[\lambda]:\ \sum_i u_ip_i(\lambda;R)=1 .$$
（$\gcd=1$ 的 Bézout 判据；$\mathbb C[\lambda]$ 是 PID，无需代数闭性。）

**把 $u_i$ 截断到次数 $\le D$**（$D$ 为有限 Bézout 界，见上一节），则
$$\sum_i u_ip_i=1$$
是关于 $u$ 的**线性方程组**，系数是 $R$ 的多项式。记其（Bézout/Sylvester 型）矩阵为 $M(R)$，右端为 $b$。于是
$$\boxed{\ \Delta_k\ \text{非零常数}\iff \operatorname{rank}\bigl[M(R)\,\big|\,b(R)\bigr]=\operatorname{rank}M(R)\ }$$
即**可解性是 $R$ 的秩条件**。因此
$$\{R\in\mathcal S_k:\ \Delta_k\ \text{非零常数}\}$$
是 $\mathcal S_k$ 中的**构造集**（有限个"秩 $=j$"条件的布尔组合）。

**这意味着什么（若成立）**
1. DEC 的可行性集合是**构造集**（在 $\mathbb C$ 上），而非真正的半代数集；
2. 于是判定问题落在**代数闭域的存在理论（ECF）**而非 $\exists\mathbb R$——专家第六轮把 DEC-Θ 描述为
   "rational input, real variables"，若变量取**复**（$R\in\mathbb C^{(q-r)\times n}$），则上界可从 $\exists\mathbb R$ 收紧为 ECF；
3. 若变量必须取**实**，则构造集与 $\mathbb R$ 相交仍是构造集（实构造集），判定仍是实代数问题，
   但对象是构造集——比一般半代数集小得多。

**必须讲清的限定（不要当成已证定理）**
* 第一步（Bézout 判据）是**标准**的，但要与上一节的**有限次数界 $D$** 配套，而 $D$ 的显式界尚未逐字证明；
* 第二步（截断到 $D$ 的线性系统与原条件等价）依赖 $D$ 的正确性；
* "$R$ 取 $\mathbb C$ 还是 $\mathbb R$" 决定收紧到 ECF 还是停在实构造集——**这一点要请专家定**；
* 规模：$M(R)$ 的尺寸 ~ $N(D+1)$，在中间层指数大 ⟹ 这是**结构性**结论，不是多项式算法。

**结论（本轮的答案雏形）**：层上的可行性**是**构造集（在 $R$ 取复数时），
因此 $q1$ 的对象更像"构造集非空性"而非"半代数可行性"；但**规模**仍是指数的，
且变量域（复/实）尚未钉死。这两点决定它能不能变成算法。
'''
if '常法秩层上的可行性是不是**秩条件**' not in s:
    k = s.find('**下一步的真实问题**')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.8 已加"层上可行性=秩条件"一节')
