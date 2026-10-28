# 受限铅笔补全模型（专家优先级 2 的第一份草案）

> 2026-10-30。目标：把本项目的"层判定"写成一个**受限矩阵铅笔补全问题**，并逐项对照 Dodig 的行/列补全理论，
> 说明多出来的约束在哪、为什么现成定理不能直接用。
> 本文是**问题重述**，不含新定理 ✗。

---

## 1. 数据与层

给定 $A\in\mathbb C^{n\times n}$、$C\in\mathbb C^{p\times n}$、$L_0\in\mathbb C^{r\times n}$、维数型 $(\rho,c)$。
记 $\mathcal J=\operatorname{row}[C;CA]$、$X=\mathbb C^n/\mathcal J$、$\pi$ 为商映射、$B=\pi(\mathcal J A)$、$d=n-\dim\mathcal J$。

**候选族**

$$\mathfrak F_{\rho,c}=\Big\{\mathcal V\subseteq\mathbb C^n:\ \operatorname{row}L_0\subseteq\mathcal V,\ \dim\pi(\mathcal V)=\rho,\ \dim(\mathcal V\cap\mathcal J)=c,\ \pi(\mathcal V A)\subseteq\pi(\mathcal V)\Big\}.$$

（第三、四条就是"类型条件 + $(5a)$"。）

**铅笔**：取 $\mathcal V$ 的一组行 $\ell_1,\dots,\ell_q$（$q=\rho+c$），则
$$Q_{\mathcal V}(\lambda)=\big[\lambda\ell_i-\ell_iA\ ;\ CA\ ;\ C\big],$$
它是 $(\rho+\dim\mathcal J)\times d$ 型的**线性铅笔**（$\lambda$ 一次）。$(5b)\iff\operatorname{rank}Q_{\mathcal V}(\lambda)=\rho$ 对一切 $\lambda$。

---

## 2. 要问的补全问题

> **受限补全问题（RCP）**：$\mathfrak F_{\rho,c}$ 中的 $\mathcal V$ 能实现哪些 **Kronecker 型**？
> 特别地：能否实现"**没有正则初等因子**"这一型（即 $(5b)$ 成立）？

按 Kronecker 标准形，$Q_{\mathcal V}$ 的型由下列数据组成：
- 有限初等因子（对应有限特征值 $\lambda$）；
- 无穷初等因子；
- 左最小指标 $\varepsilon_1\le\dots\le\varepsilon_p$；
- 右最小指标 $\eta_1\le\dots\le\eta_m$。

在层归一化（以 $\mathcal U$ 的坐标为准）下，$Q_{\mathcal V}$ 的 $\lambda$-系数矩阵是 $[I_\rho;0]$ ⟹ $\operatorname{rank}Q_1=\rho$ ✓
⟹ **无穷初等因子自动没有** ✓（与专家 2026-10-30 的说法一致 ✓）。故
$$(5b)\iff\text{无有限初等因子}\iff\text{无正则块}.$$

---

## 3. 与 Dodig 行/列补全的逐项对照

| 项 | Dodig 的行/列补全 | 本项目（RCP）|
|---|---|---|
| 已知部分 | 一个**子铅笔**（若干行/列给定）| 一个**子空间** $\mathcal V\supseteq\operatorname{row}L_0$、以及**类型** $(\rho,c)$ |
| 自由部分 | 新增的**行或列**，彼此**独立**（任意取值）| 行必须**同出一个子空间** $\mathcal V$，且 $\dim\pi(\mathcal V)=\rho$、$\dim(\mathcal V\cap\mathcal J)=c$ ✗（不独立 ✗）|
| 附加动力学 | 无 | $(5a)$：$\pi(\mathcal V A)\subseteq\pi(\mathcal V)$ ✗（把 $\mathcal V$ 与 $A$ 耦合）|
| 结论形式 | 有限条关于不变量（次数、最小指标）的不等式 ✓ | 未知 ✗ |
| 复杂度 | 未见 ✗ | 未知 ✗ |

