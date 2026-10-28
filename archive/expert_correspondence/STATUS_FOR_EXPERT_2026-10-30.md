# 现状、路线与遇到的问题（供专家参考）

> 本文档自包含，不需要其他材料。所有结论标明"已证/已验证/未证"。
> 目的：说明当前在证明或证伪该问题上的进展、试过的路线、以及具体卡住的技术问题。

---

## 1. 问题与记号

给定 $A\in\mathbb Q^{n\times n}$、$C\in\mathbb Q^{p\times n}$、$L_0\in\mathbb Q^{r\times n}$。求最小的 $q$，使存在 $R\in\mathbb Q^{(q-r)\times n}$，令 $\mathcal L=\binom{L_0}{R}$（$q$ 行、行满秩）满足

$$(5a)\ \operatorname{rank}[\mathcal LA;\mathcal L;CA;C]=\operatorname{rank}[\mathcal L;CA;C],\qquad
(5b)\ \operatorname{rank}[\lambda\mathcal L-\mathcal LA;CA;C]=\operatorname{rank}[\mathcal L;CA;C]\ \ \forall\lambda\in\mathbb C .$$

记最小值为 $q_{\min}$；问其的计算复杂度。这两条与最小阶线性功能观测器的经典存在条件（Fernando–Trinh–Jennings, IEEE TAC 2010）逐项相同。

**记号**：$\mathcal J=\operatorname{row}[C;CA]$，$j=\dim\mathcal J$；$X=\mathbb C^n/\mathcal J$，$\pi$ 为商映射；$\mathcal V=\operatorname{row}\mathcal L$，$\mathcal U=\pi(\mathcal V)$，$\rho=\dim\mathcal U$，$c=\dim(\mathcal V\cap\mathcal J)$，故 $q=\rho+c$；$B=\pi(\mathcal J A)$；$\beta(h)=\pi(hA)$（$h\in\mathcal J$）。

**层的写法**：固定 $(\rho,c)$ 与 $(\mathcal U,\mathcal H)$（$\dim\mathcal U=\rho$、$\mathcal H\subseteq\mathcal J$、$\dim\mathcal H=c$），取 $\pi$ 的截面 $s$，对每个 $u$ 和参数 $\tau(u)$ 取行 $\ell(u)=s(u)+\tau(u)$；则铅笔 $Q_{\mathcal V}(\lambda)$ 的行是 $\lambda u_i-\widetilde T(u_i)-\beta(\tau_i)$ 与 $-\beta(h_s)$，其中 $\widetilde T(u_i)$ 是 $T(u_i)=\pi(u_iA)$ 的任一提升。记 $\mathcal A$ 为满足 $(5a)$ 的 $\tau$ 的集合（仿射）；$\mathrm{Bad}\subseteq\mathcal A$ 为 $(5b)$ 失败的集合。

---

## 2. 已建立的事实

### 2.1 $(5a)$ 的商形式（曾两次写错，此处为更正后的版本）

$$(5a)\iff \pi(\mathcal V A)\subseteq\pi(\mathcal V).$$

**注意**：$\pi(xA)$ 在 $X=\mathbb C^n/\mathcal J$ 上**不是良定义的单值映射**，因为 $A(\mathcal J)\not\subseteq\mathcal J$；偏差恰好是 $B=\pi(\mathcal J A)$。因此不存在把 $(5a)$ 化归为"某个线性算子 $T$ 在 $\mathcal U$ 上不变"的等价形式；$(5a)$ **依赖 $\mathcal V$ 的提升**（在层框架里就是 $\tau\in\mathcal A$）。等价的写法是 $T(\mathcal U)\subseteq\mathcal U+B$，其中 $T$ 在 $X/B$ 上良定义。

*这句话的直接后果*：任何"枚举 $T$-不变子空间"的做法都无法处理 $(5a)$。我此前试过这条路，失败（见 §4.3）。

### 2.2 $(5b)$ 的等价形式与"上界免费"

$(5b)\iff\operatorname{rank}Q_{\mathcal V}(\lambda)=\rho$ 对一切 $\lambda$；且由 $(5a)$ 可得 $\operatorname{rank}Q_{\mathcal V}(\lambda)\le\rho$ 对一切 $\lambda$（所以 $(5b)$ 的内容只是"秩不下垂"）。
等价地：全部 $\rho\times\rho$ 子式的 $\gcd_{\mathbb C[\lambda]}$ 为非零常数。

