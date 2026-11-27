import io, os, shutil
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 专家第十八轮：可容许轨迹的正确几何 + **$\omega=1$ 的精确判据** + 五阶段修订计划

### 1. 正确的对象：可容许轨迹

$$\mathcal X_\omega=\Bigl\{R:\ \operatorname{rank}H(R)=\omega,\ \ \operatorname{rank}\begin{bmatrix}H(R)\\H_A(R)\end{bmatrix}=\omega\Bigr\}$$
（第二条等价于 $\operatorname{row}H_A\subseteq\operatorname{row}H$，即 $(5a)$。）
它是**局部闭行列式簇**，**不是**有限个仿射线性片之并。

*反例（专家给）*：$q=k=2$、$\omega=1$、$H=R$、$H_A=0$ ⟹ $\mathcal X_1=\{R\ne0,\ \operatorname{rank}R=1\}$，
其闭包是 $ad-bc=0$（不可约二次超曲面），**不**含于有限个真仿射子空间之并 ✓

### 2. 有用的替代：**固定行空间的纤维分解**

$\operatorname{Gr}(\omega,k)\ni S=\operatorname{row}H$：对固定 $S$，
$$\mathcal X_{\omega,S}=\{R:\ \operatorname{row}H(R)\subseteq S,\ \operatorname{row}H_A(R)\subseteq S\}$$
对 $R$ 是**仿射线性**条件，加上开条件 $\operatorname{rank}H=\omega$ ⟹
**纤维原理**：每个纤维是仿射线性子空间的相对开子集。且 $\mathcal X_\omega=\bigcup_{S}\mathcal X_{\omega,S}$。
（但 Grassmann 的标准有限图卡**不能**把整体化成有限仿射片——图卡里的方程仍是多项式的。）

### 3. 维数比较必须**逐分量**

$$\dim\mathcal B_\omega\ \text{vs}\ \dim\mathcal X_\omega\quad(\text{或逐不可约分量})$$
与 $\dim\mathscr R$ 比较**不够**（这正是我上一轮失败的原因）。

### 4. **新结果：$\omega=1$ 的精确判据**（专家给，极干净）

$\omega=1$ 时 $H=uv^{\mathsf T}$、$H_A=gv^{\mathsf T}$（$0\ne v$、$u,g\in\mathbb C^q$），故
$$\lambda H-H_A=(\lambda u-g)v^{\mathsf T}\ \Longrightarrow\ (5b)\iff\operatorname{rank}[u\ g]=2
\iff\boxed{\operatorname{rank}[H\ H_A]=2}.$$
* 若 $q=1$：$\omega=1$ **必不可行**；
* 若 $q\ge2$：需 $u,g$ 线性无关；若可容许约束迫使 $g\in\operatorname{span}\{u\}$，则该纤维**全坏**（正是 12 组的机制）。
* **实用诊断**：每个 $\omega=1$ 实例只需记录 $\operatorname{rank}[H\ H_A]$。

### 5. 状态表（专家给的"证明 vs 猜想"分界）

| 陈述 | 状态 |
|---|---|
| 环境拉回余维论证一般不成立 | **已证** |
| 可容许轨迹是局部闭行列式簇 | **已证** |
| 它一般**不是**有限仿射片之并 | **已证**（行列式反例）|
| 固定行空间纤维 = 仿射线性 + 开秩条件 | **已证** |
| 坏集相对可容许轨迹闭 | **已证** |
| 每个不可约分量"全坏或一般可行" | **已证** |
| 函数域 gcd 判定分量是否全坏 | **已证** |
| 12 组不可行由"可容许性塌缩"造成 | **有计算支持** |
| 塌缩是**唯一**不可行机制 | **未证；作为普适解释一般不对** |
| 可行性可由普通秩计算判定 | **猜想** |
| 多项式可判 / $\exists\mathbb R$-hard | **均未证** |
| 三个硬子族失败 ⟹ 可解 | **未证**（"未找到" $\ne$ "不可能"）|

### 6. 五阶段修订计划（专家）

1. **补完可容许轨迹几何**：用 Grassmann 关联簇 $\mathfrak I_\omega=\{(R,S):\operatorname{row}H\subseteq S,\operatorname{row}H_A\subseteq S\}$ +
   开条件；每个图卡里写出 $S$、导出方程、算纤维维数、定可达 Grassmann 子集、识别分量来源；
   目标是"用 $T$ 与 $L_0$ 描述 $\mathcal X_\omega$ 的维数与不可约分量"的定理；
2. **逐分量分类谱障碍**：对每个分量 $X_i$ 在 $\mathbb C(X_i)$ 上算 $\Delta_i=\gcd\{\text{极大子式}\}$；
   $\deg\Delta_i>0$ ⟹ 全坏；$=0$ ⟹ 一般可行；问 $\deg\Delta_i$ 能否由更简单的 $(A,C,L_0)$ 不变量表达；
3. **检验"秩-only 猜想"**：不要先当定理；问 $\Delta$ 是否由 $\operatorname{rank}(L_0N_K)$、$\operatorname{rank}(L_0AN_K)$、
   $\dim(K\cap AK)$、可达行空间族的维数等控制；
4. **选择性恢复硬度搜索**：只在找到"真正灵活"的族后做二次编码；目标族需：可容许轨迹正维、
   降阶铅笔非平凡变化、无自动的秩一/方阵障碍、谱条件的系数能编码独立变量、且能由原观测器数据实现；
5. **形式化与论文写作**。
'''
if '专家第十八轮：可容许轨迹的正确几何' not in s:
    k = s.find('## 自查：维数上界')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录第十八轮')

src = 'workspace/for_expert/44_dimension_question - answer.md'
dst = 'workspace/for_expert/archive/44_dimension_question-answer.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('44 号答复已归档')
