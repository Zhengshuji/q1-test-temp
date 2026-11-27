import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 用左逆证书重做编码（规模与次数都变小）

### 1. 证书系统（$X$ 的次数界 $2\omega-2$）

$$X(\lambda)=\sum_{j=0}^{2\omega-2}X_j\lambda^j,\qquad X(\lambda)(\lambda U-G)=I_\omega .$$
匹配 $\lambda^0,\dots,\lambda^{2\omega-1}$ 的系数得 $2\omega$ 个**矩阵**方程
$$-X_0G=I_\omega,\qquad X_{j-1}U-X_jG=0\ (1\le j\le2\omega-2),\qquad X_{2\omega-2}U=0 .$$
未知量：$(2\omega-1)\omega q$ 个标量；这些都是 $(U,G)$ 的**双线性**表达式。

### 2. 一处我差点写错的自查（重要）

我一度"推出"：由 $X_{2\omega-2}U=0$ 与 $U$ 满列秩得 $X_{2\omega-2}=0$，再归纳得 $X=0$，
与 $-X_0G=I_\omega$ 矛盾——**这个归纳是错的**：
$$X_jU=0\ \text{只说明 }X_j\ \text{在}\ \operatorname{im}U\ \text{上为零，不说明 }X_j=0$$
（$U$ 只是列满秩，不是可逆方阵）。反例：$P=\binom{\lambda}{-1}$（$q=2,\omega=1$）、$X=(0,-1)$ 为常数，
$XU=0$ 而 $XG=-1$，证书成立 ✓。**已记下，避免写进文档。**

### 3. 规模与次数（对比旧编码）

| 项 | 子式 + Bézout（旧） | **左逆证书（新）** |
|---|---|---|
| 未知量 | $N\omega$，$N=\binom{q}{\omega}$ | $(2\omega-1)\omega q$ —— **多项式** |
| 方程 | $2\omega$ 标量 | $2\omega$ **矩阵**（$=\omega q$ 标量级/条） |
| 系数对 $R$ 的依赖性 | $p_i$ 的 $\lambda$-系数，次数 $\omega$ | $U,G$ 的条目，**次数 1** |
| 坏集的次数界 | $\deg_R\le2\omega^2$ | $\deg_R\le\boxed{2\omega}$（子式阶 $\le2\omega$、条目次数 1） |

**结论**：左逆证书同时把**规模**从指数降到多项式、把**次数**从 $2\omega^2$ 降到 $2\omega$。
Stage 1 / T2 / T3 中关于 $N_{\min}=\binom{m}{h}\binom{n}{h}$ 与"中间层指数"的讨论**应据此更新**：
那个瓶颈只在"逐子式 Bézout"编码下存在，在证书编码下消失。

### 4. 于是复杂度图景重写

* 可行集（每个层-图卡）= "线性系统的秩比较"成立处 ⟹ **构造集**；坏集**闭**（闭性定理照旧）；
* **$\mathscr C$ 是线性空间**（Prop 2）⟹ **均匀采样容易**（此前"采样器未构造"的障碍消失一半）；
* 剩下的障碍只有两条：
  1. **图卡与分量的覆盖**（$\sum_\omega\binom{k}{\omega}$ 个字图卡；不可约分量的分解）；
  2. **实点**（实版本需实点稠密，Stage 3.5 的判据）；
* 因此"单侧随机判定"现在有了**多项式规模证书 + 线性相容空间 + 低次（$2\omega$）**三重支撑；
  但**仍不**等于 $\mathrm{DEC}\in\mathrm{RP}$——因为第 1 条（覆盖）没有多项式界、第 2 条未解决。
'''
if '用左逆证书重做编码' not in s:
    k = s.find('## 专家第十四轮：左逆证书')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已加左逆证书编码重做')
