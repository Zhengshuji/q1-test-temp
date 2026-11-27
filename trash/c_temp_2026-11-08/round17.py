import io, os, shutil
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## **撤回**：坏集**不**是"单参数仿射子空间族的并"（专家第十七轮）

我上一节的路线 2 试探建立在一个错的前提上：

**错在哪**：$P(R,\lambda)$ 的条目对 $R$ 仿射，但一个 $\omega\times\omega$ **行列式是 $\omega$ 个条目之积的和** ⟹
$p_i(R,\lambda)$ 对 $R$ 的次数是 $\le\omega$，**不是** 1。专家的反例：$\det\begin{pmatrix}x&y\\ z&w\end{pmatrix}=xw-yz$ 对设计变量**二次**。
故 $p_i=0$ 在 $R$ 中定义的是**代数簇**，不是仿射子空间；$L(\lambda)R=b(\lambda)$ 的写法**没有导出**。

**第二处错**：$\lambda\in\mathbb C$ 是**复**参数（实维 2），我把它当单参数实变量，故 "+1" 的维数界不成立。

**仍然有效的部分**（专家确认）
* 固定 $R$：一元行列式 gcd 精确可判 ✓
* 变 $R$：**关联集**（incidence）与投影是对的，但方程对 $R$ **是多项式的** ⟹ 正确几何是
  **参数化行列式簇及其投影**，不是仿射子空间并；
* 射影紧化 $[\alpha:\beta]\in\mathbb P^1$ 有用，且 $[1:0]$ 处由 $\operatorname{rank}H=\omega$ 排除 ✓

### 正确的几何对象（专家给的）

$$\mathcal I_\omega=\bigl\{(R,[\alpha:\beta])\in\mathbb R^N\times\mathbb P^1:\ \operatorname{rank}(\alpha H(R)-\beta H_A(R))<\omega\bigr\}$$
投影闭（闭性定理）；它才是"generic feasibility / 例外参数层 / 实点"的正确载体。

### 专家建议的**修正研究计划**

1. **改正标准表述**（Part I 保留：它是 $\exists\mathbb R$ 的合法上界，由二次证书给出，**不**由几何给出）；
2. **主张量改为"$\exists\mathbb R$-硬度的归约"**，但**不**从一般 BMI 出发（Toker–Özbay 是不等式，我们更受限）；
   四阶段：
   * **Stage 1**：精确刻画**可达系数对** $(H,H_A)$（二者共享 $R$，**不能**当独立）；
   * **Stage 2**：找**最小硬子族**（小 $\omega$、简单 $K$、特殊 $A,C,L_0$）；
   * **Stage 3**：用 $U,V,G$ 与左逆恒等式**编码二次约束**（难点在"通过共享 $R$ 强制代数关系"）；
   * **Stage 4**：证多项式多一归约（四条都要：源实例 ⟹ 有理观测器数据、解对应、规模与位长多项式）；
3. **保留一个小型结构几何工作流**（围绕 $\mathcal I_\omega$），但不当作算法。

### 专家给的文献组织（三主题）

* **A 最小阶函数观测器理论**：Fernando–Trinh–Jennings (2010)；Fernando–Trinh (2013, 2014)；
  Darouach–Fernando (2020, 2023, 2025)；**Fernando (2026) 两篇预印本**（阶谱与中间阶）
  —— 特别提醒：**先核对定义与定理陈述再声称新颖性**；
* **B 实代数几何与判定**：实量词消去/$\exists\mathbb R$、行列式簇与关联簇、消元理想与射影投影、
  复簇的实点、Smith 形与行列式因子；
* **C 非凸控制综合**：Toker–Özbay 与静态输出反馈文献——**只作动机，不作硬度证明**
  （我们不是标准 SOF-BMI，而是带矩阵铅笔证书的**结构多项式等式可行性**）。

**论文比较表（专家建议七列）**：观测器类 · 阶参数 · 代数条件 · 谱条件 · 增广方式 · 计算（构造/判定/存在性）· 复杂度。
最后一列特别重要：**"存在性充要条件"不等于"判定复杂度"**。
'''
if '**撤回**：坏集**不**是"单参数仿射子空间族的并"' not in s:
    k = s.find('## 路线 2 的试探（部分进展）')
    assert k > 0
    s = s[:k] + SEC + '\n## （以下为路线 2 的试探，前提已被上节撤回）\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已撤回路线 2 并记录修正计划')

src = 'workspace/for_expert/43_standard_form_and_literature - answer.md'
dst = 'workspace/for_expert/archive/43_standard_form_and_literature-answer.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('43 号答复已归档')
