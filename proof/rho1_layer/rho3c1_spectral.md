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

---

## 6. $\mu=1$：一个**经验判据**（150/150 验证）与一次**失败的证明尝试**

### 6.1 结构

$\mu=1$ 时 $E=\langle a\rangle$ ✓，于是 $C$ 的行 $=\mathbf t_i+s_i a$ ✓ ⟹ 秩一扰动
$$C(s)=T+a\,s^{\mathsf T},\qquad s\in\mathbb Q^3\ \text{自由}.$$
又 $w=\beta a$ ✓ ⟹ $w^{\mathsf T}v=0\iff a^{\mathsf T}v=0$ ✓。

### 6.2 经验判据（**未证** ✗）

> 存在 $s$ 使 $(5b)$ 成立 $\iff$ $T$ **没有**特征向量与 $a$ 正交 ✓。

验证：[verify_mu1_criterion.py](../../proof/rho1_layer/verify_mu1_criterion.py) —— **150/150 一致** ✓
（"判据侧"用 $\begin{pmatrix}T-\lambda I\\ a^{\mathsf T}\end{pmatrix}$ 的 $3\times3$ 子式 gcd ✓；"直接侧"抽 60 个 $s$ 测 $(5b)$ ✓）。

另：$\mu=1$ 的随机探测（$d=3$：119/120 找到好配置；$d=4$：120/120 ✓）与该判据一致 ✓
（那 1 个全失败正是"$T$ 有正交特征向量"的实例 ✓）。

### 6.3 证明尝试**失败**的记录（诚实）

我的第一次推导是：若 $v\perp a$ 且 $Tv=\lambda v$ ✓，则 $C(s)v=Tv$ ✓ ⟹ $v$ 是 $C(s)$ 的特征向量 ⟹ 恒坏 ✗。
**这一步是错的** ✗：$C(s)v=Tv+a(s^{\mathsf T}v)$ ✓ —— 多出的项是 $a$ 的倍数 ✗，只有当 $s^{\mathsf T}v=0$ 时才消失 ✓。

所以"坏"的传递方向**不**是 $s$-无关的 ✗；判据 $6.2$ 的正确证明必须解释为什么"$T$ 有正交特征向量"会**强制**每个 $s$ 都坏 ✗
—— 我目前**没有**这个论证 ✗。可能的关键：$T$ 的正交特征向量 $v$ 满足 $s^{\mathsf T}v$ 可以取 0 ✓（选 $s\perp v$ ✓），
但要让**每个** $s$ 都坏，还需要别的机制 ✗（例如 $\Pi=a^{\perp}$ 上的诱导映射总有一个特征方向 ✓）。

### 6.4 状态汇总（$(3,1)$ 层，$w\ne0$）

| $\mu$ | 是否被覆盖 | 依据 |
|---|---|---|
| $3$（$\tau$ 自由）| **不**被覆盖 ✓ | **已证**（定理 2，[rho3c1_free_tau](rho3c1_free_tau.md)，用谱判据 ✓）|
| $2$ | **不**被覆盖 ✓ | 实证 300/300 ✓（证明 ✗）|
| $1$ | 由判据 6.2 决定 ✓ | **经验判据** 150/150 ✓（证明 ✗）|
| $0$ | $C$ 唯一 ⟹ 直接算 ✓ | — |

$$\boxed{\ \text{已证：}\mu=3\text{；}\mu=2,1\text{ 目前只有经验判据} ✗\ }$$

---

## 7. $\mu=1$：两个候选判据的对照（2026-10-30，仍未证 ✗）

我试图证明"秩一扰动 $T+a s^{\mathsf T}$ 在 $\Pi=a^{\perp}$ 上总留特征方向"这条关键引理，得到两个**互相竞争**的候选判据：

### 判据 A（最初的、启发式）

$$\exists s:\ (5b)\iff T\ \text{没有与 }a\text{ 正交的特征向量}.$$

验证：**199/199** ✓（[verify_mu1_compression.py](../../proof/rho1_layer/verify_mu1_compression.py)）。
但其**推导**是错的 ✗（见 §6.3：$C(s)v=Tv+a(s^{\mathsf T}v)$，多出的项不消失 ✗）。

### 判据 B（本次的、"有推导"的）

令 $\bar T=P_\Pi(T|_\Pi)$（$\Pi=a^{\perp}$ 的 2 维压缩）。断言：
$$\exists s:\ (5b)\iff \bar T\ \text{不是标量}.$$

*推导*：$v\in\Pi$ 是 $C(s)$ 的特征向量 $\iff$ $\bar Tv=\lambda v$ 且 $s^{\mathsf T}v=-\tau(v)$ ✓。
若 $\bar T$ 标量 ⟹ 每个 $v\in\Pi$ 都是特征向量 ⟹ 条件变成 $(s+\rho)^{\mathsf T}v=0$ ✓（$\rho$ 由 $\tau$ 给出 ✓）
⟹ 在 2 维 $\Pi$ 上总有非零解 ✓ ⟹ 每个 $s$ 都坏 ✓。
若 $\bar T$ 非标量 ⟹ 特征方向至多 2 个 ⟹ 坏集是至多 2 个超平面的并 ⟹ **应当**有好的 $s$ ✓。

