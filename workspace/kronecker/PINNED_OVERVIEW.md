# Kronecker / PINNED 方向总览

> **状态（2026-12-01）**：主链已完成**内部纸面复核**（纸面 §1–§7 + 几何/位复杂度收尾 + 自审记录），
> 验收口径为**作者内部闭合审查**（外部独立审查是额外学术保障，不是定稿前提）。
> Lean 覆盖代数/组合核心（14 个模块，`lake build MyProof` 9142 jobs exit 0），
> 不覆盖几何与位复杂度。原始行满秩模型的内部审定结论为 $q1\in P$。

本文是方向总览与索引；具体论证以各专题文档为准，本文不重复证明。

---

## 1. 问题与定位

**原始问题（q1）**：给定有理矩阵 $(A,C,L_0)$，记 $r_0$ 为 $L_0$ 的行数。求最小总阶 $q\in[r_0,n]$，使存在 $q-r_0$ 行的 $R$，令 $\mathcal L=[L_0;R]$ 满足 $\operatorname{rank}\mathcal L=q$ 以及

$$
(5a)\ \operatorname{rank}[\mathcal LA;\mathcal L;CA;C]=\operatorname{rank}[\mathcal L;CA;C],\qquad
(5b)\ \operatorname{rank}[\lambda\mathcal L-\mathcal LA;CA;C]=\operatorname{rank}[\mathcal L;CA;C]\ \ \forall\lambda\in\mathbb C .
$$

q1 问：计算 $q_{\min}$ 是否 NP-hard。

**本方向的定位**：§2–§6 先在 Paper I／II 的行槽模型中求全部可达压缩维数和最小阶见证；§7 用双边提升区间接回原始 q1 的行满秩约定。候选结论覆盖给定总阶的 DEC、最小总阶 OPT 和返回有理自由行的 FIND。
Paper I／II 已解决“刻画、阶谱、逐阶充要、构造”；本条线研究的是**判定复杂度**。

**范围边界（重要）**：`workspace/q1_false/feasibility_geometry/`（845 等）是**独立的投影空间研究线**
（指定投影空间 $U$ 的相容性与可控性，必要条件路线），**不进入本主链**。
主证明直接从行对铅笔进入右块与子丛，不调用 845 的商不变判据。

---

## 2. 主定理（内部纸面复核通过）

> 在上述行槽模型中，DEC、OPT、FIND 均可在确定性多项式位时间内完成。
> FIND 有解时输出最小阶和有理自由行矩阵 $R$，其总位长为输入位长 $\mathcal L$ 的多项式；
> 无解时 OPT 返回 $+\infty$，FIND 返回 $\bot$。复设计的可行性与实设计、有理设计相同。

三种阶数约定必须区分（文档中分别处理，不可混用）：

1. **行满秩**：$\operatorname{rank}\mathcal L=q$（原始行恰有 $q$ 个独立行）；
2. **输出独立**：进一步要求 $\operatorname{rank}[C;\mathcal L]=p+q$（固定行模 $\operatorname{row}C$ 独立）；
3. **补零行槽**：允许补零行，只需 $q$ 足够大。

---

## 3. 证明链（按节）

### §2 原始输入压缩与右块提取

两条互相支持的路线：

- **Kronecker 投影论证**：可行 $W$ 的受限铅笔 $\lambda\pi_1-\pi_2$ 在整条复射影直线上满射；
  投影到任一非右块（正则块/左奇异块）后仍满射，而该块在某频率单射 ⟹ 投影后源、目标等维；
  正维时齐次行列式有射影零点，矛盾。故每个可行 $W$ 都在右块和 $W_{\max}$ 中。
- **可观测公式**：$W_{\max}=\rho(\mathcal O)$、$\rho^{-1}(W_{\max})=\mathcal O$，
  块重数 $m_a=d_{a+2}-d_{a+3}$（可观测秩增量）；配合截断核 $\mathscr N_d=\{f:\deg f\le d,\ (\lambda\pi_1-\pi_2)f=0\}$
  的有理商基，恢复标准块坐标。

得到右块源空间 $W_{\max}$ 的有理坐标及 $b+a_\Sigma\le n$，可以检验 $W_0\subseteq W_{\max}$。引入下一节的丛 $E$ 后，源空间识别为 $H^0(E)^*$，目标空间识别为 $H^0(E(-1))^*$。

### §3 用子丛的列表示指定扩张

