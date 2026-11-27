import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## Stage 1：层上图卡化的**族级**判据（专家第七轮 §6 要求的表述）

### 1. 输入模型（先钉死，避免"隐含约定"）

* 数据 $A\in\mathbb Q^{n\times n}$、$C\in\mathbb Q^{p\times n}$、$L_0\in\mathbb Q^{r\times n}$，条目用**二进制**编码；
* 整数 $q\ge r$ 用**二进制**入输入（另设 $q$ 固定为常数的版本 $\mathrm{DEC}_{\rm fix}$）；
* 设计变量 $R\in\mathbb R^{(q-r)\times n}$（**实**）；谱量词 $\forall\lambda\in\mathbb C$（**复**）；
* 判定对象：$\mathrm{DEC}(q)$ = 是否存在 $R$ 使 $(5a)\wedge(5b)$；优化版 $q_{\min}$ 的阈值判定即 $\mathrm{DEC}$；
* $q_{\min}$ 有已知有限上界（文献 $\Sigma_{FO}\subseteq[q_0,n_0-p]$），故搜索范围有限。

### 2. 分层 + 图卡

固定 $K=\ker[C;CA]$（$k=\dim K$）、$N_K$ 为 $K$ 的**有理**基，$H(R)=\mathcal L(R)N_K$（$q\times k$）、$H_A(R)=\mathcal LA(R)N_K$。

**层**：$\mathcal W_\omega:=\{R:\operatorname{rank}H(R)=\omega\}$，$\omega\in\{0,\dots,\min(q,k)\}$（构造集：秩条件）。

**图卡**：在 $\mathcal W_\omega$ 上取 $S\subseteq\{1,\dots,q\}$、$|S|=\omega$，图卡
$$U_S:=\{R\in\mathcal W_\omega:\ \det H_S(R)\ne0\},$$
其中 $H_S$ 是 $H$ 的 $S$-行（$\omega\times\omega$）。$\{U_S\}$ 覆盖 $\mathcal W_\omega$，
图卡数 $=\binom{q}{\omega}$（列的选择已由 $N_K$ 固定）。

**卡内坐标**：$w=Hc$（$c\in\mathbb C^k$，$\operatorname{rank}H=\omega$ ⟹ $w$ 只依赖 $c\bmod\ker H$）；
在 $U_S$ 上 $H_S$ 可逆，故 $W_K$ 的基取 $S$-行；$\Phi_K(w)=H_Ac$。

### 3. 卡内的构造性条件（**关键：清分母**）

在 $U_S$ 上 $\omega\ge1$。记 $P_S(\lambda):=\lambda H_S-\mathcal LA_S$（$\omega\times\omega$）。
"$\Phi_K$ 在 $W_K$ 上无不变线" $\iff$ $P_S$ 在 $\mathbb C$ 上无特征值 $\iff$
$$\gcd\bigl\{\text{全部 }\omega\times\omega\text{ 子式 of }P_S\bigr\}\in\mathbb C^\times .$$
（$\omega=\min(q,k)$ 时 $P_S$ 方阵，就是 $\det P_S\in\mathbb C^\times$。）

用 **Bézout 形式**并**清分母**：子式的分子记为 $\tilde p_i(R,\lambda)$（$R$ 的多项式），则卡内条件等价于
$$\boxed{\ \exists u_i:\ \sum_i u_i(\lambda)\,\tilde p_i(R,\lambda)=\bigl(\det H_S(R)\bigr)^{N}\ }$$
（$N$ 为清分母所需的幂；$\deg_\lambda u_i$ 由 T1 的 $D$-界控制）。
右端固定为 $(\det H_S)^N$ 后，这是**关于 $u$ 的线性系统**，数据是 $R$ 的多项式 ⟹
可解性 = 秩条件 $\operatorname{rank}[M(R)\mid b(R)]=\operatorname{rank}M(R)$ ⟹ **卡内条件是构造集** ✓

于是族级判据：
$$\mathrm{FEAS}=\bigcup_{\omega=0}^{\min(q,k)}\ \bigcup_{|S|=\omega}\Bigl[\,U_S\ \cap\ \{(5a)\}\ \cap\ \{\text{上述线性系统可解}\}\,\Bigr]
\quad(\omega=0\ \text{项为}\ \{H=0\}\cap\{(5a)\}).$$

### 4. 规模记账（**不要**把它与 $\binom{q}{\omega}$ 混为一谈）

| 项 | 量 |
|---|---|
| 层数 | $\le\min(q,k)+1$ |
| 图卡数 | $\sum_\omega\binom{q}{\omega}$（$q$ 固定时多项式；$q$ 与 $\omega$ 同时增长时**指数**）|
| 每个卡内的 Bézout 未知量 | $(\deg_\lambda D+1)\cdot\binom{\omega}{\omega}$（$P_S$ 方阵时只有一个子式 ⟹ **一个**未知多项式）|
| $R$ 的自由参数 | $(q-r)n$ |

**重要**：$P_S$ 是**方阵**（$\omega\times\omega$），所以卡内只有**一个**子式（就是 $\det P_S$），
Bézout 退化为"$1=\det P_S$ 的常数性"——即 $\det P_S$ 为**非零常数**：$\det P_S(\lambda)=\det(\lambda H_S-\mathcal LA_S)$
是 $\lambda$ 的 $\omega$ 次多项式，要求它**所有非常数系数为零、常数项非零**。
这是**显式**的 $(\omega+1)$ 条多项式方程 + 一条不等式，比 Bézout 简单得多。

### 5. 限定与未做

* **域**：$R$ 实、$\lambda$ 复；上面的构造集是在 $\mathbb C[R]$ 上算的，取实点仍需"实构造集非空"，
  故这**不**等于给出了算法；
* $\det H_S$ 作分母 ⟹ 卡内条件只在 $U_S$ 上成立，跨卡须并集（已写成并集）；
* **未做**：$\deg_\lambda$ 与 $N$ 的显式界；卡数与 $q$ 同时增长时的复杂度分析；
  "$\exists R$ 使 $\det P_S$ 常数"这一具体问题的**判定算法**（这正是 Stage 3/4 的入口）。
'''
if 'Stage 1：层上图卡化的**族级**判据' not in s:
    k = s.find('## 专家第七轮的**结构性推论**')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已加 Stage 1 族级判据')