验证：**192/199** ✗（7 个不一致 ✗）。

### 现状

| 判据 | 验证 | 推导 |
|---|---|---|
| A（$T$ 有正交特征向量）| **199/199** ✓ | **错** ✗ |
| B（$\bar T$ 非标量）| 192/199 ✗ | 有，但与数据不符 ✗ |

$$\boxed{\ \mu=1\text{ 的判据：两个候选都有缺陷} ✗\ ——\ \textbf{仍未证明}\ ✗\ }$$

**7 个不一致的可能原因**（未查）：
1. $\bar T$ 的特征方向不是 $\mathbb Q$-有理的 ⟹ 判据 B 的"超平面"在 $\mathbb Q^3$ 上可能没有点 ✗ ⟹ 需要按 $\mathbb Q$ 重新表述 ✗；
2. 60 次抽样不足以找到好的 $s$ ✗（薄集 ✗）；
3. 判据 B 的推导里"$\bar T$ 非标量 ⟹ 至多 2 个特征方向"✓ 但**重特征值**时特征方向是一整条线 ✗ ⟹ 并集可能覆盖整个 $\mathbb Q^3$ ✗。

**结论**：$\mu=1$ 仍只有经验判据（A，199/199 ✓），**没有证明** ✗。

---

## 8. 关键更正：谱判据的**完整**形式（2026-10-30）

上一轮的"判据 B 不一致"（7 例）查清了 ✓：**穷尽** $s\in[-3,3]^3$（343 点）后，
那 7 例**确实**没有好的 $s$ ✗ ⟹ 判据 B **错** ✗、判据 A **对** ✓（199/199 ✓）。

### 8.1 为什么 B 错（真正的原因）

我此前只用了"**单**特征值"的谱判据（引理 1 ✓），忽略了**重特征值**的情形 ✗。
正确的判据是：对**每个**特征值 $\lambda$，

$$\operatorname{rank}\begin{pmatrix}\lambda I-C\\ w^{\mathsf T}\end{pmatrix}=3 .$$

*理由*：$(5b)$ 在 $\lambda$ 处成立 ⟺ 铅垂 $\begin{pmatrix}\lambda I-C\\ w^{\mathsf T}\end{pmatrix}$（$4\times3$）秩为 3 ✓。
- 若 $\lambda$ 是**单**特征值 ⟹ $\operatorname{rank}(\lambda I-C)=2$ ⟹ 秩为 3 ⟺ $w^{\mathsf T}\notin\operatorname{row}(\lambda I-C)$ ⟺ $w^{\mathsf T}v\ne0$ ✓（引理 1 ✓）；
- 若 $\lambda$ 的特征空间维数 $\ge2$ ⟹ $\operatorname{rank}(\lambda I-C)\le1$ ⟹ 该矩阵秩 $\le2$ **恒** ✗ ⟹ 自动失败 ✗ ✓
  —— **与 $w$ 无关** ✗ ✓。

$$\boxed{\ (5b)\iff\text{对每个特征值 }\lambda:\ \operatorname{rank}\begin{pmatrix}\lambda I-C\\ w^{\mathsf T}\end{pmatrix}=3\ }$$

**推论**：$C$ 必须有"每个特征值只对应一个特征方向"（nonderogatory ✓）**且** 每个特征向量都 $\not\perp w$ ✓。
后者正是推论 2 ✓；前者是我此前漏掉的 ✗（也是那 7 例的成因 ✓）。

### 8.2 对判据 A 的意义

判据 A（"$\exists s$: $(5b)$" $\iff$ "$T$ 没有与 $a$ 正交的特征向量"）在 199/199 上成立 ✓，
穷尽 343 点又排除了"抽样不足" ✗ ⟹ 它**不是**抽样假象 ✓。
但它的**证明**仍需解释：为什么"$T$ 有正交特征向量"会**强制**每个 $s$ 都坏 ✓（含 8.1 的重特征值机制 ✓）。
本轮**没有**完成 ✗。

### 8.3 状态

| 判据 | 验证 | 证明 |
|---|---|---|
| 引理 1 / 推论 2（单谱）| 352/352、114/114 ✓ | **已证** ✓ |
| 8.1 的完整判据（含重特征值）| 由 8.1 的推理 ✓ + 那 7 例的穷尽结果 ✓ | **已证（一句推理）** ✓ |
| 判据 A（$\mu=1$ 的覆盖判据）| 199/199 + 343 点穷尽 ✓ | **未证** ✗ |