$E=\bigoplus_i\mathcal O(a_i)$，块态射由同一个齐次多项式作乘法；可行 $W$ 的对偶给出丛映射
$\phi:E\to F$，$H^0(\phi)$、$H^0(\phi(-1))$ 满射 ⟹ $\phi$ 逐点满射、核 $\mathcal K$ 是子丛；
扭转序列给 $H^1(\mathcal K(-1))=0$，分裂定理给 $\mathcal K=\bigoplus_j\mathcal O(e_j)$，$e_j\ge0$。
逆向：$\mathcal K\hookrightarrow E$ 且列处处独立 ⟹ 两次截面满射 ⟹ 对偶后所有射影频率满射。

$$\dim W=a_\Sigma+b-\sum_j(e_j+1).$$

### §4 固定分裂型的全频率判据

对每个标签给允许列空间 $V_e$，一般频率 $g(J)=\dim\sum_{j\in J}E_j(x)$；
Hall 条件 $g(J)\ge|J|$；紧集合 $g(J)=|J|$，对取并、取交都封闭，最大紧集合 $B$ 存在。
判据 =「逐点 Hall」+「$B$ 的一般独立代表处处独立」。

- **必要性**：已存在处处独立列 ⟹ $B$ 列张成秩 $|B|$ 子丛，行列式线丛被平凡化。
- **充分性**：固定通过的 $B$ 列；商掉后对每个非空 $J$ 用严格余量
  $\dim\sum_{j\in J}\bar E_j\ge|J|+1$；一般频率开集上，每个相关支撑的坏参数投影的闭包维数至多为参数维数减一；
  异常频率用逐点 Hall + 取商后独立补齐；好集是非空开集，故有有理点。
  另有**超越次数证明**（`PINNED_SELECTION_PROOF.md`）作独立复核。

三条形式化引理：(i) 共同一般频率；(ii) 商空间维数；(iii) 异常点兼容。

### §5 动态规划与位复杂度

嵌套允许空间下，点值像成旗，子集和 = 最大标签的像；紧集合只能是前缀。可行 ⟺ 每个前缀

$$
c(e_j)\ge j,\qquad g(e_j)=j\Longrightarrow \sum_{i\le j}e_i=D_{\det}(e_j).
$$

状态记录列数、末项、累计次数；同状态可合并；**最大末项压缩**保留全部可达维数。
$D_{\det}$ 用标架的最大子式 gcd 计算（`PINNED_MAX_MINOR_GCD.md` 的商环公式，
$D_{\det}(e)=ge+\deg\delta+v_\infty$），不必实现完整 Smith 算法。

### §6 原始行槽模型的 DEC、OPT、FIND

$q_{\min}=r_0+w_{\min}-s_0$；回溯最小可达状态得到分裂型；
用拟阵交 + gcd 根分支 + 模 Schur 逐层缩小允许列空间（超平面限缩，
`PINNED_HYPERPLANE_RESTRICTION.md`），直到每列成直线；取有理基向量、计算湮灭子空间、
提升 $W/W_0$ 的基，输出原始自由行 $R$。

### §7 两种精确阶数推论

原始行满秩版本先检查固定行独立，再在 DP 的**全部**可达维数 $w$ 中查找 $r_0+w-s_0\le q\le w+\kappa$。下端由提升 $W/W_0$ 的基达到，上端是 $\rho^{-1}(W)$ 的维数，区间内可逐行补到所需维数。固定行独立时，最小总阶与行槽模型相同。精确阶可以有空档，例如输入接口的单右块族在 $n=4$ 时只有 $q=1,4$ 可行，比较 $q_{\min}\le2$ 会给出错误答案。
输出独立版本先检查 $\operatorname{rank}[C;L_0]=p+r_0$，上端把 $\kappa$ 换成 $\kappa-p$；补零行槽只需 $w\le s_0+q-r_0$。
阶谱空档、最大阶及多阶见证复用见 `PINNED_ORIGINAL_DEC.md`。

---

## 4. 证据与分级

### 4.1 纸面（`[已证-纸面]`/候选）