**关键差异（为什么不能直接套用）**：

1. **自由度不是"独立的行"** ✗：Dodig 的自由度是"任意新增行"，其可达 Kronecker 型只受**行数/列数**约束；
   本项目的自由度是"子空间 $\mathcal V$ 的选取" ✓ —— 一旦选定 $\mathcal V$，**所有**行同时确定（可以换基，但那只是基变换 ✗）。
   换言之：Dodig 的自由参数是 $\mathbb C^{k\times n}$（整个空间），本项目的是 $\mathrm{Gr}(\rho+\dim\mathcal J,n)$ 的一个代数子集 ✓。
2. **$(5a)$ 把 $\mathcal V$ 与 $A$ 耦合** ✗：$\mathcal V$ 不能任意取，必须"$\pi$-不变" ✓ —— 这是一个**非代数无关**的约束
   （它依赖 $A$ 的作用 ✓），使可达集变小 ✗。
3. **类型条件是等式** ✗：$\dim\pi(\mathcal V)=\rho$、$\dim(\mathcal V\cap\mathcal J)=c$ —— 在格拉斯曼坐标下是"秩恰为 $\rho$"型条件 ✓（既有 $\le$ 又有 $\ge$ ✓），
   因此可达集**不是**开集 ✗，也不是闭集 ✗（是 constructible ✓）。

$$\boxed{\ \text{RCP} = \text{"在 } \mathrm{Gr}\text{ 的一个 constructible 子集上，铅笔能达到哪些 Kronecker 型"}\ }$$

---

## 4. 三个必要的子问题（按可判定性递增）

### （a）单点问题（已解）

给定 $\mathcal V$，判定 $(5b)$：**多项式** ✓（常秩铅笔判定 / 全部极大子式的 gcd）。

### （b）内层覆盖问题（未解 ✗）

固定 $(\mathcal U,\mathcal H)$（即固定 $\mathcal V$ 的"骨架"），问 $\tau$ 的仿射集 $\mathcal A$ 是否**完全**落在 $\mathrm{Bad}$ 里。
- $\rho=2$：$\mathrm{Bad}$ 仿射 ⟹ 维数比较 ✓（定理 29.1）；
- $\rho\ge3$：$\mathrm{Bad}$ 是投影 ✗ ⟹ 未解 ✗。
- **专家建议的技术路线**：按子式对 $\lambda$ 的**实际次数**分层；每层上 $\mathrm{Bad}$ 是**确定的秩退化条件** ✓（$\Phi_D(\tau)$ 不满秩 ✓），
  再逐层判定覆盖 ✓ —— 但分层的规模与层内判定成本未算 ✗。

### （c）外层问题（未解 ✗）

$\exists(\mathcal U,\mathcal H)$：即 $\mathfrak F_{\rho,c}\ne\varnothing$ **且**对应内层不被覆盖 ✓。这是 CQ 的另一半。
注意 $(5a)$ **依赖提升** ✗（$\pi(xA)$ 在 $X$ 上不良定义 ✓），所以不能把它化归为"$\overline T$-不变子空间"✗
（只有 $(5a)\Rightarrow\overline T$-不变 ✓，反向不成立 ✗，见 [docs/02 A.0](../../docs/02_theorems_proven.md)）。

---

## 5. 一个"够用"的精确子问题

若能把 RCP 化到下面这个形式，层判定就是有限检验（$\rho$ 固定时多项式）：

> **目标形式 T**：存在**有限**个由 $(\rho,c,d)$ 决定的整数元组集合 $\mathcal K$，使
> $$\mathfrak F_{\rho,c}\ne\varnothing\ \text{且内有可行的 Kronecker 型}\iff \exists\kappa\in\mathcal K:\ \kappa\ \text{在}\ \mathfrak F_{\rho,c}\ \text{上可实现},$$
> 且"$\kappa$ 可实现"是**有限条关于不变量（次数、最小指标）的不等式** ✓。

