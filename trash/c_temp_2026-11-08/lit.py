import io
# 1) 文献综述追加
p = 'docs/07_literature_review.md'
s = io.open(p, encoding='utf-8').read()
ADD = r'''
## 2026-11-07 增补：与 REAL-AUG 形状匹配的两类已知结果

**1. 双线性矩阵不等式（BMI）的可行性是 NP-hard**
Toker & Özbay, *On the NP-hardness of solving bilinear matrix inequalities and simultaneous
stabilization with static output feedback*, American Control Conference 1995.
（同方向：Blondel & Tsitsiklis 的若干线性控制设计问题的 NP-hardness。）
本项目相关性：REAL-AUG 的 (A)+(B') 是**双线性等式组**（$H=UV$、$X_jU-X_{j-1}G=0$），
属 BMI 型可行性的一个特例 ⟹ 若能把一般 BMI 可行性编码进 REAL-AUG，则 $q1$ 的硬度**有来源**。

**2. 二次方程组（QES）的实可解性是 $\exists\mathbb R$-完全**
Blum–Shub–Smale 1998（$\exists\mathbb R$ 的提出）；Schaefer & Štefankovič；
Schaefer–Cardinal–Miltzow 的汇编 *The Existential Theory of the Reals as a Complexity Class: A Compendium*
(arXiv:2407.18006) 收录 QES 的 $\exists\mathbb R$-完全性。
本项目相关性：REAL-AUG 是**次数 $\le2$** 的实方程组 ⟹ 平凡地 $\in\exists\mathbb R$；
硬度需**归约**（把 QES 或 BMI 编码进 REAL-AUG）。

**3. 由此得到的形状定位**

| 问题 | 形状 | 已知复杂度 |
|---|---|---|
| 线性等式/不等式的实可解性 | 线性 | $\mathbf P$（LP）|
| **REAL-AUG** | 双线性等式（$H=UV$、$X_jU-X_jG=0$）| **未知**（$\in\exists\mathbb R$）|
| BMI 可行性 | 双线性矩阵不等式 | **NP-hard**（Toker–Özbay）|
| QES | 一般二次 | $\exists\mathbb R$-完全 |

⟹ REAL-AUG 落在"线性（易）"与"BMI（NP-hard）/QES（$\exists\mathbb R$-完全）"之间；
$q1$ 的答案取决于它更靠近哪一端。
'''
if 'Toker & Özbay' not in s:
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s.rstrip('\n') + '\n' + ADD)
    print('docs/07 已增补文献')

# 2) B.24 记录形状定位
q = 'proof/B.24/README.md'
t = io.open(q, encoding='utf-8').read()
SEC = r'''
## 形状定位与文献匹配（2026-11-07）

REAL-AUG$_\omega$ 的 (A)+(B') 是**双线性等式组**：
$$H(R)=UV,\quad H_A(R)=GV,\quad JU=I_\omega,\quad VZ=I_\omega,\quad X_jU-X_{j-1}G=0\ (j)\quad X_{2\omega-2}U=0 .$$
每一项都**恰好双线性**（两个未知量之积，无三次项）⟹ 它是 **BMI 型等式可行性**的一个特例。

**已知的两端**
* **线性**等式可行 $\in\mathbf P$（LP）；
* **BMI 可行性** $\mathbf{NP}$-hard（**Toker–Özbay 1995**，ACC'95）；
* **QES**（一般二次）$\exists\mathbb R$-完全（BSS 1998；Schaefer–Cardinal–Miltzow 汇编 arXiv:2407.18006）。

**由此 $q1$ 的两条可能路线**
1. **硬度**：把一般 BMI 可行性（或某个 $\mathbf{NP}$-hard 的双线性等式族）**编码进 REAL-AUG** ⟹
   $q1$ hard（甚至 $\exists\mathbb R$-hard ⟹ $\mathbf{NP}\subseteq\exists\mathbb R$，更强）；
2. **算法**：利用 REAL-AUG 的**特殊结构**（$H,H_A$ 共享 $\mathcal L(R)$、$X$ 的最高次约束 $X_{2\omega-2}U=0$、
   $U$ 满列秩由 $JU=I$ 强制）给出多项式判定 ⟹ $q1$ 假。

**判断**：REAL-AUG 比一般 BMI **更受限**（共享 $\mathcal L$、$U$ 列满秩、$X$ 的阶梯结构），
故（1）需要精心的编码，（2）有机会。这正是下一步要试的。
'''
if '形状定位与文献匹配' not in t:
    k = t.find('## 专家第十六轮')
    assert k > 0
    t = t[:k] + SEC + '\n' + t[k:]
    io.open(q, 'w', encoding='utf-8', newline='\n').write(t)
    print('B.24 已记录形状定位')
