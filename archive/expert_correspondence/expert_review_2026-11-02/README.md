# 专家复核（2026-11-02，Workstream A 续）——记录与行动项

> 来源：专家对我们第二份英文简报（[REPORT_2026-11-02_WORKSTREAM_A_EN.md](../for_expert/archive/REPORT_2026-11-02_WORKSTREAM_A_EN.md)）的回复。
> 本文件是中文摘要 + 行动项。
> **一句话结论**：不要放弃最小秩层，但**改目标**；先做三件短任务（**审计 $\rho_{ci}$ 与闭包的关系**、
> **按 $\operatorname{rank}[G(\Theta)\ B]$ 分层**、**方阵情形的系数映射小 gadget**），之后把 Workstream B 作为主结构方向。

---

## 1. 专家指出的四处需要修正/精确化

### 1.1 "不是仿射"要说准（术语）
- $A_{\rm lin}$：仿射**线性**子空间（图卡坐标里的 $\Theta$ 空间）；
- $A_{\min}$：再加上多项式/秩条件后的集合——它是**仿射代数集**（affine algebraic set），
  不是仿射线性子空间。

代数几何工具仍然适用于 $A_{\min}$，只是不能套"仿射"。

### 1.2 **$A_{\min}$ 未必是闭的**（实质问题，专家给了反例）

$TU\subseteq U+B$ 写成 $\operatorname{rank}[G(\Theta)\ B\ TG(\Theta)]=\operatorname{rank}[G(\Theta)\ B]$。
**右边可能随 $\Theta$ 变**，所以这不是单个闭行列式条件。

**反例**（专家）：二维，$B=\operatorname{span}\{e_1\}$，$U_t=\operatorname{span}\{e_1+t e_2\}$。
$t\ne0$ 时 $U_t+B=\mathbb R^2$，条件自动成立；$t=0$ 时 $U_0=B$，要求 $TB\subseteq B$；
若 $Te_1=e_2$ 则失败。⟹ **可行集可以是开的**。

**做法**：按 $\operatorname{rank}[G(\Theta)\ B]=k$ 分**层** $\mathcal S_k$；每层上固定秩，条件可写成行列式方程；
整体是**有限个局部闭块**（locally closed pieces）的并，除非有额外假设使秩恒定。

### 1.3 **闭包迭代 ≠ $\rho_{ci}$**（专家给了反例）

我们的闭包 $U\mapsto U+TU+B$ 求的是"含 $U_0$ 与 $B$ 的最小 $T$-不变子空间"；
它**不一定**是 $\{U:U_0\subseteq U,\ TU\subseteq U+B\}$ 的最小维数。

**反例**（专家）：$T=0$、$U_0=0$、$B\ne0$。闭包 $=B$（维数 $>0$），但 $U=0$ 已经可行（维数 $0$）。

⟹ **需要一条独立引理**把闭包维数与 $\rho_{ci}$ 的原始定义连起来；若别处已证，要在报告与实现里写明假设。

### 1.4 方阵情形的措辞（Q4.4）
条件是"**所有正次数系数为零、常数项非零**"（避免说"非首项"，那句有歧义）。

---

## 2. 专家对四个问题的回答

| 问题 | 回答 |
|---|---|
| Q4.1 最小秩层还值不值得做 | **值得**，但要**换目标**：不是"$\exists\Theta\in A_{\min}:F(\Theta)\ne0$"的化简，而是**在该层上把谱条件描述得更简单**（Question A 结构 / Question B 复杂度分开） |
| Q4.2 换参数化还是转 B | **先做一次有限尝试**（任务 2 的秩分层），**然后以 Workstream B 为主**。不要为全局仿射参数化耗几周 |
| Q4.3 行列式簇上的泛型可行性 | **有标准结果**：$X$ 不可约且 $F$ 不恒零 ⟹ $\exists\theta\in X:F\ne0$ 且非零集稠密；可约时需逐不可约分支。**三个障碍**：① 矩形铅笔不是单个多项式条件（要按次数/秩分层 + subresultant）；② 参数集可能是**可构造的**而非闭的；③ **实/复**：复不可约不保证实点丰富 |
| Q4.4 方阵情形做硬度 | **最有希望**。且给了具体第一步：先试编码小 gadget $z=xy,\ u=x+y,\ v=1-x^2$ 到 $D_U(\lambda)$ 的正次数系数里；**主要障碍**是 $\Theta\mapsto(a_0,\dots,a_m)$ 的表达力受观测器结构约束 |

