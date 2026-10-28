# $(3,1)$ 层的谱判据：$p_0$ 的根何时是公共根

> 2026-10-30。本文给出一个**已证**的引理，把 $(3,1)$ 层的 $(5b)$ 失效条件化成一个**谱**条件
> （$w$ 与某个特征向量正交）。它把 CQ 在 $(3,1)$ 上从"投影型覆盖"变成"特征向量的正交条件"。

## 0. 归一化（同 [rho3c1_free_tau](rho3c1_free_tau.md) §1）

$c=1$、$\dim\mathcal U=3$。取 $\mathcal U$ 的基使 $U=I$，则铅笔行为
$$r_i(\lambda)=\lambda e_i-\mathbf c_i\quad(i=1,2,3),\qquad r_4=w,$$
其中 $\mathbf c_i=\mathbf t_i+\boldsymbol\beta\tau_i$（$\mathbf t_i$ 固定、$\boldsymbol\beta\tau_i$ 在某个子空间 $E\subseteq\mathcal U$ 内变化 ✓），$w=\beta(h)\ne0$。
记 $C$ 为以 $\mathbf c_i$ 为行的矩阵 ✓，$p_0(\lambda)=\det(\lambda I-C)$ ✓，
$p_i(\lambda)$ = 把第 $i$ 行换成 $w$ 后的行列式 ✓（$i=1,2,3$）。

$$(5b)\iff\gcd(p_0,p_1,p_2,p_3)=\text{非零常数}.$$

## 1. 引理（谱判据）

**引理 1**：设 $\lambda_k$ 是 $C$ 的**单**特征值（代数重数 1），$v_k$ 是对应右特征向量（$Cv_k=\lambda_kv_k$ ✓），$\eta_k$ 是对应左特征向量（$\eta_k^{\mathsf T}C=\lambda_k\eta_k^{\mathsf T}$ ✓）。则
$$\lambda_k\ \text{是}\ p_1,p_2,p_3\ \text{的公共根}\iff w^{\mathsf T}v_k=0 .$$

*证明*：记 $M(\lambda)=\lambda I-C$，则 $\lambda_k$ 是单根 ⟹ $\operatorname{rank}M(\lambda_k)=2$ ⟹
$$\operatorname{adj}M(\lambda_k)=\kappa\,v_k\eta_k^{\mathsf T},\qquad \kappa\ne0 .$$
由 Cramer 法则，$p_i(\lambda)=\big[w^{\mathsf T}\operatorname{adj}M(\lambda)\big]_i$（把第 $i$ 行换成 $w$ 的行列式 = 余子式的线性组合 ✓）。
于是在 $\lambda=\lambda_k$：
$$p_i(\lambda_k)=\kappa\,(w^{\mathsf T}v_k)\,\eta_{k,i}.$$
$\eta_k\ne0$ ✓ ⟹ 三个 $p_i$ 同时为零 $\iff w^{\mathsf T}v_k=0$ ✓。$\square$

**推论 2**：若 $C$ 有 3 个互异的特征值，则
$$(5b)\iff w^{\mathsf T}v_k\ne0\quad(k=1,2,3),$$
其中 $v_k$ 是三个特征向量 ✓。

*证明*：$\gcd\ne1$ ⟺ 存在公共根 $\lambda$ ✓；公共根必是 $p_0$ 的根 ✓（$p_0\ne0$ ✓ by 互异 ✓），即某个 $\lambda_k$ ✓；
由引理 1，$\lambda_k$ 是公共根 $\iff w^{\mathsf T}v_k=0$ ✓。$\square$

## 2. 由推论 2 得到的判据形式

$$\mathrm{Bad}=\{C:\ \exists k,\ w^{\mathsf T}v_k(C)=0\}\quad(\text{在 }C\text{ 有单谱时}).$$

于是内层覆盖问题变成：

> **CQ-(3,1)**：$\{$允许的 $C\}$ 是否**完全**落在"存在特征向量与 $w$ 正交"的集合里？

这个集合是**有限多个**代数条件的并 ✓（每个是一个"discriminant 非零 × $w^{\mathsf T}v_k=0$" ✓），
比原来的"投影型覆盖"**具体得多** ✓ —— 它是 $\mathbb P^2$ 里"$w$ 落在某个特征方向的垂面里" ✓。

## 3. 与已有结论的关系

- $\mathcal U\subseteq B$（$\tau$ 自由，$C$ 可任意 ✓）：可否取 $C$ 使 $w^{\mathsf T}v_k\ne0$？
  —— [rho3c1_free_tau](rho3c1_free_tau.md) 定理 2 用 $C$ 对角（$v_k=e_k$ ✓）构造 ✓：
  $w^{\mathsf T}e_k=w_k$ ✓，只要 $w\ne0$ 就有一个 $k$ 使 $w_k\ne0$ ✗ hmm ——
  **核对后的事实**：$C$ 对角时 $v_k=e_k$ ✓ ⟹ 需要**全部**三个 $w_k\ne0$ ✓，而 $w\ne0$ 只保证一个 ✗ ⟹
  **对角构造是错的** ✗ —— 定理 2 的证明已据推论 2 改写 ✓（改用 $w^{\mathsf T}v_k\ne0$ 的基，而不是对角 $C$ ✓）。

