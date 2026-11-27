import io, os, shutil
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 专家第十二轮裁决：降阶铅笔 Bézout 定理**通过**，两处必改

### 1. 选定列的**正确构造**（替代我的 $J\subseteq\{1..\omega\}$，那是平凡的）

取 $S\subseteq\{1,\dots,k\}$、$|S|=\omega$，使 $U(R):=H(R)_{[:,S]}\in\mathbb C^{q\times\omega}$ 满列秩；令
$$G(R):=H_A(R)_{[:,S]} .$$
由 $\operatorname{rank}H=\omega$，每个列向量都可唯一表为 $U$ 的列的组合，故存在唯一的 $V(R)^{\mathsf T}\in\mathbb C^{\omega\times k}$ 使
$$H=UV^{\mathsf T},\qquad V^{\mathsf T}_{[:,S]}=I_\omega .$$
再由 $\ker H\subseteq\ker H_A$ 逐列推得
$$\boxed{H_A=GV^{\mathsf T}}$$
（对列 $j$：$H(e_j-E_Sv_j)=0$ ⟹ $H_A(e_j-E_Sv_j)=0$ ⟹ $H_{A[:,j]}=Gv_j$）。

**关键推论**：$V^{\mathsf T}_{[:,S]}=I_\omega$ ⟹ $P_{[:,S]}=\lambda U-G=P_{\rm red}$
——**降阶铅笔就是原铅笔的选定列**，无需 $V$ 的显式形式（$V$ 对 $R$ 只是**有理**的，不是仿射）。

### 2. $M_\omega$ 的条目是**次数 $\omega$ 的多项式**，不是线性的

我写"$M_\omega(R)$ 的条目对 $R$ 线性"——**错**：$p_i$ 的 $\lambda$-系数是 $R$ 的**$\omega$ 次**多项式。
但最终界 **$2\omega^2$ 仍正确**（$s$ 阶子式次数 $\le s\cdot\omega$，$s\le2\omega$）。

### 3. **$4\omega^2$ 不必要**，删掉

在固定归一化列图卡上，选定列因子是 $I_\omega$、$P_{\rm red}=\lambda U-G$ 的条目**仿射**，故相关界就是
$$\boxed{\deg_R\le 2\omega^2}$$
（$4\omega^2$ 只在"保留全部未降阶子式且用任意因子坐标"时才是粗糙界，本项目不用。）

### 4. 专家给的定稿形态（接受）

> 固定 $S$、$U=H_{[:,S]}$、$G=H_{A,[:,S]}$、$H=UV^{\mathsf T}$、$H_A=GV^{\mathsf T}$、$V^{\mathsf T}_{[:,S]}=I_\omega$；
> $P_{\rm red}=\lambda U-G$（$q\times\omega$，**仿射**）；$N=\binom{q}{\omega}$ 个极大子式；四条件等价；
> 坏集 $=\{\operatorname{rank}[M|b]>\operatorname{rank}M\}$（**精确**）+ 秩分层构造集；$\deg_R\le2\omega^2$；
> $\omega=0$ 单列。

### 5. 它**不**解决的事（专家明确）

* 完整参数空间可能需**多个列图卡** $S$；
* 秩 $\omega$ 的观测器轨迹可能**可约**；
* 固定行 $L_0$ 限制哪些 $(U,G)$ 可出现；
* **多项式时间采样器**未构造；
* 构造性描述**不**推出 $\mathrm{DEC}\in\mathrm{RP}$。

**状态**：本条（降阶铅笔 Bézout 定理）经专家核验**通过**，可作为论文的独立命题；
两处必改（选定列构造、条目次数）已在本节写入。
'''
if '专家第十二轮裁决' not in s:
    k = s.find('## L7 的**独立陈述与完整证明**')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录第十二轮裁决')

src = 'workspace/for_expert/38_reduced_bezout - answer.md'
dst = 'workspace/for_expert/archive/38_reduced_bezout-answer.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('38 号答复已归档')