---

## 3. 专家指定的下一周期三件短任务

| 优先级 | 任务 | 交付物 |
|---|---|---|
| **1** | **审计 $\rho_{ci}$ 的定义与闭包迭代的关系** | 一条精确定理：把闭包维数与原始最小层定义连起来（或给出反例）|
| **2** | **按 $\operatorname{rank}[G(\Theta)\ B]$ 分层** | 把 $A_{\min}$ 正确描述为代数集 / 局部闭 / 可构造块的并 |
| **3** | **方阵情形的系数映射测试** | 显式的小算术 gadget，或一个严格的不可能性 |

之后：**Workstream B 作为主结构方向**；最有用的目标是
$$\boxed{\text{观测器诱导的最小层铅笔具有受限的 Kronecker 结构}}$$

**Workstream B 的具体实验程序（专家）**：
1. 只有右奇异块的例子；2. 只有左奇异块的例子；3. 正则有块 + 奇异块的例子；
4. 追踪 $U$ 变化时最小指标如何变；5. 在固定 $\rho$ 下比较可行/不可行。

---

## 4. 立即行动（本仓库）

- [ ] **任务 1**：修 `tools/verification/min_layer_closure.py` —— 把"闭包维数"与 $P$（递归定义）
      分开命名，加入专家的反例 $T=0,U_0=0,B\ne0$ 作为回归测试，并在 `attempts/10` 里更正 §7 的措辞
- [x] **任务 2**：专家的开集反例已复现（`layer_min_affine.expert_counterexample`，带断言）+ 可构造集描述（attempts/10 §12）
- [ ] **任务 3**：方阵情形 gadget（$z=xy,u=x+y,v=1-x^2$）的可实现性试算
- [ ] Workstream B：按专家五步实验程序设计

## 5. 一条自我批评

上一轮我把"闭包维数"直接当作 $P=\rho_{ci}$ 报给专家（attempts/10 §7 的表格），
**这是错的**：专家给的反例说明两者一般不等。这正是"谨慎"要防的东西——我用 4 个实例的一致
（其实那些实例里 $U_0$ 已经把闭包撑满）当成了"两者相等"的证据。
已记入 §4 的行动项，会连同修正一起提交。

---

# 附：Workstream B 的复核（同日，第二封回复）

> 对我方 [REPORT_2026-11-02_WORKSTREAM_B_EN.md](../for_expert/archive/REPORT_2026-11-02_WORKSTREAM_B_EN.md) 的回复。

## B.1 核心更正：$§5$ 的"右最小指标全为 0"是**错的**

反例：$Q(\lambda)=\begin{pmatrix}\lambda&1\end{pmatrix}$，秩恒 1，右零空间 $\operatorname{span}\{(1,-\lambda)^{\mathsf T}\}$ **随 $\lambda$ 变**
⟹ 右最小指标 $=1$。**常数秩 ⟺ 无有限初等因子**，与最小指标次数无关。

已登记 [proof/refuted R18](../../proof/refuted/README.md)，证书脚本 `tools/verification/kron_identity_probe.py`。

## B.2 正确的工具：全局恒等式

$$\sum_i\eta_i+\sum_j\varepsilon_j+\sum_k\deg\gamma_k=r,\qquad
(5b)\ \text{下}:\ \sum\eta+\sum\varepsilon+d_\infty=h.$$
**不能**用"$\sum\deg(\text{有限})+\sum\deg(\text{反转})$"当代理（我方已找到给出 7≠5 的铅笔）。