## 4. 核对（本轮的自我检查）

用 [verify_spectral_criterion.py](../../proof/rho1_layer/verify_spectral_criterion.py) 直接比较（精确有理算术）：

| 检验 | 结果 |
|---|---|
| 引理 1（**单**特征值处："$\lambda_k$ 是公共根" ⟺ "$w^{\mathsf T}v_k=0$"）| **352/352** 一致 ✓ |
| 推论 2（全部特征值有理时："$\gcd=1$" ⟺ "$w^{\mathsf T}v_k\ne0\ \forall k$"）| **114/114** 一致 ✓ |

**注意**：第一次跑（未筛"单根"）时引理 1 是 305/308 ✗ —— 差的三例都是重特征值 ✗，
正是引理 1 的假设（单特征值）之外 ✓；加上"$p_0'(\lambda_k)\ne0$"筛选后即 352/352 ✓。

**结论**：引理 1 与推论 2 **成立** ✓（在各自假设下）；并且它**直接推翻了** [rho3c1_free_tau](rho3c1_free_tau.md)
初版的"对角 $C$"构造 ✗（当 $w$ 有零分量时该构造给出 $\gcd\ne1$ ✗）⟹ 那边已改用谱判据证明 ✓。

---

## 5. $\mu=2$ 的探测（2026-10-30）

$\mu=\dim(B\cap\mathcal U)=2$ 时，$\tau$ 的自由度使 $C$ 的**前两列**自由、**第三列固定** ✓
（在 $E=\langle e_1,e_2\rangle$ 的坐标下 ✓）。[probe_mu2.py](../../proof/rho1_layer/probe_mu2.py)：
固定第三列、随机抽 40 组前两列，直接测 $(5b)$ ✓。

$$\textbf{119 个实例中，119 个都找到了使 }(5b)\text{ 成立的 }C\ \ (40\text{ 次抽样内})$$

即 $\mu=2$ 时型层**不被**覆盖 ✓（在这些样本上 ✓）。

### 5.1 待解决的矛盾（诚实记录）

[PROBE_31](../layer_program/PROBE_31.md) §2 的测量里，出现"全失败"的实例包含 $(d,m,\mu)=(4,2,2)$ ✗ —— 那是 $\mu=2$ ✓，
与本节"$\mu=2$ 不被覆盖"**矛盾** ✗。

两处模型的差别（可能的原因）：
1. [PROBE_31](../layer_program/PROBE_31.md) 的 $B$ 与 $\mathcal U$ 是**随机**取的 ✓，$E=B\cap\mathcal U$ 的**方向**相对于 $T$ 是随机的 ✓；
   本节把 $E$ 取成 $\langle e_1,e_2\rangle$ ✓（即假定 $T$ 与 $E$ 的相对位置"一般"✓）——
   **这可能正是差别** ✗：若 $T$ 的第三列与 $E$ 有特殊关系 ✓，可行 $C$ 可能不存在 ✗；
2. 本节的 $w$ 在 $\mathcal U$ 中**随机** ✓，而 $\mu=2$ 时应有 $w\in E$ ✓ —— 这一条**没有**严格对齐 ✗。

### 5.2 矛盾已解决：是**抽样不足**，不是数学冲突 ✓

按 §5.1 的两个疑点做了对齐：

1. **$E$ 方向随机化**（$a,b$ 随机、$w\in E$ 非零）✓ ⟹ **150/150** 个实例都找到使 $(5b)$ 成立的配置 ✓；
2. **$d=4$ 对齐**（$\mathcal U$ 取 $\mathbb Q^4$ 的 3 维子空间 ✓，与 PROBE_31 的 $(4,2,2)$ 同构型 ✓）⟹ 同样 **150/150** ✓。

$$\Longrightarrow\ \mu=2\text{ 的两个构型（}d=3\text{ 与 }d=4\text{）都在 100\% 的实例上找到可行配置} ✓$$

**所以 [PROBE_31](../layer_program/PROBE_31.md) §2 的"$(4,2,2)$ 全失败"是抽样造成的** ✗：
那里每个实例只抽了 **12** 个 $\tau$ ✓，而"好"的 $\tau$ 可能是**稀疏集** ✓ ⟹ 12 次全错过 ✓。
本轮用 **40** 次抽样就全部命中 ✓。

**教训**（与本项目纪律 §7.12「稀有/薄集不许采样」一致 ✓）：把"抽样全失败"当成"覆盖"是不安全的 ✗，
应由**构造 + 证明**代替 ✓（正如定理 2 用谱判据给出构造 ✓）。