### 2.3 $\tau$ 量词可消（有限判据）

设子式个数为 $N$、次数界 $D_\lambda\le\rho$。则存在 $D_0\le 2D_\lambda(N-1)$，使

$$\exists\tau\in\mathcal A:\ \gcd=1\iff\exists\ \Phi_D\ \text{的极大子式}\ \Delta:\ \Delta|_{\mathcal A}\not\equiv0 .$$

（$\Phi_D$ 是乘子映射：把 $N$ 个次数 $\le D$ 的多项式送到 $\sum a_ip_i$；引理证明：$\Phi_D$ 满射在 $D$ 上向上封闭，再对 $N$ 归纳，$N=2$ 用 Sylvester 矩阵。）

**规模**：$N=\binom{\rho+c}{\rho}\binom{d}{\rho}$，Bézout 矩阵规模 $\Theta(\rho^2N^3)$。所以 $\rho$ 固定时（如 $\rho=2$）此路是多项式 ✓；$\rho$ 随 $n$ 增长时是**指数规模** ✗。**给定 $\tau$ 时**验证 $(5b)$ 不必展开子式，用线性铅笔的常秩判定即可（多项式）。

### 2.4 固定 $(\mathcal U,\mathcal H)$ 且"容器唯一"时的判据

设 $c\ge\rho-1$ 且 $\dim\beta(\mathcal H)=\rho-1$，$W_0=\beta(\mathcal H)$。令 $E=\{(\tau,\lambda):\lambda u_i-\widetilde T(u_i)-\beta(\tau_i)\in W_0\ \forall i\}$、$\mathrm{Bad}=\pi_\tau(E)$。则 $E$、$\mathrm{Bad}$ 都是仿射的、$\mathrm{Bad}\subseteq\mathcal A$，且

$$\text{该 }(\mathcal U,\mathcal H)\ \text{可行}\iff\dim\mathrm{Bad}<\dim\mathcal A .$$

（理由：$(5b)$ 失败 $\iff$ 存在 $(\le\rho-1)$ 维、含 $\beta(\mathcal H)$ 的子空间装下所有行；$\dim W_0=\rho-1$ 使这样的子空间唯一，于是失败 $\iff\mathrm{Bad}\ne\varnothing$。）
在 200 个构造实例上，对每个实例在 $\mathcal A$ 上抽 12 个 $\tau$：110 个"全可行"、90 个"全不可行"、0 个"一半一半"，与该结论一致。

### 2.5 已知可判的层

| 层 / 情形 | 判据 |
|---|---|
| $\rho=0$ | $\mathcal V\subseteq\mathcal J$，$(5b)$ 自动 |
| $\rho=d$ | $(D_W^{\mathsf T},T_W)$ 可观测（PBH）|
| $\rho=d$ 且 $c_0=1$ | $v_W$ 是 $T_W$ 的循环向量 |
| $(2,1)$，$w=\beta(h)\ne0$ | $\mathrm{Bad}$ 仿射 $\Rightarrow$ 维数比较（同 2.4）|
| $(2,1)$，$w=0$ | 恒不可行（首一二次必有根）|

$(2,1)$、$w=0$ 的"恒不可行"在 423 个实例上复核过（全部不可行）。

### 2.6 可判定性

固定 $(\rho,c)$ 后层判定可判定：它只依赖有限多个秩，每个签名的可行性是 $\mathbb C$ 上 constructible 集的非空性问题，由 Chevalley–Tarski 可判定。**这不给出多项式算法。**

### 2.7 已被否定的判据（附数据）

| 判据 | 否证方式 |
|---|---|
| 层可行 $\iff\dim K\ge\rho$，$K=\{b\in B:T(b)\in B\}$ | 显式反例：$n=4$、$\rho=2$、$c=1$，$\dim K=0$ 而 $(5a)\wedge(5b)$ 成立 |
| 层可行由 $(\rho,c,\mu,\nu)$ 决定（$\mu=\dim(B\cap\mathcal U)$、$\nu=\dim\beta(\mathcal H)$）| 同一 $(\rho,c,\mu,\nu)=(3,1,1,0)$ 下：354 个可行、160 个不可行 |
| 层可行由 $(\rho,\mu,\nu,\kappa)$ 决定（$\kappa=\dim\ker\{(d\tau,d\lambda):d\lambda u_i=\beta(d\tau_i)\ \forall i\}$）| 4 个不同组合，每个都同时出现可行与不可行 |