## B.3 归一化：应以**原始** $Q_L$ 为主

层坐标的铅笔只在**严格等价**时才能搬 Kronecker 不变量；若是压缩/商，不变量可能变。
且"$\operatorname{rank}Q_1=\rho$"**不足以**推出无无穷初等因子——要
$\operatorname{rank}Q_1=\operatorname{nrank}$。（我方 RESTRICTED_COMPLETION_MODEL §2 的说法需要补这条假设。）

## B.4 建议的下一步（顺序）

1. 修正理论基础（已做：R18 + 恒等式）；
2. 写出 $Q_L$ 的**显式维数**与 $(5b)$ 下的 #左/#右指标（已做：[TARGET_FORM_T](../kronecker/TARGET_FORM_T.md) 第 2 条）；
3. 弄清层坐标铅笔与原铅笔的**变换关系**（未做 ✗）；
4. **定向**扩大可行样本（不同 $q,\rho,c$；$n=7,8$；优先"有非零右指标"的样本）；
5. 提出**一条**观测器特有的限制（候选：$\sum_i\eta_i=0$ 是否被分块结构强制）。

## B.5 专家认可的"好做法"

degree-truncated nullspace 算最小指标、标准块自检、以及**对 $(5a)$ 失败候选的显式更正**——
都被点名肯定。

---

# 附二：Workstream B 汇总报告的复核（同日，第三封）

> 对 [REPORT_2026-11-02_WORKSTREAM_B_FULL_EN.md](../for_expert/archive/REPORT_2026-11-02_WORKSTREAM_B_FULL_EN.md) 的回复。

## C.1 B.6 被接受 ✓

证明正确。专家建议（已采纳）：把 $(5a)$ 写成**矩阵分解** $LA=XL+Y_1CA+Y_2C$，
并明确在 $\mathbb C$ 上陈述（铅笔参数是复的）。

## C.2 **§5 的等价关系是错的**（必须改）

我写了"$d_\infty=h-\operatorname{rank}L\iff\ker L=N$"。**错**：
$\dim N=n-h$ 且 $N\subseteq\ker L$，故 $\ker L=N\iff\operatorname{rank}L=h\iff d_\infty=0$
——那是**特例**，不是一般等价。

正确的是
$$\dim(\ker L/N)=(n-\operatorname{rank}L)-(n-h)=h-\operatorname{rank}L,$$
所以 **T4-b（$d_\infty=h-\operatorname{rank}L$）$\iff d_\infty=\dim(\ker L/N)$**。

已更正（见 TARGET_FORM_T 与 kronecker/README §4.8）。

## C.3 更干净的形式（采纳）

$$\boxed{\ \sum_j\varepsilon_j=\operatorname{rank}L\ }$$
（由 T3 等价于 T4-b）。专家建议以此为主猜想。

## C.4 新的攻击方向（采纳为下一步）

分析**反转铅笔** $\widehat Q(\mu)=Q_1+\mu Q_0$。长度的 2 的无穷链存在 $\iff$
$$\exists\,0\ne w_0\in\ker L:\ Cw_0=CAw_0=0,\ LAw_0\in\operatorname{im}L .$$
专家给出候选定理 **T4-b'**：上述条件 $\Rightarrow LAw_0=0$。
**并提醒**：必须先商掉常值零模与奇异块，否则"无长度 2 链"不自动等于"所有无穷因子 1 次"。

## C.5 链族引理被认可 ✓

可观性链 $L_k=[C;\dots;CA^{k-1}]$ 恒满足 $(5b)$，专家逐行核对同意；
建议把它**写进正文**（而不是留在实验里）。已放到
[proof/observability_chain](../../proof/observability_chain/README.md)（本轮补写）。

## C.6 优先级（专家给的表）

1. 修正 §5 的等价（**已做**）；2. 把链族引理写干净（**已做**）；3. 用链方程检验无穷链（**已做，见下**）；
4. 在精确数据上检验 T4-b'；5. 在 $n=9,10$ 找 T4-b 的反例；6. B.6 的 Lean 化等纸面稳定后再说。

