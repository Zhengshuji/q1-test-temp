import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 路线 2 的试探（部分进展）：把"坏"写成**λ-族的仿射子空间**，并给一个多项式时间充分条件

### 1. 结构性观察：对固定 λ，坏条件对 $R$ 是**线性**的

$p_i(R,\lambda)$（$\omega$ 阶子式）对 $R$ **仿射**、对 $\lambda$ 次数 $\le\omega$。故"全部 $p_i(R,\lambda)=0$"是
$$L(\lambda)\,R=b(\lambda)$$
形式的**线性**系统（未知量 $R$，系数为 $\lambda$ 的多项式）。于是
$$\text{bad}(R)\iff\exists\lambda:\ L(\lambda)R=b(\lambda),\qquad
\text{bad}=\bigcup_{\lambda\in\mathbb C}A(\lambda),\quad A(\lambda):=\{R:\ L(\lambda)R=b(\lambda)\}$$
每个 $A(\lambda)$ 是**仿射子空间**。

### 2. 关键：一族（1 参数）仿射子空间的并，维数至多 "+1"

$$\dim\ \bigcup_{\lambda}A(\lambda)\ \le\ \max_{\lambda}\dim A(\lambda)\ +\ 1
\qquad(\dim\varnothing:=-\infty)$$
（$\lambda$ 只在 1 维里跑。）记 $N=(q-r)n$ 为 $R$ 的维数。

### 3. 由此得到**多项式时间的充分条件**

$$\boxed{\max_{\lambda}\dim A(\lambda)\ \le\ N-2\ \Longrightarrow\ \text{bad}\ne\mathbb R^N\ \Longrightarrow\ \exists R\ \text{可行}}$$
且此时可行集是**非空开稠密**（与闭性定理一致）。

**可计算性**：$\max_\lambda\dim A(\lambda)=N-\min\{\operatorname{rank}L(\lambda):A(\lambda)\ne\varnothing\}$；
而"$\min_\lambda\operatorname{rank}L(\lambda)$ 是否 $\le$ 某值"等价于"某族子式有公共根"，即**一元 gcd 测试** ⟹ **多项式时间** ✓

### 4. 剩余情形（本路线未解决）

$\max_\lambda\dim A(\lambda)\in\{N-1,N\}$——即坏集**几乎**填满或填满 $R$-空间。此时"+1"的界不足以判定，
需要更细的信息（该族是否真的覆盖、以及覆盖的维数）。**这正是本路线卡住的地方**：
* 若 $\max\dim A(\lambda)=N$：某 λ 使整个 R-空间都坏 ⟹ **不可行**（可直接判定 ✓）
* 若 $=N-1$：坏集是余维 1 的并，可能覆盖也可能不覆盖 ⟹ **未解决**

### 5. 意义

* 给出一个**多项式时间可判的充分条件**（第 3 条），并且它是"绝大多数"情形（余维 $\ge2$ 时必然可行）；
* 把问题**精确定位**到"$\max\dim A(\lambda)=N-1$ 的临界层"——比原来的"图卡覆盖"更窄、更可算；
* 与左逆证书的关系：$L(\lambda)R=b(\lambda)$ 的秩比较就是 (B') 的系数方程的秩比较，两种写法一致。

### 6. 状态（诚实）

**部分进展，未成算法**。缺口只在 $\max\dim A(\lambda)=N-1$ 的临界情形；
若能在该情形判定"覆盖与否"，路线 2（$\mathbf P$ 算法）即成立；若该情形本质上就是难的，则它是 $q1$ 的硬度来源。
'''
if '路线 2 的试探（部分进展）' not in s:
    k = s.find('## 形状定位与文献匹配')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录路线 2 的部分进展')