已知的类比：Dodig（2008 I/II）、Dodig–Stošić（2019）、Dodig（2026）证明了**行/列补全**版有这种形式 ✓
（有限条不等式 ✓）。RCP 是否也有，**未知** ✗。

---

## 6. 目前的一点点实证（不能当证明 ✗）

- $(2,1)$：$(5b)$ 失败 ⟺ $\mathrm{Bad}\ne\varnothing$（容器唯一）⟹ 型层可行的判据已完整 ✓；
- $(3,1)$：在 $\mathbb F_3$ 上穷尽一个实例的型层（18 个候选）⟹ **全部**失败 ✓ ⟹ "型层被完全覆盖"**可以发生** ✓
  （但这不说明 $\mathbb C$ 上如何 ✗，也不给可达 Kronecker 型的刻画 ✗）。

---

## 7. 下一步（按专家优先级 3）

1. 把 **(b) 内层**写成"按实际次数分层 + 每层秩退化条件"的形式 ✓（纸面 ✓，可核对 ✓）；
2. 在 $(3,1)$ 上**枚举验证**这个分层形式与直接 gcd 判定一致 ✓（实验 ✓）；
3. 然后才谈 (c) 外层 ✗。

---

## 8. 优先级 3 的第一步：**实际次数分层确实非平凡**（测量，2026-10-30）

脚本：[degree_strata.py](../../proof/rho1_layer/degree_strata.py)（精确有理算术）。
在上百个层样本（$\rho\in\{2,3\}$、$c=1$、$d\le6$，$\tau$ 每个样本 6 个方向）上，计算全部 $\rho\times\rho$ 子式的
**实际 $\lambda$-次数模式**（升序元组）与它们的 gcd 次数。

$$534\ \text{个样本，出现 }\ \mathbf{9}\ \text{种不同的次数模式}$$

| 次数模式 | 样本数 |
|---|---|
| $(1,1,2,3)$ | 183 |
| $(0,1,2)$ | 176 |
| $(0,1,2,3)$ | 74 |
| $(1,2)$ | 46 |
| $(1,2,3)$ | 24 |
| $(0,0,1,1,2,2)$ | 12 |
| $(2,3)$ | 7 |
| $(0,0,0,1,1,1,2,2,2)$ | 6 |
| 其余 | 6 |

**结论**：
1. 专家指出的"次数会随 $\tau$ 跳变"**确实发生** ✓ —— 至少 9 种模式 ⟹ "用统一上界 $\rho$ 写一个 $\Phi_D$" 是**不安全**的 ✗，
   必须按分层求有限析取 ✓（已写进 [theorem.md §17](../../proof/rho1_layer/theorem.md)）。
2. 另有 **6 个样本出现"全部极大子式恒为零"**（即 rank 恒 $<\rho$）⟹ $(5b)$ 在这些样本上**不可达** ✗ ——
   所以判据必须写成"**gcd 为非零常数**"，而不是"gcd 次数为 0" ✗（后者把"恒零"也算进去 ✗）。
3. 该测量**只是**说明分层的存在性与退化情形的存在性 ✓，**不**给出分层数量的一般界 ✗（专家指出的关键成本项仍未知 ✗）。

---

## 9. 优先级 3 第二步：Bézout 判据在"实际次数"下的核对（测量，2026-10-30）

脚本：[verify_bezout_actual_degree.py](../../proof/rho1_layer/verify_bezout_actual_degree.py)（精确有理算术）。
对每个层样本求全部 $\rho\times\rho$ 子式 $p_1,\dots,p_N$，取 $d_*=\max_i\deg p_i$，构造 $\Phi_D$ 的矩阵 $M_D$
（列 = 每个 $p_i$ 的位移副本；目标空间维数 $d_*+D+1$），比较"$M_D$ 满射"与"$\gcd$ 是非零常数"。