**更新（2026-11-02 晚）**：5 与 6 都已完成——
- **5**：[kron_t4b_search.py](../../tools/verification/kron_t4b_search.py) 扫 $n=6,7,8,9,10$（每维 6 seed），
  260 个合法铅笔、**188 个可行**，T4-b 的两种等价形式全部成立，**反例 0 个**；
- **6**：纸面已稳定 ⟹ 做了 **Lean 内核** [tools/lean/MyProof/KronCoeff.lean](../../tools/lean/MyProof/KronCoeff.lean)
  （`RowContains`、`kron_coeff_chain_strong`、`kron_coeff_mem_N` 等 5 条声明），
  `check_lean.sh` 51/51 OK、STATEMENT_MAP 144 声明 / 132 条 / 0 问题；
  差异（多项式翻译与 Kronecker 结论）在纸面，docs/02 B.6 标注为 [已证-纸面] + [Lean 内核] + [精确验证 150/150]。

## C.7 我方对 T4-b' 的实测（重要）

按**逐字**实现 T4-b'（"$w\in\ker L,\ Cw=CAw=0,\ LAw\in\operatorname{im}L\Rightarrow LAw=0$"）在
59 个满足 $(5a)$ 的铅笔上检验：**45 个不成立**（$LA(K_\infty)\cap\operatorname{im}L$ 非平凡）。

原因（专家 §7.2 已预警）：当 $L$ **行满秩**时 $\operatorname{im}L=\mathbb C^q$，
"$LAw\in\operatorname{im}L$"几乎自动成立 ⟹ 这些链属于**奇异部分**（右最小指标），
不是无穷初等因子。**所以 T4-b' 逐字版不是正确的判据**；正确判据要用**反转铅笔的 Smith 形**
（看是否有不变因子被 $\mu^2$ 整除）——那正是 $d_\infty$ 的直接计算，已在 103/103 上验证 $d_\infty=h-\operatorname{rank}L$ ✓。

---

# 附三：FINAL 报告的复核（同日，第四封）

## D.1 B.7 被接受 ✓

六步证明（尤其第 4–6 步的局部 Smith 形与行列式因子）专家逐条核对同意；
"不需要 $(5b)$"被点名为**最有价值的特征**。

## D.2 **必须更正的推论**（R21）

$$\sum\varepsilon_j=\operatorname{rank}L-d_{\rm fin}\quad((5a))\qquad
\sum\varepsilon_j=\operatorname{rank}L\quad((5a)+(5b))$$
我原来把后者写成 $(5a)$ 的推论。已登记 [R21](../../proof/refuted/README.md)，并更正
FINAL 报告、docs/02 B.7、TARGET_FORM_T、kronecker/README 与 `verify.py`（现在核对四条恒等式）。

## D.3 两条新推论（采纳）

1. $d_{\rm fin}\le\operatorname{rank}L$；
2. 若 $(5a)+(5b)$，则 $\operatorname{rank}L\le q+2p-h$（**谱可行性必要条件**，专家建议收进屏障清单）。

另：聚合数据依赖的参数表是 $(n,q,p,h,\operatorname{rank}L)$（右指标个数 $n-h$）。

## D.4 下一步：**约化 descriptor 铅笔**（专家给出，采纳为主攻方向）

取 $J$ 满行秩且 $\ker J=\ker H^{\mathsf T}$（例如 $H^{\mathsf T}$ 的 $h$ 个独立行），令
$$R(\lambda)=J\,D(\lambda)^{\mathsf T}=[\lambda E-F\ B],\qquad E=J_1,\ F=J_1X^{\mathsf T},\ B=[J_2\ J_3],$$
其中 $J=[J_1\ J_2\ J_3]$ 按 $(q,p,p)$ 分块。则

