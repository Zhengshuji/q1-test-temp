# 专家答复摘要（2026-11-02，对 `01_problem_progress_requests.md`）

> 原文：[answer_2026-11-02_to_01.md](answer_2026-11-02_to_01.md)（1268 行，英文）。
> 本文件只记**结论与行动项**，不改写原文。

## 1. 评价

* 认为项目的结构线是正确方向：**不要直接攻 $\exists\Theta$**，先研究 $(5a)$ 的**完备增广族**的几何与
  可控性指标结构。
* 方程 $(5b)\iff d_{\rm fin}=0\iff\sum_j\varepsilon_j=\operatorname{rank}\mathcal L$ 被点名为
  **本文档最重要的归约**，建议作为论文的中心定理，descriptor 解释作为主要应用。
* 组件级评价表（§1）：固定 $\mathcal L$ 的谱判定"基本解决"；$(5a)$ 下的 Kronecker 结构"强结构进展"；
  $\in\exists\mathbb R$ 上界"原则上已建立，编码细节待补"；NP/$\exists\mathbb R$-hard"开放"；
  可达到指标序列的刻画"重要的结构开放问题"；完备族的计算方法"未实现"；无穷因子论证的形式化"可取但非必需"。

## 2. 对四个缺口的意见

| 缺口 | 专家意见 |
|---|---|
| **G-1 复杂度** | 不建议现在声称任一方向。建议先查：$(5b)$ 是否在增广族的**不可约分支上一般成立**（generic）。给出 Nullstellensatz 型引理：$X\cap\{R\ne0\}\ne\varnothing\iff R\notin\sqrt I$（有限多个 $R_k$ 时取并）；**若 $X$ 不可约**，则要么退化恒成立、要么补集是稠密开集 ⟹ 一个点即可。**首要建议：研究完备增广族的不可约性**。另：铅笔补全理论（Dodig–Stošić 2010 等）有相关结构定理，但**没有**复杂度定理；$\exists\mathbb R$-hardness 先缓，难点是"不产生假阳性"（要控制所有图卡与所有增广） |
| **G-2 编码规模** | 先把输入模型定为**有理数**（$\mathbb Q$）；det 的比特界 $k!2^{k\tau}$；用**无除法算术电路**表示行列式（每门一个辅助变量、方程次数 $\le2$）；建议把"多项式编码规模"写成一条**独立命题**（四项：中间量界、电路规模、常数比特、等价性）；参考 Schaefer–Cardinal–Miltzow 2024 |
| **G-3 指标序列** | 认为这是**最有意思的剩余结构问题**。给出反例说明一般 descriptor 铅笔的聚合数据不决定序列（$A$ 为 4 阶幂零 Jordan，$B_1$ vs $B_2$：$\kappa=(3,1)$ vs $(2,2)$），但**有资格说明**我们的类更受限、故不构成反例。建议分两步：**定理 A**（聚合限制：找所有普适不等式）、**定理 B**（可实现性）。核心工具见 §3 |
| **G-4 完备族** | 建议四模块架构：A 参数化（必须完备，否则否定结果无意义）、B 构造 descriptor 并独立核对 $F=E\Lambda^{\mathsf T}$ 与 $[E\ B]$ 满行秩、C Toeplitz 指标计算、D 搜索与验证（枚举 / 随机 / 符号 / 消元 / Gröbner）；随机采样只用于发现规律。给出应记录的数据表（$q,p,h$、$s$、图卡、$\Theta$、完整序列、$d_{\rm fin}$、$\nu_0..\nu_s$、(5b)）|

## 3. **新定理（专家 §9，WP1 最高优先）**：单 Toeplitz 矩阵判据

对 $R(\lambda)=[\lambda E-F\ \ B]$，块 Toeplitz $T_d$、$\nu_d=\dim\ker T_d$：

$$\nu_d=\sum_{i=1}^{m}\max\{0,d-\varepsilon_i+1\},\qquad
\#\{i:\varepsilon_i=d\}=\nu_d-2\nu_{d-1}+\nu_{d-2},$$

$$\boxed{\ (5b)\iff\nu_s=(s+1)m-s\ },\qquad s=\operatorname{rank}\mathcal L,\ m=q+2p-h .$$

$T_s$ 是 $h(s+2)\times(q+2p)(s+1)$ 的常数矩阵 ⟹ **判 $(5b)$ 不需要 Smith 形**。

