import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 中心定理（无图卡、实系数）的证明：$\exists R\iff$(A)+(B) 有实解

**设定**：$A,C,L_0$ 实；$R\in\mathbb R^{(q-r)\times n}$；$H=\mathcal L(R)N_K$、$H_A=\mathcal LA(R)N_K$；
固定 $\omega\in\{1,\dots,\min(q,k)\}$；$P(\lambda)=\lambda H-H_A$。

**系统 (A)+(B)**
$$\text{(A)}\ \ H(R)=UV,\quad H_A(R)=GV,\quad JU=I_\omega,\quad VZ=I_\omega,
\qquad
\text{(B)}\ \ P(\lambda)Y(\lambda)P(\lambda)=P(\lambda),\ \deg Y\le2\omega-2,$$
未知量 $U\in\mathbb R^{q\times\omega}$、$V\in\mathbb R^{\omega\times k}$、$G\in\mathbb R^{q\times\omega}$、
$J\in\mathbb R^{\omega\times q}$、$Z\in\mathbb R^{k\times\omega}$、$Y_j\in\mathbb R^{k\times q}$（$j<2\omega-1$），以及 $R$。

**定理** $\omega\ge1$ 时：
$$\exists R\in\mathbb R^{(q-r)\times n}\ \text{使}\ (5a)\wedge(5b)\wedge\operatorname{rank}H(R)=\omega
\quad\iff\quad\text{(A)+(B) 有实解}.$$

### 证明

**(⇒)** 取这样的 $R$。由 $(5a)\iff\ker H\subseteq\ker H_A$，$H_A$ 分解为 $H_A=G_0H$；
又 $\operatorname{rank}H=\omega$，取因子化 $H=UV$（$U$ 满列秩、$V$ 满行秩，例如用列图卡 $V_{[:,S]}=I_\omega$）⟹
$H_A=GV$（$G:=G_0U$）✓。$U$ 满列秩 ⟹ $\exists J$：$JU=I_\omega$；$V$ 满行秩 ⟹ $\exists Z$：$VZ=I_\omega$ ✓。
$(5b)$ + L7 ⟹ $P$ 的 $\omega$ 阶子式 gcd 为**非零实常数**（实系数即可，因非实根成对出现 ⟹ 实二次因子整除全部子式）⟹
由广义逆/左逆定理（对因子 $P_1$ 用）$\exists Y$ 使 $PYP=P$，且**可选取 $\deg Y\le2\omega-2$**
（$Y=\sum_I u_I\operatorname{adj}(P_I)E_I$，$\deg u_I\le\omega-1$、$\deg\operatorname{adj}\le\omega-1$）。全部数据都是实的 ✓

**(⇐)** 取 (A)+(B) 的实解。
1. **秩**：$JU=I_\omega$ ⟹ $U$ 单射；$VZ=I_\omega$ ⟹ $V$ 满射。故 $\operatorname{rank}H=\operatorname{rank}(UV)=\omega$
   （$\le\min=\omega$，且 $UVZ=U$ ⟹ $\ge\operatorname{rank}U=\omega$）✓
2. **$(5a)$**：$x\in\ker H$ ⟹ $UVx=0$ ⟹ $Vx\in\ker U=0$ ⟹ $H_Ax=GVx=0$ ⟹ $\ker H\subseteq\ker H_A$ ✓（再用恒等式）
3. **法秩**：$P=(\lambda U-G)V$，$V$ 满射 ⟹ $\operatorname{rank}P(\lambda)\le\omega$；取 $\lambda$ 使 $\lambda U-G$ 满列秩
   （在 $\mathbb R$ 上稠密）⟹ $\operatorname{nrank}P=\omega$ ✓
4. **无有限秩降**：由 (B)（$PYP=P$ 为多项式恒等式）与 $\operatorname{nrank}P=\omega$，套**广义逆定理**得
   $\gcd\{\omega\text{ 阶子式}\}\in F^\times$ ⟹ 由 **L7** 得 $(5b)$ ✓

$$\square$$

### 这条定理做了什么

* "$(5a)$" ⟸ (A) 的两条满秩条件（**不需要**图卡）；
* "$\operatorname{rank}H=\omega$" ⟸ 同两条；
* "$(5b)$" ⟸ (B)（广义逆证书）；
* **全部变量实、方程多项式次数 $\le2$（对 $(R,U,V,G,J,Z,Y)$ 联合双线性/线性）**，规模 $(2\omega-1)\omega q+O(\omega^2+qr)$ ✓

**未解决的（仍是）**：(A)+(B) 的**判定复杂度**；$\omega$ 遍历 $\{0..k\}$ 时的**层数**（$k+1$，多项式 ✓，
这一点本轮澄清：层本身不是问题，问题在图卡/分量——而 (A)+(B) 已无图卡）；
实点稠密在 (A)+(B) 表述下**不再需要**（因为 (A)+(B) 本身就是实方程组）✓ —— 这是相对 Stage 3.5 的一个实质简化。
'''
if '中心定理（无图卡、实系数）的证明' not in s:
    k = s.find('## 专家第十五轮：**广义逆证书**')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已加中心定理证明')
