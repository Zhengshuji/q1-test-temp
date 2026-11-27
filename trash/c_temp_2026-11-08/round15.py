import io, os, shutil
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 专家第十五轮：**广义逆证书** —— 图卡覆盖可从**存在性表述**中完全去掉

### 1. 核心：广义逆恒等式（专家给的，比我的 $P_1R$ 好）

$$\boxed{P(\lambda)\,Y(\lambda)\,P(\lambda)=P(\lambda),\qquad \deg Y\le2\omega-2}$$
（$P=\lambda H-H_A$，$Y\in F[\lambda]^{k\times q}$）。在正确的法秩假设下，此式**等价于**"无有限秩降"，
且**不需要选列图卡、不需要枚举极大子式**。

**我的 $P_1R$ 提法不够**（专家指出）：$P=P_1R$ 还需 $R$ **处处满行秩**，否则不保证 $\operatorname{rank}P=\omega$；
广义逆没有这个问题。

### 2. 三处更正

1. **不是"线性"而是"双线性"**：$X_jU$、$X_jG$ 是关于**联合变量** $(R,X)$ 的双线性表达式 ⟹
   证书方程在 $(R,X)$ 上**次数 $\le2$**，但**仍多项式规模**（未知量 $(2\omega-1)\omega q$）；
2. **次数界 ≠ 几何次数**：$\deg_\lambda$ 或证书的次数界**不能**直接当作坏集的**几何次数**界，需另证；
3. $P_1R$ 需补 $R$ 满行秩（见上）。

### 3. 可选的**无图卡**拆分（专家确认正确，但第二项建议用广义逆）

$$(5b)\iff\bigl[\text{全部 }(\omega+1)\text{ 阶子式恒零}\bigr]\wedge\bigl[\omega\text{ 阶子式无公共有限根}\bigr]$$
* 在他的问题里**第一项自动成立**（由 $(5a)$ 与 $\operatorname{rank}H=\omega$，因 $P=(\lambda U-G)V$ 内维 $\omega$）；
* 一般 $P$ 时第一项非冗余（法秩可能 $<\omega$，此时"零族的 gcd"是 $0$ 而非单位元）。
* **推荐的可判定形式**：$\operatorname{nrank}P=\omega\ \wedge\ PYP=P$（后者用广义逆）✓

### 4. **实/复**：全程可在 $\mathbb R$ 上做

对**实**多项式矩阵 $P$，以下等价：① $P(\lambda)$ 对一切 $\lambda\in\mathbb C$ 秩 $\omega$；
② 极大子式无公共**复**根；③ 它们在 $\mathbb R[\lambda]$ 中的 gcd 为非零常数；④ $\exists Y\in\mathbb R[\lambda]^{k\times q}$ 使 $PYP=P$。
（②⟹③ 用"非实公共根成对出现，对应实二次不可约因子整除所有子式"。）
⟹ **实综合问题可全程用实系数**，即使谱参数取复——这对 $\exists\mathbb R$ 上界讨论很重要。

### 5. 专家建议的**中心定理**（下一阶段的目标）

固定 $q$ 与 $\omega$，引入存在量 $U\in\mathbb R^{q\times\omega}$、$V\in\mathbb R^{\omega\times k}$、$G\in\mathbb R^{q\times\omega}$、
$J\in\mathbb R^{\omega\times q}$、$Z\in\mathbb R^{k\times\omega}$，施加
$$\text{(A)}\quad H(R)=UV,\quad H_A(R)=GV,\quad JU=I_\omega,\quad VZ=I_\omega$$
（编码 $\operatorname{rank}H=\omega$ 与 $\ker H\subseteq\ker H_A$），再令
$$Y(\lambda)=\sum_{j=0}^{2\omega-2}Y_j\lambda^j,\qquad\text{(B)}\quad
\bigl(\lambda H(R)-H_A(R)\bigr)Y(\lambda)\bigl(\lambda H(R)-H_A(R)\bigr)=\lambda H(R)-H_A(R).$$
**定理（待证/待核）**：$\omega>0$ 时，存在实 $R$ 满足 $(5a),(5b)$ 与秩条件 $\iff$ (A)+(B) 有实解。

**意义**：这把"$\exists$ 图卡 + $\exists$ 分量"从**存在性表述**里彻底去掉；图卡/分量/实点稠密只留给
"几何分析"（generic feasibility、坏集几何、不可约分量、实点密度）。

### 6. 仍未解决的（专家明确）

* 秩 $\omega$ 层的**不可约性**未证；不同不可约分量可能需要不同图卡；
* **图卡数的多项式界**没有依据（他明确建议**不要**把它当作复杂度表述的前提）；
* **多项式时间判定**未建立；
* 实点稠密仍未解决。
'''
if '专家第十五轮：**广义逆证书**' not in s:
    k = s.find('## 用左逆证书重做编码')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已加广义逆证书与中心定理')

src = 'workspace/for_expert/41_certificate_and_cover - answer.md'
dst = 'workspace/for_expert/archive/41_certificate_and_cover-answer.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('41 号答复已归档')
