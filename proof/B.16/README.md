# B.16 · 分层判据

> **对应 docs**：[docs/02](../../docs/02_theorems_proven.md) 的 `B.16` 条目（§0.1 归并表）。

## 命题

**B.16（a）〔原 B.16〕（按 $\operatorname{rank}(J_{\mathcal Z}|_V)$ 的分层判据；专家 2026-11-04 §9 建议的分层纲领的第一步）**
设 $\mathcal Z\in\mathrm{Gr}(d,K)$ 可容许（$(5a)$ 成立），
$$S:=V\cap\mathcal Z,\qquad s:=\dim S\ (\in\{0,\dots,\min(d,\dim V)\}),$$
$$J_{\mathcal Z}:V\to X/\mathcal Z,\ x\mapsto x+\mathcal Z;\qquad
T_{\mathcal Z}:V\to X/\mathcal Z,\ x\mapsto Ax+\mathcal Z;\qquad
N_{\mathcal Z}(\lambda):=T_{\mathcal Z}-\lambda J_{\mathcal Z}.$$
注意 $\operatorname{rank}(J_{\mathcal Z}|_V)=\dim V-s$，故**按 $s$ 分层 = 按 $\operatorname{rank}(J_{\mathcal Z}|_V)$ 分层**
（也正是 G.1/G.2 编码里那个 $O(n)$ 项析取的参数）。则

* **(a)** $s=\dim V$（即 $V\subseteq\mathcal Z$）⟹ **谱可行**；
* **(b)** $s=0$ ⟹ 失败 $\iff\exists\lambda:\operatorname{rank}N_{\mathcal Z}(\lambda)<\dim V$
  $\iff$ 极大子式 gcd 有正次数（即铅笔有**有限零点**）；
* **(c)** 一般情形：失败 $\iff\exists\lambda:\ker N_{\mathcal Z}(\lambda)\not\subseteq S$。

## 纸面证明

*证明*：(a) 由 B.13c，失败需要 $x\in V\setminus\mathcal Z$；$V\subseteq\mathcal Z$ 时该集合为空。
(b) $\ker J_{\mathcal Z}=V\cap\mathcal Z=S=0$，故 $J_{\mathcal Z}$ 在 $V$ 上单射，于是对 $x\ne0$ 有 $J_{\mathcal Z}x\ne0$；
失败 $\iff\exists\lambda,x\ne0:N_{\mathcal Z}(\lambda)x=0\iff\operatorname{rank}$ 掉；对多项式矩阵，"$\exists\lambda$ 使秩掉"
$\iff$ 极大子式的 gcd 有正次数（B.8 之前的行列式因子论证）。 (c) $x\in\ker N_{\mathcal Z}(\lambda)$ 即
$T_{\mathcal Z}x=\lambda J_{\mathcal Z}x$；失败的附加要求是 $J_{\mathcal Z}x\ne0$，即 $x\notin\mathcal Z$；
而 $\ker N_{\mathcal Z}(\lambda)\subseteq V$，故"存在 $x\in\ker N_{\mathcal Z}(\lambda)\setminus(V\cap\mathcal Z)$"
$\iff\ker N_{\mathcal Z}(\lambda)\not\subseteq S$。$\square$


"gcd 有正次数" 与 B.12 可观性判据完全一致，`tools/verification/stratum_criterion.py`）。
*注（2026-11-04 推定的一步，**已否决**）*：曾猜想"中间层永不失败"，若成立则可把上述三条判据塌缩成 $s=0$ 一条。
该猜想**为假**：存在 $s=1$、$q=1$、$(5a)$ 成立而 $(5b)$ 失败的实例（此时 $U=\mathcal LV=\mathbb C^q$ 必然含特征向量）。
原因是**分层与失败条件并不同构**：$s=\dim V-\dim U$ 只约束 $U$ 的维数，而失败要求 $U$ 含 $\Lambda$ 的特征向量
（B.12）。所以 $s$-分层服务于记账（编码析取、可容许性），不简化谱条件。细节见 `attempts/78`。
*注*：(a) 说明"顶层（$\mathcal Z\supseteq V$）永远可行"——所以整族不可行只能发生在 $s<\dim V$ 的层；
(b) 说明 $s=0$ 层上判据**不需要**额外的 $x\notin\mathcal Z$ 条件（单射保证了它），这是最干净的层。

**B.16（b）〔原 B.16b〕（中间层的结构限制与一个反例）** 设 $\mathcal L$ 满足 $(5a)$、$\mathcal Z=\ker[C;\mathcal L]$、$S=V\cap\mathcal Z$。则

