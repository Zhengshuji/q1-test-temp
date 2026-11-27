import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## Stage 3 定稿（专家第八轮）：闭性定理、消元理想三情形、函数域 gcd 判据

上一节（Stage 3 初稿）的二分方向对，但**用错了"真理想"这个术语**。专家的更正与补充：

### 1. **闭性定理（Proposition A）**——坏集是 Zariski 闭的

在可容许层-图卡 $U$ 上（$\operatorname{rank}H_S=\omega$ 恒定），令 $p_1,\dots,p_N$ 为 $P_S=\lambda H_S-H_{A,S}$ 的
全部 $\omega$ 阶子式，齐次化为 $p_i^{\rm h}(R;\alpha,\beta)$（即 $\alpha H_S-\beta H_{A,S}$ 的对应子式）。

* **无穷远处无根**：$[\alpha:\beta]=[1:0]$ 时 $\alpha H_S-\beta H_{A,S}=H_S$，而 $\operatorname{rank}H_S=\omega$
  ⟹ 至少一个 $\omega$ 阶子式非零 ⟹ 齐次子式在无穷远处**不能**同时为零；
* 故关联簇 $\mathcal X=\{p_i^{\rm h}=0\ \forall i\}\subseteq U\times\mathbb P^1$ 是闭的，且其所有点的 $\beta\ne0$；
* 投影 $\mathrm{pr}:U\times\mathbb P^1\to U$ 是**proper**（$\mathbb P^1$ 射影）⟹ **闭映射** ⟹
  $$\boxed{\ \mathcal B_S=\mathrm{pr}(\mathcal X)\ \text{是}\ U\ \text{中的 Zariski 闭集}\ }$$
  且**恰好等于**有限 $\lambda$ 的公共根集（不是它的闭包）——这正是对"消元只给闭包"的疑问的答案
  （一般反例 $\langle R\lambda-1\rangle$ 的机制在这里被"首项满列秩"排除）。

### 2. **消元理想的三情形**（更正我的"真理想"错误）

设 $A$ 是图卡的坐标环（整环）、$J=\langle p_i\rangle\subseteq A[\lambda]$、$E=J\cap A$。则

| $E$ | $\mathcal B$ | 可行集 |
|---|---|---|
| $E=(0)$ | $\mathcal B=U$ | **空** |
| $0\ne E\ne A$ | 真闭子集 | **非空开稠密** |
| $E=A$ | $\mathcal B=\varnothing$ | 整个 $U$ |

**关键**：可行 $\iff E\ne(0)$，**不是**"$E$ 是真理想"——在整环里 $E=(0)$ 与 $0\ne E\ne A$ **都**是真理想，
但结论相反。等价地：**判投影 $\pi:\mathcal X\to U$ 是否 dominant**（不 dominant ⟺ 有可行点）。

### 3. **函数域 gcd 判据（Proposition C）**——最可算的形式

设 $F=\mathbb C(U)$ 为不可约图卡分量的函数域，$P_S(\lambda)\in F[\lambda]^{q\times\omega}$。则
$$\deg_{\lambda}\gcd_{F[\lambda]}\{\text{全部 }\omega\text{ 阶子式 of }P_S\}>0
\iff \mathcal B=U\ (\text{该分量全不可行});\qquad =0\iff \mathcal B\subsetneq U .$$
即**把"$\exists$ 参数"的族级问题化成"一个函数域上一次 gcd 的次数"**。

### 4. **不要枚举子式**：用多项式矩阵的**最大行列式因子**

$$\boxed{d_\omega(\lambda)=\gcd\{\text{全部 }\omega\text{ 阶子式}\}\ \sim\ \prod_{i=1}^{\omega}s_i(\lambda)}$$
（$s_i$ 为 Smith 不变因子）。故可用 Smith/Popov 形算法**避开 $\binom{q}{\omega}$ 个组合**。
限定：系数域是函数域 $F$，其算术本身可能昂贵；"$F$ 上的多项式时间"≠"二进制位复杂度"。

### 5. **复 ≠ 实**（重要限定）

上面的闭性/二分是**复**的。$R$ 是**实**变量，故
* **单向**：实可行 ⟹ $\mathcal B_{\mathbb C}\ne U_{\mathbb C}$；
* **反向需要实点稠密**（例如某分量有不奇异实点 ⟹ 实点 Zariski 稠密 ⟹ 可推）；
* 反例（专家给）：$x^2+y^2=0$ 的复维数是 1，实点只有原点——复开稠密**不**保证实可行。

### 6. 更正后的 $q_{\min}$ 形式

$$q_{\min}=\min\{q:\ \exists\omega,\ S,\ \nu:\ (U_{\omega,S,\nu}\setminus\mathcal B_{\omega,S,\nu})(\mathbb R)\ne\varnothing\},$$
其中 $U_{\omega,S,\nu}$ 是**可容许**层-图卡的**不可约分量**，$\nu$ 是分量指标。
若实点稠密成立，末条可简化为 $\mathcal B_{\omega,S,\nu}\subsetneq U_{\omega,S,\nu}$。

### 7. 专家给的优先级

1. **证闭性定理**（$\mathbb P^1$ 紧化；已在上文给出）——**做掉**；
2. **导出函数域 gcd 判据**——**做掉**（Proposition C）；
3. **解决实点问题**（实点是否稠密）——未做，**关键缺口**；
4. **复杂度**（先研究"仿射矩形铅笔的一般判"的硬度，再看能否嵌入本族）——未做。
'''
if 'Stage 3 定稿（专家第八轮）' not in s:
    k = s.find('## Stage 3：与企业级候选问题的对照')
    assert k > 0
    s = s[:k] + SEC + '\n## （以下为 Stage 3 初稿，已被上节取代；"真理想"的表述是错的）\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已加 Stage 3 定稿')
