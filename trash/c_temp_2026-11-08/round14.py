import io, os, shutil
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 专家第十四轮：左逆证书（**把子式枚举换成多项式规模编码**）+ 三处更正

### 1. **主要收获：多项式左逆定理**

**定理（多项式左逆）** 设 $P(\lambda)\in F[\lambda]^{q\times\omega}$、$q\ge\omega$、满列法秩。则
$$\gcd\{\text{全部 }\omega\text{ 阶子式 of }P\}\in F^\times
\iff\exists X(\lambda)\in F[\lambda]^{\omega\times q}:\ X(\lambda)P(\lambda)=I_\omega .$$

*证明*（专家给）
* (⇐) Cauchy–Binet：$XP=I_\omega$ 的每个条目是**极大子式的多项式组合** ⟹ 子式生成单位理想 ✓
* (⇒) 由有界次数 Bézout：$\sum_I u_Ip_I=1$、$\deg u_I\le\omega-1$；令 $P_I=E_IP$（方阵），则
  $\operatorname{adj}(P_I)E_IP=\det(P_I)I_\omega=p_II_\omega$，故
  $$X(\lambda):=\sum_I u_I(\lambda)\operatorname{adj}(P_I(\lambda))E_I
  \quad\text{满足}\quad X(\lambda)P(\lambda)=I_\omega,\qquad \boxed{\deg X\le2\omega-2}$$
  （$\operatorname{adj}(P_I)$ 的条目次数 $\le\omega-1$）✓

**编码规模（关键）**：取 $X=X_0+X_1\lambda+\cdots+X_{2\omega-2}\lambda^{2\omega-2}$，未知量为
$$\boxed{(2\omega-1)\omega q\ \text{个标量}}$$
——**多项式规模**，不再需要 $\binom{q}{\omega}$ 个子式！系数比较给 $2\omega$ 个**矩阵**方程
$$-X_0G=I_\omega,\qquad X_{j-1}U-X_jG=0\ (1\le j\le2\omega-2),\qquad X_{2\omega-2}U=0 .$$

**限定（专家明确）**：左逆证书只编码"无有限谱点"这一条；$U$ 的满列秩须**另加**（引入 $J$ 使 $JU=I_\omega$）。

**意义**：这把"精确编码"的规模从 $\binom{q}{\omega}$（中间层指数）降到 $O(\omega^2q)$——
**此前被当作瓶颈的规模问题消失了**。Stage 1 与 T2/T3 的规模讨论应据此更新。

### 2. 三处更正

1. **主从关系**：**Prop 2（精确像 $\ker T\subseteq\ker B$）应为主定理**，Prop 1（满射判据）作为其推论
   （专家：$\ker T\subseteq\ker B\iff B$ 通过 $T$ 分解，商空间的泛性质）；
2. **转置笔误**：$V\in\mathbb C^{\omega\times k}$ 时归一化是 $\boxed{V_{[:,S]}=I_\omega}$，我写成 $V^{\mathsf T}_{[:,S]}=I_\omega$ 是笔误；
3. **$\omega=1$ 的陈述要拆成两个问题**：
   * **问题 A**：秩一层是否**全部**坏（多项式恒等测试）；
   * **问题 B**：是否存在**一个**好点；
   二者**不同**。若层是**显式仿射参数化**，恒等测试可化为系数比较；若层只由秩条件**隐式**给出，
   恒等测试可能要算该层的理想/坐标环——**不**自动是普通线性代数。
   专家建议的措辞：
   > "对 $\omega=1$，候选的谱验证归结为检验 $\operatorname{rank}[u\ g]=2$；对**显式参数化**的仿射族，
   > 一般可行性可由"wedge 多项式是否恒零"判定；**一般**存在性仍是实代数判定问题，除非另有结构。"
4. $\omega\ge2$：**没有**理由声称 $\omega=2$ 是复杂度阈值。

### 3. CTS：把相容关系**放进输入**（专家建议的表述）

$$\mathrm{CTS}:\quad\text{给定 } H_0,H_{A,0}\ \text{与线性相容空间}\ \mathscr C\subseteq\mathbb R^{m\times k}\times\mathbb R^{m\times k},
\quad\text{问是否存在 }(B_1,B_2)\in\mathscr C\ \text{使 }\ker H\subseteq\ker H_A\ \text{且降阶铅笔无有限秩降};$$
其中 $H=\begin{bmatrix}H_0\\B_1\end{bmatrix}$、$H_A=\begin{bmatrix}H_{A,0}\\B_2\end{bmatrix}$，
$$\mathscr C=\{(B_1,B_2):\ B_1v+B_2w=0\ \forall(v,w)\in\ker T\}\quad(\text{由 Prop 2}).$$

**两个逻辑上独立的结果**（专家强调）：
1. **归约**：由观测器数据 $(A,C,L_0)$ 算出 $K,N_K,T$、固定顶部块与 $\ker T$ 的基 ⟹ 得 $\mathscr C$（用 Prop 2）；
2. **复杂度分析**：把 $\mathscr C$ 当输入，研究由此产生的多项式约束族（**不再提** $R$、$A|_K$、延拓论证）。

**注意（专家给的 caveat）**：若允许**任意**线性子空间 $\mathscr C$，CTS 可能包含"观测器造不出来"的族；
原始问题的 $\mathscr C$ 有特殊结构 $\mathscr C=\operatorname{im}\Theta$。故"CTS 的复杂度"与"$q1$ 的复杂度"之间还需
一步：**CTS 的硬度 ⟹ $q1$ 硬度**成立；**反向不**成立（除非证明 $\mathscr C$ 可任意化）。
'''
if '专家第十四轮：左逆证书' not in s:
    k = s.find('## 漏洞自查（全链条')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已加左逆证书与三处更正')

src = 'workspace/for_expert/40_fixed_rows_corrected - answer.md'
dst = 'workspace/for_expert/archive/40_fixed_rows_corrected-answer.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('40 号答复已归档')
