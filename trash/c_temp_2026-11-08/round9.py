import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 专家第九轮裁决：归约**未成立**（秩层缺口）+ 一个新恒等式 + AZE 的泛性质定理

### 1. 哪些对、哪些不对（专家逐条）

| 条目 | 裁决 |
|---|---|
| $K\cap AK=0$ 的可实现性引理 | ✅ **正确**（他给了更干净的表述：$\Psi:M\mapsto(MN_K,MAN_K)$ 满射 ⟺ $(v,w)\mapsto v+Aw$ 单射 ⟺ $K\cap AK=0$）|
| 维度条件 $n-p\ge2k$ | ✅ **正确** |
| 临界情形的显式构造 | ✅ 一致 |
| "首 $r$ 行固定"的处理 | ⚠️ **不够**：固定的**不只是 $H$ 的首 $r$ 行，还有 $(H_A)$ 的首 $r$ 行**，且两者由同一个 $L_0$ 联系 |
| AZE hard ⟹ DEC hard | ❌ **未成立** |
| AZE 硬度的文献 | ❌ **未找到**直接结果 |

### 2. 关键缺口：**秩层**

AZE 要求 $\operatorname{rank}H=k$（满列秩），但观测器问题允许 $\omega=\operatorname{rank}H<k$。
于是存在**假阳性路线**：AZE 实例在"满列秩意义下"是 no-instance，
但观测器可能存在一个 $\omega<k$ 的候选（满足 $\ker H\subseteq\ker H_A$）使 $(5b)$ 成立 ⟹ DEC 是 yes-instance。
⟹ **硬度不能传递**。

**三种修复（专家给）**
1. **强制满列秩**：令 $\operatorname{rank}(L_0N_K)=k$（需 $r\ge k$）——最干净，但改变 AZE 子类；
2. **秩分层 AZE 目标**：把 $\omega=0,\dots,k$ 全部纳入，每层带 $\ker H\subseteq\ker H_A$ 与对应降阶铅笔——
   这是 DEC 的**忠实**重述；
3. **秩排除 gadget**：加数据使所有 $\omega<k$ 候选不可行——需新构造。

### 3. 专家新给的恒等式（已证，本项目采纳）

$$\boxed{(5a)\iff \ker H\subseteq\ker H_A}$$
*证明*：$(5a)$ ⟺ $\ker[M;CA;C]\subseteq\ker(MA)$；左核 $=K\cap\ker M$，其元素形如 $N_Kx$ 且 $Hx=0$；
而 $MAN_Kx=H_Ax$。故包含关系 ⟺ $\ker H\subseteq\ker H_A$ ✓。
**推论**：若 $H$ 满列秩 $k$，则 $(5a)$ **自动成立**；若 $H$ 降秩，则 $(5a)$ 是额外约束。

### 4. AZE 的**泛性质定理**（专家给的，是本轮最重要的数学）

设 $H(t),H_A(t)\in\mathbb C[t_1..t_s]^{q\times k}$ 仿射线性、$U=\{\operatorname{rank}H=k\ne\varnothing\}$、$F=\mathbb C(t)$。则
$$\mathrm{AZE}\ \text{YES}\iff \gcd_{F[\lambda]}\{\text{全部 }k\text{ 阶子式 of }\lambda H-G\}=1 .$$
即**AZE 是"泛性质"，不是"找例外点"**；有解 ⟹ 解集 Zariski 开稠密（与我们的 Stage 3 同一机制）。

**推论（方阵情形完全解决）**：$q=k>0$ ⟹ **AZE 恒为 NO**；$q<k$ ⟹ 不可能满列秩，也是 NO。
**非平凡区域只有 $q>k$**。且一般对 $(H,G)$ 确实存在无有限秩降的满列秩铅笔，例如
$P(\lambda)=\begin{pmatrix}\lambda I_k\\-I_k\end{pmatrix}$。

### 5. 复杂度现状（专家结论）

* **未找到** AZE 的 NP-hard / $\exists\mathbb R$-hard 结果；文献主要是 Smith 形算法与结构理论，**不是**判定分类；
* 而且**有理由怀疑 AZE 容易**：泛性质 ⟹ 随机取一个 $t$ 即单侧判定（no-instance 无人能过，yes-instance 高概率通过）⟹
  若该单侧算法属 RP，则"AZE NP-hard"会推出 $\mathrm{NP}\subseteq\mathrm{RP}$；
* 因此：**不应**把多项式优化/矩阵补全/特征值问题的 NP-hard 结果当作自动适用于 AZE。

### 6. 文献（专家给，供 `docs/07` 采用）

1. Kaltofen, Krishnamoorthy, Saunders, *Fast parallel computation of Hermite and Smith forms*, SIAM J. Alg. Disc. Meth.
2. Storjohann, Labahn, *A fast Las Vegas algorithm for Smith normal form*, LAA 253 (1997) 155–173
3. Villard, *Generalized subresultants for Smith normal form*, JSC 20 (1995) 269–286
4. Murota, *On the Smith normal form of structured polynomial matrices*
5. Giesbrecht, Haraldson, Labahn, *Computing nearby non-trivial Smith forms*, JSC 102 (2021) 304–327

（**不可**把它们当作 AZE 的硬度或多项式可解性结论。）

### 7. 专家建议的四步

1. **形式化 AZE 泛性质定理**（含 projective no-infinity 论证）——独立定理；
2. **定该 gcd 检验的复杂度**（Smith/Popov、行列式因子、随机特殊化；分算术/位/随机三种模型；不要枚举子式）；
3. **修观测器归约**：形式化 $(5a)\iff\ker H\subseteq\ker H_A$；决定能否强制 $\operatorname{rank}H=k$；否则改用秩分层 AZE；
4. **最后**才谈硬度（实观测器问题：实点存在性，那里才可能有真正的实代数困难）。
'''
if '专家第九轮裁决：归约**未成立**' not in s:
    k = s.find('## Stage 4（第二步）')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已记录第九轮裁决')
