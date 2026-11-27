import io
p = 'proof/B.8/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## T2 / T3：可容许层上的构造性定理（专家第七轮请求的正题）

### 设定

记 $B(R):=\begin{bmatrix}\mathcal L\\CA\\C\end{bmatrix}$（$m\times n$），$m=q+2p$。对 $0\le k\le\min(m,n)$：

* **可容许层** $\mathcal A_k:=\bigl\{R:\ \operatorname{rank}B(R)=k,\ \operatorname{rank}\begin{bmatrix}\mathcal LA\\B(R)\end{bmatrix}=k\bigr\}$
  （第一条定法秩、第二条就是 $(5a)$）；
* $\Delta_k(R)$：$Q_{\mathcal L}(\lambda)$ 的全部 $k\times k$ 子式的 gcd（$k=0$ 时约定为 $1$，$\mathcal A_0$ 上 $(5b)$ 自动成立）。

### Theorem 2（可容许层上"谱可行"是构造集）

对每个 $k$，
$$\mathcal C_k:=\bigl\{R\in\mathcal A_k:\ \Delta_k(R)\in\mathbb C^\times\bigr\}$$
是 $\mathbb C^{(q-r)\times n}$ 中的**构造集**。

*证明*：
1. $\mathcal A_k$ 是构造集：$\{\operatorname{rank}B\le k\}$ 与 $\{\operatorname{rank}[\mathcal LA;B]\le k\}$ 都是闭的（子式为零），
   与 $\{\operatorname{rank}B\ge k\}$（即 $\{\le k-1\}$ 的补）取交，得局部闭 ✓；
2. 在 $\mathcal A_k$ 上，$\Delta_k(R)\in\mathbb C^\times\iff\gcd(p_1,\dots,p_N)=1$（$p_i$ 为 $k$ 阶子式，
   $\deg\le k$）$\iff$ 存在乘子 $u_i$，$\deg u_i\le k-1$，使 $\sum u_ip_i=1$（**T1**，$D=k-1$）；
3. 把 $u_i=\sum_{j<k}u_{ij}\lambda^j$ 代入并匹配 $\lambda^j$ 的系数，得**线性系统** $M(R)u=b$，
   其条目是 $R$ 的多项式、右端是常数向量的系数；
4. 该系统可解 $\iff\operatorname{rank}[M(R)\mid b]=\operatorname{rank}M(R)$——秩条件，故是构造集 ✓。
5. $\mathcal C_k=\mathcal A_k\cap\{\text{该系统可解}\}$，两个构造集之交 ✓。$\square$

### Theorem 3（有限分层判定描述）

$$\boxed{\ \mathrm{FEAS}=\bigcup_{k=0}^{\min(m,n)}\mathcal C_k\ }$$
且每项 $\mathcal C_k$ 上法秩恒为 $k$、判据是**固定尺寸**的行列式条件。

*证明*：$R$ 可行 $\iff(5a)+ (5b)$；$(5a)\iff R\in\mathcal A_k$（某个 $k$）；$(5b)\iff\Delta_k\in\mathbb C^\times$（在 $\mathcal A_k$ 上，
因 $h=k$ 由 $\operatorname{nrank}=\operatorname{rank}B$ 给出）；故并集即 FEAS ✓。$\square$

### 三个必要的限定

1. **域**：$R$ 取**实数**（观测器问题的原意），$\lambda$ 取复数。于是只得到"**实构造集**"，
   判定仍是实代数问题；复情形（$R\in\mathbb C^{\cdot}$）才有 $\Delta_k\in\mathbb C^\times$ 的纯构造性陈述。
   **两种情形分开写**（专家第七轮 §2.2）。
2. **规模**：$\mathcal C_k$ 的描述规模 $\sim N(D+1)=kN$，$N=\binom{m}{k}\binom{n}{k}$；
   在中间层指数大 ⟹ 这是**结构性**定理，**不**给出多项式算法。
3. **不是硬度结论**：构造性**不**蕴含"比 $\exists\mathbb R$ 容易"；NP-hardness 仍是有效目标（专家 §3）。
'''
if 'T2 / T3：可容许层上的构造性定理' not in s:
    k = s.find('## 有界次数 Bézout 引理')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.8 已加 T2/T3 定理')
