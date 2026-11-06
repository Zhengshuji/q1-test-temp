# B.37 · 谱可行性的统一刻画（统一定理）

> **对应 docs**：[docs/02](../../docs/02_theorems_proven.md) 的 `B.37` 条目（§0.1 归并表）。
> 本条是**综合**：把 B.1、B.17、B.24、B.8 接到同一条定理上；每一环都是已复核的命题，
> 本条新增的只有两处识别（见 §"证明"的 (A)(B)）与不变量陈述的合并。

## 命题

设 $\mathcal L$ 满足 $(5a)$，记
$$V=\operatorname{row}[\mathcal L;C],\quad S=V\cap\mathcal Z,\quad W=\mathcal LV,\quad \rho=\dim W,$$
并设 $\Phi:W\to\mathbb C^q$ 为题 B.24 的偏映射（$\Phi(x\mathcal L)=x\Lambda$）、$\iota:W\hookrightarrow\mathbb C^q$ 为包含，
$$P_\Phi(\lambda):=\lambda\iota-\Phi\in\mathbb C^{q\times\rho},\qquad
\overline N_{\mathcal Z}(\lambda):V/S\longrightarrow X/\mathcal Z .$$
则以下四条**等价**：

1. $(5b)$ 成立；
2. $\overline N_{\mathcal Z}(\lambda)$ 对每个有限 $\lambda$ **单射**（商铅笔逐点满列秩）；
3. **不存在非零部分特征向量**：$\nexists\,0\ne w\in W$ 与 $\lambda\in\mathbb C$ 使 $\Phi(w)=\lambda w$；
4. $P_\Phi(\lambda)$ 的全部 $\rho\times\rho$ 极大子式的 $\gcd$ 是**非零常数**。

此外（核结构，来自 B.17）：

* 公共核 $\bigcap_{\lambda\in\mathbb C}\ker\overline N_{\mathcal Z}(\lambda)=S$；
* 多项式零模 $\ker_{\mathbb C[\lambda]}\overline N_{\mathcal Z}(\lambda)=S\otimes_{\mathbb C}\mathbb C[\lambda]$；
* 由 B.6：$(5a)$ 下右最小指标全为 $0$、无穷初等因子全为 $1$ 次，故**有限初等因子承载全部谱障碍**：
$$(5b)\iff d_{\rm fin}=0\iff\sum_j\varepsilon_j=\operatorname{rank}\mathcal L .$$

## 纸面证明

**(i)⟺(ii).** B.17 给出 $(5b)\iff\ker\overline N_{\mathcal Z}(\lambda)=S$ 对一切 $\lambda$，且 $S\subseteq\ker\overline N_{\mathcal Z}(\lambda)$
对一切 $\lambda$ 成立（B.17 第 1 条）。于是"$\ker=S$"与"$\ker\subseteq S$"等价，而后者正是
$\overline N_{\mathcal Z}(\lambda)$ 在 $V/S$ 上为**单射**。$\square$

**(i)⟺(iii).** 即 B.24：$\Phi=K_1|_W$，且 $(5b)$ 失败 $\iff\exists\,0\ne w\in W:\Phi(w)\in\mathbb C w$。$\square$

**(iii)⟺(iv).** 关键是识别 (B)：$P_\Phi$ 是**单参数矩形铅笔**，其首项系数 $\iota$ 的秩为 $\rho$，
故正规秩 $=\rho$。而
$$\ker P_\Phi(\lambda)\ne0\iff\exists\,0\ne w:\ \lambda w-\Phi(w)=0\iff\Phi(w)\in\mathbb C w,$$
所以"(iii) 成立"$\iff\operatorname{rank}P_\Phi(\lambda)=\rho$ 对一切 $\lambda$。
把 B.8（取 $h=\rho$、域 $F=\mathbb C$）用于 $P_\Phi$：
$$\operatorname{rank}P_\Phi(\lambda)=\rho\ \forall\lambda\iff \gcd\{\text{全部 } \rho\times\rho\text{ 极大子式}\}\in\mathbb C^\times .$$
两条合起来即 (iii)⟺(iv)。$\square$

由 (i)⟺(ii) 与 (i)⟺(iii) 得 (ii)⟺(iii)，四条等价。核结构与有限初等因子结论分别由 B.17、B.6 给出。$\square$

**两处识别（本条新增，其余为引用）**：
* **(A)** "(ii) 的单射"与 B.17 的"$\ker=S$"是同一件事——用到 B.17 第 1 条给出的 $\ker\supseteq S$；
* **(B)** B.8 的 $h$ 取 $\rho$、矩阵取 $P_\Phi$——用到 $\iota$ 满列秩故正规秩 $=\rho$。

## Lean

**无独立内核（F1）**。四条各自的内核已存在：
B.1（`PencilEquivalence.pencil_rank_forall` 等）、B.17（`B21_B13f` 等）、B.24（`B24Phi` 的商泛性质）、
B.8（纸面，无内核）。本条本身是**组装**，两处识别 (A)(B) 是短推理，尚未形式化。

## 精确验证

* 固定候选判据（(iii)⟺(iv)）已在 `tools/verification/spectral_gcd.py` 的极大子式 gcd 路径上被反复使用；
* 统一性本身是逻辑综合，无可独立检验的数值内容。

## 验证状态

| 维度 | 状态 |
|---|---|
| 数学 M | M3（四个组分均经独立复核；组装部分为本轮新写） |
| 形式 F | F1 |
| 导出等级 | **L2** |
| 完成判定 | **完成**（标准：M≥3 即可；Lean 为加分项）—— Lean 无独立内核（四条各自有内核或纸面） |

## 状态与历史

* 2026-11-07：按专家第四轮建议（"把 B.17、B.23–B.24、B.8 合成一条四层统一"）新立本条。
* 专家对该形式的评价：四等价"给出同一现象的四重视角（原秩 / 商铅笔 / 部分特征向量 / 行列式因子）"，
  并建议把它作为论文的**中央定理**。
* 未形式化的仅是组装；若将来形式化，应先在 `MyProof` 里定义 $P_\Phi$ 与 $\overline N_{\mathcal Z}$ 两个对象。

## 支撑目录

[proof/B.17/](../B.17/README.md)、[proof/B.24/](../B.24/README.md)、[proof/B.8/](../B.8/README.md)、
[proof/B.1/](../B.1/README.md)、[proof/B.6/](../B.6/README.md)

（本卷宗只汇总证据；支撑目录里的脚本与文档保持原位。）

## 专家复核意见（第四轮：采纳为中央定理形式，待复核组装）

专家在 29 号答复 §6.4、§11 提出该形式，并明确"subject to checking the equivalences and hypotheses in the
complete proofs"。本轮把两处识别写成显式论证（§"证明"的 (A)(B)）；请复核这两处，以及
"(iii)⟺(iv)"是否确实只需 B.8（即 $P_\Phi$ 的正规秩是否确为 $\rho$）。

## 待办（按专家 §9.1 优先级 1）

**证明行列式因子与 B.17 的 Kronecker 不变量的精确关系**：
$$\Delta_{P_\Phi}(\lambda)\ \leftrightarrow\ \bigl(\text{永久核 }S,\ \text{右最小指标},\ \text{有限初等因子}\bigr),$$
使统一定理成为"结构 → 谱 → 几何 → 代数"的闭环。这是专家列的 Task 1。
