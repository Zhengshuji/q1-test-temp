import io
p = 'proof/B.24/README.md'
s = io.open(p, encoding='utf-8').read()
SEC = r'''
## 闭性定理：**独立陈述与完整证明**（专家第十轮优先级 2）

**定理（闭性）** 设 $U\subseteq\mathbb C^{N}$ 是一个代数集，在其上 $\operatorname{rank}H(R)=\omega\ge1$ 恒定
（$H,H_A$ 是 $R$ 的多项式矩阵，$H$ 为 $q\times k$）。令 $P(R,\lambda)=\lambda H(R)-H_A(R)$ 与
$$\mathcal B:=\{R\in U:\ \exists\lambda_0\in\mathbb C,\ \operatorname{rank}P(R,\lambda_0)<\omega\}.$$
则 $\mathcal B$ 是 $U$ 中的 **Zariski 闭集**。

*证明*（四步）

**① 齐次化**：令
$$P^{\rm h}(R;\alpha,\beta):=\alpha H(R)-\beta H_A(R)\qquad([\alpha:\beta]\in\mathbb P^1),$$
则 $P^{\rm h}(R;\lambda_0,1)=P(R,\lambda_0)$，且每个 $\omega$ 阶子式对 $(\alpha,\beta)$ **齐次**。

**② 关联簇闭**：令
$$\mathcal X:=\bigl\{(R,[\alpha:\beta])\in U\times\mathbb P^1:\ \text{全部 }\omega\text{ 阶子式 of }P^{\rm h}(R;\alpha,\beta)\ \text{为零}\bigr\}.$$
它由"$R$ 的多项式 × $(\alpha,\beta)$ 的齐次多项式"定义，故在 $U\times\mathbb P^1$ 中**闭** ✓

**③ 无穷远处为空**：在 $[\alpha:\beta]=[1:0]$ 处 $P^{\rm h}=H(R)$，而 $\operatorname{rank}H(R)=\omega$ ⟹
某个 $\omega$ 阶子式非零 ⟹ **不是全部为零** ⟹
$$\mathcal X\cap\bigl(U\times\{[1:0]\}\bigr)=\varnothing.$$
故 $\mathcal X$ 上处处 $\beta\ne0$。

**④ proper 投影**：$\mathrm{pr}_1:U\times\mathbb P^1\to U$ 是 proper（第二因子射影）⟹ **闭映射** ⟹
$\mathrm{pr}_1(\mathcal X)$ 在 $U$ 中闭 ✓

**⑤ 等同**：由 ③，$R\in\mathrm{pr}_1(\mathcal X)$ $\iff$ 存在 $\lambda_0=\alpha/\beta\in\mathbb C$ 使
$P^{\rm h}(R;\lambda_0,1)=P(R,\lambda_0)$ 的全部 $\omega$ 阶子式为零 $\iff\operatorname{rank}P(R,\lambda_0)<\omega$
$\iff R\in\mathcal B$ ✓ 故 $\mathcal B=\mathrm{pr}_1(\mathcal X)$ 闭。$\square$

### 推论 1（二分）：$U$ 不可约时
$$\mathcal B=U\quad\text{或}\quad\mathcal B\subsetneq U\ (\text{则}\ U\setminus\mathcal B\ \text{非空开稠密}).$$

### 推论 2（消元理想三情形）
设 $A$ 为 $U$ 的坐标环（整环）、$J=\langle\text{全部 }\omega\text{ 阶子式}\rangle\subseteq A[\lambda]$、$E=J\cap A$。则
$$\mathcal B=V(E),\qquad
E=(0)\iff\mathcal B=U;\quad 0\ne E\ne A\iff\mathcal B\ \text{真闭};\quad E=A\iff\mathcal B=\varnothing .$$
（**注意**：可行性判据是 $E\ne(0)$，**不是**"$E$ 是真理想"——专家第九轮 §3 的更正。）

### 三点限定
1. 结论只需"$\operatorname{rank}H=\omega$ 在 $U$ 上恒定"，**不需要**图卡（$\det H_{[:,S]}\ne0$）；
   图卡只是让计算显式化；
2. $\omega=0$ 时 $\mathcal B$ 的定义空洞（无 $\omega$ 阶子式），$(5b)$ 自动成立——单列；
3. 反例说明"首项满列秩"这一条**不可省**：一般情形 $\{R:\exists\lambda,\ Rp(\lambda)=0\}$ 可以**不闭**
   （专家给的 $\langle R\lambda-1\rangle$：坏集 $=\mathbb C\setminus\{0\}$，其消元理想为零 ⟹ 消元只给闭包）。

**Lean 状态**：暂不形式化。需要"射影空间 + proper 态射 + 闭映射"——Mathlib 有 `ProjectiveSpace` 与
`IsProper` 的部分基础设施，但把"多项式矩阵的 $\omega$ 阶子式"接到射影簇语言上工作量很大。
按专家建议（§6 优先级 2），本定理**纸面独立核验**价值最高，Lean 化列后续。
'''
if '闭性定理：**独立陈述与完整证明**' not in s:
    k = s.find('## L7 的**独立陈述与完整证明**')
    assert k > 0
    s = s[:k] + SEC + '\n' + s[k:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s)
    print('B.24 已加闭性定理独立证明')
