import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## Stage 4 修复（专家第九轮第 3 步）：把目标换成**秩分层的 RAZE**

### 1. 目标问题 RAZE（Rank-stratified Affine Zero Exclusion）

**输入**：仿射线性族 $H(t),H_A(t)\in\mathbb C[t_1..t_s]^{q\times k}$，以及**指定的顶部块**
$H^{(0)}\in\mathbb C^{r\times k}$、$H_A^{(0)}\in\mathbb C^{r\times k}$（对应 $L_0N_K$ 与 $L_0AN_K$）。

**问**：是否存在 $t$ 与 $\omega\in\{0,\dots,k\}$，使
1. $\operatorname{rank}H(t)=\omega$（且顶部块等于指定值）；
2. $\ker H(t)\subseteq\ker H_A(t)$（由 $(5a)$ 的恒等式，见上一节）；
3. 任一 $\omega$ 列图卡 $S$ 上，$q\times\omega$ 的 $P_S=\lambda H_{[:,S]}-H_{A,[:,S]}$ 的全部 $\omega$ 阶子式的 gcd 为**非零常数**？

（$\omega=0$ 时条件 3 空洞、自动成立。）

### 2. 引理 A（DEC = RAZE，**精确等价**）

对观测器数据 $(A,C,L_0,q)$，令 $k=\dim K$、$N_K$ 为基。则
$$\boxed{\mathrm{DEC}(q)\iff \mathrm{RAZE}\ \text{在}\ (H(t)=\mathcal L(t)N_K,\ H_A(t)=\mathcal L(t)AN_K)\ \text{上为 YES}}$$
*证明*：$R\mapsto(H,H_A)$ 是仿射线性映射（Stage 4 第一步）；$(5a)\iff\ker H\subseteq\ker H_A$（专家恒等式）；
$(5b)$ 在 $\omega=\operatorname{rank}H$ 上 $\iff$ 降阶铅笔 $\omega$ 阶子式 gcd 常数（Stage 1 定稿 + L7）。
三个条件逐条对应，$\omega$ 遍历 $\{0..k\}$ 与 $R$ 的取值一一对应 ✓。$\square$

**这一步补上了专家指出的缺口**：原先把目标写成 AZE（只含 $\omega=k$），漏掉 $\omega<k$ 的候选；
RAZE **显式**量化全部 $\omega$，与 DEC 的候选类完全相同。

### 3. 引理 B（逐层可实现性）

若 $K\cap AK=0$，则对**每个** $\omega\in\{0,\dots,k\}$ 以及**每个**满足
$H^{(0)}=L_0N_K$、$H_A^{(0)}=L_0AN_K$ 的秩 $\omega$ 对 $(H,H_A)$，存在 $M$（顶部 $r$ 行为 $L_0$）实现它。
*证明*：由可实现性引理（$K\cap AK=0$ ⟹ $\Psi$ 满射），满射限制在秩 $\omega$ 子集上仍满射到该子集 ✓。$\square$

### 4. 于是归约**形式上成立**（但仍是有条件的）

$$\boxed{K\cap AK=0\ (\text{即 }n-p\ge2k)\ \Longrightarrow\ \bigl(\text{RAZE\ with prescribed blocks 是硬的}\ \Rightarrow\ q1\ \text{是硬的}\bigr)}$$

**与上一版的区别**：上一版把目标写成 AZE（只 $\omega=k$），**不成立**；本版目标 RAZE 覆盖全部 $\omega$，
故不再有"降秩候选造成假阳性"的漏洞 ✓。

**仍然存在的两个条件**
1. **指定顶部块**：RAZE 的实例带 $H^{(0)},H_A^{(0)}$（由 $L_0,A,K$ 决定）。故硬度必须对**带指定块的 RAZE** 成立，
   或需给出从无块 RAZE 到带块 RAZE 的多项式变换（专家 §2 的要求）；
2. **变量域**：RAZE 若要求 $t\in\mathbb R$，则还需实点稠密（Stage 3.5）；若 $t\in\mathbb C$，则归约给出的是复版本的硬度。

### 5. 状态与下一步

* 引理 A、B 都是**一行级**的组装（都已证）；
* **RAZE 的复杂度未知**：它既含 $\omega=k$（AZE 那一层，专家认为可能容易），又含 $\omega<k$（降秩层）；
* 由于 AZE 很可能容易（专家 §6.5 的 RP 论证），**$q1$ 的硬度若有，必须来自降秩层**——这是本版给出的
  **明确指认**：难度不在"满秩族的零排除"，而在"**降秩候选 + $(5a)$ 相容 + 实点**"的联合。
* 下一步：研究 $\omega=0$ 与 $\omega=1$ 两层的 RAZE（层数最小、条件最显式），看它们是否已是硬的；
  若这两层容易，再往 $\omega=2$ 走。
'''
if 'Stage 4 修复（专家第九轮第 3 步）' not in s:
    k = s.find('## 专家第九轮裁决：归约**未成立**')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已加 RAZE 修复')
