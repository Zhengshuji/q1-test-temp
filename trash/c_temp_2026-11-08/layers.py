import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 逐层 RAZE 的复杂度初探：$\omega=0,1$ 是 P；一般层给出**单侧随机判定**

### 0. 层的显式判据（用 $(5a)\iff\ker H\subseteq\ker H_A$）

### 1. $\omega=0$：**P（常数时间检查）**

$\operatorname{rank}H=0$ ⟹ $H=0$；$\ker H=\mathbb C^k\subseteq\ker H_A$ ⟹ $H_A=0$。
故该层是**单点** $\{(0,0)\}$：可行 ⟺ 指定顶部块 $H^{(0)}=L_0N_K$ 与 $H_A^{(0)}=L_0AN_K$ **都为零**。
这是一个 $O(rk)$ 的检查 ✓（条件 3 空洞）。

### 2. $\omega=1$：**P（线性代数）**

$\operatorname{rank}H=1$，取列 $s$ 使 $H_{[:,s]}\ne0$；降阶铅笔 $P_S$ 是 $q\times1$，条目为
$p_i(R,\lambda)=\lambda H_{i,s}(R)-H_{A,i,s}(R)$（$q$ 个**一次**多项式）。
gcd 为非零常数 ⟺ **无公共根** ⟺ 不存在 $\lambda_0$ 使 $H_{i,s}\lambda_0=H_{A,i,s}\ \forall i$。

这等价于：投影点 $[H_{i,s}:H_{A,i,s}]$（对 $(H_{i,s},H_{A,i,s})\ne0$ 的 $i$）**不全相同**，且
若某个 $H_{i,s}=0$ 则须 $H_{A,i,s}=0$。即
$$\text{坏}\iff \forall i,j:\ \det\begin{pmatrix}H_{i,s}&H_{A,i,s}\\H_{j,s}&H_{A,j,s}\end{pmatrix}=0\ \text{且}\ (H_{i,s}=0\Rightarrow H_{A,i,s}=0).$$
坏条件是**二次齐次方程组**；可行 ⟺ 这些二次式在层上**不恒为零**——这是**多项式恒等测试**，
在 $\omega=1$ 时可直接由线性代数判定（只需查是否有某一对 $(i,j)$ 的行列式在层上非恒零）⟹ **P** ✓。

### 3. $\omega\ge2$：开放条件 ⟹ **单侧随机判定**（这是本轮的关键）

由闭性定理（Stage 3 定稿），坏集 $\mathcal B$ 在层上是**闭**的，故
$$\text{可行}\iff \mathcal B\subsetneq U .$$
于是：**在层上随机取一点 $R$，若该点可行，则层可行（单侧、无假阳性）**；
若层不可行（$\mathcal B=U$），随机点必不可行。若要给出概率界，需 Schwartz–Zippel 型的次数界
（$\mathcal B$ 由次数 $\le D$ 的多项式定义，随机点落入的概率 $\le D/|\mathbb F|$）。

**如何"在层上随机取点"**（专家 §5.4 的告诫：不能在环境空间乱采样）：
用秩参数化 $H=UV^{\mathsf T}$（$U\in\mathbb C^{q\times\omega}$、$V\in\mathbb C^{k\times\omega}$ 随机），
再解线性方程组 $H(R)=UV^{\mathsf T}$、$H_A(R)=$（相应目标）得 $R$；可解则得到层上的一个随机点。
**在 $K\cap AK=0$ 区域（$n-p\ge2k$），该线性系统对任意目标对都可解**（可实现性引理）✓
⟹ 采样可行。

### 4. 因此得到一个**复杂度上界**（有条件）

$$\boxed{\ \mathrm{DEC}(q)\ \in\ \mathrm{RP}\quad(\text{复版本；实版本需实点稠密})\ }$$
条件是：① 层用秩参数化可采样；② $K\cap AK=0$ 或相应区域使线性系统可解；
③ 给出 $\mathcal B$ 的显式次数界。

**推论（重要的负面结论）**：若上述成立，则
$$\boxed{q1\ \text{为 NP-hard}\ \Longrightarrow\ \mathrm{NP}\subseteq\mathrm{RP}\ }$$
即**在标准假设下 $q1$ 很可能为假**（不是 NP-hard）；$q_{\min}$ 的优化版则落在 $\mathrm{FP}^{\mathrm{RP}}$。

这与专家第九轮关于 AZE 的 RP 论证**一致**，且把该论证**推广到降秩层**（即 RAZE 全层）。

### 5. 限定（必须写清）

* 上面第 4 条是**条件性**结论：需要 ③ 的次数界、① 的采样正确性、② 的区域假设；
* **实版本**：需实点稠密（Stage 3.5）才能把复结论转实；否则只能得"复可行"；
* $\omega=1$ 的"P"依赖"行列式在层上是否恒零"的判定——这在**仿射层**上是线性代数，
  但层若由多个分支组成，须逐分支判定；
* **未做**：显式次数界；采样算法的实现与检验；$\omega=2$ 的显式判定。
'''
if '逐层 RAZE 的复杂度初探' not in s:
    k = s.find('## Stage 4 修复（专家第九轮第 3 步）')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已加逐层 RAZE 复杂度初探')
