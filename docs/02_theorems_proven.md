# 02 · 已证命题

> **只收有完整证明的命题**（纸面证明或 Lean 检查）。
> 全部 Python 复核（精确算术的实例检查）**不在本文件**——它们在 `proof/<claim>/verify.py`，只算"验证"，不算"证明"。
> 每条：陈述 → 证明 → 等级 → 证明位置。

> **关于"证明"栏的硬度**：本文件每条都写了证明要点，并给出**展开版**的位置。
> 截至 2026-10-30，**全部 18 条**（表内 17 条 + 正文 D.4）**都有展开版**（见下表的"完整证明"列），故一律按 [已证] 计。

| 条目 | 完整证明 |
|---|---|
| A.1 A.2 A.3 | [proof/lower_bound/theorem.md](../proof/lower_bound/theorem.md) |
| B.1 | [proof/pencil_equivalence/README.md](../proof/pencil_equivalence/README.md) |
| B.2 | [proof/top_layer_observability/theorem.md](../proof/top_layer_observability/theorem.md) |
| B.3 | [proof/rho0_layer/README.md](../proof/rho0_layer/README.md) |
| B.4 | [proof/top_layer_observability/theorem.md](../proof/top_layer_observability/theorem.md) §2 引理 2.3 |
| B.5 | [proof/cyclic_vector_criterion/README.md](../proof/cyclic_vector_criterion/README.md) |
| C.1 | [proof/s_j_family/theorem.md](../proof/s_j_family/theorem.md) |
| D.1 D.2 D.3 | [proof/p_is_polynomial/theorem.md](../proof/p_is_polynomial/theorem.md) + [algorithm.md](../proof/p_is_polynomial/algorithm.md) |
| E.1 E.2 | [proof/p_is_polynomial/reduction.md](../proof/p_is_polynomial/reduction.md) |
| F.1 F.2 | [proof/rank_barrier/README.md](../proof/rank_barrier/README.md) |
| G.1（复杂度上界）| [proof/dec_q_existsR/README.md](../proof/dec_q_existsR/README.md) |

---

## A. 维数分解与下界

**A.1** 对任何解 $\mathcal L$：$q=\rho+c$，$\rho=\dim\pi(\mathcal V)$、$c=\dim(\mathcal V\cap\mathcal J)$。
*证明*：$0\to\mathcal V\cap\mathcal J\to\mathcal V\to\pi(\mathcal V)\to0$ 正合。**等级**：定义性 $+$ **[Lean]**（`A3sem.finrank_inter_add_finrank_map_mkQ`：$\dim(T\sqcap B)+\dim(T/B)=\dim T$）。

**A.2** $c\ge\max(c_0,1)$。（**$c_0$ 是项目内下界参数**，与文献 $q_0$ 的恒等式**未证**：$\min(f+g)\ne\min f+\min g$，需证同一配置同时达到两个最小值——专家 2026-11-01 §Q5.5。）
*证明*：$c\ge c_0$ 因 $S\subseteq\mathcal V$；$c\ge1$ 因若 $c=0$，$A$ 在 $\mathcal V$ 上诱导 $\varphi$，其特征向量 $v$ 给 $(\lambda I-A)v\in\mathcal J$，于是 $\dim((\lambda I-A)\mathcal V+\mathcal J)\le q-1+j<q+j$，与 $(5b)$ 矛盾。
**等级**：[已证]（**完整证明**：[proof/lower_bound/theorem.md](../proof/lower_bound/theorem.md) §3）$+$ **[Lean]**
（`Eigen.c_pos_of_five_b`：$V\ne0$、$V\cap J=\bot$、$AV\le V\sqcup J$ 与"$(5b)$ 对所有 $\lambda$ 成立"矛盾——
即 $c\ge1$ 那半；用 `Eigen.exists_eigenvector` 与 `Eigen.finrank_lt_of_eigenvector_mod`。
$c\ge c_0$ 是 $S\subseteq\mathcal V$ 的定义性事实）。

**A.3（下界）** $q_{\min}\ge\max(r+\varepsilon,\ \rho+\max(c_0,1))$。
*证明*：$q\ge r$；$L_0$ 非解时 $q\ge r+1$；再由 A.1、A.2。**等级**：[已证] $+$ **[Lean]**（维数部分：
`A3Bound.a3_rows` 给 $q\ge r$；`A3Bound.a3_epsilon` 给 $q\ge r+\varepsilon$（把"$L_0$ 非解"写成 $V_0\ne V$）；
`A3Bound.a3_rho` 给 $c\ge1\Rightarrow q\ge\rho+1$；`Eigen.c_pos_of_five_b` 从 $(5b)$ 给 $c\ge1$。
**未覆盖**：$\max(c_0,1)$ 里的 $c_0$——它需要 $S$ 的 $A$-侧最小维数（A.4/$P$ 的语言））。
**不紧**：[proof/refuted/](../proof/refuted/README.md) R4 给出下界 3、真值 4 的实例（本例 $q_0=4$，**A.4 能补上**）。

**A.4（$q_0$ 下界，比 A.3 紧）** 记 $q_0:=\min\{\dim\mathcal V:\ \operatorname{row}L_0\subseteq\mathcal V,\ (5a)\}$（即条件 $(A)$ 下的最小维数）。则
$$q_{\min}\ \ge\ q_0\ \ge\ \max\big(r+\varepsilon,\ \rho_{ci}+\max(c_0,1)\big)\quad(\text{后一个不等式见 A.3}).$$
**$q_0$ 多项式可算**：对生成行 $g=(C_1,\dots,C_p,L_1,\dots,L_r)$ 按 $g_iA^q$（$q$ 递增、同幂次按 $i$）做**全局秩保留**，$\eta_j$ = 第 $j$ 个 $L$-生成行被保留的次数，$q_0=\sum_j\eta_j$。
*等级*：**[引用]**（arXiv:2609.33615, §II–III：$q_0=\sum_j\eta_j$ 是 $(A)$ 下的最小维数；本项目复核了它的算法与例子）+ **[精确验证 20/20]**（所有见证 $q_{\text{wit}}\ge q_0$；其中 **6/20 个实例 $q_0$ 比 A.3 更紧**）。
*位置*：[tools/ledger/c208_q0_lower_bound.py](../tools/ledger/c208_q0_lower_bound.py)、[proof/layer_program/c207_q0_eta.py](../proof/layer_program/c207_q0_eta.py)（外部例子）。
**注意**：$q_0$ 只用到 $(5a)$，所以它是**无条件**下界；$q_{\min}-q_0$ 才是 $(5b)$ 要付的代价 —— 这与项目的层分解 $\rho+c$ 互补。
**待核（2026-11-02）**：定义级计算（$(5a)$ 下的精确最小 $\dim\mathcal V$，即"闭包"，见
[tools/verification/omega_construct.py](../tools/verification/omega_construct.py) 的 `closure`）
在 $2/12$ 个实例上**严格大于** $\sum_j\eta_j$（$n=7$ seed 1000：$4$ vs $3$；seed 1001：$5$ vs $3$）。
可能是 c208 的淘汰规则过早，或"最小功能维数"与"最小行数"不是同一量。**未定论**；
在此之前，$(5a)$ 侧的下界取两者中**较大者**（闭包）。

---

## B. $(5b)$ 的等价形式

**B.1（商铅笔）** $(5b)\iff\operatorname{rank}Q_{\mathcal V}(\lambda)=\rho\ \forall\lambda$，$Q_{\mathcal V}(\lambda)=\lambda\pi(\mathcal L)-\pi(\mathcal LA)$。
*证明*：对 $\mathcal J$ 取商，秩条件变成 $\operatorname{rank}(\lambda\pi(\mathcal L)-\pi(\mathcal LA))=\dim\pi(\mathcal V)$。**等级**：[已证] $+$ **[Lean]**（`PencilEquivalence.pencil_rank_forall` = 本条原句；逐 $\lambda$ 版 `pencil_rank_eq`；核心恒等式 `finrank_sup_eq_add_quotient`：$\dim(W\sqcup J)=\dim J+\dim\pi_J(W)$。$\operatorname{rank}$ 用 $\dim$ 行空间写，依据 `AlphaBridge.alpha_matrix_rank_row`）。
位置：[proof/pencil_equivalence/](../proof/pencil_equivalence/README.md)。

**B.2（顶层）** 若 $\rho=d$，则 $(5b)\iff(D_W^{\mathsf T},T_W)$ **可观测**。
*证明*：$\rho=d$ 时 $Q_{\mathcal V}(\lambda)=\begin{pmatrix}-D_W^{\mathsf T}\\ \lambda I_d-T_W\end{pmatrix}$；秩恒为 $d$ $\iff$ 不存在 $\ker D_W$ 里的特征向量 $\iff$ PBH $\iff$ 可观测。**等级**：[已证]（**完整证明**：[proof/top_layer_observability/theorem.md](../proof/top_layer_observability/theorem.md)）$+$ **[Lean-conditional]**（`PBH.pbh_iff` = 第三步 PBH；`PBH.Observable` = 可观测性定义。**差异**：分块形式已有**逐点版**（`B2Block.block_on_J`/`block_on_W`）；未做的是"组装成矩阵 + 接秩条件"的建模）。
位置：[proof/top_layer_observability/](../proof/top_layer_observability/README.md)。

**B.3（$\rho=0$ 层）** $\rho=0\iff\mathcal V\subseteq\mathcal J$；此时 $(5a)\iff S\subseteq\mathcal J$ 且 $SA\subseteq\mathcal J$，且 $(5b)$ 自动。
*证明*：$\rho=0\iff$ 商像为零；若 $S,SA\subseteq\mathcal J$ 取 $\mathcal V=S$ 即得 $(5a)$，而 $\lambda\mathcal L-\mathcal LA$ 的行全在 $\mathcal J$ 里，故 $(5b)$ 的秩恒为 $\dim\mathcal J$；反之 $(5a)$ 给 $SA\subseteq\mathcal V A\subseteq\mathcal J$。**等级**：[已证] $+$ **[Lean]**（`Rho0Layer.rho_zero_iff`：$\pi_J V=\bot\iff V\le J$；`Rho0Layer.five_a_of_le`：$V\le J$ 时 $(5a)\iff AV\le J$；`Rho0Layer.five_b_auto`：$V\le J$ 且 $AV\le J$ ⟹ 每个 $\lambda$ 的 $(5b)$ 自动）。
位置：[proof/rho0_layer/](../proof/rho0_layer/README.md)。

**B.4（$V=\mathbb C^n$ 可行性）** $\mathcal V=\mathbb C^n$ 满足 $(5b)$ $\iff$ $A^{\mathsf T}$ 没有落在 $K=\ker[C;CA]$ 里的特征向量。 **等级**：[已证] $+$ **[Lean]**（`B4FullSpace.b4_iff_no_eigenvector` = 本条陈述；`B4FullSpace.b4_finrank_iff` = 对偶维数判据 $\dim(ME+J)=n\iff\ker M^{\mathsf T}\cap J^{\perp}=0$）。归档：[proof/b4_full_space/](../proof/b4_full_space/README.md)。
*证明*：$V=\mathbb C^n$ 时 $[\lambda I-A;CA;C]$ 行满秩 $\forall\lambda$；其核为 $\{v:\ v(\lambda I-A)=0,\ vC=vCA=0\}$，非空即得左特征向量在 $K$ 里。**等级**：[已证]。
位置：[proof/top_layer_observability/](../proof/top_layer_observability/README.md)。

**B.5（$c_0=1$、$\rho=d$：循环向量判据）** 设 $c_0=1$（$S=\operatorname{span}\{j_0\}\subseteq\mathcal J$），$W$ 为 $\mathcal J$ 的补、$\mathcal V=\operatorname{span}\{j_0\}\oplus W$（此时 $(5a)$ 自动）。记 $T_W$ 为 $A$ 沿 $\mathcal J$ 的压缩、$v_W=\pi_W(j_0A)$。则
$$\mathcal V\ \text{满足}\ (5b)\iff v_W\ \text{是}\ T_W\ \text{的循环向量}\quad(\operatorname{rank}[v_W;v_WT_W;\dots;v_WT_W^{d-1}]=d).$$
*证明*：$(5b)$ 失败 $\iff\exists\lambda,\ 0\ne\psi\in\mathcal J^\perp:\ \psi(\lambda\ell-\ell A)=0\ \forall\ell$；由 $j_0\in\mathcal J$ 得 $\psi(j_0)=0$，故 $\psi(j_0A)=0$，而 $\psi|_W$ 是 $T_W$ 的左特征向量 ⟹ 其核是含 $v_W$ 的真不变子空间。**等级**：[已证] $+$ **[Lean-conditional]**（`CyclicVector.isCyclic_iff` = 事实 1（循环 $\iff$ 无含 $v$ 的真不变子空间）；`not_cyclic_of_left_eigen` + `exists_left_eigen_of_not_cyclic` = **双向**；`CyclicStructural.b5_five_b_fails_imp_not_cyclic` = **$(5b)$ 秩降 $\Rightarrow$ $v_W$ 不循环**（经 `ProjW` 的桥梁与 `exists_functional_of_rank_drop`））。**双向都已 Lean**：`b5_five_b_fails_imp_not_cyclic`（$(5b)$ 失败 $\Rightarrow$ 不循环）$+$ `b5_converse`（不循环 $\Rightarrow$ 存在 $\lambda$ 使秩降）。"循环"写成 $\operatorname{span}\{T_W^kv_W\}=W$，秩形式由 $\alpha$ 桥翻译）。
位置：[proof/cyclic_vector_criterion/](../proof/cyclic_vector_criterion/README.md)（[精确验证 35/35]，负侧待构造）。

---

