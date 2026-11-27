import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## **撤回**：Bézout 系统的方程数与"全部极大子式为零"的刻画（专家第十轮）

上一节（"逐层 RAZE …次数界"）有两处**硬错**，已被专家逐条指出：

### 1. 方程数是 $2\omega$，不是 $2\omega-1$

$\deg\bigl(\sum_i u_ip_i\bigr)\le(\omega-1)+\omega=2\omega-1$，故要匹配的系数是
$\lambda^0,\dots,\lambda^{2\omega-1}$，共 $\boxed{2\omega}$ 条方程，**我漏了最高次那一条**。
$\omega=1$ 的检验最清楚：$\sum u_i(a_i\lambda+b_i)=1$ 需要 $\sum u_ia_i=0$ **与** $\sum u_ib_i=1$ 两条；
只写一条会把大量不可解系统误判为可解。

故正确的系统是
$$M_\omega(R)\,u=b_\omega,\qquad M_\omega(R)\in\mathbb C^{2\omega\times N\omega},\quad b_\omega=(1,0,\dots,0)^{\mathsf T}.$$

### 2. "全部 $(2\omega-1)$ 阶子式 of $[M|b]$ 为零"**不**刻画不相容

不相容是 $\operatorname{rank}[M|b]>\operatorname{rank}M$，**不是** $\operatorname{rank}[M|b]<$(行数)。
反例：$\operatorname{rank}M=m-1,\ \operatorname{rank}[M|b]=m$ ⟹ 不相容但 $[M|b]$ 有非零 $m$ 阶子式；
反之 $\operatorname{rank}M=m-2,\ \operatorname{rank}[M|b]=m-1$ ⟹ 不相容但全部 $m$ 阶子式为零。

**正确刻画：秩分层构造集**
$$\mathcal B_\omega=\bigcup_{s=0}^{2\omega-1}\Bigl\{R:\ \operatorname{rank}M_\omega(R)=s,\ \operatorname{rank}[M_\omega(R)\mid b_\omega]\ge s+1\Bigr\}.$$
（"秩恰 $s$" = 全部 $(s{+}1)$ 阶子式为零 **且** 某个 $s$ 阶子式非零；"秩 $\ge s+1$" = 某个 $(s{+}1)$ 阶子式非零。）

**但**——秩比较式本身是**精确**的：$\mathcal B_\omega=\{R:\operatorname{rank}[M|b]>\operatorname{rank}M\}$ ✓
（线性系统相容性判据；不需要闭性定理）。

### 3. 次数界的更正

$M_\omega$ 有 $2\omega$ 行、条目对 $R$ 次数 $\le\omega$ ⟹ $s$ 阶子式次数 $\le s\omega$ ⟹ 均匀界
$$\boxed{\deg_R\le 2\omega^2}\quad(\text{我在上一节写的 }2\omega(2\omega-1)\text{ 因方程数错而不对})$$

### 4. 秩分解要**三个**因子

$H=UV^{\mathsf T}$ 只给 $H$；还需 $H_A=ZV^{\mathsf T}$（因为 $\ker H\subseteq\ker H_A\iff H_A=ZV^{\mathsf T}$）。
于是 $\lambda H-H_A=(\lambda U-Z)V^{\mathsf T}$，$(\omega\times\omega)$ 子式**分解**为
$\det((\lambda U-Z)_{I,:})\cdot\det(V_{J,:}^{\mathsf T})$。
在 $(U,V,Z)$ 上：每个子式对 $(U,Z)$ 次数 $\le\omega$、对 $V$ 次数 $\le\omega$ ⟹ 总次数 $\le2\omega$；
配合 $2\omega$ 阶子式 ⟹
$$\boxed{\deg_{(U,V,Z)}\le 4\omega^2}$$

### 5. 抽样对**固定行**不成立；RP 结论**未证**

* 可实现性引理是**无约束** $M$ 的；观测器 $M=[L_0;R]$ 的首 $r$ 行固定 ⟹ 随机 $(U,V,Z)$ 一般**不满足**
  $H_{1:r}=L_0N_K$、$(H_A)_{1:r}=L_0AN_K$ ⟹ 采样器**未构造**（$r=0$ 时可，$r>0$ 需专门的参数化）；
* 且需"用多项式个参数空间覆盖所有候选"，未做；分量分解无多项式界；
* 故**只能**断言**逐图卡的条件命题**（专家 §8 的形式），**不能**断言 $\mathrm{DEC}\in\mathrm{RP}$。

### 6. 若将来真证出 RP，正确的推论是 $\mathrm{NP}=\mathrm{RP}$（不是"不可能"）

$L$ 属 RP 且 NP-hard（确定性多项式多一归约）⟹ $\mathrm{NP}\subseteq\mathrm{RP}$，又 $\mathrm{RP}\subseteq\mathrm{NP}$ ⟹
$$\boxed{\text{NP-hard}\ \Longrightarrow\ \mathrm{NP}=\mathrm{RP}}$$
这是**条件性推论**，不是"$q1$ 非 NP-hard"的证明。

### 7. 专家给的核验优先级

1. **L7**（降阶判据）——几乎所有后续论证都依赖它，最该先形式化；
2. **闭性定理**（射影证明；Lean 化可能不如纸面经济）；
3. **Bézout 系统**（两条引理：有界次数 Bézout；恒等式 ⟺ 系数线性系统可解）——**不要**形式化错的极大子式式；
4. **可实现性（含固定行）**——要单独的"像 = 指定块"陈述；
5. **RAZE ⟺ DEC**（含 $\omega=0$ 层，必须显式包含）；
6. 逐层复杂度（$\omega=2$ 的"边界"不要轻言，需输入规模分析）。
'''
if '**撤回**：Bézout 系统的方程数' not in s:
    k = s.find('### 6. 次数界（补上 RP 论证的缺口 ③）')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录第十轮撤回与更正')