* $\operatorname{rank}E=\operatorname{rank}L$，$[E\ B]=J$ 满行秩 $h$；
* **$R$ 的右最小指标 = $Q_L$ 的左最小指标**（专家给出等价链：$R y=0\iff JD^{\mathsf T}y=0\iff H^{\mathsf T}D^{\mathsf T}y=0\iff Q'^{\mathsf T}y=0$）。

⟹ 分类问题变成：**哪些右最小指标序列能出现在这种 descriptor 铅笔 $[\lambda E-F\ B]$ 上**
（$[E\ B]$ 满行秩、$\operatorname{rank}E=\operatorname{rank}L$）——可接 descriptor 系统的可控性指标理论。

## D.5 专家给的六步优先级

1. 更正左指标推论（**已做**）；2. 在代码里构造 $R(\lambda)$（**已做**：
[tools/verification/descriptor_pencil.py](../../tools/verification/descriptor_pencil.py)）；
3. 证明"左指标 = $R$ 的右指标"（**已做**：[proof/descriptor_reduction](../../proof/descriptor_reduction/README.md)，含精确验证）；
4. 找 descriptor 可控性指标的文献；5. 找划分的限制；6. 视情况 Lean 化行列式因子引理。

---

---

# 附四：对专家 §2 两条"新推论"的核对（2026-11-02 夜）

## E.1 $d_{\rm fin}\le\operatorname{rank}L$ ✓ 成立

由 $\sum\varepsilon=\operatorname{rank}L-d_{\rm fin}$ 与 $\sum\varepsilon\ge0$ 立得 ✓。

## E.2 $\operatorname{rank}L\le q+2p-h$ ✗ **不成立**（反例）

专家的论证是"左指标个数 $=q+2p-h$ 且非负 ⟹ $\operatorname{rank}L\le q+2p-h$"。
这隐含假设每个左指标 $\le 1$；但**单个左指标可以很大**。

**反例（本项目数据，精确）**：$n=6$、seed 1001，取满足 $(5a)+(5b)$ 的 $L$（$q=6$ 行，$p=1$）：
$$\operatorname{rank}L=6,\qquad h=6,\qquad s=q+2p-h=2,\qquad \varepsilon=[5,1] .$$
左边 $6$，右边 $2$ ⟹ 不等式失败。证书：$L$ 的行
$$\begin{pmatrix}0&1&0&0&0&0\\ 0&0&0&0&0&2\\ 0&0&-2&4&-2&0\\ -2&6&2&0&0&0\\ 0&0&0&-4&-2&12\\ -2&-2&-10&24&-14&0\end{pmatrix}$$
（$A,C$ 由 `find_layer_instance.make_instance(6,1001)` 给出；复现脚本
[proof/t4b_infinite_divisors/verify.py](../../proof/t4b_infinite_divisors/verify.py) 的同族候选里可见）。

**正确的必要条件**只有：$\#\varepsilon=q+2p-h$、$\sum\varepsilon=\operatorname{rank}L$（$(5b)$ 时）、$\varepsilon_j\ge0$。
**没有** $\operatorname{rank}L\le q+2p-h$。

## E.3 两个任务（专家 §7 的 4、5）的交付

* **任务 4（文献对接）**：已把左指标识别为 descriptor 系统 $(-E,-EX^{\mathsf T},B)$ 的**可控性指标**
  （SLICOT AG08BZ 文档；记录在 [literature/notes/DESCRIPTOR_CONTROLLABILITY_INDICES.md](../../literature/notes/DESCRIPTOR_CONTROLLABILITY_INDICES.md)），
  并给出标准情形（$E$ 可逆）$\sim[\lambda I-X^{\mathsf T},E^{-1}B]$ 的严格等价推导；
* **任务 5（划分的限制）**：见 [attempts/01 第十轮](../../workspace/kronecker/attempts/01_kronecker_structure.md)——
  140 个可行铅笔、35 个聚合组，**没有**发现同一 $(q,p,h,r)$ 下两种不同划分（不是证明）；
  同时**推翻**了 E.2 这条"限制"。