| 文档 | 作用 |
|---|---|
| `PINNED_MAIN_THEOREM.md` | 主定理、§1–§7 证明链、饱和次数直接计算 |
| `PINNED_GEOMETRY_CLOSURE.md` | §3/§4 的展开：右块映射、双向恢复、核丛分裂、坏参数有理参数化、前缀逐向核对 |
| `PINNED_BIT_CLOSURE.md` | 原始输入对齐、有理原语位界、加边子式判定、调用次数与跨轮高度 |
| `PINNED_FIXED_SPLITTING.md` | Hall/Rado 判据、最大紧集、两条充分性证明 |
| `PINNED_SELECTION_PROOF.md` | 选列判据充分性的独立复核（关联集维数） |
| `PINNED_SPLITTING_DP.md` | 前缀条件、最大末项压缩、完备性、$D_{\det}$ 复用 |
| `PINNED_ORIGINAL_DEC.md` | 原始输入到压缩模型的接口、三种阶数约定 |
| `PINNED_RANK_STRATIFICATION.md` | $\delta_j$ 分层、Taylor 秩、模 $f$ Schur 消元 |
| `PINNED_MAX_MINOR_GCD.md` | 最大子式 gcd 商环恒等式、无穷远局部截断 |
| `PINNED_SMITH_BOUND.md` | 矩形 Smith 的位长记账（备选路径） |
| `PINNED_HYPERPLANE_RESTRICTION.md` | 单块超平面引理、$D=0$ 边界、反例 |
| `PINNED_END_TO_END_COMPLEXITY.md` | 六模块规模、四层计数、DEC/OPT/FIND 记账 |
| `PINNED_DEC_AUDIT.md` | 模型边界、原始矩阵交叉验证、复杂度检查 |
| `PINNED_FINAL_AUDIT.md` | **终审清单**：A–F 链、三处已修问题、未闭合项、外部审阅顺序 |
| `PINNED_PAPER_REVIEW.md` | 对主链的自审走查与三处修正记录（**内部审阅，不等于独立复核**） |

曾修复的三处真问题（细节见 `PINNED_FINAL_AUDIT.md` §2）：
① §4/§5 层次混用；② 见证收缩的 $u_s=z u_{s-1}$ 代换失效（改为超平面 + 因子计数，补 $D=0$ 的 $B=\max(1,2D)$）；
③ 查询矩阵 $M_S$ 的维数（$N_0=A+b$ 是系数空间，逐点独立用 $b\times h$ 纤维矩阵）。

### 4.2 Lean（`[Lean]`，14 个模块）

构建：WSL 内 `cd ~/WorkSpace/lean4/MyProof && lake build MyProof`（**9142 jobs，exit 0**）；
仓库内 `tools/lean/check_lean.sh` 的“组 3”会把 `workspace/kronecker/lean/MyProof/Pinned*.lean` 复制进 WSL 并逐个检查。
所有声明只依赖 `propext`、`Classical.choice`、`Quot.sound`。

| 模块 | 覆盖的主要声明 |
|---|---|
| `PinnedLift` | `pinned_lift_iff`（双边提升区间，显式带 $A\le C$、$B\le C$）、`exists_between` |
| `PinnedChains` | 截断核的商同构（接口 2） |
| `PinnedDP` | DP 状态合并、回溯、可达维数 |
| `PinnedMaxLast` | 最大末项压缩 |
| `PinnedHyperplaneUnivariate` / `Multivariate` | 超平面限缩单步（根计数、$B=\max(1,2D)$ 边界） |
| `PinnedHyperplaneRename` | 变量重编号、`finSuccEquiv` 的 eval 对照、原编号显式代入 `exists_slope_subst_ne_zero` |
| `PinnedRankSurplus` | 严格余量、商维数恒等式、`strict_surplus_quotient` |
| `PinnedExceptional` | 取商后仍独立 |
| `PinnedPrefix` / `PinnedPrefixColumns` | 逐点 Hall ⟺ 前缀条件（含同一次数多列） |
| `PinnedOrder` | 阶数区间两端、每个 $q$ 可达、$\kappa-p$ 修正 |
| `PinnedTightSets` | 紧集合对取并/取交封闭、紧集分支商 Hall |
| `PinnedRado` | 必要性、无紧集分支（严格性/非零元/商 Hall/提升/粘合）、紧集分支商 Hall、粘合引理、`optionEquiv`、**`rado`（Hall ⇒ 独立代表，完整强归纳）** |

**Lean 尚未覆盖**：§2 的压缩/Kronecker 提取、§3 的丛论与上同调、
§4 的一般频率/有理参数化、§6 的多轮限缩循环、§7 的见证提升、位复杂度成本模型。

### 4.3 精确验证（`[精确验证]` 单实例 / `[初步验证]` 参数族）

