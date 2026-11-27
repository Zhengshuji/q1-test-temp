import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 定理（RAZE ⟺ DEC，独立陈述；**含 $\omega=0$**）

### 定义

**观测器数据** $(A,C,L_0,q)$；$\mathcal L(R)=\begin{bmatrix}L_0\\R\end{bmatrix}$、$K=\ker[C;CA]$、$k=\dim K$、
$N_K$ 为 $K$ 的基（$n\times k$ 满列秩）、$h=\operatorname{rank}[\mathcal L;CA;C]$。
$$\mathrm{DEC}(q):\quad \exists R\in\mathbb C^{(q-r)\times n}:\ (5a)\wedge(5b).$$

**RAZE（由观测器数据诱导）**：$\exists R$ 与 $\omega\in\{0,1,\dots,k\}$ 使
1. $\operatorname{rank}H(R)=\omega$，其中 $H=\mathcal L(R)N_K$、$H_A=\mathcal LA(R)N_K$；
2. $\ker H(R)\subseteq\ker H_A(R)$；
3. 取列图卡 $S\subseteq\{1..k\}$、$|S|=\omega$、$H_{[:,S]}$ 满列秩，令 $U=H_{[:,S]}$、$G=H_{A,[:,S]}$，
   则 $\lambda U-G$ 的全部 $\omega$ 阶子式的 gcd 为**非零常数**；$\omega=0$ 时此条**空洞、自动成立**。

### 定理
$$\boxed{\ \mathrm{DEC}(q)\iff\mathrm{RAZE}(q)\ }$$

### 证明

**(⇒)** 取满足 $(5a),(5b)$ 的 $R$，令 $\omega=\operatorname{rank}H(R)$。
* 条件 1 按定义 ✓
* 条件 2：$(5a)\iff\ker H\subseteq\ker H_A$（恒等式；Lean：`B36FiveA.ker_inf_le_iff_restrict`）✓
* 条件 3：$\omega=0$ 时自动；$\omega>0$ 时由 **L7**（专家已核验）得"无有限秩降 $\iff$ gcd 常数"；
  再由第十二轮引理 $P_{[:,S]}=P_{\rm red}=\lambda U-G$ 与 $\operatorname{rank}P=\operatorname{rank}P_{\rm red}$
  （$V^{\mathsf T}$ 行满秩）把判据搬到降阶铅笔 ✓

**(⇐)** 取满足条件 1–3 的 $(R,\omega)$。
* $(5a)$：由条件 2 + 恒等式 ✓
* $(5b)$：由 **(12)**，$\dim\ker Q_{\mathcal L}(\lambda)=\dim D+\dim\ker P_K(\lambda)$（$D=K\cap\ker\mathcal L$），
  故 $(5b)\iff\ker P_K(\lambda)$ 维数恒定 $\iff\Phi_K$ 在 $W_K$ 上无不变线；
  而条件 3（L7 的降阶形式）恰好说"无有限秩降"，即 $\operatorname{rank}(\lambda U-G)=\omega$ 对一切 $\lambda$；
  由 $\operatorname{rank}P=\operatorname{rank}P_{\rm red}$ 得全铅笔无秩降，再由 L7 与 (12) 得 $(5b)$ ✓
  （$\omega=0$：$H=H_A=0$ ⟹ 条件 2 自动；由 L7 的 $\omega=0$ 分支 $(5b)$ 自动成立 ✓）

### 依赖清单（每一项的状态）

| 依赖 | 状态 |
|---|---|
| $(5a)\iff\ker H\subseteq\ker H_A$ | ✅ **Lean**（`ker_inf_le_iff_restrict`）|
| (12) 集合层 | ✅ **Lean**（`l4_ker_fiber`）；"$+\dim D$"纸面（秩-零化度）|
| L7（降阶判据，含 $\omega=0$） | ✅ **专家核验通过** |
| $P_{[:,S]}=P_{\rm red}$、$\operatorname{rank}P=\operatorname{rank}P_{\rm red}$ | ✅ **专家核验通过**（第十二轮）|

### 三点说明

1. **$\omega=0$ 必须在内**（专家强调）：否则无法排除"$H=0$ 而 $(5b)$ 自动成立"这一类可行解；
2. 本定理是**等价**而非归约：它只是把同一判定问题换成"降阶铅笔 + 秩分层"的语言，
   **不**含复杂度内容；
3. RAZE 的输入除观测器数据外还带 $(L_0N_K,L_0AN_K)$ 两个顶部块（由数据决定，不是自由参数）——
   这与可实现性引理（含固定行）的像刻画一致 ✓
'''
if '定理（RAZE ⟺ DEC，独立陈述' not in s:
    k = s.find('## 可实现性**含固定行**的精确版本')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已加 RAZE ⟺ DEC 定理')