1. **（必要条件）** $A(S)\subseteq\mathcal Z$。即：中间层（$s>0$）上的可容许增广**必须**把 $S$ 映进 $\mathcal Z$；
2. 若还有 $A(S)\subseteq S$（$S\ne0$），则 $S$ 是 $\ker C$ 内的 $A$-不变子空间，与 $(C,A)$ 可观测矛盾；因此中间层上只能断言 $A(S)\subseteq\mathcal Z$ 而 $A(S)\not\subseteq S$——**不**能进一步说 $S$ 是"广义特征向量方向"（专家 2026-11-04 §6.1 的更正）；
3. **（反例）** 存在 $(5a)$-可容许、$s=1$ 的实例，其铅笔 $N_{\mathcal Z}(\lambda)$ 对**所有** $\lambda$ 都**不满列秩**
   （$\operatorname{rank}N_{\mathcal Z}(\lambda)=1<2=\dim V$），但 $(5b)$ **成立**——
   故 B.16(b) 的判据在中间层**无效**，必须用 (c) 的核判据。

*证明*：1. 由 $(5a)$ 存在 $T$ 使 $\mathcal LA=T[\mathcal L;CA;C]$。取 $x\in S$：$\mathcal Lx=0$、$Cx=CAx=0$，故
$(\mathcal LA)x=T[\mathcal Lx;CAx;Cx]=0$，即 $\mathcal L(Ax)=0$；又 $C(Ax)=CAx=0$，于是 $Ax\in\ker[C;\mathcal L]=\mathcal Z$。$\square$
2. 若 $A(S)\subseteq S$ 且 $S\ne0$，则 $S$ 是 $\ker C$ 内的 $A$-不变子空间，与 $\operatorname{rank}\mathcal O(C,A)=n$ 矛盾。
3. 具体实例（$n=p+r+2=6$、$p=r=2$、$\dim V=\dim K=2$、$\dim(V\cap K)=1$）：
$$A=\begin{pmatrix}2&-1&1&-1&1&0\\-2&-2&1&0&-1&1\\-2&0&-2&2&0&2\\0&0&-1&1&-2&2\\0&0&0&1&-2&-2\\-2&1&-1&-1&-2&1\end{pmatrix},\
C=\begin{pmatrix}2&0&1&0&1&2\\1&0&0&-1&0&1\end{pmatrix},\
L_0=\begin{pmatrix}1&0&-1&1&0&1\\1&0&1&0&2&1\end{pmatrix},$$
取 $\mathcal Z=K$（$d=2$）则 $s=1$；$(5a)$ 成立、$\operatorname{rank}\mathcal L=2$，而 $(5b)$ 经 B.12 核验**成立**；
同时 $\operatorname{rank}N_{\mathcal Z}(\lambda)\equiv1$（$\lambda=0,\pm1,\pm2,3$ 全部为 1）。
*意义*：这条反例把"**压缩不满列秩 $\ne$ 谱失败**"从口头提醒变成显式实例（正如专家 2026-11-04 §1.4 所告诫），
并说明中间层必须用核判据。

## Lean

* 等级行引用的 Lean 声明：`Criterion.b16b_mapsTo`、`RowSpace`
* 差在哪里：见等级行括注（内核一般只覆盖代数/维数骨架，矩阵实例化多为纸面）

## 精确验证

* 见等级行给出的精确验证数字。

## 状态与历史

*等级*：**[已证-纸面]** $+$ **[精确验证]**（$s=0$ 层：402 个随机可容许 $(\mathcal Z,q)$ 样本上
*等级*：1、2 **[已证-纸面]** $+$ **[Lean-conditional]**（`Criterion.b16b_mapsTo`：抽象映射层面，矩阵实例化见 `RowSpace`）；3 **[精确验证]**（有理算术）。
* 2026-11-06：按 docs/proof 分工契约，从 docs/02 迁入本卷宗（证明逐字保留）。



## 验证状态

| 维度 | 状态 |
|---|---|
| 纸面证明 | 完整（`## 纸面证明` 一节，可直接用于写论文）|
| 专家复核 | **已复核：成立**（依据 `25_review_checklist-answer.md`）|
| Lean | `[Lean-conditional]` —— 内核覆盖代数/维数骨架，矩阵实例化仍是纸面 |
| 精确验证 | [精确验证] |

## 支撑目录

无（证据全部在本卷宗内）。

## 专家复核意见（成立）

中间层（$0<s<\dim V$）的正确判据是 $\exists\lambda:\ker N_Z(\lambda)\not\subseteq S$，**不能**用 $N_Z(\lambda)$ 满列秩；该判据对固定 $Z$ 可代数判定，但对"$\exists Z$"仍只是半代数可行性。