**本项目已落地**：[proof/toeplitz_criterion](../../proof/toeplitz_criterion/README.md)
（陈述+证明+[已证-纸面]）与实现 [tools/verification/toeplitz_criterion.py](../../tools/verification/toeplitz_criterion.py)，
与 Smith 路径**交叉验证 66/66**（序列与判据都一致）。

## 4. 对问题 4（B.7 是否需 Lean）

**纸面证明足够**（前提：局部行列式因子论证写严谨）。专家给出更干净的局部环证明：
$P(\mu)=[L;\ \mu G]$（$G=[CA;C]$，$\ell=\operatorname{rank}L$），在 $\mathcal O=\mathbb C[\mu]_{(\mu)}$ 上
$$v_\mu(\Delta_k(P))=\max\{0,k-\ell\},\qquad 1\le k\le h,$$
再由 $\sum_{i\le k}v_\mu(d_i)=v_\mu(\Delta_k)$ 得 $v_\mu(d_i)=0\ (i\le\ell)$、$=1\ (i>\ell)$ ⟹ $h-\ell$ 个一次因子。
建议若要形式化，优先这五条引理（第 4 条"达到下界"是最关键的问题相关步骤）。

## 5. 其他提醒（§8）

1. **术语**：descriptor 文献里"可控性指标 / 无穷可控性指标 / 列最小指标 / 右 Kronecker 指标"用法不统一
   ⟹ 应**用多项式零模显式定义**我们用的量，再说"它们是 system pencil 的右最小指标"。
2. **不要把"和条件"当成完整的指标赋值问题**：我们的目标是**受约束的可控性指标和**可实现问题；
   和可能比整序列容易（§3 的公式正好支持）。
3. **最小阶族 vs 固定阶族**是两个不同问题（$\exists\mathcal L\in\mathfrak F_{q_0}$ vs $\mathfrak F_q$），
   复杂度不必相同，论文里要分开。
4. **非单调性**的算法后果（不能二分、不能假设可加一行），但不同阶之间仍可能有不等式联系。

## 6. "可以发表"与"不要声称"（§11）

**可写进论文**（7 条）：常数秩/行列式因子/无有限初等因子的等价；$(5a)$ 下的 $Q_L$ 因子化；右最小指标全为 $0$；
无穷因子全为一次；$\sum\varepsilon=\operatorname{rank}\mathcal L-d_{\rm fin}$；左指标的 descriptor 解释；
固定增广下的多项式可判性。

**不要声称**（6 条）：$\mathrm{DEC}(q)$ 是 NP-hard；是 $\exists\mathbb R$-complete；可达到序列由聚合维数决定；
满足和条件的每个划分都可实现；完备族已被穷尽；有多项式规模编码就等于有多项式时间算法。

## 7. 专家建议的下一阶段（WP1–WP4，按序）

1. **WP1**：Toeplitz 判据的严格证明 + 实现 + 与 Smith 交叉验证 + 序列恢复 ← **本轮已完成**
2. **WP2**：增广族的几何（显式参数化、维数、**不可约性**、退化簇、generic vs 例外）
3. **WP3**：指标序列分类（必要不等式、与补全理论对比、反例、受限类的可实现定理）
4. **WP4**（长期）：复杂度（完整比特规模的 ETR 编码；特例族的多项式算法或硬度归约）

**§12 具体六步**：(1) 严格证明 Toeplitz 判据 ✅；(2) 实现并与 Smith 对比 ✅；
(3) 用**完整序列**（不是聚合数据）重新分析 140 个可行铅笔；(4) 判断同一固定 $(A,C,L_0,q)$ 内是否出现不同序列；
(5) 研究最小阶族的不可约性；(6) 完成 ETR 的系数比特规模证明。
专家强调 **(4) 是最重要的实验**。

## 8. 文献阅读顺序（专家 §11.4）

Dodig–Stošić (2010) → Baragaña–Zaballa (1990) → Dodig (2008) I/II → Loiseau et al. (1998) →
Herrera–Mondié (2001) → Bunse-Gerstner et al. (1999) → Schaefer–Cardinal–Miltzow (2024)。
**注意**：这些文献解决的是**相关结构**问题，**没有**解决我们的 $\mathrm{DEC}(q)$ 的复杂度。
