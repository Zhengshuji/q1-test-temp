import io, os, shutil
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 专家第十九轮：三处更正 + 证据评估（**否证 ≠ 硬度**）+ 实验清单

### 1. 更正的**子式计数**（我错了）

$U=[I_\omega;0]$ 时，$q\times\omega$ 铅笔的极大子式按行分布：

| 用到的行 | 个数 | $\lambda$ 次数 |
|---|---|---|
| 全为活跃行 | $1$ | $\omega$ |
| 一活跃一非活跃 | $2(q-2)$ | $\le1$ |
| 两行都非活跃 | $\binom{q-2}{2}$ | $0$ |

故 $\omega=2$ 正确的描述是
$$\boxed{1\ \text{个二次}+2(q-2)\ \text{个线性}+\tbinom{q-2}{2}\ \text{个常数}}$$
（我写的"$1+(q-2)$ 个线性"**错**；$q=3$ 时恰好也是 1+2 ⟹ 之前没暴露。）

### 2. 术语更正：这是 **right primeness**（右互质），不是"正则"

对**矩形**铅笔，正确说法是"对一切有限 $\lambda$ 满列秩"，即多项式矩阵理论中的 **right prime**；
"regular" 是方阵铅笔的术语，不可混用。本项目的谱条件 = 降阶铅笔的 right primeness。

### 3. 我的反例**范围要缩小**（重要）

* 它否证的是"**那几个普通秩不变量**足以判定"，**不是**"一切基于秩或代数的判据"；
* 它**没有**证明 $G_a,G_b$ 属于**同一个**观测器诱导的可达族——若要用它支撑关于 REAL-AUG 的定理，须核验这一点；
* 另有冗余：$U$ 满列秩时 $\operatorname{rank}[U;G]=\omega$ 自动成立，四元组里该项无信息。

### 4. 更好的 resultant 构造（专家给）

取全部子式的两组**一般线性组合** $f_a=\sum a_im_i$、$f_b=\sum b_im_i$，令
$$\mathcal R(t,a,b)=\operatorname{Res}_\lambda(f_a,f_b)$$
则在 $\mathbb C(t,a,b)$ 上
$$\boxed{\mathcal R\not\equiv0\iff\gcd(m_1,m_2,m_3)=1}$$
且 **$\deg_t\mathcal R\le8$**（每个子式对 $t$ 二次 ⟹ 系数二次 ⟹ Sylvester 为 $4\times4$）。
**注意**：齐次 resultant 会检测**无穷远公共根**；$U$ 满列秩保证一处子式非零，一般组合避开无穷远，
但实现时须显式检查首项秩或用子结式/gcd 直接测**有限**公共根。

### 5. 证据评估（专家给的平衡表述）

| 主张 | 评估 |
|---|---|
| 普通秩不变量在 $\omega=2$ 决定可行性 | **已被否证** |
| 固定铅笔的谱可行性困难 | **不**；是一元 gcd |
| **$k=\omega=2$ 的仿射族可行性困难** | **证据指向可解**（生成性定理给有限精确计算，次数与参数个数无关）|
| 一般 $k>\omega$ 的观测器综合可解 | **开放** |
| 一般 $k>\omega$ 为 $\exists\mathbb R$-hard | **未证** |
| **可容许行列式簇是剩余复杂度的可能来源** | **强结构假设，值得追** |

**他的结论**："秩-only 是错的，但证据**尚不支持硬度猜想**；仿射谱子问题有生成性代数判据；
真正的障碍更可能来自 $(5a)$ 的非线性可容许簇，尤其 $k>\omega$ 时。"

### 6. 修订优先级 + 四个实验

1. **先改正并固化 $\omega=2$ 的代数**（子式计数、三个显式子式、反例范围、实现 $\deg\le8$ 的 resultant）；
2. **继续逐分量分类**（主方向：$k>\omega$；图卡上的可容许轨迹；最小非平凡例的不可约分量；逐分量 generic gcd）；
3. **识别真正的非线性瓶颈**（实点？分量选择？generic 谱可行性？相互作用？）；
4. **最后才试归约**（目标应是**非线性可容许几何**，不是 $\omega=2$ 的仿射公共根条件）。

四个实验：**A** 计算验证仿射生成性定理（generic resultant + 采样比对）；**B** 同数据下比较 $k=\omega$ 与 $k>\omega$；
**C** 搜索"坏的可容许分量"（$k>\omega$、可容许轨迹非空、某分量 generic gcd 非常数、另一分量或另一实例为常数）；
**D** 之后才试二次编码（须满足**六条**：源问题编码、变量表示、方程强制、两个方向的对应、位复杂度）。

**归约的六条要求**里他最强调：**"每个可行增广都对应源解"**（没有意外的可行增广）——这比"源解 ⟹ 可行"难得多。
'''
if '专家第十九轮' not in s:
    k = s.find('## Stage 3 入口：')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录第十九轮')

src = 'workspace/for_expert/45_rank_only_refuted_and_mismatch - answer.md'
dst = 'workspace/for_expert/archive/45_rank_only_refuted_and_mismatch-answer.md'
if os.path.exists(src):
    shutil.move(src, dst)
    print('45 号答复已归档')