| 脚本 | 内容 |
|---|---|
| `verify_pinned_pipeline.py` | 端到端：可行原始阶数、回溯分裂型、拟阵交/gcd 缩列、返回保留固定行的观测器；另有穷举对照 |
| `verify_pinned_invariants.py` | 6 组 $\delta_j$ vs Smith、34 个最小、代换反例、超平面计数、最大子式恒等式 6 个矩阵 |
| `verify_pinned_direct_dec.py` | 原始坐标对照：归一化图表、Bézout 系数、Gröbner 基；68 项阶数约定、35 个有理见证 |
| `verify_pinned_original.py` | 原始增广矩阵的直接核验 |
| `kronecker_paper_ii_example.py` | Paper II 附录例（$n=8,p=2,r_0=2$）的完整 Kronecker 流水线：$q_{\min}=4$、有理 $R$、$(5a)$ 秩 7=7、$(5b)$ Smith 不变因子全为单位 |

注意：这些是**实例级精确验证**（可被坏输入打挂），参数族的网格/随机采样只能标 `[初步验证]`，不能当证明。

---

## 5. 当前状态（2026-12-01）

| 内容 | 纸面 | Lean |
|---|---|---|
| 原始输入压缩 | 基本完整 | 缺失 |
| 最大可行空间 | 两条证明相互支持 | 缺失 |
| 子丛双向对应 | 基本完整 | 缺失 |
| 固定型选列判据 | 两条充分性证明 | 关键组件已覆盖（余量/独立/前缀/紧集/商 Hall） |
| 前缀判据与 DP | 完整 | 已覆盖 |
| 饱和行列式次数 | 两条计算路线 | 未覆盖 |
| 超平面限缩 | 已修补旧漏洞 | 核心引理已覆盖 |
| 多轮见证恢复 | 基本完整 | 未覆盖 |
| 阶数区间 | 完整 | 已覆盖（含每个 $q$ 可达） |
| 位复杂度 | 完整账本 | 未覆盖 |

**复核范围与后续事项**（`PINNED_FINAL_AUDIT.md` §3）：

1. **内部闭合审查**——逐节结论已登记于终审清单文首
   （外部独立审查是额外学术保障，不是前提）；
2. 定量 $T\le Cn^{17}H_0^2$——待补证（Schur 全矩阵更新等未计入）；定性 $\operatorname{poly}(\mathcal L)$ 已由
   [WITNESS §FIND ∈ FP](PINNED_WITNESS.md) 给出；
3. Storjohann 中间次数界——只影响备选的完整 Smith 路径，主路径已绕开；
4. Lean 缺口——见 §4.2（不影响主定理的纸面成立性，按项目标准 Lean 不是硬门槛）。

---

## 6. 如何复现

### Python 脚本

```bash
python workspace/kronecker/verification/verify_pinned_pipeline.py
python workspace/kronecker/verification/verify_pinned_invariants.py
python workspace/kronecker/verification/verify_pinned_direct_dec.py
python workspace/kronecker/verification/verify_pinned_original.py
python workspace/kronecker/verification/kronecker_paper_ii_example.py
```

通用求解器（JSON 输入、三种阶数约定、DEC/OPT/FIND、Smith 验证）：

```bash
python workspace/kronecker/verification/general_solver/q1_paper2_general.py --self-test
python workspace/kronecker/verification/general_solver/q1_paper2_general.py --example
```

（需要 sympy；全部为有理/整数精确算术。）

### Lean

```bash
# WSL 内
cd ~/WorkSpace/lean4/MyProof
lake build MyProof            # 应 exit 0（当前 9142 jobs）
# 或从仓库源重放
wsl -e bash tools/lean/check_lean.sh
```

### 关键文档入口

- 主定理：`PINNED_MAIN_THEOREM.md`
- 终审清单：`PINNED_FINAL_AUDIT.md`
- 几何/位复杂度收尾：`PINNED_GEOMETRY_CLOSURE.md`、`PINNED_BIT_CLOSURE.md`
- 自审记录：`PINNED_PAPER_REVIEW.md`
- 具体专题：见 §4.1 表

---

## 7. 术语

- **行槽模型**：以行对 $(L_0,R)$ 的行数 $q$ 为阶的行空间模型；与 Paper I／II 的记号一致。
- **右块**：Kronecker 标准形中与右最小指标 $a_i$ 对应的块 $\mathcal O(a_i)$；$W_{\max}$ 是全部右块之和。
- **$g,c,D_{\det}$**：一般频率秩、全频率最小秩、饱和子丛的行列式次数。
- **紧集合**：$g(J)=|J|$ 的标签集；最大紧集合记为 $B$。
- **DEC/OPT/FIND**：判定给定阶、求最小阶、恢复有理见证。

---

> **边界说明**：`workspace/q1_false/feasibility_geometry/`（845、$R_T$-relative、$C_a$、$R_T^\infty$ 等）
> 是独立的投影空间研究线，不属于本主链；本总览不包含它。