**B.6（右最小指标为零）** 设 $L$ 满足 $(5a)$。则观测器铅笔 $Q_L(\lambda)=[\lambda L-LA;CA;C]$ 的**右最小指标全为 $0$**
（右零模有常值基）。只用 $(5a)$，不需要 $(5b)$。
*证明*：[proof/kron_null_module/theorem.md](../proof/kron_null_module/theorem.md)——按 $\lambda$ 的幂展开，最高次系数
$v_d$ 满足 $Lv_d=CAv_d=Cv_d=0$，由 $(5a')$ 得 $LAv_d=0$，故 $v_d$ 是常值零向量；减去 $\lambda^dv_d$ 后归纳。
**表述要点（专家 2026-11-04 §1）**：结论应写成"右零模由常值向量在 $\mathbb C[\lambda]$ 上**生成**"：
取常值零空间的**向量空间基**即得该模的多项式基，故右最小指标全为 0（这一步正是"模是常值零空间的多项式扩张"）。
**等级**：[已证-纸面] $+$ **[Lean-conditional]**（`KronCoeff.kron_coeff_chain_strong`：系数方程的倒向归纳；`KronCoeff.kron_coeff_mem_N`：系数全在 $N$ 里。**差异**：多项式←→系数序列的翻译、以及"右零模有常值基 ⟹ 右最小指标为 0"的 Kronecker 步骤在纸面，未 Lean 化）$+$ **[精确验证 150/150]**（$n=6,7,8$，每维 50 个满足 $(5a)$ 的铅笔）。
位置：[proof/kron_null_module/](../proof/kron_null_module/README.md)。
**注意**：这是一般铅笔理论中"常数秩 ⇏ 右指标 0"（反例 $[\lambda\ 1]$，见 [proof/refuted R18](../proof/refuted/README.md)）的**对照**——
这里用的是 $Q_L$ 的**分块结构 + $(5a)$**，不是 $(5b)$。

**B.7（无穷初等因子全是 1 次）** 设 $L$ 满足 $(5a)$，$h=\operatorname{rank}[L;CA;C]$。则观测器铅笔
$Q_L(\lambda)=[\lambda L-LA;CA;C]$ 的无穷初等因子全是 1 次，故 $d_\infty=h-\operatorname{rank}L$。
配合 B.6 与全局恒等式得 $\sum_j\varepsilon_j=\operatorname{rank}L-d_{\rm fin}$（$d_{\rm fin}$ = 有限初等因子的总次数）；
**只有再加 $(5b)$（$d_{\rm fin}=0$）才有 $\sum_j\varepsilon_j=\operatorname{rank}L$**。
**B.7 本身只用 $(5a)$，不需要 $(5b)$。**
*证明*（**2026-11-04 按专家审阅意见重写**；旧证明"$D(\lambda)$ 在 $\mu=0$ 可逆故不贡献无穷因子"是**错的**——反转后 $D_{\rm rev}(\mu)$ 的下对角块是 $\mu I$，在 $\mu=0$ 奇异）：

反转铅笔 $Q_{\rm rev}(\mu)=\mu Q_L(1/\mu)=[\,\mathcal L-\mu\mathcal LA;\,\mu CA;\,\mu C\,]$。

1. $\mu=0$ 处 $\operatorname{rank}Q_{\rm rev}(0)=\operatorname{rank}[\mathcal L;0;0]=q$（$\mathcal L$ 行满秩）；法秩为 $h$。
2. 取 $H=[\mathcal L;CA;C]$ 的 $h$ 个线性无关行，**包含 $\mathcal L$ 的全部 $q$ 行**（可做到，因这 $q$ 行无关，
   可延拓成 $H$ 的行基）；再取 $h$ 列使对应的 $h\times h$ 子式非零。
   对应的 $Q_{\rm rev}(\mu)$ 的 $h\times h$ 子式为 $\mu^{h-q}(c+O(\mu))$，$c\ne0$：
   每个被选中的下方行贡献一个 $\mu$，而前 $q$ 行在 $\mu=0$ 处 specialize 为 $\mathcal L$。
3. 另一方面 $Q_{\rm rev}$ 的**任何** $h\times h$ 子式都被 $\mu^{h-q}$ 整除：只有 $q$ 个顶行，
   故任意 $h$ 行的选取至少含 $h-q$ 个下方行。
   ⟹ 第 $h$ 个行列式因子在 $\mu=0$ 的赋值**恰为** $h-q$。
4. $\mu=0$ 处秩为 $q$ ⟹ 前 $q$ 个局部不变因子是单位；法秩为 $h$ ⟹ 其余 $h-q$ 个非单位，
   其赋值之和 $=h-q$ ⟹ 每个赋值恰为 $1$。

故无穷初等因子全为 1 次、总次数 $d_\infty=h-q=h-\operatorname{rank}\mathcal L$。$\square$
**等级**：[已证-纸面] $+$ **[Lean-conditional]**（`KronFactor.kron_block_factor`：分解恒等式 $LA=XL+Y_1CA+Y_2C\Rightarrow\lambda L-LA=(\lambda I-X)L-\dots$，仍用于第 2 步起点的写法；**差异**：行列式因子的 $\mu$-赋值未 Lean 化）$+$ **[精确验证 151/151]**（$n=6,7,8,9,10$，含 43 个不可行；反例 0）。
位置：[proof/t4b_infinite_divisors/](../proof/t4b_infinite_divisors/README.md)。
**注意**：$d_\infty$ 必须按反转铅笔不变因子在 $\mu=0$ 的**阶**算，不能用多项式总次数（[proof/refuted R20](../proof/refuted/README.md)）。
**推论（必要性屏障）**：若 $(5a)+(5b)$ 同时成立，则 $\operatorname{rank}L\le q+2p-h$
（左指标个数 $q+2p-h$ 非负、和 $=\operatorname{rank}L$）。
**惩罚**：早先把 $\sum\varepsilon=\operatorname{rank}L$ 写成 $(5a)$ 的推论是错的，已登记 [R21](../proof/refuted/README.md)。

**B.19（顶层与等号互斥：$V\subseteq\mathcal Z$ 时 $h<q+r_1$）** 设 $q\ge1$、$\mathcal L$ 可容许、$\mathcal Z=\ker[C;\mathcal L]$、
$V=\ker[C;CA]$、$h=\operatorname{rank}[\mathcal L;CA;C]$。若 $V\subseteq\mathcal Z$ 则 $h<q+r_1$。

*证明（专家 2026-11-05 §Part III.1 的短证明）*：$V\subseteq\mathcal Z$ ⟹ $S=V\cap\mathcal Z=V$；由 B.21 的 $s=n-h$ 得
$n-h=\dim V=n-r_1$，故 $h=r_1<q+r_1$（$q\ge1$）。$\square$

*备注*：原证明走 B.11c 的 Type I 判据（$V\subseteq\mathcal Z\Rightarrow R\subseteq V^\perp=W\Rightarrow R\cap W=R\ne0\Rightarrow h<q+r_1$），
也正确；上面这条更短且更几何（$V\subseteq\mathcal Z$ 意味着商定义域为零，即"自动可行"，而它严格发生在等号之下）。
*等级*：**[已证-纸面]**。

**B.20（等号情形的结构记账）** 设 $\mathcal L$ 可容许、$h=q+r_1$（等号）、$C\ne0$（$p\ge1$）、
$Q_{\mathcal L}(\lambda)=[\lambda\mathcal L-\mathcal LA;CA;C]$（$q+2p$ 行、$n$ 列）、$S=V\cap\mathcal Z$。则

1. **常值右零空间恰是 $S$**：$\{v:\ Q_{\mathcal L}(\lambda)v=0\ \ \forall\lambda\}=S$，且 $\dim S=s$。
   故 Kronecker 形中**零次右最小指标的个数**为 $s$。
2. **$W\cap\mathcal Z^\perp=C$**：由 $h=\dim(\mathcal Z^\perp+W)=p+q+r_1-\dim(\mathcal Z^\perp\cap W)$ 与 $h=q+r_1$ 得
   $\dim(\mathcal Z^\perp\cap W)=p$；又 $C\subseteq W\cap\mathcal Z^\perp$ 且 $\dim C=p$，故相等。
3. 由 B.11c 的 Type I 判据，等号时还有 $R\cap W=0$、$s_0=r_1+r$、$R\cap S=\operatorname{row}L_0$。

*证明*：1. 由 $CAv=0$ 与 $Cv=0$ 得 $v\in V$；再由 $\lambda\mathcal Lv-\mathcal LAv=0$ 对一切 $\lambda$ 得
$\mathcal Lv=0$ 与 $\mathcal LAv=0$，故 $v\in V\cap\ker\mathcal L=S$；反向显然（$C,\mathcal L$ 在 $S$ 上为零且 $A(S)\subseteq\mathcal Z$，
后者用 B.16b）。2. 见文中推导。3. 即 B.11c。$\square$

*意义*：等号情形的 Kronecker 记账现在有了可用的锚点：
$$h=\sum_i\varepsilon_i+\sum_j\eta_j+d_{\rm fin}+d_\infty,\qquad
\#\{\text{左指标}\}=2p-r_1\ (\text{等号时全为零次}),\qquad
\#\{\text{零次右指标}\}=s .$$
故等号时 $d_{\rm fin}+d_\infty=q+r_1-\sum_j\eta_j$，**失败（$d_{\rm fin}>0$）等价于 $\sum_j\eta_j+d_\infty<q+r_1$**。
把这个不等式证明出来就是等号排除定理；目前只有精确证据（26\,822 个等号样本全部失败）。
*等级*：**[已证-纸面]**（1、2、3 都只是秩/核的直接计算）。

**B.23（谱侧的统一因子化：$Q_{\mathcal L}(\lambda)=P(\lambda)H_0$）** 设 $\mathcal L$ 满足 $(5a)$、$\operatorname{rank}\mathcal L=q$；
取 $B\in\mathbb C^{r_1\times n}$ 满行秩且 $\operatorname{row}B=\operatorname{row}[CA;C]$，令 $H_0=[\mathcal L;B]$。由 $(5a)$ 的
$\operatorname{row}(\mathcal LA)\subseteq\operatorname{row}H_0$ 得 $\mathcal LA=KH_0$，记 $K=[K_1\ K_2]$（$K_1$ 为 $q\times q$、$K_2$ 为 $q\times r_1$）。则
$$Q_{\mathcal L}(\lambda)=\begin{bmatrix}\lambda\mathcal L-\mathcal LA\\ B\end{bmatrix}
=P(\lambda)\,H_0,\qquad P(\lambda)=\begin{bmatrix}\lambda I_q-K_1&-K_2\\ 0&I_{r_1}\end{bmatrix},$$
且对每个 $\lambda\in\mathbb C$：
$$\operatorname{rank}Q_{\mathcal L}(\lambda)=\operatorname{rank}H_0-\dim\bigl(\ker P(\lambda)\cap\operatorname{im}H_0\bigr),\qquad
\det P(\lambda)=\det(\lambda I_q-K_1).$$
于是
$$(5b)\ \text{失败}\iff\exists\lambda:\ \ker P(\lambda)\cap\operatorname{im}H_0\ne0,$$
且这样的 $\lambda$ **必是 $K_1$ 的特征值**（因 $\det P(\lambda)=\det(\lambda I_q-K_1)$）。

*证明*：逐块相乘即得因子化；秩公式是 $\operatorname{rank}(PH)=\operatorname{rank}H-\dim(\ker P\cap\operatorname{im}H)$；
行列式由下三角块的 $I_{r_1}$ 得到。$\square$

*推论*：
1. **B.22 是等号特例**：$h=q+r_1$ 时 $\operatorname{im}H_0=\mathbb{C}^{q+r_1}$，于是 $K_1$ 的任一特征值都给出秩跌；$q\ge1$ 时必有特征值 ⟹ 必失败 ✓。
2. **谱侧统一为一个对 $(K_1,\operatorname{im}H_0)$ 的问题**：$(5b)\iff$ 对 $K_1$ 的每个特征值 $\lambda$，$\ker P(\lambda)$ 与 $\operatorname{im}H_0$ 交为零。
   即"坏广义特征向量避开子空间 $\operatorname{im}H_0$"。
3. 由此 $(5b)$ 的失败只可能发生在**有限个** $\lambda$ 上（$K_1$ 的特征值），这与 B.16 的"坏集是有限并"一致。
*等级*：**[已证-纸面]** $+$ **[Lean-conditional]**（`WorkA.finrank_range_comp` 秩公式、`B22.det_blockIdentity` 方块行列式、`B22.exists_root_of_pos_natDegree`；差在矩阵实例化与 $\lambda$-依赖运算） $+$ **[精确验证 8128/8128]**（因子化、秩一致、行列式一致；
`tools/verification/b23_factorization_rank.py`）。

**B.25（Workstream A：矩形铅笔 $D-\lambda U$ 与 gcd 判据）** 设 $\mathcal L$ 可容许、$W=\mathcal LV\subseteq\mathbb C^q$、$\Phi$ 如 B.24。
取 $U\in\mathbb C^{q\times k}$ 列满秩、$\operatorname{col}U=W$（$k=\dim W=h-r_1$），并令 $D\in\mathbb C^{q\times k}$ 的第 $i$ 列为 $\Phi(u_i)$
（$u_i$ 为 $U$ 的第 $i$ 列），则 $\Phi(Ua)=Da$。于是

1. **矩形广义特征值判据**：
$$(5b)\ \text{失败}\iff\exists\lambda\in\mathbb C:\ \operatorname{rank}(D-\lambda U)<k ;$$
2. **gcd 判据**：$\iff$ 矩形铅笔 $D-\lambda U$（$q\times k$，法秩 $k$）的 $k$ 阶极大子式的 gcd 是**正次数**多项式
   （等价地：它在 $\mathbb C[\lambda]$ 上的 Smith 形有非常数不变因子，即 B.8a 的 $d_{\rm fin}>0$）；
3. **次数界**：极大子式是次数 $\le k$ 的多项式，故失败判据是"有限个次数 $\le k$ 的多项式有公根"。

*证明*：1 由 $\operatorname{rank}(D-\lambda U)<k\iff\exists a\ne0:Da=\lambda Ua\iff\exists0\ne u=Ua:\Phi(u)=\lambda u$（B.24 第 3 条）。
2 由"多项式矩阵在某个 $\lambda$ 掉秩 $\iff$ 极大子式 gcd 有根 $\iff$ 正次数"（B.8a 的行列式因子论证）。3 直接。$\square$

*意义*：
* 这是把谱条件写成**一个矩形广义特征值问题**——正是我们先前定位的"约束子铅笔/AVOID"在 Class I 的具体形式；
* $U$ 由 $\mathcal L$（经 $W=\mathcal LV$）决定、$D$ 由 $\Phi=\mathcal L A|_V$ 决定，两者**同源**，耦合显式化；
* 与 Smith/gcd 工具直接相连：判定只需在 $\mathbb C[\lambda]$ 上算 $D-\lambda U$ 的不变因子。
*等级*：**[已证-纸面]** $+$ **[精确验证 3453/3453]**（`tools/verification/partial_operator.py`：gcd 有正次数 $\iff$ B.12 判据失败）。

**B.28（一般 $(p,r)$ 的子空间归约与"不变子空间排除"；专家 2026-11-05 §2 给出）** 设 $\mathcal L$ 可容许
（$\operatorname{rank}[C;\mathcal L]=p+q$）、$\mathcal Z=\ker[C;\mathcal L]$、$\mathcal V:=\mathcal Z^\perp$（代数零化子）。
记 $R=\operatorname{row}C$、$W_0=\operatorname{row}[CA;C]$、$r_1=\dim W_0$。则

1. **子空间归约（对任意 $(p,r)$）**：
$$\mathcal V=\operatorname{row}[\mathcal L;C]=U\oplus R\quad(U=\operatorname{row}\mathcal L),\qquad \dim\mathcal V=q+p ;$$
$$(5a)\iff\mathcal VA\subseteq\mathcal V+W_0\ (=\mathcal V+\operatorname{row}(CA)),$$
即 **$(5a)$ 只依赖于 $\mathcal V$**（从而只依赖 $\mathcal Z$），与 $\mathcal L$ 在补空间里的选取无关。
2. **维数公式**：$h=\dim(\mathcal V+W_0)=q+p+r_1-\dim(\mathcal V\cap W_0)$，故
$$q+p\le h\le q+r_1 .$$
3. **不变子空间排除定理**：若 $\operatorname{row}(CA)\subseteq\mathcal V$，则 $\mathcal VA\subseteq\mathcal V$（由 1），于是由 $R\subseteq\mathcal V$ 归纳得
$\operatorname{row}(CA^k)\subseteq\mathcal V$ 对一切 $k$；若 $(C,A)$ 可观测则 $\operatorname{span}\{\operatorname{row}(CA^k)\}=\mathbb C^{1\times n}$，故 $\mathcal V=\mathbb C^{1\times n}$，
$q+p\ge n$。即
$$\boxed{q+p<n\ \text{且}\ \mathcal L\ \text{可容许}\ \Longrightarrow\ \operatorname{row}(CA)\not\subseteq\mathcal V .}$$

*证明*：1. $\mathcal L$ 的行与 $C$ 的行都零化 $\mathcal Z$，故 $\subseteq\mathcal Z^\perp$；$\operatorname{rank}[C;\mathcal L]=p+q$ 给出维数相等，
且 $U\cap R=0$（否则堆叠秩 $<p+q$）。
$(5a)\iff\operatorname{row}(\mathcal LA)\subseteq\operatorname{row}[\mathcal L;C;CA]=U+W_0$；$(\impliedby)$ 由 $\mathcal LA\subseteq UA$；
$(\implies)$ 由 $\mathcal V=\operatorname{row}\mathcal L\oplus R$、$RA\subseteq\operatorname{row}(CA)\subseteq W_0$ 得
$\mathcal VA\subseteq\operatorname{row}(\mathcal LA)+W_0\subseteq\mathcal V+W_0$ ✓。
2. $h=\dim(\operatorname{row}[\mathcal L;CA;C])=\dim(\mathcal V+W_0)$（因 $h$ 是 $\mathcal V$ 与 $W_0$ 之和的行空间维数），再用法则
$\dim(X+Y)=\dim X+\dim Y-\dim(X\cap Y)$；$R\subseteq\mathcal V\cap W_0$ 给出下界。
3. 见文中。$\square$

*等级*：**[已证-纸面]**（专家给出，本项目复核；Class I 的 $p=1$ 特例即 B.26，已 2954/2954 精确验证）。

**B.28b（分层参数 $\delta$；专家 2026-11-05 §3.3 的建议）** 在 B.28 的记号下（设 $\operatorname{row}(CA)\cap R=0$，一般位置成立）令
$$\delta(\mathcal V):=\dim\frac{\operatorname{row}(CA)}{\operatorname{row}(CA)\cap\mathcal V}
=(r_1-p)-\dim\bigl(\operatorname{row}(CA)\cap\mathcal V\bigr),$$
即"$\operatorname{row}(CA)$ 中落在 $\mathcal V$ 外的方向数"。则
$$h=q+p+\delta(\mathcal V),\qquad 0\le\delta\le r_1-p .$$
* **等号障碍**对应 $\delta=r_1-p$（此时 $\operatorname{row}(CA)\cap\mathcal V=0$、$h=q+r_1$，**B.22** 给失败）；
* **不变子空间排除**排除 $\delta=0$（当 $q+p<n$，由 B.28 第 3 条）；
* **未决**的恰是中间层 $1\le\delta<r_1-p$。Class I 时 $r_1-p=2-1=1$，故**没有中间层**——这正是它能被一次二分解决的**结构原因**（专家 §2.3 的判断）。

*等级*：**[已证-纸面]**（$h=q+p+\delta$ 的推导）+ **[观察]**（"未决=中间层"是问题定位，不是定理）。

**B.36（控制变量实验：同一 $A$、同一 $L_0$、只变 $C$ 的支撑 ⟹ 阶差只由 $\rho$ 决定；谱延迟为零）** 取
$n=6$、$p=2$、$A=\operatorname{diag}(1,\dots,6)$（谱互异）、$L_0$ 固定；$C$ 的两行分别支撑在互不相交的两组坐标上，
故可观测指标为两段长度 $(\mu_1,\mu_2)$、$\Delta_k=\#\{i:\mu_i\ge k+1\}$、$r_k=\sum_i\min(k+1,\mu_i)$：

| $C$ | 支撑 | $\Delta$ 剖面 | $q_0$ | $r_1$ | $\rho$ | $q_{\rm geom}$ | $q_{\rm spec}$ | $q_{\min}$ |
|---|---|---|---|---|---|---|---|---|
| $C_{33}$ | $(3,3)$ | $(2,2)$ | 2 | 4 | 2 | 3 | 3 | **3** |
| $C_{42}$ | $(4,2)$ | $(2,1,1)$ | 2 | 4 | 2 | 3 | 3 | **3** |
| $C_{24}$ | $(2,4)$ | $(2,1,1)$ | 2 | 4 | 2 | 3 | 3 | **3** |
| $C_{51}$ | $(5,1)$ | $(1,1,1,1)$ | 3 | 3 | **1** | **$\infty$**（无中间层）| $\infty$ | **4 $=n-p$** |

*定义*：$q_{\rm geom}$、$q_{\rm spec}$ **只统计次终端**（$q+p<n$）的中间层候选，$\rho=1$ 时中间层为空故为 $\infty$；$q_{\min}$ 含终阶，故 $\rho=1$ 时为 $n-p$（专家 §2 指出的口径问题，已改）。
*三条结论*：
1. 在 $n,p,r,\rho$ **固定**、$A$ 与 $L_0$ **固定**、只有剖面不同（$(2,2)$ vs $(2,1,1)$）时，$q_{\min}$ **相同**（都为 3）
   ⟹ **该族里阶差只由 $\rho$ 决定**，与剖面的后段无关（支持"$\rho$-only"猜想而**不支持**剖面依赖版）；
2. $\rho=1$ 的 $C_{51}$ 给出 $q_{\min}=4=n-p$ ⟹ **B.32 的终端唯一性在该族里被独立确认** ✓；
3. 四例都有 $q_{\rm geom}=q_{\rm spec}$ ⟹ **谱延迟为零**：几何允许的候选没有被谱条件再筛掉，
   故按专家 §3.4 的分解 $q_{\min}-q_0=(q_{\rm geom}-q_0)+(q_{\rm spec}-q_{\rm geom})$ 的第二项在此族中为 0。
*等级*：**[精确验证]**（`tools/verification/controlled_profile.py`；单族四例，非定理）。

**B.35（两阶段流程：几何筛选对 B.31 是**可靠**的；以及 $\Delta$ 剖面与阶差）** 记
$$r_k=\operatorname{rank}[C;CA;\dots;CA^k],\qquad \Delta_k:=r_k-r_{k-1}\ (k\ge1),\qquad \Delta_1=\rho .$$

1. **两阶段流程的可靠性**（专家 §5.3/§5.4 的建议，已实现）：先用 B.31 的几何条件 $1\le\delta<\rho$（或终阶偏 $q+p\ge n$）
   筛掉候选，再跑谱检验。在 599 个实例、3400 个可容许候选上：
   * 筛后谱检验量 $=1905$，即原来的 **56.0%**（省 44%）；
   * **筛掉的候选里没有一个可行**（$0$ 个反例）⟹ B.31 的筛选**不会丢掉可行解** ✓；
   * 可行计数筛前筛后一致（$1905=1905$）✓。
2. **$\Delta$ 剖面与阶差**（专家 §8.2 方向的初步数据，$\rho=2$）：
   * 剖面 $(2,2)$（$n=6$，即 $r=(2,4,6)$）：766 个实例，阶差**恒为 1**；
   * 剖面 $(2,2,1)$（$n=7$，$r=(2,4,6,7)$）：733 个实例，阶差 $\in\{1,2\}$，平均 **1.50**。
   ⟹ 同一 $\rho$ 下，后续秩增长分布不同，阶差分布也不同（与专家 §8.2 的猜测一致），但 $n$ 也同时变化，需进一步控制变量。
*等级*：1 **[精确验证]**（可跑的筛选器，0 反例）；2 **[精确验证]**（初步数据，非定理）。
*注（bug 记录）*：初版剖面脚本把 $r_k$ 算成 $\operatorname{rank}[C;CA^k]$（漏了中间的 $CA^j$），得到"$\Delta_k=0$ 却有可观测性"的
矛盾结果；改为逐次堆叠后正确。

**B.34（最窄中间层 $r_1=p+2$：$\delta=1$ 层全可行、阶差 $\le2$；**[精确验证]**）** 设 $\rho=r_1-p=2$（即 $r_1=p+2$）。
此时中间层只有一个值 $\delta=1$（由 $0\le\delta\le\rho$），约化铅笔尺寸由 B.33 给出为 $(p+q)\times(q-1)$。在 $n=6,7$ 的
745 个实例上（$p\in\{2,3\}$、$r\in\{1,2\}$、$(C,A)$ 与 $(L_0,A)$ 均可观测）：

| 量 | 结果 |
|---|---|
| $\delta=2=\rho$ 层（等号）| **0 可行 / 742**（与 B.22 一致 ✓）|
| $\delta=1$ 层（唯一中间层）| **745 可行 / 745** |
| $\delta=0$ 层（终阶）| 745 可行 / 745 |
| $q_{\min}-q_0$ | $0$：3 例，$1$：543 例，$2$：**199 例** |
| $q_{\min}<n-p$ | **745/745** |

*解读*：
1. $\rho=2$ 时**次终端总是可行**（$q_{\min}<n-p$ 全成立），与 B.32 的 $\rho\le1$ 情形形成对照；
2. 中间层（$\delta=1$）在本次样本里**全部可行**——但 B.30 的薄集现象说明这只是"几乎总可行"，不是定理；
3. 阶差**不超过 2**（$0/1/2$），比 Class I 的 $n-1-q_0$ 小得多。
*猜想（待证）*：$\rho=2$ 时 $q_{\min}-q_0\le2$；一般 $\rho$ 时阶差有界（$\le$ 某个只依赖 $\rho$ 的函数）。
*等级*：**[精确验证 745/745]**（`tools/verification/narrow_intermediate.py`）。

**B.32（终端唯一区：$r_1\le p+1$ ⟹ $q_{\min}=n-p$；专家 2026-11-05 §3.1 给出）** 设 $(C,A)$ 可观测、
$\operatorname{rank}[C;L_0]=p+r$、$r_1=\operatorname{rank}[CA;C]$，记 $\rho:=r_1-p$。若 $\rho\le1$（即 $r_1\le p+1$），则
$$\boxed{q_{\min}=n-p .}$$

*证明*：
1. **无中间层**：由 B.28b，$0\le\delta\le\rho$；若 $\rho\le1$ 则不存在整数 $\delta$ 满足 $1\le\delta<\rho$，故中间层为空；
2. **低于终阶不可行**：由 **B.31**（当 $q+p<n$），可行 ⟹ $1\le\delta<\rho$——与 1 矛盾；故 $q\le n-p-1$ 全部不可行；
3. **终阶可行**（$q=n-p$、$d=0$、$\mathcal Z=0$）：取 $U$ 为 $\operatorname{row}L_0$ 的 $(n-p)$ 维扩张且 $U\cap\operatorname{row}C=0$
   （存在，因 $\operatorname{rank}[C;L_0]=p+r$），令 $\mathcal L$ 以 $U$ 的基为行；则 $\operatorname{rank}[C;\mathcal L]=n$，
   $(5a)$ 自动（行空间为整个 $\mathbb C^{1\times n}$）；$(5b)$：在 $T=[C;\mathcal L]$ 的坐标下化为
   $\operatorname{rank}\begin{bmatrix}\lambda I_q-A_{22}\\ A_{12}\end{bmatrix}=q$ 对一切 $\lambda$，由 PBH 等价于 $(C,A)$ 可观测 ✓。
故 $q_{\min}=n-p$。$\square$

*推论*：
* **$p=1$**：$r_1\le 2p=2=p+1$ ⟹ $\rho\le1$ ⟹ $q_{\min}=n-1$ ——**这正是 B.29**，于是 B.29 成为 B.32 的特例；
* $\rho\le p$（因 $r_1\le 2p$），故 $\rho\ge2$ 需要 $p\ge2$ ✓；
* **$\rho\le1$ 是"终端唯一"的充分条件**；$\rho\ge2$ 只是"可能有次终端可行"，不保证。
*等级*：**[已证-纸面]** $+$ **[Lean-conditional]**（`B32.terminal_only` + `B32.no_intermediate`（终端唯一 + 无中间层的算术））（专家给出，本项目复核；终端可行部分与 B.18b 一致）。

**B.33（分层与约化铅笔尺寸的精确关系；专家 §5.2 给出）** 在 B.28/B.28b 的记号下，
$$\dim(V/S)=\dim V-\dim S=(n-r_1)-(n-h)=h-r_1=q+\delta-\rho ,$$
故商铅笔 $\overline N_{\mathcal Z}:V/S\to X/\mathcal Z$ 的尺寸是
$$\boxed{(p+q)\times(q+\delta-\rho)} .$$
*证明*：$\dim V=n-r_1$、$\dim S=n-h$（B.21）、$h=q+p+\delta$、$r_1=p+\rho$，相减即得。$\square$
*意义*：分层的几何参数 $\delta$ **直接就是**约化铅笔的列数偏移——这把"几何筛选"与"谱检验"接在同一条公式上。
*等级*：**[已证-纸面]** $+$ **[Lean-conditional]**（`B33.dim_quotient` 商维数公式、`B33.dim_arith` 算术）。

**B.31（可行性的必要条件：$\delta$ 必须落在中间层）** 设 $(p,r)$ 任意、$\mathcal L$ 可容许、$q+p<n$（即低于终阶）。则
$$\boxed{(5b)\ \text{成立}\ \Longrightarrow\ 1\le\delta(\mathcal V)<r_1-p ,}$$
其中 $\delta(\mathcal V)=\dim\bigl(\operatorname{row}(CA)/(\operatorname{row}(CA)\cap\mathcal V)\bigr)$、$\mathcal V=\mathcal Z^\perp$。

*证明*：设 $(5b)$ 成立且 $q+p<n$。
* 若 $\delta=r_1-p$，则 $\operatorname{row}(CA)\cap\mathcal V=0$，由 B.28(2) 得 $h=q+r_1$，于是 **B.22** 断言 $(5b)$ 失败——矛盾；
* 若 $\delta=0$，则 $\operatorname{row}(CA)\subseteq\mathcal V$，由 B.28(1) 的 $(5a)\iff\mathcal VA\subseteq\mathcal V+W_0$ 得 $\mathcal VA\subseteq\mathcal V$，
  归纳得 $\operatorname{row}(CA^k)\subseteq\mathcal V$（因 $\operatorname{row}C\subseteq\mathcal V$）；$(C,A)$ 可观测时
  $\operatorname{span}\{\operatorname{row}(CA^k)\}=\mathbb C^{1\times n}$，故 $\mathcal V=\mathbb C^{1\times n}$，$n\le\dim\mathcal V=q+p$——矛盾。
故 $1\le\delta<r_1-p$。$\square$

*推论（统一 B.27/B.29）*：$p=1$ 时 $r_1\le 2p=2$ ⟹ $r_1-p\le1$ ⟹ 中间层为空 ⟹ 低于终阶无可行候选 ⟹ $q_{\min}=n-1$ ✓
（这给出了 B.29 的**一行动机**：不是两情形的巧合，而是"中间层不存在"）。
*锐利性（中间层非空且可行）*：$n=6$、$p=r=2$、$q=3$（$q_0=2$）、$r_1=4$、$\delta=1$ 的显式证书（$(5a)$ ✓、$\operatorname{rank}[C;\mathcal L]=5$ ✓、
$\operatorname{row}L_0\subseteq\operatorname{row}\mathcal L$ ✓、$(5b)$ ✓）——见 `proof/delta1_feasible/README.md` 与
`tools/verification/certificate_delta1.py`。
*等级*：**[已证-纸面]** $+$ **[Lean-conditional]**（`B31.logic` / `B31.necessary` 的逻辑骨架（两极端层不可行 ⟹ 可行时 $1\le\delta<\rho$））（必要条件）+ **[精确验证]**（锐利性证书）。

**B.30（$\delta$ 三分；2026-11-05 用**修正后的 $\delta$ 公式**重扫）** 在 B.28b 的记号下，
$$\delta(\mathcal V)=h-\dim\mathcal V=h-(q+p)\qquad(\text{维数恒等式}),\qquad 0\le\delta\le\rho:=r_1-p .$$

| 层 | 结论 | 依据 |
|---|---|---|
| $\delta=\rho$ | **绝不可行**（等号 $h=q+r_1$）| **B.22**（已证）|
| $\delta=0$ 且 $q+p<n$ | **绝不可行**（$\operatorname{row}(CA)\subseteq\mathcal V$ ⟹ $\mathcal VA\subseteq\mathcal V$ ⟹ 可观测性 ⟹ $n\le q+p$）| **B.28(3)**（已证）|
| $\delta=0$ 且 $q+p=n$ | 可行（**终阶**，$\mathcal V=\mathbb C^{1\times n}$）| B.32 的终阶构造 |
| $1\le\delta<\rho$ | **可行**（本次扫描 **1107/1107** 全可行）| **[精确验证]**（非定理）|

*修正记录（2026-11-05）*：先前脚本把 $\delta$ 算成了 $\dim(\operatorname{row}(CA)\cap\mathcal V)$（**交维数**），与 $\delta$ 相差
$\dim\operatorname{row}(CA)$；用正确公式 $\delta=h-(q+p)$ 重扫后上表才正确（此前"$\delta=0$ 层 0 可行"的样本其实是 $\delta=\rho$ 的等号层 ✓，
结论方向未受影响）。
*精确数据*（$n=6,7$；记 $\rho=r_1-p$）：$(p,r,r_1)=(2,1,4)$：$\delta=0$ 216 全可行（**均终阶**）、$\delta=\rho$ 216 全不可行、中间层 216 全可行；
$(2,2,4)$：192 / 192（不可行）/ 192；$(3,1,6)$：208 / 107（不可行）/ 416；$(3,2,6)$：196 / — / 283。
**B.32 的核验**：$\rho\le1$ 的 385 个实例**全部** $q_{\min}=n-p$ ✓；$\rho\ge2$ 的 812 个实例**全部** $q_{\min}<n-p$ ✓。
*等级*：前两行 **[已证-纸面]**；第三行由 B.32 的终阶构造；第四行 **[精确验证 1107/1107]**（`delta_fixed.py`）。

**B.29（$p=1$、**任意** $r$：$q_{\min}=n-1$）** 设 $p=1$（$C=c^{\mathsf T}$）、$r\ge1$、$\operatorname{rank}[C;L_0]=1+r$、
$(c,A)$ 可观测、$\mathcal L$ 可容许。则对一切 $1\le q\le n-2$，$(5b)$ 失败；$q=n-1$ 可行。故
$$\boxed{q_{\min}=n-1 .}$$

*证明*（与 B.27 同构，只用 $p=1$）：
1. $r_1=\operatorname{rank}[CA;C]\le 2p=2$（$[CA;C]$ 只有 $2$ 行），又 $\ge\operatorname{rank}C=1$；$(c,A)$ 可观测使 $c,cA$ 独立，故 **$r_1=2$**；
2. 由 B.28(1)，$\mathcal V=\mathcal Z^\perp=\operatorname{row}[\mathcal L;c]$、$\dim\mathcal V=q+1$、$c\in\mathcal V$；
3. $W_0=\operatorname{row}[CA;C]=\langle cA,c\rangle$，故 $h=\dim(\mathcal V+W_0)=\dim(\mathcal V+\langle cA\rangle)\in\{q+1,q+2\}$，
   且 $h=q+2\iff cA\notin\mathcal V$；
4. **情形 A**（$cA\notin\mathcal V$）：$h=q+2=q+r_1$，由 **B.22** 得失败 ✓；
5. **情形 B**（$cA\in\mathcal V$）：$W_0\subseteq\mathcal V$，由 B.28(1) 的 $(5a)\iff\mathcal VA\subseteq\mathcal V+W_0$ 得 $\mathcal VA\subseteq\mathcal V$；
   归纳得 $cA^k\in\mathcal V$ 对一切 $k$；可观测性给 $\operatorname{span}\{cA^k\}=\mathbb C^{1\times n}$，故 $n\le q+1$，与 $q\le n-2$ 矛盾 ✓；
6. $q=n-1$（$d=0$、$\mathcal Z=0$）：与 B.18b 同理——$\operatorname{rank}[\mathcal L;C]=n$ 使 $(5a)$ 自动，$(5b)$ 的失败会需要 $V\ni x\ne0$ 且 $x$ 是 $A$ 的特征向量，被可观测性排除 ✓。

*注意*：$r$ **完全不进入**论证——$p=1$ 已决定 $\dim\mathcal V=q+1$、$r_1=2$、$W_0=\langle c,cA\rangle$。
*与 B.28b 的关系*：$r_1-p=2-1=1$，故 $\delta\in\{0,1\}$ **没有中间层**。这说明**中间层需要 $p\ge2$**；
专家 2026-11-05 §5.1 猜测 "$p=1,r=2$ 有 $r_1=3$、$\delta=1$ 的中间情形"——由于 $r_1\le 2p=2$（$[CA;C]$ 只有 $2p$ 行），
该情形**对 $p=1$ 不可能出现**。
*等级*：**[已证-纸面]** $+$ **[精确验证 597/593/589（$r=1,2,3$）全部失败、$q=n-1$ 无样本]**（`tools/verification/p1_general_r.py`）。

**B.26（Class I：$\mathcal V=\mathcal Z^\perp$ 决定一切）**
*约定*：$\mathcal Z^\perp$ 指**代数零化子**（$\{y: y^{\mathsf T}z=0\ \forall z\in\mathcal Z\}$），不是 Hermite 正交补；行空间恒等式在该约定下成立（专家 2026-11-05 §1.1）。
 设 $p=r=1$、$\mathcal L$ 可容许、$\mathcal Z=\ker[C;\mathcal L]$、$\mathcal V:=\mathcal Z^\perp$。
则

1. **$\mathcal V=\operatorname{row}[\mathcal L;c]$**（故 $\dim\mathcal V=q+1$，且 $\mathcal V$ **只依赖 $\mathcal Z$**）；
2. **$h=\dim(\mathcal V+\langle cA\rangle)$**（同理只依赖 $\mathcal Z$），故 $h\in\{q+1,q+2\}$，且
   $$h=q+2\iff cA\notin\mathcal V ;$$
3. **$(5a)\iff \mathcal VA\subseteq\mathcal V+\langle cA\rangle$**；
4. 特别地：若 $cA\in\mathcal V$（即 $h=q+1$），则 $(5a)\iff\mathcal V$ 是 $A$-不变子空间。

*证明*：1. $\mathcal L$ 的行与 $c$ 都零化 $\mathcal Z$，故都在 $\mathcal Z^\perp$ 里；又
$\operatorname{rank}[C;\mathcal L]=1+q$ 给出 $\dim\operatorname{row}[\mathcal L;c]=q+1=\dim\mathcal V$ ✓。
2. $h=\dim(\operatorname{row}[\mathcal L;c]+\langle cA\rangle)$（$[CA;C]$ 的行空间 $=\operatorname{row}[cA;c]$，$c\in\operatorname{row}[\mathcal L;c]$），
   代入 1 即得；$cA\in\mathcal V$ 与否只改变一维。
3. $(5a)\iff\mathcal VA\subseteq\mathcal V+\langle cA\rangle$：由 1 与可容许性，$\mathcal V=\operatorname{row}\mathcal L\oplus\langle c\rangle$（直和），
   故 $\mathcal VA=\operatorname{row}(\mathcal LA)+\langle cA\rangle$；而 $(5a)$ 恰为 $\operatorname{row}(\mathcal LA)\subseteq\mathcal V+\langle cA\rangle$，两者合并即得 ✓
   （这是专家 2026-11-05 §1.3 给出的更简证明）。
4. 由 3 与 $cA\in\mathcal V$ 即得。$\square$

*意义*：Class I 的全部信息都压到 $\mathcal Z$（或 $\mathcal V$）上——$(5a)$、$h$、$(5b)$（B.13c）都只依赖它。
这既解释了为什么"整族不可行"（同一 $\mathcal Z$ 的所有 $\mathcal L$ 行为一致），也给出 $h$ 只能取两个值的二分。
*等级*：**[已证-纸面]** $+$ **[精确验证 2954/2954]**（`tools/verification/b26_class_I_only_Z.py`：1、2、3 与情形判别全部成立）。

**B.27（Class I 的 $q_{\min}=n-1$ —— 定理，不再是猜想）** 设 $p=r=1$（$C=c^{\mathsf T}$、$L_0=\ell^{\mathsf T}$）、
$(c,A)$ **可观测**、$\operatorname{rank}[c;\ell]=2$（保证终阶可行；**不需要** $(\ell,A)$ 可观测，专家 2026-11-05 §2）、$\mathcal L$ 可容许（$(5a)$、$\operatorname{rank}[C;\mathcal L]=1+q$、含 $L_0$）。若 $1\le q\le n-2$，则
$$(5b)\ \text{失败};\qquad\text{而 } q=n-1 \text{ 可行（B.18b）}\ \Longrightarrow\ \boxed{q_{\min}=n-1 .}$$

*证明*：令 $\mathcal Z=\ker[C;\mathcal L]$、$\mathcal V:=\mathcal Z^\perp$。因 $\mathcal L$ 的行与 $c$ 都在 $\mathcal Z^\perp$ 里，
且 $\operatorname{rank}[C;\mathcal L]=1+q$，故
$$\mathcal V=\operatorname{row}[\mathcal L;c],\qquad \dim\mathcal V=q+1 .$$

$h=\operatorname{rank}[\mathcal L;CA;C]=\dim\bigl(\operatorname{row}[\mathcal L;c]+\langle cA\rangle\bigr)=\dim(\mathcal V+\langle cA\rangle)$，
故 $h\in\{q+1,q+2\}$，且 $h=q+2\iff cA\notin\mathcal V$。

* **情形 A（$cA\notin\mathcal V$）**：$h=q+2=q+r_1$，由 **B.22**（等号障碍）得 $(5b)$ 失败 ✓。
* **情形 B（$cA\in\mathcal V$）**：由 $(5a)$ 与 $\operatorname{row}[\mathcal L;c]=\mathcal V$ 得
  $$\operatorname{row}(\mathcal LA)\subseteq\operatorname{row}[\mathcal L;c;cA]=\mathcal V+\langle cA\rangle=\mathcal V ;$$
  又 $\mathcal V=\operatorname{row}\mathcal L\oplus\langle c\rangle$，故 $\mathcal VA\subseteq\operatorname{row}(\mathcal LA)+\langle cA\rangle\subseteq\mathcal V$，
  即 $\mathcal V$ 是 $A$-不变子空间。于是 $c\in\mathcal V$ 与归纳给出 $cA^k\in\mathcal V$ 对一切 $k\ge0$；
  由 $(c,A)$ 可观测，$\operatorname{span}\{c,cA,\dots\}=\mathbb C^n$，故 $\mathbb C^n\subseteq\mathcal V$，
  $n\le\dim\mathcal V=q+1$，与 $q\le n-2$ 矛盾。故**情形 B 在 $1\le q\le n-2$ 时不可能发生**。

两个情形合并：$q\le n-2$ 且可容许 ⟹ 必为情形 A ⟹ 失败 ✓；$q=n-1$ 时（$d=0$、$\mathcal Z=0$）由 B.18b 可行 ✓。
故 $q_{\min}=n-1$。$\square$

*备注*：
* 证明只用到 $(c,A)$ 的可观测性（不需要 $(\ell,A)$，也不需要 $\mathcal Z\subseteq K$）；
* 关键结构事实是 $\mathcal V=\operatorname{row}[\mathcal L;c]$（**$\mathcal V$ 只依赖 $\mathcal Z$**）与 $h=\dim(\mathcal V+\langle cA\rangle)$；
* 这也解释了为什么整族不可行：情形 A 由 B.22 直接杀掉，情形 B 与维数矛盾。
*等级*：**[已证-纸面]** $+$ **[Lean-conditional]**（`B27.krylov_le`、`B27.eq_top_of_krylov` 给出情形 B 的归纳与 $\mathcal V=\top$；`B27.no_caseB` 给维数矛盾；情形 A 由 `B22` 的 `exists_root_of_pos_natDegree`；差在行空间实例化与"$(5a)\Rightarrow$ 右乘 $A$ 封闭"）$+$ **[精确验证 2454/2454]**
`tools/verification/b27_check.py`）；结构前提（$\mathcal V=\operatorname{row}[\mathcal L;c]$、$h=\dim(\mathcal V+\langle cA\rangle)$、
"情形 B ⟺ $\mathcal V$ $A$-不变"）另由 **2954/2954** 核验（`b26_class_I_only_Z.py`）。

**B.24（内蕴形式：偏算子 $\Phi$ 的特征向量；专家 2026-11-05 §2.1 的改进）** 设 $\mathcal L$ 满足 $(5a)$、
$\operatorname{rank}\mathcal L=q$，$W:=\mathcal LV\subseteq\mathbb C^q$。定义**偏算子**
$$\Phi:W\longrightarrow\mathbb C^q,\qquad \Phi(\mathcal Lx):=\mathcal LAx\quad(x\in V).$$
则

1. **$\Phi$ 良定义**：若 $\mathcal Lx_1=\mathcal Lx_2$（$x_i\in V$），则 $s=x_1-x_2\in S=V\cap\ker\mathcal L$；由 $(5a)$ 的因子化
   $\mathcal LA=K_1\mathcal L+K_2B$ 得 $\mathcal LAs=K_1\mathcal Ls+K_2Bs=0$，故 $\mathcal LAx_1=\mathcal LAx_2$。
2. **$\Phi=K_1|_W$**（对任何因子化）：$K_1$ 的选取只影响它在 $W$ 外的延拓，**在 $W$ 上的限制唯一**。
3. **判据**：
$$\boxed{(5b)\ \text{失败}\iff\exists\,0\ne u\in W:\ \Phi(u)\in\operatorname{span}\{u\}}$$
4. **维数**：$\dim W=\dim V-s=(n-r_1)-(n-h)=h-r_1$；Class I（$r_1=2$）时 $\dim W=h-2$。

*证明*：1、2 见上；3 由 B.23 的秩公式（$\ker P(\lambda)=\ker(\lambda I_q-K_1)\oplus\{0\}$、$\ker B=V$）得
$\ker P\cap\operatorname{im}H_0\ne0\iff\exists x\in V:\ \mathcal Lx\ne0,\ K_1\mathcal Lx=\lambda\mathcal Lx$；4 用 B.21 的 $s=n-h$。$\square$

*为何这是最终形式*：$h<q+r_1$ 时 $H_0$ 不满行秩、$K_1$ **不唯一**，但判据只涉及 $K_1|_W$，故与选取无关 ✓。
*注（"一般位置可避开"需要修正，专家 §2.2）*：单个矩阵不一定只有有限条特征向量**直线**——特征空间维数 $\ge2$ 时含无穷多方向；
且 $k$ 维子空间与固定 $g$ 维特征空间必有正维交当 $k+g>q$。故"维数不禁止"只在特征空间都小（如单谱）时成立。
*等级*：**[已证-纸面]** $+$ **[精确验证 3453/3453]**（把 $\Phi$ 具体算成矩形铅笔 $D-\lambda U$，其极大子式 gcd 有正次数
$\iff$ $(5b)$ 失败，与 B.12 判据完全一致；`tools/verification/partial_operator.py`）。
*关于"不变子空间"（专家 §4 方向 A 的诊断）*：一维不变子空间 $\langle u\rangle$（$\Phi(u)\in\langle u\rangle$）**就是**失败条件本身，
故"存在非零不变子空间"与失败**等价**（高维不变子空间也给出特征向量）。测试"整个 $W$ 不变"（$\Phi(W)\subseteq W$）：
$2187/3453$ 的样本成立（那些样本必然失败），其余 1266 个**不**成立——所以不能指望"$W$ 整体不变"这条强形式。

**B.22（等号障碍：$h=q+r_1$ 时 $(5b)$ 必失败；专家 2026-11-05 给出证明）** 设 $\mathcal L$ 满足 $(5a)$、
$\operatorname{rank}\mathcal L=q\ge1$、$h=\operatorname{rank}[\mathcal L;CA;C]=q+r_1$，其中 $r_1=\operatorname{rank}[CA;C]$。则
$$\exists\lambda_0\in\mathbb C:\ \operatorname{rank}Q_{\mathcal L}(\lambda_0)<h,$$
故 $(5b)$ 失败。更强地：$Q_{\mathcal L}$ 严格等价于 $\operatorname{diag}(\lambda I_q-K_1,\ I_{r_1})$，于是
$$d_{\rm fin}=q,\qquad d_\infty=r_1 .$$

*证明*（专家原文的分步）：
1. 取 $B\in\mathbb C^{r_1\times n}$ 满行秩且 $\operatorname{row}B=\operatorname{row}[CA;C]$；令 $H_0=[\mathcal L;B]$。
   等号 $h=q+r_1$ 意即 $\operatorname{rank}H_0=q+r_1$，即 $H_0$ **满行秩**（$q+r_1$ 行）。
2. 由 $(5a)$，$\operatorname{row}(\mathcal LA)\subseteq\operatorname{row}[\mathcal L;CA;C]=\operatorname{row}H_0$，故存在
   $K=[K_1\ K_2]\in\mathbb C^{q\times(q+r_1)}$（$K_1$ 为 $q\times q$、$K_2$ 为 $q\times r_1$）使 $\mathcal LA=KH_0$。
3. **关键因子化**：
$$\begin{bmatrix}\lambda\mathcal L-\mathcal LA\\ B\end{bmatrix}
=\begin{bmatrix}\lambda\mathcal L-K_1\mathcal L-K_2B\\ B\end{bmatrix}
=\begin{bmatrix}\lambda I_q-K_1&-K_2\\ 0&I_{r_1}\end{bmatrix}
\begin{bmatrix}\mathcal L\\ B\end{bmatrix}.$$
4. 左端与 $Q_{\mathcal L}(\lambda)$ 的秩相同（$B$ 与 $[CA;C]$ 行空间相同）；右端的 $H_0$ 满行秩，故右端秩 = 那个方块
   $P(\lambda):=\begin{bmatrix}\lambda I_q-K_1&-K_2\\ 0&I_{r_1}\end{bmatrix}$ 的秩。
5. $\det P(\lambda)=\det(\lambda I_q-K_1)$ 是**$q$ 次首一**多项式；$q\ge1$ 时在 $\mathbb C$ 上有根 $\lambda_0$，
   该处 $\operatorname{rank}P(\lambda_0)=q-1+r_1<h$（hmm：见下注），故 $(5b)$ 失败。
6. 定量：用常数可逆行变换消去 $-K_2$，$\begin{bmatrix}I_q&K_2\\0&I\end{bmatrix}P(\lambda)=\operatorname{diag}(\lambda I_q-K_1,I_{r_1})$，
   故 $d_{\rm fin}=q$、$d_\infty=r_1$（$r_1$ 个无穷初等因子，全为 1 阶）。$\square$

*注*：第 5 步的秩：$P(\lambda_0)$ 是 $q+r_1$ 阶方阵且 $\det=0$，故 $\operatorname{rank}<q+r_1=h$ ✓。
*意义*：这是**等号情形的完整解**——不需要 Kronecker 形、不需要可观测性、不需要 B.21。配合行数界
（$h>q+r_1$ 时 $\operatorname{rank}Q\le q+r_1<h$ 直接排除），得到
$$h\ge q+r_1\ \Longrightarrow\ (5b)\ \text{失败}.$$
*等级*：**[已证-纸面]**（专家证明）$+$ **[Lean-conditional]**（`B22.det_blockIdentity` 方块行列式、`B22.exists_root_of_pos_natDegree` 正次数有根；差在 $H_0$ 满行秩 ⟹ 秩不变、$K$ 存在性、秩化归三步）。

**B.21（右零空间与指标：$s=n-h$、$\sum_j\eta_j=0$）** 设 $\mathcal L$ 可容许、$S=V\cap\mathcal Z$、$s=\dim S$、
$h=\operatorname{rank}[\mathcal L;CA;C]$、$Q_{\mathcal L}(\lambda)=[\lambda\mathcal L-\mathcal LA;CA;C]$。则

1. **$s=n-h$**。由对偶：$S=V\cap\mathcal Z=W^\perp\cap\mathcal Z$，故 $S^\perp=W+\mathcal Z^\perp$，于是
   $s=n-\dim(W+\mathcal Z^\perp)=n-h$。
2. **右零空间 $=S[\lambda]$**：$Q_{\mathcal L}(\lambda)x(\lambda)=0$（$x\in\mathbb C[\lambda]^n$）$\iff$ $x(\lambda)\in S[\lambda]$。
   证明：$C$ 块与 $CA$ 块逐系数给 $x_i\in V$；$\mathcal L$ 块用 $\mathcal LAy=\Lambda\mathcal Ly$（$y\in V$）化为
   $(\lambda I-\Lambda)\mathcal Lx(\lambda)=0$，而 $\lambda I-\Lambda$ 在 $\mathbb C(\lambda)$ 上可逆，故 $\mathcal Lx(\lambda)=0$，
   即 $x_i\in V\cap\ker\mathcal L=S$。反向：$S[\lambda]$ 显然在右零空间里（用 B.16b 给 $A(S)\subseteq\mathcal Z$）。
3. **推论**：$Q_{\mathcal L}$ 的右最小指标共 $n-h=s$ 个，且**全部为零次**；于是
$$\sum_j\eta_j=0 .$$

*意义*：把等号情形的 Kronecker 记账进一步钉死：$\sum\varepsilon=0$（B.9 第 4 步）、$\sum\eta=0$（本条），
故恒等式 $h=\sum\varepsilon+\sum\eta+d_{\rm fin}+d_\infty$ 在等号时化为
$$d_{\rm fin}+d_\infty=h=q+r_1 .$$
于是等号排除定理等价于 $d_\infty<h$（即：铅笔必有非平凡的有限初等因子）。
**这一点已由 B.22 给出更强结论**：等号时 $d_{\rm fin}=q$、$d_\infty=r_1$，故 $d_\infty=r_1<h=q+r_1$（$q\ge1$）✓。
*附记（错误路线的记录）*：$d_\infty$ **不能**由 $\operatorname{rank}A_0,\operatorname{rank}A_1,h$ 决定——反例
$\begin{pmatrix}1&\lambda\\0&1\end{pmatrix}$（$h=2$、$\operatorname{rank}A_1=1$、$\det\equiv1$ 故 $d_\infty=2$）；
$\nu_\infty:=h-\operatorname{rank}A_1$ 数的是无穷初等因子的**个数**（专家 §Q1.2）。

*等级*：**[已证-纸面]**（1、2、3）；**[精确验证 650/650]**（1 的恒等式）。 $+$ **[Lean-conditional]**（`B21.dim_inf_ker`；差在矩阵翻译）。
*注*：第 1 条 $s=n-h$ 值得单独记住：它说明"交集维数"与"秩亏损"完全对偶。

**B.8a（Smith 判据；(5b) $\iff$ 无有限初等因子）** 设 $L$ 满足 $(5a)$、$h=\operatorname{rank}[L;CA;C]$。则
$$(5b)\iff d_{\rm fin}=0,$$
其中 $d_{\rm fin}$ 是 $Q_L(\lambda)$ 的 Smith 形中**非零不变因子的次数之和**（等价地：有限初等因子的总大小）。
*证明*：设 Smith 形的非零不变因子为 $d_1,\dots,d_h$。在有限 $\lambda_0$ 处秩跌破 $h$，当且仅当某个 $d_i(\lambda_0)=0$；
$\mathbb C$ 上非常数多项式必有根，故"$\operatorname{rank}Q(\lambda)=h$ 对一切 $\lambda\in\mathbb C$"$\iff$ 每个 $d_i$ 是非零常数
$\iff d_{\rm fin}=0$。$\square$
*等级*：**[已证-纸面]**（初等；专家 2026-11-05 §Q3 确认此半正确）。

**B.8b（观测器铅笔的 Kronecker 恒等式；2026-11-05 修正）** 设 $\mathcal L$ 满足 $(5a)$、$h=\operatorname{rank}[\mathcal L;CA;C]$。则
$Q_{\mathcal L}$ 的**右最小指标全为零次**（由 B.21：右零空间 $=S[\lambda]$，共 $n-h$ 个），故正确的恒等式是
$$h=\sum_i\varepsilon_i+d_{\rm fin}+d_\infty .$$
*证明*：一般恒等式 $h=\sum\varepsilon+\sum\eta+d_{\rm fin}+d_\infty$ 中 $\sum\eta=0$（B.21）。$\square$
*修正记录*：
* 原版把上式写成 $h=\sum\varepsilon_i+d_{\rm fin}$（即假设 $d_\infty=0$）——**错误**：等号情形下 $d_\infty=r_1>0$（B.22）。
* 原版还说"观测器铅笔无右最小指标"——**也不准确**：它恰有 $n-h$ 个右最小指标，只是**全为零次**（专家 2026-11-05 §Q3）。
* 有用的记账引理（专家 §Q1.2）：$\nu_\infty:=h-\operatorname{rank}A_1$ 数的是无穷初等因子的**个数**（不是总次数）；
  对本铅笔 $A_1=[\mathcal L;0;0]$、秩 $q$，故 $\nu_\infty=r_1$ ✓。**总次数** $d_\infty$ 不能由 $\operatorname{rank}A_0,\operatorname{rank}A_1,h$ 决定
  （专家给了同秩不同 $d_\infty$ 的反例）。

**B.9（必要条件 $h<q+r_1$）** 设 $\mathcal L$ 行满秩、含 $L_0\ne0$，$h=\operatorname{rank}[\mathcal L;CA;C]$、$r_1=\operatorname{rank}[C;CA]$、$s=\operatorname{rank}\mathcal L$。则 $Q_{\mathcal L}=[\lambda\mathcal L-\mathcal LA;CA;C]$ 有 $2p-r_1$ 个零左指标，非零左指标个数为 $q+r_1-h$；因此
$$(5b)\ \Longrightarrow\ h<q+r_1 .$$
*证明*（**2026-11-04 按专家审阅意见补全"常值向量 ↔ 零指标"这一步**）：

1. **左零模的秩**：$m:=q+2p$ 行。左零模是 $Q_{\mathcal L}:\mathbb C[\lambda]^m\to\mathbb C[\lambda]^n$ 的核；
   核在 PID $\mathbb C[\lambda]$ 上**自由**，其秩 $=$ 分数域 $\mathbb C(\lambda)$ 上左核的维数 $=m-h$。
   故左最小指标（按重数）共 $q+2p-h$ 个。
2. **零指标的个数 $=$ 常值左零向量的维数**：取左零模的**约化最小基**（reduced minimal basis）$(b_1,\dots,b_k)$，
   其次数即最小指标。约化最小基的 predictable-degree 性质给出：常值元素只能是**零次基向量的常系数组合**。
   因此常值左零空间的维数 $=$ 零指标的个数。
3. **常值左零向量的计算**：$\varphi=(\varphi_1,\varphi_2,\varphi_3)$ 常值且 $\varphi^{\mathsf T}Q_{\mathcal L}(\lambda)=0$
   $\iff$ $\varphi_1\mathcal L=0$ 且 $-\varphi_1\mathcal LA+\varphi_2CA+\varphi_3C=0$。
   $\mathcal L$ 行满秩 ⟹ $\varphi_1=0$；余下 $(\varphi_2,\varphi_3)\in\ker_{\rm left}[CA;C]$，维数 $2p-r_1$。
   故零指标恰 $2p-r_1$ 个。
4. **非零指标个数** $=(q+2p-h)-(2p-r_1)=q+r_1-h$。一致性检查：$h\ge r_1$（行堆叠）与
   $h\le q+r_1$（$(5a)$ 给 $\operatorname{row}\mathcal LA\subseteq\operatorname{row}H$），故该数非负。
5. **两种情形必须分开（2026-11-05 按专家 §Q1(a)/§Q3 修订）**：
   * $h>q+r_1$：无非零左指标，$\sum\varepsilon=0$；而行数给出 $\operatorname{rank}Q_{\mathcal L}(\lambda)\le q+r_1<h$，
     故 $(5b)$ 不可能 ✓（**不需要** B.8）。
   * $h=q+r_1$：仍无非零左指标（$\sum\varepsilon=0$），但行数界退化为 $\operatorname{rank}Q\le h$，**不能**排除 $(5b)$。
     在**正确**的 Kronecker 恒等式 $h=\sum\varepsilon+\sum\eta+d_{\rm fin}+d_\infty$（B.8b）下只能推出
     $\sum_j\eta_j+d_{\rm fin}+d_\infty=h>0$——这只在额外假设 $\sum_j\eta_j+d_\infty=0$ 时才给出 $d_{\rm fin}>0$。
     **等号情形已由 B.22 关闭**（$h=q+r_1$, $q\ge1$ ⟹ $(5b)$ 必失败）；精确证据为 $22\,877$ 个
     （`tools/verification/equality_case.py`），但这不是证明。$\square$
*等级*：$h>q+r_1$ 半 **[已证-纸面]**；$h=q+r_1$ 半 **[已证-纸面]**（由 B.22）。$+$ **[精确验证 56/56]**、**[精确验证 698/698]**、**[精确验证 22877/22877]（等号处全部失败）**。
*位置*：[proof/left_index_count](../proof/left_index_count/README.md)。

**B.9b（"Type II" 是空类）** 在 B.9 的同一假设下，令 $k=q+r_1-h$（非零左指标个数）、$s=\operatorname{rank}\mathcal L$。则
$$k\le s\quad\text{恒成立；}\qquad\text{因此条件 }k>s\ \text{（"Type II"）永不可能发生。}$$
*证明*：一方面 $[\mathcal L;CA;C]$ 是 $[CA;C]$ 的**行堆叠超矩阵**，故 $h=\operatorname{rank}[\mathcal L;CA;C]\ge\operatorname{rank}[CA;C]=r_1$；于是 $k=q+r_1-h\le q$。另一方面 $\operatorname{rank}[C;\mathcal L]=p+q$（$C$ 与 $\mathcal L$ 行不交）蕴含 $\operatorname{rank}\mathcal L=q=s$。故 $k\le q=s$。$\square$
*推论*：$q_0$ 阶（或任意阶）的 $(5b)$ 失败**只有两类**：$h\ge q+r_1$（Type I，纯计数）与 $h<q+r_1$ 但 $d_{\rm fin}>0$（Type III，谱/几何）。专家原分类中的"计数不足"一类是空的，不需检查。
*等级*：**[已证-纸面]** + **[Lean]**（`TypeII.typeII_rank_mono`：$\dim J\le\dim(V\sqcup J)$；`TypeII.typeII_vacuous`：$s=q$ 与 $r_1\le h$ 之下 $\neg(s<q+r_1-h)$；`TypeII.typeII_vacuous_geometric`：维数版。**差异**：$h\ge r_1$ 与 $s=q$ 作为假设给入——前者由 `typeII_rank_mono` 提供，后者即 $\operatorname{rank}\mathcal L=q$）$+$ **[精确验证 93/93]**（$k>s$ 的违例 0；`tools/verification/failure_types.py` 的分类计数中 Type II 恒为 0）。
*位置*：[workspace/augmentation_family/attempts/08_failure_types.md](../workspace/augmentation_family/attempts/08_failure_types.md)。

**B.11b（Type I 的几何形式）** 记 $R=\operatorname{row}\mathcal L$、$\pi:\mathbb C^n\to\mathbb C^n/\operatorname{row}C$ 为商映射。则
$$h=q+r_1-\dim\bigl(\pi(R)\cap\pi(W)\bigr),$$
因此
$$\text{Type I}\ (h\ge q+r_1)\iff \pi(R)\cap\pi(W)=0\quad(\text{"}R\text{ 模 }C\text{ 避开 }W\text{"}).$$
*证明*：$\mathcal Z^\perp=\operatorname{row}[C;\mathcal L]=C+R$（$C=\operatorname{row}C$），故
$\dim(\mathcal Z^\perp\cap W)=\dim((C+R)\cap W)=\dim(W\cap C)+\dim(\pi(R)\cap\pi(W))$；代入 B.11 的 $h=q+r_1-\delta$、$\delta=\dim(\mathcal Z^\perp\cap W)-p$ 并用 $p=\dim C$、$\dim(W\cap C)=p-\dim\pi(W)$ 即得。$\square$
*推论（可判的二分）*：设 $w=\dim\pi(W)$、$\dim(\mathbb C^n/C)=n-p$。若 $q+w>n-p$，则**任何** $R$ 都与 $\pi(W)$ 相交，Type I 在该阶**不可能发生**；若 $q+w\le n-p$，则"避开"是 $\\operatorname{Gr}(q,\mathbb C^n/C)$ 中的**开稠**条件，Type I 是该阶的**一般情形**——要它不发生，必须靠 $(5a)$ 把可容许簇整个压进 incidence 子簇（这正是 incidence/occlusion 现象）。
*等级*：**[已证-纸面]** + **[Lean]**（`TypeIGeom.mkQ_map_inf_eq`：$\pi((C\sqcup R)\sqcap W)=\pi R\sqcap\pi W$；`TypeIGeom.typeI_dim`：维数形式；`TypeIGeom.typeI_geometric`：$\dim((C\sqcup R)\sqcup W)+\dim(\pi R\sqcap\pi W)=\dim R+\dim W$。**差异**：写成等式而非"$\iff$"，"$h\ge q+r_1\iff\pi R\sqcap\pi W=0$"由等式直接读出）$+$ **[精确验证 21/21]**（恒等式 $h=q+r_1-\dim(\pi(R)\cap\pi(W))$ 无违例）。
*位置*：本文件 B.11；[workspace/augmentation_family/attempts/57_gap_arithmetic.md](../workspace/augmentation_family/attempts/57_gap_arithmetic.md)。

**B.11c（$h$ 的**无条件**线性公式；取代原来依赖未定义 $V'$ 的"整族一致"）** 设 $\mathcal L$ 行满秩、
$\operatorname{row}L_0\subseteq\operatorname{row}\mathcal L$，记 $R=\operatorname{row}\mathcal L$、
$C=\operatorname{row}C$、$W=\operatorname{row}[C;CA]$、$S=\operatorname{row}[C;L_0]+W=\operatorname{row}[C;L_0;CA]$、
$s_0=\dim S$。则
$$\boxed{\,h=s_0+q-\dim(R\cap S)\,},\qquad\text{从而}\quad h\le s_0+q-r .$$
且 Type I（$h\ge q+r_1$）$\iff\dim(R\cap S)\le s_0-r_1$。
*证明*：$\mathcal Z^\perp=C\oplus R$（因 $\operatorname{rank}[C;\mathcal L]=p+q$）。由 $\operatorname{row}L_0\subseteq R\subseteq
\mathcal Z^\perp$ 得 $\mathcal Z^\perp+S=\mathcal Z^\perp+W$，故 $h=\dim(\mathcal Z^\perp+S)
=(p+q)+s_0-\dim(\mathcal Z^\perp\cap S)$。又 $C\subseteq S$、$C\cap R=0$，故
$\mathcal Z^\perp\cap S=(C\oplus R)\cap S=C\oplus(R\cap S)$，即 $\dim(\mathcal Z^\perp\cap S)=p+\dim(R\cap S)$。
代入得 $h=q+s_0-\dim(R\cap S)$。再由 $\operatorname{row}L_0\subseteq R\cap S$（$\operatorname{row}L_0\subseteq R$ 且
$\subseteq S$）得 $\dim(R\cap S)\ge r$，故 $h\le s_0+q-r$。$\square$
*推论 1（$s_0$ 的上界）*：$s_0=\dim(\operatorname{row}[C;L_0]+W)=(p+r)+r_1-\dim(\operatorname{row}[C;L_0]\cap W)$，
而 $\operatorname{row}C\subseteq\operatorname{row}[C;L_0]\cap W$，故 $s_0\le r_1+r$。
*推论 2（**无条件**排除计数障碍）*：若 $s_0<r_1+r$，则对**任何** $\mathcal L$ 都有
$h\le s_0+q-r<q+r_1$，即**不存在** Type I——计数障碍在该阶不可能触发，与 $\mathcal L$ 无关。
*推论 3（Type I 的唯一可能情形）*：由推论 1–2，Type I 只在 $s_0=r_1+r$ 时可能，此时
$\text{Type I}\iff\dim(R\cap S)=r\iff R\cap S=\operatorname{row}L_0$（等价地 $R\cap W=0$，即 B.11b）。
*等级*：**[已证-纸面]** $+$ **[Lean-conditional]**（`Dims.b11c_modular`、`Dims.b11c_add`） + **[精确验证 35/35]**（公式）$+$ **[精确验证 54/54]**（不等式与等号判据
$\dim(\mathcal Z^\perp\cap S)=p+r$）$+$ **[精确验证]（$s_0<r_1+r$ 的 39 个样本中 Type I 出现 0 次）**。
*位置*：本文件 B.11、B.11b；[docs/08_results.md](08_results.md) §3（3.1–3.3 已按本条重写）。

**B.11d（"计数-谱分离"下的可解性归约；专家 2026-11-04 §Q2 建议的形式）** 称实例满足
**计数-谱分离（CSS）**，若对每个可容许阶 $q$：每个满足 $(5a)$ 且 $h<q+r_1$ 的增广**也**满足 $(5b)$（即无 Type III）。
则在 CSS 下，对每个 $q$
$$\exists\mathcal L:\ (5a)\wedge(5b)\ \iff\ \exists\mathcal L:\ (5a)\wedge h<q+r_1 ,$$
（等号情形 $h=q+r_1$ 已由 **B.22** 关闭：该情形下 $(5b)$ 必失败，故不可作为可行见证。）
*证明*：$\Rightarrow$ 由 B.9b；$\Leftarrow$ 即 CSS。$\square$
**推论**：若**在指定输入类上**"存在 $(5a)$ 且 $h<q+r_1$ 的增广"可多项式时间判定，则该类上 $q_{\min}$
可多项式时间计算（逐阶 $O(n)$ 次调用；每候选的谱检验由 B.12 为多项式）。
**注意（必须一起读）**：两个前提都不可省：(i) CSS 是结构假设，C4 是它的反例；
(ii) 那个存在性判定在 $(5a)$ 限制可容许行空间时**不是自动的**（专家原话）——只有 $(5a)$ 自动成立（如 $h=n$，见 3.4）
时才退化为 Grassmannian 上的秩计算。
*注（等号情形 $h=q+r_1$，2026-11-05 按专家评审修订，**现已关闭**）*：$Q_{\mathcal L}$ 只有 $q+r_1$ 行，故
$\operatorname{rank}Q_{\mathcal L}(\lambda)\le q+r_1$。
* $h>q+r_1$：$(5b)$ **不可能**（行数界）✓；
* $h=q+r_1$：**由 B.22，$(5b)$ 必失败**（专家给出的块因子化证明：$Q$ 秩 $=$ 方块 $\begin{bmatrix}\lambda I_q-K_1&-K_2\\0&I\end{bmatrix}$ 的秩，
  其行列式为 $q$ 次首一多项式，$q\ge1$ 时必有根）✓。
故 $h\ge q+r_1\Rightarrow(5b)$ 失败，CSS 归约（本命题）**不再需要附加条件**。
*等级*：**[已证-纸面]** $+$ **[Lean-conditional]**（`Logic.b11d_css` 逻辑骨架、`Logic.typeI_kills` 算术内核）（初等逻辑 + B.9b + B.12）。

**B.10（谱障碍的定域）** 设 $\mathcal LA=\Lambda\mathcal L+G_0C+G_1CA$，$Q_{\mathcal L}=D(\lambda)H$（$H=[\mathcal L;CA;C]$）。则
$$\lambda\notin\operatorname{spec}\Lambda\ \Longrightarrow\ \operatorname{rank}Q_{\mathcal L}(\lambda)=h .$$
*证明*：$D(\lambda)$ 分块上三角、对角块为 $\lambda I-\Lambda$ 与 $I$，故 $\lambda\notin\operatorname{spec}\Lambda$ 时 $D$ 可逆，左乘不改秩。$\square$
*推论*：$(5b)\iff$ 每个 $\lambda\in\operatorname{spec}\Lambda$ 处 $\operatorname{rank}Q_{\mathcal L}(\lambda)=h$；有限初等因子的根必在 $\operatorname{spec}\Lambda$ 内。
*等级*：**[已证-纸面]** + **[精确验证 3/3]**（候选 #1 的坏根为复根，说明"扫有理 $\lambda$"不能当判据）。
*位置*：[proof/eigenvalue_confinement](../proof/eigenvalue_confinement/README.md)。

**B.10b（谱失败轨迹在每个层上是闭的；专家 2026-11-04 §Q6/§10.2 的建议）** 固定一个图卡，并在其上取
**局部闭层**
$$\Sigma=\{\theta:\ \operatorname{rank}[V\mid Z(\theta)]=\rho,\ \ h(\theta)=h_0,\ \ (5a)\ \text{成立}\}$$
（$\rho,h_0$ 固定；$(5a)$ 那一项本身是闭条件，故 $\Sigma$ 仍局部闭）。则
$$\{\theta\in\Sigma:\ (5b)\ \text{在}\ \theta\ \text{处失败}\}$$
在 $\Sigma$ 的 Zariski 拓扑中是**闭**的；等价地，$\Sigma$ 中**谱可行**的 $\theta$ 构成**开**集。

*证明*：在 $\Sigma$ 上 $\operatorname{rank}[\mathcal L;CA;C]=h_0$ 固定，故由 Cramer 法则可把
$\mathcal LA=\Lambda\mathcal L+G_0C+G_1CA$ 的 $\Lambda$（$q\times q$）取成 $\theta$ 的**有理函数**，
分母（$[\mathcal L;CA;C]$ 的某个 $h_0$ 阶子式）在 $\Sigma$ 上不为零。于是
$$\mathcal D:=\{(\theta,\lambda)\in\Sigma\times\mathbb P^1:\ \operatorname{rank}P_{Z(\theta)}(\lambda)<\rho
\ \text{且}\ \det(\lambda I-\Lambda(\theta))=0\}$$
是 $\Sigma\times\mathbb P^1$ 中的闭集（前者由 $P$ 的 $\rho$ 阶子式全为零定义，后者是多项式方程）。
$\mathbb P^1\to\mathrm{pt}$ 是**紧合**（proper）的，故投影 $\pi:\Sigma\times\mathbb P^1\to\Sigma$ 是**闭映射**，
$\pi(\mathcal D)$ 闭。另一方面，在 $\Sigma$ 上 $(5a)$ 成立，故由零空间铅笔判据（本文件 2.4，文献 Thm 4）
$(5b)\iff\operatorname{rank}P_{Z(\theta)}(\lambda)=\rho\ \forall\lambda$；再由 B.10 的推论，
掉秩的 $\lambda$ 必满足 $\det(\lambda I-\Lambda(\theta))=0$，而掉秩处存在当且仅当 B.10 意义下的
$\operatorname{rank}Q<h_0$ 处存在。故 $\theta$ 在 $\Sigma$ 上谱失败 $\iff\exists\lambda$ 使
$(\theta,\lambda)\in\mathcal D$，即失败集 $=\pi(\mathcal D)$，闭。$\square$

*推论*：**层上**可行集开；**跨层**（取所有 $\rho$ 与 $h_0$ 的层之并）时，可行集只是
有限个"局部闭集 ∩ 开集"之并，即 **constructible**——两层陈述并不矛盾：
$\rho$ 或 $h$ 变化处可以出现"可行点列收敛到不可行点"。
*注（必须一起读）*：本条的"闭"是**在层内**；不能据此说全局可行集开。另外 $\Lambda$ 的正则选取
只在 $h$ 固定的层上成立（分母是某个 $h_0$ 阶子式），这正是必须分层的技术原因。
**2026-11-04 专家补充（采纳）**：Cramer 只保证"某个主元子式非零处"可解，单个主元未必在整层上非零；
故正确表述应再细分为**有限多个主元子图卡**（每个上取定一个非零 $h_0$ 阶子式来定义 $\Lambda$），
在每个子图卡上做上述紧合性论证。结论（层内闭）不变，只是层的"分层"要再细一层。
*等级*：**[已证-纸面]**（用紧合性；不依赖任何计算）。**[未做]**：把该论证写成一维情形下的显式例子以交叉核对。

**B.12（谱条件的可观性归约；专家 2026-11-04 §3 给出，本项目独立核验）** 设 $(5a)$ 成立，取
$$\mathcal LA=\Lambda\mathcal L+G_0C+G_1CA\qquad(\Lambda\in\mathbb C^{q\times q}),$$
令 $V=\ker[C;CA]$、$U:=\mathcal L(V)\subseteq\mathbb C^q$。则
$$(5b)\iff U\ \text{不含}\ \Lambda\ \text{的非零特征向量}
\iff (E,\Lambda)\ \text{可观测}\ (\ker E=U)
\iff \operatorname{rank}\bigl[E;E\Lambda;\dots;E\Lambda^{q-1}\bigr]=q .$$

*证明*（逐步）：
1. $Q_{\mathcal L}(\lambda)=D(\lambda)H$，其中 $H=[\mathcal L;CA;C]$、
   $D(\lambda)=\begin{pmatrix}\lambda I-\Lambda&-G_1&-G_0\\0&I&0\\0&0&I\end{pmatrix}$
   （第一块：$(\lambda I-\Lambda)\mathcal L-G_1CA-G_0C=\lambda\mathcal L-\mathcal LA$ ✓）。
2. 对任意两个映射，$\operatorname{rank}(DH)=\operatorname{rank}H\iff\ker D\cap\operatorname{im}H=0$
   （秩-零化度：$\operatorname{rank}(DH)=\dim\operatorname{im}H-\dim(\ker D\cap\operatorname{im}H)$）。
3. $\ker D(\lambda)=\{(u,0,0):(\lambda I-\Lambda)u=0\}$；
   $\operatorname{im}H=\{(\mathcal Lx,CAx,Cx):x\in\mathbb C^n\}$。
4. 故 $\ker D(\lambda)\cap\operatorname{im}H\ne0\iff\exists x\in V,\ \mathcal Lx\ne0,\
   \Lambda\mathcal Lx=\lambda\mathcal Lx$。
5. 于是 $(5b)$（$\operatorname{rank}Q(\lambda)=h$ 对所有 $\lambda$）$\iff$ 不存在这样的 $(x,\lambda)$
   $\iff U$ 不含 $\Lambda$ 的非零特征向量。
6. 取 $E$ 使 $\ker E=U$。PBH：$(E,\Lambda)$ 不可观测 $\iff\exists\lambda:\operatorname{rank}
   \begin{pmatrix}\lambda I-\Lambda\\ E\end{pmatrix}<q\iff\exists$ 特征向量 $u$ 使 $Eu=0\iff U$ 含特征向量。
   故三个等价成立；最后一个是最优观测性矩阵的秩判据。$\square$

*等级*：**[已证-纸面]** + **[精确验证 44/44]**（`tools/verification/observability_test.py`：
在 44 个 $(5a)$-可行候选上与 Toeplitz 判据**完全一致**，含 $V\cap\mathcal Z\ne0$ 的掉秩样本）。
*意义*：
* **固定候选的谱检验降为一个 $q$ 维可观性秩计算**——不用极大子式、gcd、Smith 形，也不必对 $\lambda$ 量化；
* 给 $\exists\mathbb R$ 编码一个更紧凑的证书（观测性矩阵的左逆），且 $s=\operatorname{rank}\mathcal L(V)$
  只有 $q+1$ 种取值 ⟹ 层析取是多项式的；
* **因子化不唯一，但判据不变**：$\Lambda,G_0,G_1$ 的选取不是典范的；不同选取给出不同的 $(E,\Lambda)$，
  但每个观测性检验都等价于**同一个** $(5b)$（第 5 步对任意可行因子化成立），故真值不依赖选取。
* **边界（必须一起读）**：这是"给定 $\mathcal L$"的多项式时间检验；**不**给出选择 $\mathcal L$ 的多项式算法，
  也不改变 $q1$ 的开放状态；$\Lambda,E,\mathcal L$ 是**耦合的设计变量**，全局搜索仍未解决。
*位置*：本文件 B.10；专家 2026-11-04 §3；[workspace/for_expert/archive/10_status_and_direction-answer.md](../workspace/for_expert/archive/10_status_and_direction-answer.md)。

**B.18（$p=r=1$ 的结构与降维）** 设 $p=r=1$（$C=c^{\mathsf T}$、$L_0=\ell^{\mathsf T}$）且 $(c,A)$ 可观测。则

1. $r_1=\operatorname{rank}[c;cA]=2$（若 $=1$，则 $cA=\alpha c$，故 $cA^k=\alpha^kc$，观测性矩阵秩为 $1$，矛盾），
   $\dim V=\dim K=n-2$，$\dim(V\cap K)=\dim\ker\{c,cA,\ell\}\ge n-3$；
2. $s_0=\dim(\operatorname{row}[c;\ell]+W)\in\{2,3\}$，且 $s_0=3\iff\ell\notin\operatorname{span}\{c,cA\}$；
3. 因 $r_1+r=3$：若 $\ell\in\operatorname{span}\{c,cA\}$ 则 $s_0=2<3$，**该实例任何阶都无 Type I**（B.11c）；
4. **降维**：若 $\mathcal Z\subseteq V\cap K$（当 $d=n-1-q\le\dim(V\cap K)$，即 $q\ge2$ 时可行），则 $S=\mathcal Z$，
$$\rho=\dim(V/S)=\dim V-d=q-1,$$
故商铅笔 $\overline N_{\mathcal Z}$ 的尺寸为 $(q+1)\times(q-1)$——形状只由 $q$ 决定；$q=2$ 时为 $3\times1$（单列）。

*证明*：1. 见括号内论证；维数公式由 $\operatorname{rank}[c;cA]=2$、$\operatorname{rank}[c;\ell]=2$ 直接得到。
2. 两个二维行空间都含 $c$，故并维数 $\in\{2,3\}$，取 $3$ 当且仅当 $\ell\notin W$。3. $s_0<r_1+r$ ⟹ 由 B.11c，任何可容许增广都不是 Type I。
4. $\mathcal Z\subseteq V$ ⟹ $V\cap\mathcal Z=\mathcal Z$；再由 $\dim V=n-2$、$d=n-1-q$ 得 $\rho=q-1$；商铅笔的列数即 $\rho$、行数 $n-d=q+1$。$\square$

*等级*：**[已证-纸面]** $+$ **[精确验证]**（第 4 条的 $\rho=q-1$ 在 **714/714** 个 $(n,q,\mathcal Z\subseteq V\cap K)$ 样本上成立；
第 2 条的二分在 393 个可观测实例上均取 $s_0=3$（$\ell\notin W$ 一般成立））。
*注（负结果）*：$q=2$ 时 $d=n-3=\dim(V\cap K)$，故 $\mathcal Z=V\cap K$ 是 $V\cap K$ 内唯一的 $(n-3)$ 维子空间；
在 77 个可构造实例上它**全部不可容许**（$(5a)$ 失败）——所以 $q=2$ 的候选必须落在 $s<d$ 的层里。
*观察（2026-11-04 扫描，**未证**）*：$p=r=1$ 的阶差远大于 $p=r=2$ 的两个反例。随机 $n=4..7$ 的 881 个可观测实例中，
$q_0$、$q_0+1$、$q_0+2$ 三阶**都没有**找到可行增广（多数小阶连 $(5a)$-可容许候选都没有）；
由文献 $q_{\min}\le n-1$ 得 $q_{\min}-q_0\ge3$（$n=7$ 样本）。机制不是直和放大，而是
"$d$ 接近 $\dim K=n-2$ 时 $(5a)$ 几乎不可满足"。详见 `attempts/82`。
*意义*：把 $p=r=1$、$n$ 增长的问题压成"每阶一个 $(q+1)\times(q-1)$ 的小铅笔"，
是 Class I 分类的第一步（专家 15 号评审 §2.6）。

**B.18c（$p=r=1$ 的"坏像"落在超平面 $\ker c$ 内；$d=1$ 的判据是像的包含）** 设 $p=r=1$、$C=c^{\mathsf T}$，
$$\psi:V\times\mathbb C\to\mathbb C^n,\quad (x,\lambda)\mapsto(\lambda I-A)x,\qquad
\operatorname{im}\psi=\bigcup_{\lambda}(\lambda I-A)V .$$
则

1. **$\operatorname{im}\psi\subseteq\ker c$**（对 $x\in V$ 有 $cx=0$、$cAx=0$，故 $c(\lambda I-A)x=\lambda cx-cAx=0$）；
2. 对 $d=1$（$\mathcal Z=\langle z\rangle$，$z\in K\setminus0$）且 $z\notin V$：
$$(5b)\ \text{在}\ \mathcal Z\ \text{处失败}\iff z\in\operatorname{im}\psi;$$
3. 因此在 $d=1$ 上**整族不可行 $\iff K\setminus\{0\}\subseteq\operatorname{im}\psi$**。
而 $\dim\ker c=n-1$、$\dim K=n-2$、$\dim\operatorname{im}\psi\le n-2$，故
$$K\subseteq\operatorname{im}\psi\iff K\ \text{是}\ \operatorname{im}\psi\ \text{的一个不可约分支（维数相配）}.$$

*证明*：1 见括号。2：$\ker\overline N_{\mathcal Z}(\lambda)\ne0\iff\exists x\in V\setminus\langle z\rangle:\ (\lambda I-A)x\in\langle z\rangle$；
若 $(\lambda I-A)x=tz$ 且 $t\ne0$，则 $z=(\lambda I-A)(x/t)\in\operatorname{im}\psi$；反之若 $z\in(\lambda I-A)V$，
取原像 $x$，若 $x\in\langle z\rangle$ 则 $x=sz$ 给 $(\lambda I-A)z=(t/s)z$（$z$ 成为特征向量方向，另行排除），
否则即得失败。3 由 2 逐 $z$ 取全称。$\square$

*等级*：**[已证-纸面]** $+$ **[Lean-conditional]**（`Dims.b18c_annihilate`：第 1 条）（1、2、3 的结构部分）$+$ **[精确验证]**（在一个 $n=6$ 实例上 12 个随机
$\mathcal Z=\langle z\rangle$ 候选：$(5a)$ 全部成立、$(5b)$ **全部失败**，与"$K\subseteq\operatorname{im}\psi$"一致）。
*核验（2026-11-05）*：精确判据（增广铅笔 $[\lambda B_V-AB_V\mid z]$ 的 $(d_V+1)$ 阶子式 gcd 有正次数）
上，$229/229$ 个 $(z,\mathcal Z=\langle z\rangle)$ 样本满足"$(5b)$ 失败 $\iff z\in\operatorname{im}\psi$"；
另在 240 个随机 $z\in K$ 上的列联表为：**可容许 $\wedge$ $z\in\operatorname{im}\psi$：239**、
不可容许 $\wedge$ 成员：1、**可容许 $\wedge$ 非成员：0** ⟹ $d=1$ 上没有可行候选。

**撤回（2026-11-05）**：曾猜 $\operatorname{im}\psi=\ker c$——**为假**。专家给出 $n=3$ 反例
（$A$ 为循环移位、$c=e_1^{\mathsf T}$、$\ell=e_2^{\mathsf T}$）：$V=K=\langle e_3\rangle$、$\ker c=\langle e_2,e_3\rangle$、
$\operatorname{im}\psi=\{0\}\cup\{ae_2+be_3:a\ne0\}$，故 $e_3\notin\operatorname{im}\psi$。已核验，见
proof/refuted/psi_image_ker_c.md。
同时更正两处：$\dim\operatorname{im}\psi\le(n-2)+1=n-1=\dim\ker c$（**不是** $n-2$）；
$d=1$ 的整族条件应是 $\mathbb P(K)\setminus\mathbb P(K\cap V)\subseteq\mathbb P(\operatorname{im}\psi)$
（只排除 $S=0$ 的那些直线），且 $(5a)$ 必须**另行**处理（该反例的 $q=1$ 唯一候选正是 $(5a)$ 失败）。
*注（实施陷阱）*：判断 $z\in\operatorname{im}\psi$ **不能**只在有理 $\lambda$ 上取样——坏 $\lambda$ 可为代数数
（本项目已两次踩到此坑）；必须用消元/结式或对全部代数 $\lambda$ 判定。

**B.18b（$p=r=1$ 时终阶必然可行：$q=n-1$）** 设 $p=r=1$（$C=c^{\mathsf T}$、$L_0=\ell^{\mathsf T}$）、$(c,A)$ 可观测，
取 $q=n-1$（即 $d=0$、$\mathcal Z=0$），$\mathcal L$ 为任一满足 $\operatorname{row}L_0\subseteq\operatorname{row}\mathcal L$ 且
$[c;\mathcal L]$ 可逆的 $(n-1)\times n$ 矩阵。则 $(5a)$ 与 $(5b)$ **都成立**。

*证明*：$(5b)$：由 B.13c，失败 $\iff\exists x\in V\setminus\{0\},\lambda:\ (\lambda I-A)x\in\mathcal Z=\{0\}$，
即 $x$ 是 $A$ 在 $V\subseteq\ker c$ 中的特征向量；而 $(c,A)$ 可观测意味着 $\ker c$ 内没有特征向量，矛盾。
$(5a)$：由 $[c;\mathcal L]$ 可逆得 $\operatorname{rank}[\mathcal L;CA;C]=n$，故
$\operatorname{rank}[\mathcal LA;\mathcal L;CA;C]\ge n$，又只有 $n$ 列，故 $=n$。$\square$

*等级*：**[已证-纸面]** $+$ **[精确验证 589/589]**（$n=4..8$ 各约 120 个实例，$(5a)$ 与 $(5b)$ 全部成立）。
*意义*：这是"终阶可行"（文献的 $q_{\min}\le n_0-p$）在 $p=r=1$ 情形下的**本证明**，
与下面的扫描一起给出 $q_{\min}$ 的定量位置。

**B.17（永久核与商铅笔判据；专家 2026-11-04 §2.1/§5 给出，本项目核验）** 设 $\mathcal L$ 满足 $(5a)$、
$\mathcal Z=\ker[C;\mathcal L]$、$S=V\cap\mathcal Z$、$N_{\mathcal Z}(\lambda)=T_{\mathcal Z}-\lambda J_{\mathcal Z}$。则

1. **永久核**：$S\subseteq\ker N_{\mathcal Z}(\lambda)$ 对**一切** $\lambda$ 成立；
2. **商判据**：
$$(5b)\ \text{成立}\iff\ker N_{\mathcal Z}(\lambda)=S\ \ \forall\lambda
\iff \overline N_{\mathcal Z}(\lambda):V/S\to X/\mathcal Z\ \text{对一切}\ \lambda\ \text{单射};$$
3. **可计算形式**：取 $V'$ 为 $S$ 在 $V$ 中的补（$\dim\rho=\dim V-s$）、$P_{\mathcal Z}$ 满足 $\ker P_{\mathcal Z}=\mathcal Z$，则
$\overline N_{\mathcal Z}(\lambda)$ 的矩阵为 $P_{\mathcal Z}(A-\lambda I)V'$（$(n-d)\times\rho$），它对**一切有限** $\lambda$ 单射
$\iff$ 其 $\rho$ 阶极大子式的 gcd 为**非零常数**（$\rho=0$ 时条件空、自动可行）。

*证明*：1. $x\in S$ 时 $x\in\mathcal Z$ 给 $J_{\mathcal Z}x=x+\mathcal Z=0$；由 B.16b 的 $(5a)\Rightarrow A(S)\subseteq\mathcal Z$ 给
$T_{\mathcal Z}x=Ax+\mathcal Z=0$；故 $N_{\mathcal Z}(\lambda)x=0$。
2. 由 B.16(c)，失败 $\iff\exists\lambda:\ker N_{\mathcal Z}(\lambda)\not\subseteq S$；而 1 说 $S\subseteq\ker$ 恒成立，
故 $\neg$失败 $\iff\ker N_{\mathcal Z}(\lambda)=S\ \forall\lambda$。又 $\ker\overline N_{\mathcal Z}=\ker N_{\mathcal Z}/S$，
故"核 $=S$"$\iff$"$\overline N_{\mathcal Z}$ 单射"。
3. 多项式矩阵在一切有限 $\lambda$ 上单射 $\iff$ 极大子式无公共有限根 $\iff$ gcd 为非零常数（行列式因子论证）。
**注意**：这与"法秩满"**不同**（专家 2026-11-04 §2.2）：法秩满只排除**一般** $\lambda$ 的掉秩，不排除有限个 $\lambda$。$\square$

*等级*：**[已证-纸面]** $+$ **[Lean-conditional]**（`Criterion.permanent_kernel` 永久核、`Criterion.ker_eq_iff` 判据的核形式；差在"诱导映射 $W/S\to W$ 单射"的商空间表述）$+$ **[精确验证]**（**1513/1513** 个随机可容许 $(\mathcal Z,q)$ 样本上"商铅笔单射"与 B.12 可观性判据完全一致，`tools/verification/quotient_pencil.py`）。
*意义*：这是**统一所有 $s$ 层的一条判据**——$s=0$ 时退化为 $N_{\mathcal Z}$ 本身，$s=\dim V$ 时条件空；
它取代了"$s>0$ 时必须用核判据"的分情形叙述（专家 §2.1 的更正）。

**B.16（按 $\operatorname{rank}(J_{\mathcal Z}|_V)$ 的分层判据；专家 2026-11-04 §9 建议的分层纲领的第一步）**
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

*证明*：(a) 由 B.13c，失败需要 $x\in V\setminus\mathcal Z$；$V\subseteq\mathcal Z$ 时该集合为空。
(b) $\ker J_{\mathcal Z}=V\cap\mathcal Z=S=0$，故 $J_{\mathcal Z}$ 在 $V$ 上单射，于是对 $x\ne0$ 有 $J_{\mathcal Z}x\ne0$；
失败 $\iff\exists\lambda,x\ne0:N_{\mathcal Z}(\lambda)x=0\iff\operatorname{rank}$ 掉；对多项式矩阵，"$\exists\lambda$ 使秩掉"
$\iff$ 极大子式的 gcd 有正次数（B.8 之前的行列式因子论证）。 (c) $x\in\ker N_{\mathcal Z}(\lambda)$ 即
$T_{\mathcal Z}x=\lambda J_{\mathcal Z}x$；失败的附加要求是 $J_{\mathcal Z}x\ne0$，即 $x\notin\mathcal Z$；
而 $\ker N_{\mathcal Z}(\lambda)\subseteq V$，故"存在 $x\in\ker N_{\mathcal Z}(\lambda)\setminus(V\cap\mathcal Z)$"
$\iff\ker N_{\mathcal Z}(\lambda)\not\subseteq S$。$\square$

*等级*：**[已证-纸面]** $+$ **[精确验证]**（$s=0$ 层：402 个随机可容许 $(\mathcal Z,q)$ 样本上
"gcd 有正次数" 与 B.12 可观性判据完全一致，`tools/verification/stratum_criterion.py`）。
*注（2026-11-04 推定的一步，**已否决**）*：曾猜想"中间层永不失败"，若成立则可把上述三条判据塌缩成 $s=0$ 一条。
该猜想**为假**：存在 $s=1$、$q=1$、$(5a)$ 成立而 $(5b)$ 失败的实例（此时 $U=\mathcal LV=\mathbb C^q$ 必然含特征向量）。
原因是**分层与失败条件并不同构**：$s=\dim V-\dim U$ 只约束 $U$ 的维数，而失败要求 $U$ 含 $\Lambda$ 的特征向量
（B.12）。所以 $s$-分层服务于记账（编码析取、可容许性），不简化谱条件。细节见 `attempts/78`。
*注*：(a) 说明"顶层（$\mathcal Z\supseteq V$）永远可行"——所以整族不可行只能发生在 $s<\dim V$ 的层；
(b) 说明 $s=0$ 层上判据**不需要**额外的 $x\notin\mathcal Z$ 条件（单射保证了它），这是最干净的层。

**B.16b（中间层的结构限制与一个反例）** 设 $\mathcal L$ 满足 $(5a)$、$\mathcal Z=\ker[C;\mathcal L]$、$S=V\cap\mathcal Z$。则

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
*等级*：1、2 **[已证-纸面]** $+$ **[Lean-conditional]**（`Criterion.b16b_mapsTo`：抽象映射层面，矩阵实例化见 `RowSpace`）；3 **[精确验证]**（有理算术）。

**B.15（阶差无界：$k$ 个同型副本的直和把阶差乘以 $k$）** 设单副本 $(A_1,C_1,L_{0,1})$ 满足
$$V_1\cap K_1=0\quad\text{且}\quad\exists\lambda_0:\ (\lambda_0I-A_1)V_1=K_1\qquad(\dim V_1=\dim K_1),$$
并设它在某阶 $q_1$ 有可行的增广 $\mathcal L_1$（如 $q_1=q_{\min}$），且 $d_1=n_1-p_1-q_1=0$。
取 $k$ 重直和 $(A,C,L_0)=(A_1,C_1,L_{0,1})^{\oplus k}$（于是 $n=kn_1$、$p=kp_1$）。则

1. $V=V_1^{\oplus k}$、$K=K_1^{\oplus k}$、$V\cap K=0$，且 $(\lambda_0I-A)V=K$（**同一个** $\lambda_0$）；
2. 由 B.13e，**每个**阶 $q$ 只要 $d=n-p-q\ge1$ 就整族不可行（无例外，因 $V\cap K=0$）；
3. 在 $q=kq_1$（即 $d=0$）处，块对角增广 $\mathcal L=\mathcal L_1^{\oplus k}$ 满足 $(5a)$ 与 $(5b)$
   （两者都按块相加）。

于是
$$\boxed{\ q_{\min}\big((A_1,C_1,L_{0,1})^{\oplus k}\big)=k\,q_{\min}(A_1,C_1,L_{0,1}),\qquad
\text{阶差}=k\cdot(\text{单副本阶差})\ }$$
*证明*：1 由分块对角结构直接得到；2 由 B.13e（例外集空）；3 因 $Q_{\mathcal L}$、$[\mathcal L;CA;C]$ 均分块对角，
秩按块相加，故 $(5a)/(5b)$ 逐块成立即整体成立。$\square$

*等级*：**[已证-纸面]** $+$ **[Lean-conditional]**（`LemmaA.exists_witness_not_mem` / `_not_mem'`：若 $V\cap K=0$、
$Z\le K$ 非零、$(\lambda_0I-A)|_V$ 满射，则 $\exists x\in V$ 使像在 $Z$ 内而 $x\notin Z$——即第 2 步的机制；
`LemmaB.finrank_range_prodMap`：直和映射的秩可加——即第 3 步的抽象核。**差异**：两个 Lean 文件都只证抽象核，
分块直和与矩阵 `fromBlocks`（Mathlib 无 `Matrix.rank_fromBlocks`）的实例化是纸面）
$+$ **[精确验证]**：单副本（$\lambda_0=-2$、$q_{\min}=4$、阶差 2）；
两副本（$q_0=4$、$q=4..7$ 的 1820 个候选无可行点、$q=8$ 块对角见证满足 $(5a)(5b)$）；
三副本（$\exists\lambda=-2:(\lambda I-A)V=K$；$q=12$ 的块对角见证：$\operatorname{rank}[C;\mathcal L]=18$、
$(5a)$ 真、B.12 可观性真）。
*意义*：**阶差可以任意大**（$k$ 个 gap-2 副本给阶差 $2k$）——这是"阶差不是一步病态"的严格版本，
也说明 $q_{\min}$ 与代数最小阶之间的差可随实例规模线性增长。

**B.14（一个可判的多项式时间可解类：投影铅笔满列秩）** 设 $B_V$ 为 $V=\ker[C;CA]$ 的基，$P_K$ 为满行秩、
$\ker P_K=K$ 的矩阵（$K=\ker[C;L_0]$）。若
$$\operatorname{rank}\bigl(P_K(\lambda I-A)B_V\bigr)=\dim V\qquad\forall\lambda\in\mathbb C, \tag{T*}$$
则该实例**在每一阶都谱可行**：任何 $\mathcal Z\subseteq K$、任何 $x\in V$，若 $(\lambda I-A)x\in\mathcal Z\subseteq K$
则 $P_K(\lambda I-A)x=0$，由 (T*) 得 $x=0$，与 B.13c 要求的 $x\in V\setminus\mathcal Z$ 矛盾。$\square$

*判据实现*：$P_K(\lambda I-A)B_V$ 是 $\lambda$ 的一次多项式矩阵；对每个 $\lambda$ 满列秩 $\iff$ 其
$\dim V$ 阶极大子式的 gcd 为**非零常数**（且至少一个子式非零）。

*等级*：**[已证-纸面]** $+$ **[精确验证]**（`tools/verification/t_star_coverage.py`：595 个随机可观测实例中
**56** 个满足 (T*)（约 $9.4\%$），且这 56 个在 $q_0$ 阶**全部**找到显式可行见证；其余 539 个不满足）。
*注（专家 2026-11-04 §1.4 的提醒）*：(T*) 只用于**充分性**。其**否定**并**不**蕴含失败：
失败要求同时有 $P_{\mathcal Z}(\lambda I-A)B_Vu=0$ 且 $P_{\mathcal Z}B_Vu\ne0$；
仅"压缩不满列秩"时，$u$ 可能落在 $\ker(P_{\mathcal Z}B_V)$ 里，那**不是**谱障碍。
*注*：(T*) 与候选 $\mathcal L$ 无关，故它给出的是**实例级**可解性证书；它**强于**单-$\lambda$ 证书所需
（(T*) 成立时必有 $(\lambda I-A)V\cap K=0$，故单-$\lambda$ 证书**不可能**成立——两者互补）。
这是专家 2026-11-04 §Q5 建议的"可验证可解类"的第一个实例。

**B.13f（标量情形的不可行判据 = **一个二次方程**；gadget 构件）** 设 $\dim V=\dim K=1$，$V=\langle v\rangle$、$K=\langle k\rangle$
（$v,k\in\mathbb C^3$ 的情形下用叉积；一般 $n$ 用下面的外积形式）。则"该阶不可行"（$\mathcal Z=K$ 被强制，$d=1$）
$$\iff\ \exists\lambda:\ (\lambda I-A)v\parallel k
\iff\ \bigl((Av)\times k\bigr)\times\bigl(v\times k\bigr)=0\ \text{且}\ v\times k\ne0 .$$
最后一条是**数据里的一个二次方程**（$Av$ 与 $k$、$v$ 与 $k$ 的双线性式再相乘一次；无非是消去 $\lambda$ 的结式）。
*证明*：$\lambda v-Av=\mu k$ 对某个 $\lambda,\mu$ 有解 $\iff$ 向量 $Av$ 与 $k$、$v$ 与 $k$ 的张成条件相容，即
$\exists\lambda:\ \lambda(v\times k)=Av\times k$；对 $\lambda$ 可解 $\iff (Av\times k)\parallel(v\times k)$；
而 $v\times k=0$ 时（$V=K$）该式恒成立但**无信息**（正是 B.13e 的例外情形，此时反例表明该阶可以可行）。$\square$

*等级*：**[已证-纸面]** $+$ **[精确验证 2676/2676]**（`tools/verification/scalar_gadget.py`：$n=3,p=r=1,q=1$、
$\dim V=\dim K=1$ 的 2707 个可容许实例中 2676 个非退化样本上"二次条件 $\iff$ 该阶不可行"完全一致；
另 31 个退化样本 $V=K$ 全部**可行**，与 B.13e 的例外一致）。

**重要限制（2026-11-04 自查）**：在 $\dim V=\dim K=1$ 的**唯一**情形（$n=p+r+1$、且 $\dim V=1$ 迫使 $r_1=n-1$），
$v\in\ker C$、$Av\in\ker C$（因 $CAv=0$）、$k\in\ker C$，而 $\dim\ker C=n-p=r+1$；当 $p=r=1$ 时
$\dim\ker C=2$，三个向量落在 2 维空间里 ⟹ 行列式**恒为零**，条件 $\det[Av,v,k]=0$ **自动成立**
（数值核验：$C=(1,x,0)$、$L_0=(0,0,1)$ 的 372 个实例条件全部恒零）。**注意（2026-11-05 按专家 §B.13f 更正）**：这里"恒为零"的是三向量行列式 $\det[Av,v,k]$（三向量在 2 维空间里），**不是**商铅笔的行列式——后者是非零仿射多项式（有有限根，因此失败），两者不可混同；此前把后者说成"恒为零"是我们的措辞错误，已撤回。此时真正的判据退化为 $v\not\parallel k$
（即 $V\ne K$）。故 B.13f 的"二次方程"在该情形**没有内容**；有内容的 gadget 必须从
$\dim V=\dim K\ge2$（如 $n=4,p=r=1,r_1=2$）开始。

**B.13e（单-$\lambda$ 覆盖证书：一个可判的整族不可行充分条件）** 设 $\dim V=\dim K=:d_0$，且
$$\exists\lambda_0:\quad (\lambda_0I-A)V=K .$$
则对每个 $d$ 维子空间 $\mathcal Z\subseteq K$（$1\le d\le d_0$）只要 $(\lambda_0I-A)^{-1}\mathcal Z\not\subseteq\mathcal Z$，
$(5b)$ 就在 $\lambda_0$ 处失败；因此若没有 $d$ 维子空间被 $(\lambda_0I-A)^{-1}$ 保持，则该阶**整族不可行**。

*证明*：$(\lambda_0I-A)|_V:V\to K$ 是线性同构（两空间同维、像为 $K$）。取 $z\in\mathcal Z\setminus0$，
令 $x=(\lambda_0I-A)^{-1}z\ne0$；则 $(\lambda_0I-A)x=z\in\mathcal Z$。若 $x\notin\mathcal Z$，由 B.13c 即在 $\lambda_0$ 处掉秩。
若对**所有** $z\in\mathcal Z$ 都有 $x\in\mathcal Z$，则 $(\lambda_0I-A)^{-1}\mathcal Z\subseteq\mathcal Z$，与假设矛盾。$\square$

*推论*：例外集是被 $(\lambda_0I-A)^{-1}$ 保持的 $d$ 维子空间——由广义特征向量张成，**有限**个；
故该证书给出"除有限个 $\mathcal Z$ 外全部失败"，剩下的有限个需逐个核验。

**参考形式（专家 2026-11-04 §1.2；比"13 个二次式"更安全）**：令 $u=\operatorname{vec}(M_1)$、$v=\operatorname{vec}(M_2)$，则
$$\exists\lambda:\ \lambda M_1=M_2\iff\operatorname{rank}[u\ v]\le1\ (u\ne0),\qquad u=0\Rightarrow v=0 .$$
这是"两列向量的比例检验"，**多项式时间可判**（一个标量的线性方程组），因此**不是**硬度的来源；
其多项式方程虽为二次，但未知量只有一维。已核验它与逐列 $2\times2$ 子式 + 列间 $\lambda$ 一致的写法**等价**
（含零列与退化情形，**3000/3000**，`tools/verification/t_star_coverage.py`）。

**充分而非必要（2026-11-04 实测）**：在底座 $n=6,p=r=2,q=3$（$\dim V=\dim K=2$、$V\cap K=0$）的 2983 个实例上，
该证书**充分**推出整族不可行（2981/2981 无误报）；但有 **2** 例整族不可行而证书不成立——
因为整族可以在**不同的** $\lambda$ 处逐 $\mathcal Z$ 失败。故本证书是"显式描述的代数充分轨迹"，
不能当充要条件用，也不能用来刻画整个不可行轨迹。

**例外的更精确来源（2026-11-04 补）**：证明中的例外是"$x\in\mathcal Z$ 对所有 $z$ 成立"。因 $x\in V$、
$\mathcal Z\subseteq K$，只需 $V\cap K=0$ 即**无例外**。而
$$\dim(V\cap K)=\dim\ker[C;CA;L_0]\ \ge\ n-(2p+r),$$
故 $V\cap K=0$ 要求 $2p+r\ge n$；本项目的两个整族反例都恰好落在边界 $2p+r=n$（$n=6,p=r=2$）。
另外 $\dim V=n-r_1\ge n-2p$，故 $\dim V=\dim K=2$ 且 $V\cap K=0$ 的最小可行配置正是 $n=6,p=r=2$——
这解释了为什么两个反例都在这一组参数上。
*等级*：**[已证-纸面]**（三行）+ **[精确验证]**：在新实例的单参数族 $A_{00}=t$ 上，
"$\exists\lambda:(\lambda I-A)V=K$" 当且仅当 $t=2$（10 个整点精确核验）；而 $t=2$ 正是整族不可行的唯一参数值。
即该证书**恰好**刻画了该族里的不可行点。

**B.13d（$\varepsilon=0$ 的三情形刻画；专家 2026-11-04 §B/§Q6 给出，本项目核验）** 设
$U_0=L_0|_V$、$U_1=L_0A|_V:V\to\mathbb C^r$，比例性轨迹 $P=\{x\in V:U_0x\wedge U_1x=0\}$，
$\varepsilon=\dim V-\dim P$。因 $V$ 不可约、$P$ 代数，$\varepsilon=0\iff P=V$。且

1. $\operatorname{rank}U_0=0$：条件自动成立；
2. $\operatorname{rank}U_0=1$：$\varepsilon=0\iff\operatorname{im}U_1\subseteq\operatorname{im}U_0$；
3. $\operatorname{rank}U_0\ge2$：$\varepsilon=0\iff U_1=\alpha U_0$ 对某个 $\alpha\in\mathbb C$。

*证明*（专家给出）：
(2) 若 $U_0x\ne0$ 则依赖性迫 $U_1x\in\operatorname{im}U_0$；对 $k\in\ker U_0$ 与使 $U_0x_0\ne0$ 的 $x_0$，
$U_1x_0$ 与 $U_1(x_0+k)$ 都在 $\operatorname{im}U_0$ 中，故 $U_1k\in\operatorname{im}U_0$。反向显然。
(3) 对每个 $U_0x\ne0$ 写 $U_1x=\alpha_xU_0x$；若 $U_0x,U_0y$ 线性无关，对 $x+y$ 用依赖性得 $\alpha_x=\alpha_y$；
再对 $k\in\ker U_0$ 用两个像独立的向量夹逼得 $U_1k=0$；故 $U_1=\alpha U_0$。反向显然。$\square$

*意义*：$\varepsilon=0$（整族覆盖判据的唯一非维数假设）变成**纯秩判据**——不需要 Gröbner 基：
只需算 $\operatorname{rank}(L_0|_V)$ 再查"像包含"或"标量倍数"。对本项目的反例：$\operatorname{rank}U_0=1$，
故其 $\varepsilon=0$ 恰是 $\operatorname{im}(L_0A|_V)\subseteq\operatorname{im}(L_0|_V)$。
*等级*：**[已证-纸面]** $+$ **[精确验证 5983/5983]**（`tools/verification/epsilon_zero_characterization.py`；
随机实例上"$q\equiv0$ on $V$"与三情形判据完全一致，覆盖 $\operatorname{rank}U_0=0/1/\ge2$ 三种）。
*注*：**不能**由此推出"Type III $\Rightarrow\varepsilon=0$"——本项目的 $n=7,p=2,r=2$ 与 $n=8,p=3,r=2$
实例上比例性在 $V$ 上**不**恒成立（$\varepsilon\ge1$），却有逐个候选的 Type III。该推测已撤回。

**B.13c（$(5b)$ 失败的精确几何刻画；把"坏点直线"的说法换成显式条件）** 设 $(5a)$ 成立。则
$$(5b)\ \text{在}\ \mathcal Z\ \text{处失败}\iff\exists x\in V\setminus\mathcal Z\ \text{与}\ \lambda:\ (\lambda I-A)x\in\mathcal Z .$$
*证明*：取 $\mathcal LA=\Lambda\mathcal L+G_0C+G_1CA$（$(5a)$ 保证存在）。对 $x\in V$ 有 $Cx=CAx=0$。于是
* $x\in V\setminus\mathcal Z\iff\mathcal Lx\ne0$（$\mathcal Lx=0$ 且 $Cx=0$ $\iff x\in\ker[C;\mathcal L]=\mathcal Z$）；
* $C(\lambda x-Ax)=\lambda Cx-CAx=0$，故 $(\lambda I-A)x\in\mathcal Z\iff\mathcal L(\lambda x-Ax)=0$；
* 而 $\mathcal L(\lambda x-Ax)=\lambda\mathcal Lx-\mathcal LAx=(\lambda I-\Lambda)\mathcal Lx$（因 $Cx=CAx=0$）。

右侧于是等价于"$\exists\lambda:\ker(\lambda I-\Lambda)$ 含 $\operatorname{im}\mathcal L$ 中的非零元"，即 B.12 的掉秩条件；
由 B.12 该条件等价于 $(5b)$ 失败。$\square$
*等级*：**[已证-纸面]** $+$ **[Lean-conditional]**（`Criterion.b13c_factor`：$F\circ(cI-A)=(cI-\Lambda)\circ F$，即上式"$\mathcal L(\lambda x-Ax)=(\lambda I-\Lambda)\mathcal Lx$"的抽象版）$+$ **[精确验证]**（6 个显式证书）。

*注*：（0）**专家 2026-11-04 独立导出了同一条件**，并建议把它作为整个谱侧论证的**基础定理**
（原话：$(5a)\Rightarrow\bigl[(5b)\text{ 失败}\iff\exists x\in V,\lambda:\ x\notin\mathcal Z,\ (\lambda I-A)x\in\mathcal Z\bigr]$，
"exact, applies beyond the special examples, and directly links the original matrix-pencil condition to the
geometry of admissible nullspaces"）。他还特别提醒：**不能**把"压缩满列秩"的**否定**当成失败——
失败还要求 $P_{\mathcal Z}B_Vu\ne0$（见 B.14 的注）。
（i）**这个等价与文献 Thm 4（零空间铅笔判据）等价**——本条只是把它重述成"跨 $\mathcal Z$ 的一对 $(x,(\lambda I-A)x)$"，
不声称新；新增的是**把 $x\notin\mathcal Z$ 这一必要条件的显式化**（旧"坏点直线"语言遗漏了它），
以及它与 B.12 的桥。
（ii）**"$L_0x\ne0$ 且 $Ax=\lambda x$"的情形自动被覆盖**：此时对**每个** $\mathcal Z$（$\mathcal Z\subseteq\ker L_0$）
都有 $x\notin\mathcal Z$、$(\lambda I-A)x=0\in\mathcal Z$ ⟹ $(5b)$ 处处失败 ⟹ $q_{\min}=\infty$。
在"$(C,A)$ 可观测"的标准假设下该情形为**空**（$V=\ker[C;CA]$ 不含 $A$ 的特征向量）。
**商空间对偶形式（专家 2026-11-04 §9 的建议）**：令
$$J_{\mathcal Z}:V\to X/\mathcal Z,\ x\mapsto x+\mathcal Z,\qquad
T_{\mathcal Z}:V\to X/\mathcal Z,\ x\mapsto Ax+\mathcal Z .$$
则 $(5b)$ 在 $\mathcal Z$ 处失败 $\iff$ 对 $(T_{\mathcal Z},J_{\mathcal Z})$ 存在**广义特征向量**：
$\exists x\in V$，$J_{\mathcal Z}x\ne0$，$T_{\mathcal Z}x=\lambda J_{\mathcal Z}x$。
这把问题从"比例性轨迹上的有理映射"变成"**一对线性映射**的广义特征值问题"，
且 $x\notin\mathcal Z$ 自动由 $J_{\mathcal Z}x\ne0$ 表达——是 C2 路线（逐 $\mathcal Z$ 构造）的合适语言。

*等级*：**[已证-纸面]**（三行推导）$+$ **[精确验证]**：C4 的 $q_0=3$ 阶上对 6 个图卡/参数显式构造 $(x,\lambda_0)$
并核验 $\operatorname{rank}Q(\lambda_0)=5<h=6$（`tools/verification/drop_certificate.py`；$\lambda_0$ 可为 $1-2\sqrt3$、
$3-2i$ 等无理/复数——再次说明不能只在有理 $\lambda$ 上检验）。

**B.13（incidence variety 的维数与"整族不可行"的覆盖判据；专家 2026-11-04 §5 的建议）**
记 $V=\ker[C;CA]$、$K=\ker[C;L_0]$，并设 $h=n$（此时 $(5a)$ 对**每个** $\mathcal Z\subseteq K$ 自动成立，见 3.4）。
考虑 incidence variety
$$\mathfrak I=\{([x],\lambda,[z]):\ x\in V\setminus0,\ L_0x\ne0,\ z=(\lambda I-A)x\ne0,\ z\in K\}\subseteq\mathbb P(V)\times\mathbb P^1\times\mathbb P(K),$$
及其到 $\mathbb P(K)$ 的投影像 $S$（"坏点直线"全体）。

*命题*：
1. **$\lambda$ 与 $z$ 被 $x$ 决定**：$x\in V$ 时 $C(\lambda x-Ax)=0$ 自动成立，而
   $L_0(\lambda x-Ax)=\lambda L_0x-L_0Ax$，故 $z\in K\iff\lambda L_0x=L_0Ax$。
   * $r=1$：$\lambda=L_0Ax/L_0x$ 唯一确定；* $r\ge2$：仅当 $L_0Ax\in\operatorname{span}\{L_0x\}$（比例性）时有解，
   且解唯一。故 $\mathfrak I$ 是 $\mathbb P(V)$ 上某个**开子集与比例性轨迹之交**上的图，特别地
   $$\dim\mathfrak I\le\dim\mathbb P(V)=n-r_1-1,\qquad \dim S\le\min(n-r_1-1,\ n-p-r-1).$$
2. **覆盖判据**：设 $d=n-p-q$。若 $\dim S\ge q-r$，则 $S$ 与 $\mathbb P(K)$ 的**每个** $\mathbb P^{d-1}$ 相交
   （射影维数定理：$\mathbb P^{d-1}$ 与 $s$ 维子簇在 $\mathbb P^{N}$ 中必交当 $s+(d-1)\ge N$，
   $N=\dim\mathbb P(K)=n-p-r-1$，代入得 $s\ge q-r$）。于是**每个** $\mathcal Z\in\mathrm{Gr}(d,K)$ 都含一条坏点直线，
   $\mathcal Z$ 上必有掉秩 $\lambda$ ⟹ 该阶**整族不可行**。（这正是"遮蔽/incidence"判据，见 §4.6。）
3. **对"$r_1=p+r$"的更正**：$\Phi$ 的**支配性**只要求 $n-r_1-1\ge n-p-r-1\iff r_1\le p+r$，
   **等号不是必要的**；且 Type III 的**逐候选**出现并不要求等号——实测 $n=8,p=3,r=2,q_0=3$ 的实例
   （$r_1=6>p+r=5$，$\dim\mathbb P(V)=1<\dim\mathbb P(K)=2$）**也有** Type III 候选（30 个候选里 1 个）。
   真正需要的是上面的**余维条件** $\dim S\ge q-r$；$r_1=p+r$ 只是使 $\mathbb P(V)$ 与 $\mathbb P(K)$ 等维的特例
   （C4 与另一 $n=7,p=2,r=2$ 实例均属此列）。

*等级*：**第 1 条 [已证-纸面]；第 2 条（覆盖判据）降级为 [条件性]** —— 专家 2026-11-04 §2 指出两个未解决的点：

1. **像未必射影闭**：$\mathfrak I$ 的定义排除了 $L_0x=0$ 与 $(\lambda I-A)x=0$，故其像 $S$ 只是**可构造集**；
   射影维数定理只对**闭**子簇成立。取闭包 $\overline S$ 不修复论证：某个 $\mathbb P^{d-1}$ 可能只与
   $\overline S\setminus S$ 相交，而边界点不给出真正的有限 $\lambda$ 障碍。修法：或证像闭，或证边界点也对应真实障碍。
2. **被排除的两个轨迹不能直接丢掉**：$u\ne0$ 而 $z=0$（此时 $x$ 不在 $K$ 里、对任何 $\mathcal Z$ 都是障碍，
   但没有射影直线 $[z]$）；以及 $u=0$（此时 $\lambda$ 不再被确定，若还有 $v=0$ 则对一切 $\lambda$ 成立，
   是一族 $z$）。二者必须或加假设排除、或作为额外的 incidence 分量计入维数。

**因此**：$P=\{x\in V:v\wedge u=0\}$、$\varepsilon=\dim V-\dim P$、$\dim S\le n-r_1-1-\varepsilon$ 作为
**代数观察**保留；覆盖判据与"整族不可行"的推论标为**条件性**，在主结果中不出现（专家 §Q6 同意见）。
$+$ **[精确验证]**（C4 上 $\dim S=1=q-r$；$n=8,p=3,r=2,q_0=3$ 实例上 $r_1=6$、$\dim\mathbb P(V)=1$、
30 个候选中 1 个 Type III）——这些是**实例核对**，不修复上述两个一般性问题。

**B.13b（比例性轨迹的维数与整族不可行的**精确余维条件**；关于 $\varepsilon$ 的结构按专家 2026-11-04 §Q3 重述）**
记 $U_0=L_0|_V$、$U_1=L_0A|_V$，$\Phi(x)=\begin{pmatrix}U_0x\\U_1x\end{pmatrix}$（$2\times r$ 的线性形式矩阵），则
$$P=\{x\in V:\operatorname{rank}\Phi(x)\le1\},$$
即 $P$ 是**行列式簇 $\{\operatorname{rank}\le1\}\subseteq\mathbb C^{2r}$ 在 $x\mapsto(U_0x,U_1x)$ 下的原像**——
一个**线性截面**。故 $\varepsilon$ 是"比例性行列式轨迹"的余维，可用 Gröbner 基 / Hilbert 多项式**实际计算**
（在 $V$ 的坐标环里计算 $2\times2$ 子式的理想之维数），但**不能**只从 $V$ 上某个算子的 Kronecker 数据读出：
$V=\ker[C;CA]$ 未必 $A$-不变，且该不变量依赖 $U_0,U_1$ 的**联合位置**（专家 §Q3）。
命名建议：称 $\varepsilon$ 为"比例性行列式轨迹的余维"，不用未证实的标准名。

记 $u=L_0x$、$v=L_0Ax$，比例性条件是
$v\wedge u=0$，即**二次形式族**
$$q_{ij}(x):=v_iu_j-v_ju_i=0\quad(i<j)$$
的公共零点集 $P\subseteq V$（仿射锥）。令 $\varepsilon:=\dim V-\dim P\ge0$（比例性条件削减的维数；$r=1$ 时无此条件，$\varepsilon=0$）。
则

$$\dim S\le\dim\mathbb P(P)=\dim P-1=n-r_1-1-\varepsilon,$$
故 B.13 的覆盖判据（$\dim S\ge q-r$，且 $h=n$）成立的必要条件是
$$\boxed{\ q-r+\varepsilon\ \le\ n-r_1-1\ }$$

*证明*：$P$ 上的 $x$（且 $L_0x\ne0$）给出唯一的 $\lambda$ 与 $z(x)\in K$，故 $\mathfrak I$ 的像 $S$ 是 $\mathbb P(P)$
的子簇，$\dim S\le\dim\mathbb P(P)=\dim P-1$。代入覆盖判据 $\dim S\ge q-r$。$\square$

**实测（四个实例，全部用精确有理算术核验比例性）**

| 实例 | $\dim V$ | $r_1$ | $q_0$ | 比例性在 $V$ 上恒成立？ | $n-r_1-1$ | $q_0-r$ | 结论 |
|---|---|---|---|---|---|---|---|
| C4（$n=6,p=r=2$）| 2 | 4 | 3 | **是**（$\varepsilon=0$）| 1 | 1 | 等式成立 ⟹ 覆盖可能，**实际发生**（整族不可行）|
| $n=7,p=2,r=2$ | 3 | 4 | 4 | **否** | 2 | 2 | $\varepsilon\ge1$ ⟹ 条件失败 ⟹ 覆盖不可能（只有个别候选失败）|
| $n=8,p=3,r=2$ | 2 | 6 | 3 | **否** | 1 | 1 | 同上 ⟹ 30 个候选里仅 1 个失败 |
| $n=5,p=2,r=1$ | 1 | 4 | 2 | 是（$\varepsilon=0$）| 0 | 1 | 维数不足 ⟹ 覆盖不可能 |

**这与"$r_1=p+r$"无关**：正确的不变量是 $q-r+\varepsilon\le n-r_1-1$，其中 $\varepsilon$ 是 **$A$ 在 $V$ 上的作用**
（比例性二次形式）决定的——正印证专家 §Q6 的话："谱侧取决于 $A$ 在相关子空间上的作用，而不只是维数与交"。

*等级*：**[已证-纸面]** $+$ **[精确验证]**（四实例的比例性与维数见上表；C4 上已有 $\dim S=q-r=1$ 的独立核验）。
*位置*：本文件 B.13；[docs/08_results.md](08_results.md) §4.11；`attempts/60`。

*位置*：本文件 3.4（$h=n\Rightarrow(5a)$ 自动）、§4.6（遮蔽判据）；[docs/08_results.md](08_results.md) §4.11。

**G.2（用可观性归约的**紧凑秩分层编码**；专家 2026-11-04 §4/§7 的 work package 2）** 固定阶 $q$。下列系统
（对 $s\in\{0,\dots,q\}$ 作**有限析取**）与"存在 $(5a)\wedge(5b)$ 的 $\mathcal L$"等价：

| 变量 | 尺寸 | 约束 |
|---|---|---|
| $\mathcal L$（或 $W$：$\mathcal Z=KW$）| $q\times n$（$W$：$k\times d$）| $\operatorname{row}L_0\subseteq\operatorname{row}\mathcal L$；$Y_W W=I_d$；$\operatorname{rank}[C;\mathcal L]=p+q$（用 $\mathcal L$ 的行加 $C$ 的左逆证书）|
| $T$ | $q\times(q+2p)$ | $(5a)$：$\mathcal LA=T[\mathcal L;CA;C]$ |
| $\Lambda,G_0,G_1$ | $q\times q,\ q\times p,\ q\times p$ | $\mathcal LA=\Lambda\mathcal L+G_0C+G_1CA$ |
| $A,B$ | $q\times s,\ s\times d_V$ | $M:=\mathcal LV_0=AB$（$V_0$ 为 $V=\ker[C;CA]$ 的固定基）|
| $Y_A,Y_B$ | $s\times q,\ d_V\times s$ | $Y_AA=I_s$、$BY_B=I_s$（$\operatorname{rank}M=s$ 的证书）|
| $E$ | $(q-s)\times q$ | $EM=0$ |
| $Y_E$ | $q\times(q-s)$ | $EY_E=I_{q-s}$（$\operatorname{rank}E=q-s$ 的证书）|
| $E_0,\dots,E_{q-1}$ | $q\times(q-s)$ 各 | $E_0=E$、$E_{j+1}=E_j\Lambda$（**递推**，见下）|
| $Y_O$ | $q\times q(q-s)$ | $Y_O\widetilde{\mathcal O}=I_q$，$\widetilde{\mathcal O}=[E_0;E_1;\dots;E_{q-1}]$ |

**规模**：变量 $O(q^3+qn)$、约束 $O(q^3+qn)$、次数 $\le2$（全部线性/双线性）；析取 $q+1$ 项。
**必须用递推（专家 2026-11-04 §4.1 的更正）**：若直接展开 $\mathcal O=[E;E\Lambda;\dots;E\Lambda^{q-1}]$，
则 $E\Lambda^k$ 的条目次数是 $k+1$，**破坏"次数 $\le2$"**。改为引入辅助变量 $E_j$ 与双线性约束
$E_0=E$、$E_{j+1}=E_j\Lambda$，观测性矩阵用 $\widetilde{\mathcal O}$ 代替，则每条约束都是双线性的，
变量增加 $O(q^3)$ 而阶数不变。脚本已按递推实现并核验 $E_{j+1}=E_j\Lambda$ 与 $Y_O\widetilde{\mathcal O}=I_q$。

*必要性*：给定满足 $(5a)\wedge(5b)$ 的 $\mathcal L$——$T$ 由 $(5a)$ 存在；$\Lambda,G_0,G_1$ 由 $(5a)$ 的
行包含存在；$s=\operatorname{rank}M$、$A$ 取 $M$ 的 $s$ 个主元列、$B$ 取行最简形的 $s$ 行，则 $AB=M$；
$E$ 取 $\operatorname{im}M$ 的零化子则 $EM=0$、$\operatorname{rank}E=q-s$；$Y_O$ 存在由 B.12
（$(5b)\iff\operatorname{rank}\mathcal O=q$）。
*充分性*：由 $T$ 得 $(5a)$；由 $Y_W$ 得 $\dim\mathcal Z=d$；由 $EM=0$、$\operatorname{rank}E=q-s$、
$\operatorname{rank}M=s$ 得 $\ker E=\operatorname{im}M=\mathcal L(V)$；由 $Y_O\mathcal O=I_q$ 得
$\operatorname{rank}\mathcal O=q$ ⟹ $(E,\Lambda)$ 可观测 ⟹ 由 B.12 得 $(5b)$。$\square$

*等级*：**[已证-纸面]**（必要性 + 充分性如上一段）$+$ **[精确验证]**：`tools/verification/compact_obs_encoding.py`
在**两个已知可行见证**（C4 的 $q=4$ 见证、$n=5,p=2,r=1$ seed 3023 的 $q=2$ 见证）上**显式构造全部辅助变量**
并逐条核验 16 条约束（含 $Y_O\mathcal O=I_q$ 的数值验证），全部通过。
*注*：这是**编码**，不是算法；它把 $\exists\mathbb R$ 成员性做成"变量/约束多项式、次数 $\le2$"的形式，
* **规模记账（专家 2026-11-04 §4.2 的复杂度模型要求；脚本 `encoding_size_accounting.py`）**：
  模型为——输入有理、$\le B$ 比特；实数变量（复变量拆实/虚部，变量与约束各 $\times2$）；**位复杂度**；
  秩层析取**计入**规模（$\le(q+1)\times$单分支）。单分支在 $n=8,p=r=2,q=4,s=2$ 时为
  **变量 200 / 约束 208 / 次数 $\le2$**（含 $q+1=5$ 项析取：$\le1000$ / $\le1040$）；
  $n=12$ 时单分支约 570 / 515 ⟹ 均为 $O(q^3+qn)$，最大项来自 $E_j$ 递推与 $Y_O$（$q^2\cdot(q-s)$）。
  位长 $O(n^2(B+\log n))$（Hadamard + Cramer）。
与 G.1 的 Bézout 左逆编码相比更短（不需要 $t^2q$ 个左逆系数与 Noferini–Van Dooren 次数界）。
*位置*：本文件 B.12、G.1；专家 2026-11-04 §4/§7。
*位置*：本文件 B.10；[docs/08_results.md](08_results.md) §4.11.1。

**B.11（$h$ 的几何公式）** 设 $\mathcal L$ 行满秩、$\operatorname{row}L_0\subseteq\operatorname{row}\mathcal L$，
$\mathcal Z=\ker[C;\mathcal L]$、$W=\operatorname{row}[C;CA]$。则
$$h=\operatorname{rank}[\mathcal L;CA;C]=\dim(\mathcal Z^{\perp}+W),$$
且 $h=q+r_1-\delta$，$\delta=\dim(\mathcal Z^{\perp}\cap W)-p\ge0$。
*证明*：$\operatorname{row}\mathcal L+W=\mathcal Z^{\perp}+W$（$\operatorname{row}[C;\mathcal L]=\mathcal Z^{\perp}$ 且 $\operatorname{row}C\subseteq W$）。$\square$

*推论*：$(5b)\Rightarrow\delta\ge1\iff\mathcal Z^{\perp}\cap W\supsetneq\operatorname{row}C\iff\exists w\in W\setminus\operatorname{row}C$ 使 $\mathcal Z\subseteq\ker(w^{\mathsf T})$；
若 $q+r_1>n$ 则整数障碍自动不触发。
*等级*：**[已证-纸面]** + **[Lean]**（`TypeIGeom.B11_dim`：$\dim((C\sqcup R)\sqcup W)+(\dim((C\sqcup R)\sqcap W)-\dim C)=\dim R+\dim W$；**差异**：$\delta$ 写成维数差，非负性由 $C\le(C\sqcup R)\sqcap W$ 保证）$+$ **[精确验证 240/240]**。
*位置*：[proof/h_formula](../proof/h_formula/README.md)。

## C. 特殊族的精确值

**C.1（$S=\mathcal J$ 闭包族）** 若 $\operatorname{row}(L_0)=\mathcal J$ 且 $\langle\mathcal J\rangle_A=\mathbb C^n$，则唯一可行解是 $\mathbb C^n$，$q_{\min}=n$。
*证明*：$(5a)$ 强制 $\mathcal V$ 是 $A$-不变且 $\supseteq\mathcal J$，故 $\supseteq\langle\mathcal J\rangle_A=\mathbb C^n$。**等级**：[已证] $+$ **[Lean]**（`C1Closure.c1_of_closure_top`：$A$-不变闭包 $=\top$ ⟹ $V=\top$；`c1_finrank` 给 $q_{\min}=n$；闭包用"所有含 $J$ 的 $A$-不变子空间的交"定义）。
**用途**：严格推翻 $\dim V+1$（R1）与 $\max(r,\rho^*+1)$（R3）；**不**推翻 $F_3$（R4）。**完整证明** + 用途表：[proof/s_j_family/theorem.md](../proof/s_j_family/theorem.md)；复核 `tools/certificates/c190_invariant_family.py`（$8/8$）。

---

## D. $P$ 的递归定理

**D.1（下界）** $P(A,B,S)\ge\dim S+\dim\frac{AS+S+B}{S+B}$。
*证明*：$AW\subseteq W+B\Rightarrow AS+M\subseteq W+M$，故 $\dim\frac{AS+M}{M}\le\dim\frac{W+M}{M}\le\dim\frac{W}{S}$。**等级**：[已证] $+$ **[Lean]**（`D1Core.d1_P_lower_bound` = 本条陈述（$P$ 的定义 `D1Core.P` 在 `D1Core.lean`）；逐 $W$ 版 `d1_lower_bound`。假设"可行集非空"，空集时 $P=0$ 无意义）。

**D.2（一步递归）** 记 $\mathcal P(Y,C,\Phi,T)=\min\{\dim U:\ T\subseteq U,\ \Phi(U)\subseteq(U+C)/C\}$，$M=T+C$、$\pi:Y\to Y/M$、$C'=\pi\Phi(M)$、$T'=\pi\Phi(T)$、$\Phi'=\Phi\bmod M$。则
$$\mathcal P(Y,C,\Phi,T)=\dim T+\mathcal P(Y/M,C',\Phi').$$
*证明*：$({\ge})$ 用 $T\subseteq U\cap M$ 与 $\dim U=\dim(U\cap M)+\dim\pi(U)$；$({\le})$ 用截面 $s$ 与 $M\to C'$ 的满射性构造修正映射 $\sigma$。**等级**：[已证] $+$ **部分 [Lean]**（D.4 覆盖 $({\ge})$ 半、可行性下降、$\Phi'$ 良定义、截面与构造步；$({\le})$ 的实构造仍纸面）。
位置：[proof/p_is_polynomial/theorem.md](../proof/p_is_polynomial/theorem.md)。

**D.3（算法）** 由 D.2 迭代 $O(n)$ 步、每步 $O(n^3)$ ⟹ $P\in\mathbf P$（$O(n^4)$）。**等级**：[已证]。

**D.4（Lean）** D.2 的 $({\ge})$ 半、可行性下降、$\Phi'$ 良定义、截面与构造步、通用提升引理均已机器检查。
**等级**：[Lean] `PRecursion` / `PRecursionLift` / `PRecursionSigma`（见 [tools/lean/](../tools/lean/README.md)）。
**未形式化**：$\sigma$ 存在性的区间包含一步（纸面已证）。

---

## E. 算术侧

**E.1** $\rho_{ci}=P(T,B,U_0)$，其中 $T$ 是 $A$ 在 $\mathbb C^n/\mathcal J$ 上的作用、$B=\pi(\mathcal J A)$、$U_0=\pi(S)$。
*证明*：$(5a)\iff T(U)\subseteq U+B$ 且 $U\supseteq U_0$，而 $\rho=\dim U$；对 $U$ 取最小即得。**等级**：[已证]（**完整证明**：[proof/p_is_polynomial/reduction.md](../proof/p_is_polynomial/reduction.md)，含 $T$ 的良定义）。

**E.2** $\rho_{ci}$ 可在 $O(n^4)$ 内计算。**等级**：由 D.3。

---

## F. 秩屏障：层的 $\rho$ 上界

**F.1（秩屏障）** 设 $\mathcal L$ 是层 $(\rho,c)$ 的任一候选（$\rho=\dim\pi(\mathcal V)$、$c=\dim(\mathcal V\cap\mathcal J)$）。
对 $\lambda_0\in\mathbb C$ 记
$$r(\lambda_0):=\dim\pi\big(\mathbb C^n(\lambda_0I-A)\big)=\operatorname{rank}[\lambda_0I-A;\,C;\,CA]-j .$$
则：**若 $(5b)$ 在 $\lambda_0$ 处成立，必有 $\rho\le r(\lambda_0)$。**
特别地，若 $\rho>\min_{\lambda}r(\lambda)$，该层**不可行**。

*证明*：$\lambda_0\mathcal L-\mathcal LA=\mathcal L(\lambda_0I-A)$，故其行空间含于 $\mathbb C^n(\lambda_0I-A)$，于是
$\operatorname{rank}[\lambda_0\mathcal L-\mathcal LA;CA;C]=\dim(\operatorname{row}(\mathcal L)(\lambda_0I-A)+\mathcal J)\le j+r(\lambda_0)$；
而 $(5b)$ 在该处要求左端 $=\operatorname{rank}[\mathcal L;CA;C]=j+\rho$。$\square$
**等级**：[已证-纸面] $+$ [精确验证 1484+113] $+$ **[Lean]**（`RankBarrier.rank_barrier_full`：$(5b)$ ⟹ $\rho\le\dim\pi_J(\operatorname{range}M)$，
即本条陈述；内核 `RankBarrier.rank_barrier`。差异：$r(\lambda)$ 在 Lean 里写成 $\dim\pi_J(\operatorname{range}(\lambda I-A))$，
未与"$\operatorname{rank}[\lambda I-A;C;CA]-j$"显式等同——见 [STATEMENT_MAP](../tools/lean/STATEMENT_MAP.md)）。
**位置**：[proof/rank_barrier/](../proof/rank_barrier/README.md)；

**F.2（无解判据）** 若 $\min_{\lambda}r(\lambda)<\rho_{ci}$，则原问题**没有解**。
*证明*：任何解满足 $\rho\ge\rho_{ci}$（E.1）与 $\rho\le\min_\lambda r(\lambda)$（F.1），矛盾。$\square$
**等级**：[已证-纸面]（由 E.1 + F.1）。

**注**：$\lambda\notin\operatorname{spec}(A)$ 时 $r(\lambda)=d$，故 $\min_\lambda r$ 只在**特征值**上取到；
实践中常取 $\lambda_0=0$ 做快速筛。用途：①过滤层（$\rho>\min_\lambda r$ 的全部不看）；
②约束 hardness gadget（必须 $r(\lambda)\ge\rho$ 对所有 $\lambda$）；③§82 反例即 $r(0)=1<3=\rho$。

---

## 附：复核

精确算术的实例复核（**验证，不是定理**）在 [proof/README.md](../proof/README.md)。

**A.0（$(5a)$ 的商形式——**再次校正**）** 记 $\mathcal J=\operatorname{row}[C;CA]$、$U=\pi(\mathcal V)$、$B=\pi(\mathcal J A)$。
则
$$(5a)\iff \pi(\mathcal V A)\subseteq\pi(\mathcal V).$$

*证明*：$(5a)\iff\operatorname{row}(\mathcal L A)\subseteq\operatorname{row}\mathcal L+\mathcal J$，两边取 $\pi$。$\square$

**要点（曾两次写错）**：$\pi(xA)$ 在 $X=\mathbb C^n/\mathcal J$ 上**不是良定义的单值映射**，因为 $A(\mathcal J)\not\subseteq\mathcal J$；
这里的偏差恰好是 $B=\pi(\mathcal J A)$。因此正确说法是：

**与此相关的只有单向蕴含**：令 $\overline T:X/B\to X/B$ 由 $A$ 诱导（良定义，因为 $B=\pi(\mathcal J A)$）、
$\overline U=(U+B)/B$，则

$$\overline T(\overline U)\subseteq\overline U\iff\pi(\mathcal V A)\subseteq U+B,$$

而 $(5a)$ 是 $\pi(\mathcal V A)\subseteq U$ —— **更强**。于是只有
$$(5a)\ \Longrightarrow\ \overline T(\overline U)\subseteq\overline U .$$
**反向不成立**：此点由专家 2026-10-30 指出，但**本项目从未复现其反例**；按专家 2026-11-04 §8 的建议，
该否定陈述**先从证明链中撤下**，仅作为"待复核的记录"保留（若复现出来再写回）。
因此本文只使用上面的**单向蕴含**；"枚举 $\overline T$-不变子空间能否替代 $(5a)$"这个问题**保持开放**，
不作断言。$(5a)$ 依赖 $\mathcal V$ 的提升（在层框架里等价于 $\tau\in\mathcal A$，$\mathcal A$ 仿射）✓ ——
这一点不依赖上述否定陈述（它来自 $(5a)\iff\pi(\mathcal V A)\subseteq U$ 与 $U$ 只记录 $\pi(\mathcal V)$ 的维数）。

*等级*：**[已证-纸面]** + **[Lean]**（`A0Row.five_a_row_iff`：$\operatorname{rank}[\mathcal LA;\mathcal L;CA;C]=\operatorname{rank}[\mathcal L;CA;C]\iff\operatorname{row}(\mathcal LA)\le\operatorname{row}[\mathcal L;CA;C]$，即本条的第一步；`A0Row.rank_eq_of_rowSpace_le`：包含 $\Rightarrow$ 秩等式。**差异**：不含再往后的商形式 $\pi(\mathcal V A)\subseteq\pi(\mathcal V)$）。

---

## C. $(3,1)$ 层的四条**格子级**判据（2026-10-29）

> **冻结版定理包**：[proof/layer_31_theorems/](../proof/layer_31_theorems/README.md)（C.1–C.5 连同全部假设与证明 ✓；本节保留为索引）。

> 记号见 [01_notation](01_notation.md)：$\mathcal J$、$X=\mathbb C^n/\mathcal J$、$\pi$、$B=\pi(\mathcal J A)$；
> 层 $(\rho,c)=(3,1)$；一个**格子** = 固定 $(\mathcal U,\mathcal H)$（$\dim\mathcal U=3$、$\mathcal H\subseteq\mathcal J$ 一维、$\beta(\mathcal H)\subseteq\mathcal U$）；
> $E=B\cap\mathcal U$、$\mu=\dim E$；$\tau$ 的自由度使每行可加 $E$ 中元素，故 $C=T+\sum_{k}s_ka_k^{\mathsf T}$（$T$ 以 $\mathbf t_i$ 为行）。
> 格子被**覆盖** ⟺ 所有 $\tau$ 都使 $(5b)$ 失败。

**定理 C.1（$\mu=3$）**：若 $E=\mathcal U$（即 $\mathcal U\subseteq B$）**且 $w\ne0$**，则格子**不被覆盖** ✓。

**定理 C.2（$\mu=1$）**：若 $w\ne0$，则格子不被覆盖 $\iff$ $T$ **没有**与 $a$ 正交的特征向量（$E=\langle a\rangle$）✓。
（**真实实例的状态**（2026-10-30 更正）✗→✓：§52.7 那个 $n=6$ 实例**其实 $w=0$**
——$H=\langle e_5\rangle$、$w=\beta(e_5)=\pi(e_6)=0$ ⟹ 归 **C.5**（恒被覆盖），**不是** C.2 的实例；
修正后的 [verify_mu1_covered_instance.py](../proof/rho1_layer/verify_mu1_covered_instance.py) 三组一致 ✓。
**两个方向现在都有真实实例**（2026-10-30）："被覆盖"见
[verify_mu1_w_ne_0_instance.py](../proof/rho1_layer/verify_mu1_w_ne_0_instance.py)（判据 gcd 次数 $=2$、直接验 25/25）；
"不被覆盖"见 [verify_mu1_w_ne_0_not_covered.py](../proof/rho1_layer/verify_mu1_w_ne_0_not_covered.py)
（判据 gcd 次数 $=0$，且 $\mathcal L=[e_1;e_2;e_3;e_6]$ 满足 $(5a)\wedge(5b)$）。
旧的两个 $\mu=1$ 脚本：一个（`verify_mu1_instance_cell.py`）的 $E$ 取成 $B\setminus U$、且把 $a$ 当 $w$，
已标为不可引用 ✗；C.2 的**纸面证明**不受影响 ✓。）

**定理 C.3（$\mu=2$）**：若 $w\ne0$，则格子不被覆盖 $\iff$ $T$ **没有**落在 $E^{\perp}$ 里的非零特征向量 ✓。

**定理 C.4（$\mu=0$）**：格子**恒被覆盖**（恒不可行）✓。

**定理 C.5（任意 $\mu$，$w=0$）**：若 $w=0$，则格子**恒被覆盖** ✓（与 $\mu$ 无关）。

*证明*：$w=0$ ⟹ 第 4 行恒为零 ⟹ 铅笔秩 = 前三行的秩 ⟹ $(5b)$ ⟺ $\det(\lambda U - C)\ne0$ 对一切 $\lambda$ ✓；
而该行列式是 $\lambda$ 的**三次**多项式（或恒为零）⟹ 由代数基本定理必有根 ⟹ 该处秩降 ⟹ 失败 ✓。$\square$
（2026-10-29 专家指出：C.1–C.3 的陈述漏了 $w\ne0$ ✗；本条补上缺口 ✓。精确验证：$w=0$ 的 120 个格子无一可行 ✓。）

- **证明**：[rho3c1_spectral.md](../proof/rho1_layer/rho3c1_spectral.md)（引理 1、定理 2、定理 5、定理 11）
  与 [RESTRICTED_COMPLETION_MODEL.md](../proof/layer_program/RESTRICTED_COMPLETION_MODEL.md)（定理 2、19）。
- **等级**：**【已证-纸面】**；其中三处已 **Lean** 化：C.4 的因式分解（`Theorem12.lean`）、C.3 的二次式与其非恒零（`QuadraticMu2.lean`）、C.2/C.3 的扰动引理（`Perturbation.lean`）。
- **验证**（[VERIFICATION_STATUS](../proof/rho1_layer/VERIFICATION_STATUS.md)）：
  - 抽象模型：C.1 200/200、C.2 199/199、C.3 295/295、C.4 42/42 ✓；
  - **真实实例**：C.1 200/200、C.2 17/17、C.3 43/43 ✓；
  - **端到端**（判据 ⟹ 构造出真正的 $\mathcal V$，并用堆叠判据验 $(5a)\wedge(5b)$）：
    **C.3（$\mu=2$）12/12，且每条实例都逐项检查 10 个条件** ✓ ——
    $\dim\mathcal U=3$、$W_0\subseteq\mathcal U$、$w\ne0$、$(N)$、$\mu\ge1$、
    **$\operatorname{row}(L_0)\subseteq\mathcal V$**、$\dim\mathcal V=4$、类型 $(3,1)$、$(5a)$、$(5b)$
    （[verify_end2end_fixed.py](../proof/rho1_layer/verify_end2end_fixed.py) ✓）。
    **C.1、C.2 的端到端未做** ✗。

> **更正说明（2026-10-29）**：此前记录的端到端数字（$\mu=1$ 12/12、$\mu=2$ 60/60、$\mu=3$ 12/12）
> **验证不完整** ✗ —— 它们没有检查 $\operatorname{row}(L_0)\subseteq\mathcal V$，而用任意截面构造的
> $\mathcal V$ 一般**不含** $L_0$ ✗（把它并入后 $\dim\mathcal V$ 从 4 变 5、类型从 $(3,1)$ 变 $(3,2)$ ✗）。
> 取截面时令 $s(u_0):=\ell_0$ 即修复 ✓；用修法重跑得 **12/12 且 10 条全 PASS** ✓，全部落在 $\mu=2$ ✓。
> 旧的三个数字**作废** ✗。

> **边界**：以上都是**格子级**（给定 $(\mathcal U,\mathcal H)$）✓。**层级别**（$\exists(\mathcal U,\mathcal H)$）**没有** iff 判据 ✗ ——
> 曾写过的定理 8、13 因"$T$ 随格子变"而被撤回 ✗（见 RESTRICTED_COMPLETION_MODEL §21）；
> "条件不变子空间对交封闭 / 有最小元"也已被专家反例推翻 ✗（同文件 §30）。

## G. 复杂度上界

**B.18e（$d=1$ 的三分解：两半已证，第三半是猜想）** $p=r=1$、$q=n-2$（$d=1$）、$\mathcal Z=\langle z\rangle$，$0\ne z\in K$。

1. **（已证）$z\in V$ ⟹ 不可容许**。此时 $\mathcal Z\subseteq V$，故 $S=V\cap\mathcal Z=\mathcal Z$；
   由 B.16b 的 $(5a)\Rightarrow A(S)\subseteq\mathcal Z$ 得 $Az\in\langle z\rangle$，即 $z$ 是 $A$ 在 $V\subseteq\ker c$
   中的特征向量——与 $(c,A)$ 可观测矛盾。故**不存在**可容许的 $\mathcal L$ 使 $\ker[C;\mathcal L]=\langle z\rangle$。
2. **（已证）$z_2\ne0$（即 $z\notin V$，在标准坐标下）⟹ 可容许性自动成立**。
   因 $\dim\ker[C;\mathcal L]=1$ 得 $\operatorname{rank}[C;\mathcal L]=n-1$，故
   $\operatorname{rank}[\mathcal L;CA;C]\in\{n-1,n\}$。若 $=n-1$，则 $\operatorname{row}[C;\mathcal L]=\operatorname{row}[\mathcal L;CA;C]$
   （维数相同且前者包含于后者），于是 $cA\in\operatorname{row}[C;\mathcal L]$，从而对 $z\in\ker[C;\mathcal L]$ 有
   $cAz=0$；但在伴矩阵坐标下 $cAz=(Az)_1=z_2\ne0$，矛盾。故 $\operatorname{rank}[\mathcal L;CA;C]=n$，此时 $(5a)$ 自动成立
   （两边都等于 $n$）。
3. **（已证）$z_2\ne0\Rightarrow z\in\operatorname{im}\psi$**。证明：由 B.18d 的递归，
   $x_3=-z_2\ne0$ 且 $x_{k+1}=\lambda x_k-z_k$，故 $x_k$ 的次数**恰为** $k-3$、首项系数为 $-z_2\ne0$（归纳）；
   于是 $P_z=\lambda x_n+(\text{次数}\le n-3\text{ 的项})$ 的次数**恰为** $n-2\ge1$；
   而 $\mathbb C$ 上正次数多项式必有根（代数基本定理），故 $P_z$ 有零点，即 $z\in\operatorname{im}\psi$。
   由 1、2、3 得：**$d=1$ 阶的每个可容许候选都违反 $(5b)$**（$z\in V$ 者不可容许；$z\notin V$ 者可容许但谱上失败）——准确说法不是"每个 $K$ 中的直线都可容许"（$K\cap V$ 内的直线被第 1 条排除），也不是"整族 $\mathcal Z$ 都失败"；
   结合 B.18b 得 **$d\le1$ 的两个阶**各自的结论**（$d=0$ 可行、$d=1$ 必失败）。**注意（专家 2026-11-05 §6 的提醒，现已解决）**：$d\ge2$ 对应**更小的** $q$，不能由 $d\le1$ 直接推出 $q_{\min}$。这一点已由 **B.27** 补上：$1\le q\le n-2$ 时任何可容许 $\mathcal L$ 都失败 ⟹ 配合 B.18b 得 **$q_{\min}=n-1$（定理）**。

*证据（第 3 条）*：伴矩阵实例 $n=5,6,7$ 的 $821$ 个 $z\in K$（$z_2\ne0$）样本**全部**落在 $\operatorname{im}\psi$ 中；
同时 $z\in V$ 的 $77$ 个样本**全部**不可容许（与第 1 条一致）、$z_2\ne0$ 的 $821$ 个**全部**可容许（与第 2 条一致）。
*等级*：三条均 **[已证-纸面]**；第 3 条的**内核**已 **[Lean-conditional]**（`PsiImage.recX_natDegree_and_ne`、
`PsiImage.natDegree_X_mul_add_of_lt`、`PsiImage.exists_root_of_natDegree_eq_two`：递归次数恰为 $k$、
加低次项不改次数、$\mathbb C$ 上次数 $n-2$ 必有根），差在"$P_w$ 的显式组装"（纸面 + 精确验证 **412/412**：
$w_2\ne0$ 时 $\deg P_w=n-2$ 全部成立）。
*位置*：本文件 B.16b、B.18b、B.18c、B.18d；`attempts/84`、`attempts/85`；`tools/verification/class_I_d1.py`。

**B.18d（标准（循环）坐标下 $\operatorname{im}\psi$ 的精确刻画；专家 2026-11-05 §3 建议的目标）** 设 $p=r=1$、$(c,A)$ 可观测，
取循环基使 $c=e_1^{\mathsf T},cA=e_2^{\mathsf T},\dots,cA^{n-1}=e_n^{\mathsf T}$（于是 $A$ 呈伴矩阵形状：
$Ae_1=-a_0e_n$、$Ae_j=e_{j-1}-a_{j-1}e_n$），则 $V=\operatorname{span}\{e_3,\dots,e_n\}$ 且
$$(\lambda I-A)x=\Bigl(0,\ -x_3,\ \lambda x_3-x_4,\ \dots,\ \lambda x_{n-1}-x_n,\
\lambda x_n+\sum_{k\ge3}a_{k-1}x_k\Bigr).$$
对 $w\in\ker c$（坐标 $w=(0,w_2,\dots,w_n)$）令
$$x_3=-w_2,\qquad x_{k+1}=\lambda x_k-w_k\ (k=3,\dots,n-1),\qquad
P_w(\lambda)=\lambda x_n(\lambda)+\sum_{k\ge3}a_{k-1}x_k(\lambda)-w_n .$$
则
$$w\in\operatorname{im}\psi\iff P_w\ \text{不是非零常数}\qquad(P_w\equiv0\ \text{也算}).$$

*证明*：把 $x=\sum_{k\ge3}x_ke_k$ 代入坐标表达式，前 $n-1$ 个分量给出递归 $x_3=-w_2$、$x_{k+1}=\lambda x_k-w_k$，
最后一个分量给出一个方程 $P_w(\lambda)=0$。故 $w\in\operatorname{im}\psi\iff P_w$ 在 $\mathbb C$ 有零点；
而多项式在 $\mathbb C$ 上必有零点**除非**它是非零常数（$\equiv0$ 时任意 $\lambda$ 都是解）。$\square$

*推论*：$\operatorname{im}\psi$ 是 $\ker c$ 中的**稠密真子集**（被排除的是 $P_w$ 为非零常数的那些 $w$，一个非空代数集），
这解释了为什么随机采样（534/534）看不到它——稠密真子集不能靠采样发现。
*等级*：**[已证-纸面]** $+$ **[Lean-conditional]**（`PsiImage.recX_natDegree_and_ne` 等三条） $+$ **[精确验证 300/300]**（伴矩阵实例 $n=4,5,6$ 上，公式刻画与精确 gcd 判据完全一致；
实现中修过一个下标 off-by-one：$w_k$ 对应 `w[k-1]`）。

**G.1** $\mathrm{DEC}(q)\in\exists\mathbb R$（chart-free 编码；变量/方程 $O(n^3)$、次数 $\le n$、$O(n)$ 个 $s$ 分支）。
*证明要点*：$Z$-表述（无图卡析取）$+$ 核心引理 $\ker(CAZ)=Z\cap\mathcal V$（故 $(A)\iff A(S)\subseteq Z$）
$+$ 多项式左逆证书 $X(\lambda)P(\lambda)=I_t$（$\deg X\le t-1$）。
**等级**：[已证-纸面] $+$ 两实例精确验证 $+$ **部分 [Lean]**（`CoreLemma` 的核心引理、`ExistsRLemmas` 的左逆 $\Rightarrow$ 单射；$\exists\mathbb R$ 的**编码规模**不是 Lean 的对象）。
**完整证明**：[proof/dec_q_existsR/README.md](../proof/dec_q_existsR/README.md)。

**编码为什么是多项式规模（2026-11-04 澄清，此前被我们自己的"更正"误伤）**：编码**不用**"列出全部极大子式"的
非结构化 Bézout $\sum u_im_i=1$（那个变体的规模是指数的：$N=\binom{n}{\rho}\binom{\rho+d}{\rho}$），而是
* **结构化左逆** $X(\lambda)P(\lambda)=I_t$（对 $X$ 的系数线性，未知数 $t^2q=O(n^3)$、次数 $\le t-1\le n$），
  次数界来自 Noferini–Van Dooren（LAA 658, 2023）Lemma 5.2 的右逆判据（转置使用），本文档已逐条核对条件；
* **退化层（$Z\cap\mathcal V=S\ne0$）**由**对 $s=\dim S$ 的 $O(n)$ 项析取**处理，并在商 $V/S$ 上做左逆——
  故不需要"一般秩的广义逆"或 Smith 酉模的次数控制。
⟹ **每个固定阶 $q$ 的 $\mathrm{DEC}(q)$ 都在 $\exists\mathbb R$**，且编码为多项式规模；这一点从未被推翻。
**注**：这是 $q1$ 的**上界**，不是答案；下界（$\exists\mathbb R$-hard）与多项式算法**均未知**。

## H. 商等价、方阵条件、$d=0$ 边界（2026-11-01）

**H.1（商等价定理 Theorem Q）** 设 $Z\subseteq H$、$S=Z\cap V$、$A(S)\subseteq Z$、$U=Z/S$、
$P(\lambda)=(A-\lambda I)|_{V/S}$。则
$$\operatorname{rank}\big[(\lambda I-A)V\mid Z\big]=\dim(V+Z)
\iff \operatorname{rank}\big[U\mid P(\lambda)\big]=r+t .$$
*证明*：$S\subseteq Z$ ⟹ $\operatorname{rank}M=s+\dim(\operatorname{col}M/S)$；模 $S$ 后列空间 $=[U\mid P(\lambda)]$（需 $(A)$ 才良定义）；
$\dim(V+Z)=s+r+t$。
**等级**：[已证-纸面] $+$ [精确验证 18 个 $Z$] $+$ **[Lean]**（`QuotientEquivalence.qe_full` = 本条陈述；
内核 `qe_colspace` / `qe_finrank` / `qe_well_defined`。差异：$r+t$ 写成 $\dim((V+Z)/S)$，二者的相等是纸面记账）。
**位置**：[proof/quotient_equivalence](../proof/quotient_equivalence/README.md)。

**H.2（方阵条件）** $[U\mid P(\lambda)]$ 是 $w_m\times(r+t)$；它方阵 $\iff q=t$。
而 $m=r+t\iff h=w$（$L_0\subseteq\operatorname{row}C$）——与 $q=t$ 无关。
*证明*：$r+t=w-q+v-2s$、$t=v-s$、$w_m=w-s$。**等级**：[已证-纸面] $+$ 精确验证 $+$ **[Lean]**（`DimArithmetic.r_add_t`、`square_iff`、`m_iff_h`；$\mathbb N$ 无截断前提 `no_truncation`）。归档：[proof/h2_dim_arithmetic/](../proof/h2_dim_arithmetic/README.md)。
**注**：这更正了旧文档的 $r+t=w-q$（笔误）与"$h-s=w_m\iff q=t$"（错）。

**H.3（$d=0$ 边界）** $d=0$ 时 $(A)$ 自动；$(S)\iff V\cap\ker(\lambda I-A)=0\ \forall\lambda$
$\iff A$ 在 $V$ 里没有特征向量。加行满秩条件：$q_{\min}=w$ 可行 $\iff$
$\operatorname{rank}[C;L_0]=p+r_0$ 且 $V$ 无特征向量。
*证明*：$Z=0\Rightarrow S=0$，$(S)$ 即 $(\lambda I-A)|_V$ 单射。
**等级**：[已证-纸面] $+$ [精确验证 40/40] $+$ **[Lean]**（`D0Boundary.d0_forall` = 本条陈述的 $\forall\lambda$ 版；
内核 `d0_rank_nullity` / `d0_rank_iff`。差异：未形式化"$A$ 在 $V$ 里没有特征向量"这一说法）。
**推论**：第二实例 $e_1..e_4\in V$ 是 $\lambda=1$ 的特征向量 ⟹ $q=w$ 也不可行 ⟹ $q_{\min}=\infty$
（"$q=w$ 时 $(5b)$ 平凡"是错的）。

## I. 判据矩阵（判据 × 域 × 强度 × 证据）

> 这是交接文档 §3 的**固化版**。**不知道域就会用错判据**——上一阶段正是这样错的。

| # | 判据 | 适用域 | 对 $(S)$ 的强度 | 依据 | 等级 |
|---|---|---|---|---|---|
| I.1 | 全部 $(r+t)$-子式的 gcd 是非零常数 | 任意 $q$（$r+t\le w_m$；$r+t>w_m$ 恒不可行）| **充要** | B.1 + H.1 | [已证-纸面] |
| I.2 | 单个 $\det[U\mid P(\lambda)]$ 是非零常数 | **仅 $q=t$**（$r+t=w_m$，方阵）| **充要** | H.2 + Laplace 恒等式 | [已证-纸面] + [精确验证] |
| I.3 | 系数判据 C1：$p_U\in K$、$a_0(p_U)\ne0$，且 $p_U$ 可分解、$U$ 可容许 | $q=t$ | **充要** | §3.2 的 C1 | [已证-纸面]（$r\le3$）+ [精确验证] |
| I.4 | 线性松弛 C2：$a_0|_K\ne0$ | 任意 $q$ | **只必要**（C1 ⟹ C2）；$q\ne t$ 时对 $(S)$ 不必需 | §3.2 的 C2 | [已证-纸面] |
| I.5 | 行列式因子 $\Delta_{r+t}$ 是常数（Smith 形）| 任意 $q$ | 与 I.1 同一个量 | §J | [已证-纸面] + [精确验证] |

**三条容易踩的（每条都有实例）**

1. $q\ne t$ 时"单个 $\det$"**不存在**（非方阵）⟹ 用它否定可行性不合法（支 5 的 58 例，2026-11-01 撤回）。
2. $m=r+t$ **不是**方阵条件：方阵 $\iff r+t=w_m\iff q=t$；$m=r+t\iff h=w$（$L_0\subseteq\operatorname{row}C$ 的退化情形）。
   用 $m$ 行对象当 $\det[U\mid P]$ 只在 $H=W$ 时正确（H.2 与 CLAUDE §10.1）。
3. 均匀条件 $D_{\rm adm}(K)=K$ **不成立**：$q=t,r=2$ 上已有 $\dim K\ne0$ 而 $\dim D_{\rm adm}=0$ 的实例
   （12 个 $S$、60 个可容许 $U$），所以 I.4 不能替代 I.3。

## J. 固定 $U$ 的谱判据 = 行列式因子（Smith 形）

**命题**：$Q(\lambda)$ 为 $a\times b$ 多项式矩阵，$a\ge b$，$\operatorname{rank}_{\mathbb Q(\lambda)}Q=b$。则
$$\operatorname{rank}Q(\lambda)=b\quad\forall\lambda\in\mathbb C
\iff\Delta_b(\lambda):=\gcd\{\text{全部 } b\times b \text{ 极大子式}\}\in\mathbb Q^\times,$$
且 $\Delta_b=d_1d_2\cdots d_b$（Smith 不变因子之积）。

*证明*：$\operatorname{rank}Q(\lambda_0)<b$ $\iff$ 全部 $b\times b$ 子式在 $\lambda_0$ 为零 $\iff$ $\Delta_b(\lambda_0)=0$；
$\mathbb C$ 上非常数多项式必有根 ⟹"无根 $\iff$ 常数"。$\Delta_b$ 与不变因子的关系是 Smith 标准形的标准性质。$\square$

**等级**：[已证-纸面]；实现与"枚举极大子式"路径在 84 个随机矩阵 + 86 个真实铅笔（R17 $q=3,2$、c282 $q=4$、第二实例 $q=2$，含 $q\ne t$ 的矩形情形）上 **0 不一致**，等级 [精确验证]。
**位置**：[tools/verification/poly_smith.py](../tools/verification/poly_smith.py)、[verify_smith.py](../tools/verification/verify_smith.py)。

**复杂度（只对精确算术模型成立）**：Smith 形可在 $\mathrm{poly}(a,b,\deg)$ 内算出，故**固定 $U$ 时谱判据是多项式时间**。三点限定：
(i) 需要系数可有效表示（本项目用 $\mathbb Q$，输入即有理数）；
(ii) 界里含系数增长项；
(iii) 这**只覆盖固定 $U$**——$\exists U$（Grassmannian 上的搜索）仍未知，那才是 $q1$ 本体。
引文：Kaltofen–Krishnamoorthy–Saunders (1987) 的并行 Hermite/Smith 算法；Storjohann–Labahn (1997) 的多项式矩阵 Smith 形 Las Vegas 算法。

## K. $r=2$ 的可分解性：三段"自动"（2026-11-01）

$E=\mathbb C^m$、$N=\binom m2$、$K\subseteq\Lambda^2E$、$\ell=\dim K$；$p$ 可分解 $\iff\operatorname{rank}M(p)\le2$。

**K.1** $m=3$：每个非零双向量都可分解（$\mathrm{Gr}(2,3)=\mathbb P(\Lambda^2\mathbb C^3)$）。[已证-纸面]

**K.2** $m=4$ 且 $\ell\ge2$：$q|_K$ 是 $\ge2$ 元二次型，$\mathbb C$ 上必有非零零点 ⟹ 必有可分解元；
$\ell=1$ 时退化为 $q(p_0)=0$。[已证-纸面] $+$ [精确验证 20/20] $+$ **[Lean-conditional]**
（`Isotropy.exists_root_quadratic`：$a\ne0$ 时 $at^2+bt+c$ 在代数闭域有根；
`Isotropy.exists_ne_zero_quadraticMap_eq_zero`：$\dim\ge2$ 的二次型有非零零点；
`Isotropy.K2_isotropic`：限制到 $\ge2$ 维子空间仍成立。
**差异**：未形式化"Klein 二次型 $=0\iff$ 双向量可分解"这一步（需要 $\Lambda^2$ 与 Plücker 的建模）——所以这里是**内核**，不是整条 K.2）。

**K.3** $\ell\ge N-(2m-4)$：必有可分解元（由 $\mathbb P(K)$ 投影的维数计数）。[已证-纸面] **（复版本：$E=\mathbb C^m$、$K$ 复线性；若最终要求**实**观测器，需另加实点论证——专家 2026-11-01 §3.3 指出射影维数定理只给复交点。）**

**推论**：$m\le4$ 或 $\ell$ 大时"可分解性"**不构成障碍** ⟹ $r=2$ 的难度只能来自
可容许性的开条件（$U_p\cap B=0$）与 $\exists S$；$m\ge5,\ell\le3$ 时才是真约束（判定算法见 K.4）。

**K.4**（算法，$m\ge5$、$\ell\le3$）：$\ell=2$ 用 5 个一元二次式的 gcd；$\ell=3$ 用 $(x,y,z)^s\subseteq I$ 的理想成员判定
（可靠 NO）加有理点（可靠 YES），都不是则"未决"。
**等级**：[精确验证]（可靠性核对：65 True / 43 False / 0 未决，无"说谎"情形）。
**位置**：[proof/bivector_r2](../proof/bivector_r2/README.md)。

**实例观察**：构造的 $n=9,p=2,q=4,s=1$ 实例上 $\dim K=6$、加线性可容许后 $\dim K'=2$，
可分解点在**二次扩张**里（gcd 次数 2、无有理根），有理格点枚举 720 个可容许 $U$ 一个也没命中
⟹ "$\exists$ 可容许 $U$"的精确判定不能只靠有理搜索（CLAUDE §7.12 的又一实例）。

