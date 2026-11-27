import io, os, shutil
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 专家第十六轮：(B) 是**三次**不是二次 —— 改用降阶铅笔的 (B')

### 1. 更正：(B) 的次数

$PYP=P$ 中 $P$ 对 $R$ **仿射**、$Y$ 对自身系数**线性** ⟹ 系数方程含 $R_iR_j(Y_\ell)_{ab}$ ⟹ **三次**。
（标量例：$(\lambda h-a)y(\lambda h-a)$ 对 $h$ 二次、对 $y$ 线性 ⟹ 总次数 3。）
故我写的"次数 $\le2$"**错**。

### 2. 修复：换成降阶铅笔的左逆证书 (B')

由 (A)：$P=(\lambda U-G)V$、$V$ 满行秩 ⟹ $\operatorname{rank}P(\lambda)=\operatorname{rank}(\lambda U-G)$。令
$$S(\lambda):=\lambda U-G\in\mathbb R[\lambda]^{q\times\omega},\qquad
\text{(B}'\text{)}\quad X(\lambda)S(\lambda)=I_\omega,\quad \deg X\le2\omega-2,\quad X_j\in\mathbb R^{\omega\times q}.$$
$S$ 对 $(U,G)$ **仿射**、$X$ 对自身系数**线性** ⟹ **(B') 对联合变量双线性，次数 $\le2$** ✓

### 3. 更正后的定理（专家给的定稿形态）

**Theorem（无图卡二次证书）** 固定 $\omega\ge1$，以下等价：
1. $\exists$ 实 $R$ 使 $(5a)$、$(5b)$、$\operatorname{rank}H(R)=\omega$；
2. $\exists$ 实 $R,U,V,G,J,Z$ 与实多项式矩阵 $X=\sum_{j<2\omega-1}X_j\lambda^j$ 使
   $$H(R)=UV,\quad H_A(R)=GV,\quad JU=I_\omega,\quad VZ=I_\omega,\quad X(\lambda)(\lambda U-G)=I_\omega .$$

*证明*（专家）：(⇒) 用第十六轮 Q1 的因子化 + 降阶判据 + 多项式左逆定理；
(⇐) $JU=I$、$VZ=I$ 给两条满秩 ⟹ $\operatorname{rank}H=\omega$；$Hx=0\Rightarrow Vx=0\Rightarrow H_Ax=0$ ⟹ $(5a)$；
(B') ⟹ $\operatorname{rank}(\lambda U-G)=\omega$ 且 $V$ 满射 ⟹ $\operatorname{rank}P(\lambda)=\omega$ ⟹ $(5b)$ ✓

### 4. 三个确认（专家）

* **Q1**：$H_A=G_0H$ 的因子化与 $G=G_0U$ ✓（他建议记法上 $G_0$ 只用于证明、$G$ 留给 (A) 的未知量）；
* **Q2**：法秩 $\omega$ **由 (A) 单独推出**（取 $\det U_{I,:}\ne0$ 的那个 $\omega$ 阶子式，$\det(\lambda U_{I,:}-G_{I,:})$ 是 $\omega$ 次非零多项式 ⟹ 有实根 ⟹ 该 $\lambda$ 处满列秩），**不需 (B)** ✓；
* **Q3**：**实 gcd 步正确**——共同根 $\alpha$ 若实取 $\lambda-\alpha$，若非实取 $(\lambda-\alpha)(\lambda-\bar\alpha)$，都是**实**非定常公因子 ⟹
  $\gcd_{\mathbb C}\in\mathbb C^\times\iff\gcd_{\mathbb R}\in\mathbb R^\times$ ✓（关键是"公共根"而非"某个子式的根"）

### 5. 决策问题的正式命名（专家建议）

$$\mathrm{REAL\text{-}AUG}(q):\ \exists R\in\mathbb R^{(q-r)\times n}\ \text{使}\ (5a)\wedge(5b);\qquad
\mathrm{REAL\text{-}AUG}_\omega(q):\ \text{同上并}\ \operatorname{rank}H(R)=\omega,$$
$$\mathrm{REAL\text{-}AUG}(q)\iff\bigvee_{\omega=0}^{\min(q,k)}\mathrm{REAL\text{-}AUG}_\omega(q),$$
$\omega=0$ 单独陈述。**固定 $\omega$ 的每个分支都是多项式规模的二次方程组** ⟹ $q1$ 的复杂度 = 这个析取的判定复杂度。
'''
if '专家第十六轮：(B) 是**三次**不是二次' not in s:
    k = s.find('## 中心定理（无图卡、实系数）的证明')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录第十六轮更正')

src = 'workspace/for_expert/42_central_theorem - answer.md'
dst = 'workspace/for_expert/archive/42_central_theorem-answer.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('42 号答复已归档')
