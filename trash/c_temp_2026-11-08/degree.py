import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
### 6. 次数界（补上 RP 论证的缺口 ③）——用 **Bézout 矩阵**

**构造**：在层-图卡上，$p_1,\dots,p_N$（$N=\binom{q}{\omega}$）为 $\lambda$ 的次数 $\le\omega$ 的多项式，
系数是 $R$ 的**线性**函数（因为 $H_S,H_{A,S}$ 对 $R$ 仿射、子式是 $\omega$ 次）。

由 **T1**（有界次数 Bézout，$D=\omega-1$）：$\gcd$ 是单位 $\iff\exists u_i$，$\deg u_i\le\omega-1$，使
$$\sum_{i=1}^N u_i(\lambda)\,p_i(\lambda;R)=1 .$$
把 $u_i=\sum_{j=0}^{\omega-1}u_{ij}\lambda^j$ 代入、匹配 $\lambda^0,\dots,\lambda^{2\omega-2}$ 的系数，得**线性系统**
$$M(R)\,u=b,$$
* $u$ 有 $N\omega$ 个未知量；
* 方程 $2\omega-1$ 条；
* $M(R)$ 的条目是 $p_i$ 的 $\lambda$-系数 ⟹ 对 $R$ **线性**；
* $b$ 是常数向量（$1$ 的系数）。

于是
$$\text{坏}\iff M(R)u=b\ \text{不可解}\iff \operatorname{rank}[M(R)\mid b]>\operatorname{rank}M(R)
\iff \text{全部 } (2\omega-1)\text{ 阶子式 of }[M(R)\mid b]\ \text{为零}.$$
故**坏集被次数**
$$\boxed{\ \deg\le(2\omega-1)\cdot 1=2\omega-1\ }\quad(\text{对 }R\text{ 而言})$$
的多项式切出（$M$ 的条目对 $R$ 线性、$b$ 为常数）✓

**在秩参数化坐标 $(U,V)$ 下**（$H=UV^{\mathsf T}$，$q\times\omega$ 与 $k\times\omega$）：
$M$ 的条目对 $U$ 与对 $V$ 各是 $\omega$ 次 ⟹ 子式次数 $\le(2\omega-1)\omega$ ⟹ 总次数
$$\boxed{\deg\le 2\omega(2\omega-1)=O(\omega^2)\ \text{（对 }(U,V)\text{ 而言）}}$$

**结论**：Schwartz–Zippel 给出失败概率 $\le 2\omega(2\omega-1)/|\mathbb S|$，
于是**单侧随机判定**在 $\omega$ 固定时是多项式次数的 ✓ —— 缺口 ③ **已补**（在 Bézout 形式下）。

**仍存的限定**
* 需要图卡分母 $\det H_S\ne0$ 的清晰处理（在层上它恒非零，故可用局部化）；
* 采样的正确性（秩参数化是否覆盖层的不可约分量）仍需逐支检查；
* "$\mathcal B$ 的定义多项式"是 $[M|b]$ 的极大子式，其**公共零点集**恰是坏集（双向）✓。
'''
if '次数界（补上 RP 论证的缺口 ③）' not in s:
    k = s.find('### 5. 限定（必须写清）', s.find('逐层 RAZE 的复杂度初探'))
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已补次数界')