---

## 3. 难度的定位

由 2.3 + 一条观察：$(5b)$ 是**开条件**，在固定 $(\mathcal U,\mathcal H)$ 上"泛型成立"
（200 个构造实例中，$\mathrm{Bad}$ 覆盖整个 $\mathcal A$ 的只有 4 个，约 2%）。

于是层可行 $=\exists(\mathcal U,\mathcal H)$ 满足"类型条件 + $(5a)$"，**且**该 $(\mathcal U,\mathcal H)$ 的型层不被 $\mathrm{Bad}$ 覆盖。把后一半单独写出：

> **CQ**：给定实例与 $(\rho,c)$，判定"$(\text{类型}+(5a))$ 型层是否**完全**落在 $\mathrm{Bad}$ 里"。

- $\rho=2$：容器唯一 $\Rightarrow$ $\mathrm{Bad}$ 仿射 $\Rightarrow$ 维数比较（2.4）$\Rightarrow$ 已解；
- $\rho\ge3$：$\mathrm{Bad}$ 是投影 $\Rightarrow$ CQ 未解。

### 3.1 关于 CQ 的一个有限域观察

取 §2.7 中那个反例实例（整数数据），模一个小素数后在 $\mathbb F_3$ 上**穷尽枚举**全部 4 维子空间（RREF 唯一表示），筛出满足 $\mathcal V\supseteq\operatorname{row}L_0$、类型 $(3,1)$、$(5a)$ 的：

$$18\ \text{个候选，其中 }(5b)\text{ 成立的}\ 0\ \text{个}.$$

即：在该实例上，$\mathbb F_3$ 的型层**完全**落在 $\mathrm{Bad}$ 里。这只说明"完全覆盖"会发生；它**不**推出 $\mathbb C$ 上也如此（$\mathbb F_p$ 无解不能推出 $\mathbb C$ 无解；反方向才成立）。

### 3.2 关于 $\mathbb C$ 侧的一个候选反例

同一实例（$\mathbb Q$ 上）存在一个 $\mathcal V$ 满足类型 $(3,1)$ 与 $(5a)$，但 $(5b)$ 失败；对该 $\mathcal V$ 的 20 个 $\tau$ 变体、以及另起的 14 个同类型层样本，$(5b)$ **全部失败**。这只说明该实例"看起来"不可行；要确认需要证明整个型层被覆盖（即 CQ），未做到。

---

## 4. 试过的路线与遇到的问题

### 4.1 用秩型不变量判定（失败，见 2.7）

三次尝试（$\dim K$、$(\rho,c,\mu,\nu)$、加细的 $(\rho,\mu,\nu,\kappa)$）都被显式数据否定。结论：可行性依赖子空间的方向，不能由这类有限秩签名决定。

### 4.2 把 $\tau$ 量词消除后当成多项式算法（规格错误）

我一度把 2.3 的"有限判据"表述为"多项式判定"。这是不准确的：$N$ 与 Bézout 矩阵规模在 $\rho$ 随 $n$ 增长时是指数级（见 2.3 的规模公式）。已更正为"$\rho$ 固定时多项式；否则只是有限判据"。

### 4.3 用商算子枚举型层（失败，原因是 2.1）

原计划：显式算出 $A$ 在 $X$ 上的"诱导映射" $T$，用 $\ker g(T)$ 枚举 3 维 $T$-不变子空间，从而穷尽型层。
自检（对随机 $\mathcal L$ 比较"$T(\mathcal U)\subseteq\mathcal U$"与直接检验的 $(5a)$）给出 **297/298** 一致 —— 不一致的那一例暴露出：$\pi(xA)$ 在 $X$ 上**不是良定义的单值映射**（2.1），所以"$T$-不变"与 $(5a)$ **不是**同一件事；这条路线作废。

### 4.4 试图为 CQ 找"一般位置"论证（未成功）