| 取值 | 结果 |
|---|---|
| $D=2d_*(N-1)$（**正确**）| 一致 **19/19** ✓ |
| $D=2\rho(N-1)$（**松上界**）| 不一致 **0/19** ✗（这一批样本恰好都 $d_*=\rho$）|

**解读（重要）**：这一批样本没有覆盖 $d_*<\rho$ 的情形 ✗，所以"松上界"的差别在此**没有暴露** ✗。
而 §8 的测量**确实**出现了 $d_*<\rho$ 的模式（如 $(0,1,2)$、$(1,2)$ ✓）⟹ C1 的更正**在那些模式上才起作用** ✓。
换句话说：**不能**用"$d_*=\rho$ 常见"来为松上界辩护 ✗ —— 它有真实的反例（专家的 $p_1=1,p_2=2$ 就是 ✓）。

## 10. 优先级 3 的下一步

内层覆盖问题在"分层 + 秩退化"形式下变成：

> 对每个次数分层 $s$：判定 $\mathcal A_s\ \subseteq\ \{\tau:\operatorname{rank}M_{D(s)}(\tau)<\text{目标维数}\}$ 是否成立。

这是一个"**秩退化条件覆盖仿射子空间**"的问题 ✓（比一般的投影问题具体 ✓）。
最小试验场：$(\rho,c)=(3,1)$、$d$ 很小、在 $\mathbb F_p$ 上**穷尽**（$\mathbb F_p$ 上型层有限 ✓，可完全枚举 ✓）。

---

## 11. 优先级 3 的收尾状态（2026-10-30）

| 事项 | 状态 |
|---|---|
| 内层问题的"分层 + 秩退化"形式 | 已写出 ✓（§10）|
| Bézout 判据在实际次数下正确 | 已验证 **19/19** ✓（§9）|
| $\mathbb F_3$ 上 $(3,1)$ 型层的**整体**结论 | **18 个候选、0 个可行** ✓（[enum_31_finitefield.py](../../proof/rho1_layer/enum_31_finitefield.py)，穷尽 ✓）|
| $\mathbb F_3$ 上的**分层次**结论 | **未做成** ✗ |

### 11.1 为什么"分层次"没做成（诚实记录）

我写了 [enum_31_strata.py](../../proof/rho1_layer/enum_31_strata.py)：
1. **第一版有 bug** ✗ —— 铅笔只用了 $\lambda L-LA$ 的 4 行，**漏了** $CA$ 与 $C$ 的行，
   于是它报告"18 个全部可行"✗，与 `cond_5b` 的"0 个可行"矛盾 ✗；该输出**作废** ✗；
2. **修正版**（补上 $CA,C$ 行 ✓）枚举 + 分析要算 $\binom{6}{3}\binom{n}{3}$ 个子式，
   运行 25 分钟未完成 ✗ ⟹ **终止** ✗ ⟹ 没有分层次数据 ✗。

### 11.2 已知与未知（清楚分开）

- **已知** ✓：该实例的 $(3,1)$ 型层在 $\mathbb F_3$ 上有 18 个候选、全部不可行 ✓（穷尽 ✓，用 `cond_5a/5b` 堆叠判据 ✓）；
  且 gcd 判据与 Bézout 判据在 19 个 $\mathbb Q$ 样本上一致 ✓。
- **未知** ✗：那 18 个候选各自的次数分层与"每层是否被完全覆盖" ✗；
  $\mathbb C$ 上该实例的型层是否被完全覆盖 ✗（这才是 C31 的关键 ✗）。

### 11.3 下一步（若要补）

把枚举**拆开**：先跑 `enum_31_finitefield.py` 把 18 个候选**缓存到 JSON** ✓（约 4 分钟 ✓），
再单独对 18 个候选做分层分析 ✓（秒级 ✓）。本轮没做这一步 ✗（时间用在了修正版上 ✗）。
