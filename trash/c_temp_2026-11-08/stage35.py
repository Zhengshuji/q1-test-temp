import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## Stage 3.5：实点稠密性（专家优先级 3）

### 1. 要证的是什么

复结论（Prop A/B/C）说的是 $\mathcal B_{\mathbb C}\subsetneq U_{\mathbb C}$；要推出**实**可行，需要
$$\mathcal F_{\mathbb C}=U_{\mathbb C}\setminus\mathcal B_{\mathbb C}\ \text{非空开稠密}\ \Longrightarrow\ \mathcal F_{\mathbb C}\cap U(\mathbb R)\ne\varnothing .$$
充分条件：$U(\mathbb R)$ 在 $U_{\mathbb C}$ 中 **Zariski 稠密**（专家 §5.2）。

### 2. 一条标准判据（本项目可直接用）

**事实**（实代数几何的标准结论）：若不可约实代数集 $U$（定义在 $\mathbb R$ 上）有一个**非奇异实点**，
则 $U(\mathbb R)$ 在 $U$ 中 Zariski 稠密。

**本项目的情形**：所有定义多项式（$H=\mathcal L N_K$、$H_A=\mathcal L AN_K$、$\det H_{T,S}$、$(5a)$ 的秩条件）
的系数都是**有理数**（$A,C,L_0,N_K$ 有理），故每个层-图卡都定义在 $\mathbb R$ 上 ✓。
于是"实点稠密"的检验退化为：**在每个不可约分量上找到一个非奇异实点**。

### 3. 在 Stage 2 的实例上核对

数据：$C=e_1^{\mathsf T}$、$L_0=e_2^{\mathsf T}$、$A$ 如 Stage 2、$k=q=2$；$\omega=1$ 层 = 超平面 $\{r_3=0\}$。

* 图卡：$S=\{1\}$（$H$ 的第 1 列 $=(1,r_2)\ne0$ ✓）、$T=\{1\}$（$1\times1$ 子式 $=1\ne0$ ✓）；
* 该图卡 = $\mathbb R^4$ 中的**线性子空间** $\{r_3=0\}$（维 3），显然不可约有大量实点；
* 取实点 $R=(0,1,0,1)$：$\det H_{T,S}=1\ne0$ ✓（非奇异），且**可行**（Stage 2 已用 `consistency_checks` 验证）⟹
  该分量的实点稠密成立，**且可行集含实点**（直接验证，不需要稠密性）。

### 4. 一般情形的诚实评估

* 图卡由"秩条件 + 开条件"定义 ⟹ 通常是**不可约**的（秩条件在层内是恒等式，开条件不切割）；
  真正可能的不可约分解发生在 $(5a)$（秩等式）与 $\operatorname{rank}H=\omega$ 的**交集**上；
* 但**不**能排除"实点稀少"的退化分量（专家给的 $x^2+y^2=0$ 型）；
  本项目是否需要这类检验，取决于 $A,C,L_0$ 是否会产生"实点少"的层-图卡——**未做系统检查**；
* 因此：**逐层-图卡检验非奇异实点**是可执行的步骤，但目前只在个别实例上做过。

### 5. 结论与状态

* Stage 2 的实例：实点稠密 ✓（线性图卡，且可行点已显式给出）；
* 一般情形：需对每个不可约分量找非奇异实点；这是"存在性 + Jacobi 秩"的检验，**弱于**一般实可行性，
  但仍不是多项式算法；
* **未做**：$n=4$、$p=1$ 的更大实例族上的系统检查；$(5a)$ 引起的分量分解。
'''
if 'Stage 3.5：实点稠密性' not in s:
    k = s.find('## Stage 3 定稿（专家第八轮）')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已加 Stage 3.5')