若型层与 $\mathrm{Bad}$ 都是"足够一般"的代数集，则"型层 $\not\subseteq$ $\mathrm{Bad}$"可由维数/横截性看出。没有做到：型层含等式型约束（$\dim\pi(\mathcal V)=\rho$、$\dim(\mathcal V\cap\mathcal J)=c$），$\mathrm{Bad}$ 是投影集（非闭），两者都不适合直接做横截性论证。

---

## 5. 两条方向上的可能做法（按"需要什么"列出）

### 5.1 若目标是"$q1$ 为真（hard）"

- **需要**：一个从某个已知难问题到"层可行"的归约；关键环节是把"组合数据不可满足"翻译成"型层被 $\mathrm{Bad}$ 完全覆盖"。
- **已知障碍**：$\mathrm{Bad}$ 由 $A$ 与 $\mathcal V$ 决定，不像静态输出反馈那样可以逐条设计多项式；且 $(5b)$ 的自然量是"结式/判别式是否为零"（两态），而不是 Routh 行列式的**符号**，所以经典的符号编码方式不能直接用。
- **文献**：目前没有找到"给定仿射族是否含常秩 pencil 成员"的 hardness 结果（Rubei 2022、de Seguins Pazzis 2025 研究的是常秩仿射子空间的最大维数与结构）。

### 5.2 若目标是"$q1$ 为假（polynomial）"

- **观察**：$(5b)$ 等价于"铅笔的 Kronecker 型只含零块与右最小指标"（无有限/无穷初等因子）—— 一个**离散**不变量上的条件。于是层判定 $=$ "$\exists\mathcal V$（类型 + $(5a)$）使其铅笔的 Kronecker 型属于给定集合"。
- **需要**：这类"**子空间补全**"问题的判据（给定部分行的结构，能达到哪些 Kronecker 型）。文献中对应的"**行/列补全**"版本由 Dodig (LAA 2008) 给出完整解（有限条不等式），但其补全对象是**任意铅笔的行/列**，而这里的自由度是**子空间**，两者不同。
- **状态**：该"子空间补全"版本我没有找到现成判据，也未证明。

---

## 6. 具体想请教的问题

**Q1（关于 CQ）**：判定"$(\text{类型}+(5a))$ 型层是否完全落在 $\mathrm{Bad}$ 里"，是否有已知的判据或算法？
等价说法：给定一个仿射族 $\{P(\tau,\lambda)\}$（对 $\tau$ 仿射、对 $\lambda$ 线性），判定"每一个 $\tau$ 都存在某个 $\lambda$ 使秩 $<\!\rho$"。
若一般情形未知：是否有针对"秩上界恒成立（即所有 $(\rho+1)$ 阶子式恒为零）"这一特殊结构的已知结果？

**Q2（关于子空间补全）**：在"铅笔的行空间必须包含给定子空间、且满足给定的维数型条件"的约束下，**可达的 Kronecker 型**是否有已知刻画？
若有，是否像 Dodig 的行/列补全那样可以写成有限条关于不变量（次数、最小指标）的不等式？

**Q3（关于硬度）**：是否有已知结果（多项式算法或 hardness）针对"**仿射族是否含指定 Kronecker 型（特别是常秩型）的成员**"这个问题？
若有，是否适用于"行空间被约束在一个给定子空间族里"的情形？

**Q4（技术性）**：$\mathrm{Bad}$ 是投影集（constructible 但不闭）。对于"型层 $\subseteq\mathrm{Bad}$"这类判定，是否有比一般量词消去更有效的方法（例如利用 $\mathrm{Bad}$ 的纤维是仿射的、或利用 $\lambda$ 的次数界 $\le\rho$）？

---

## 附：$\mathrm{Bad}$ 的具体形式

固定 $(\mathcal U,\mathcal H)$ 后，设铅笔的行按 $\lambda$ 是仿射的、共 $q=\rho+c$ 行 $d$ 列；则

$$\mathrm{Bad}=\{\tau\in\mathcal A:\ \exists\lambda,\ \operatorname{rank}Q(\tau,\lambda)\le\rho-1\}
=\pi_\tau\bigl(V(I)\cap(\mathcal A\times\mathbb C)\bigr),\quad I=\langle\text{全部 }\rho\times\rho\text{ 子式}\rangle .$$

（$I$ 的次数界：每个子式对 $\lambda$ 的次数 $\le\rho$。）
