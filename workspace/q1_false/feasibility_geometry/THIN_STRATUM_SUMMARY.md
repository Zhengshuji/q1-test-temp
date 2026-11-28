# 薄层结构小结（801–803）

> 2026-11-28。把这一阶段关于"薄层（$d'+t-k<a<d'$）"的结果整理成一份可交接的小结。
> Paper V 的正文与 Lean 在 artifact 仓库 `q1-functional-observer`；本文件只记研究侧的结构与状态。

## 一、问题

固定 $U$（$U=\operatorname{row}H$，$d'=\operatorname{rank}H$）、$T$（$\dim T=t$）、$Z''$，记 $a=\dim(U\cap T)$、$S=T\cap U$。

- **相容**：$UZ''\subseteq U+T$（等价于纤维 $\mathcal F_U\ne\varnothing$）；
- **可行**：存在 $G'\in\mathcal F_U$ 使命题 V 的判据通过（$\gcd$ 次数为 0）；
- **薄层**：$d'+t-k<a<d'$——相容不自动成立，且 $a$ 小于压缩秩（后者是判据的前提）。

**THIN-FEAS**：给定 $(Z'',T,U_0)$，是否存在薄层中的 $U$ 既相容又可行？

## 二、已证

| 结论 | 表述 | 出处 / 验证 |
|---|---|---|
| **$\rho$ 判据**（充分方向待重审） | 若某 $\lambda_0$ 使 $\rho(\lambda_0)<d'$，802 的证明称 $U$ 坏；但证明把 $G'$ 的行当作落在 $S=T\cap U$ 里，一般纤维还有 $T/S$ 分量，故该方向未证 | 802；806 指出证明缺口 |
| **谱形式（仅充分，必要性被 806 否定）** | $\rho(\lambda_0)<d'$ $\Rightarrow$ 坏；反之不成立：806 的严格薄层反例中坏、但 $\rho(0)=\rho(1)=d'$ | 802/803 的 $\Leftarrow$；反例 [806](attempts/806_rho_criterion_not_necessary.md)，证书 `thin_rho_gap.py` |
| **核形式（必要）** | $U$ 坏 $\Rightarrow$ 存在特征值使 $U\cap\ker(\lambda I-Z'')\ne0$；对偶地，与全部特征空间平凡相交 ⟹ 可行 | 803；一般幂等 3×36 点全部吻合 |
| **幂等情形的充要条件**（$a=1,d'=2$） | **已被 806 反例否定**：$P=\operatorname{diag}(0,0,1,0)$、$U=\operatorname{span}\{e_1,e_2+e_3\}$ 时两个包含都不成立，但 $U$ 坏 | 803 原命题 + 806 反例 |
| **坐标投影族的整层谓词**（任意 $k$） | $Z''=\operatorname{diag}(1_S)$ 时薄层整层坏 $\iff[2\in S]=[3\in S]$ | 803；$k=4$ 16/16、$k=5$ 32/32 |
| **$\lambda_0=0$ 的充分条件** | $UZ''\subseteq T\cap U$ 且 $a<d'$ ⟹ 一致坏（$\lambda_0=0$） | 802 |
| **$a=2$ 的判据验证（强）** | 32 个坐标幂等里有 8 个混合配置（$5\in S$），8×16 = 128 个相容点上谱形式判据 128/128 全中，同时覆盖坏点与可行点 | 803 |
| **可实现性两条约束** | $t\le c-\operatorname{rank}(CN_2)$、$t\le c/2$（$c=n-k$）；故 $t=2,k=4$ 需 $n\ge8$ | 801 |
| **交数形式判据（任意 $a$）** | $U$ 坏 $\iff\exists\lambda\in\operatorname{spec}(Z'')$：$\dim S+[d'-\dim(U\cap K_\lambda)]-\dim(S\cap U(\lambda I-Z''))<d'$，$K_\lambda=\ker(\lambda I-Z'')$（谱形式 + 维数记账） | 803；$a=2,d'=3$ 两幂等 48/48 |
| **全局闭性：否**（反例） | 坏集在整条 $\mathrm{Gr}(d',k)$ 上**不闭**：$a=1$ 层整层坏，极限点 $U=T$（$a=2$）可行（显式 $G'$，gcd 次数 $0$） | 804；`thin_boundary_limit.py` |
| **$C_a$ 可约，分支数无常数界** | $T=0,a=0,Z''=\operatorname{diag}(1,\dots,k)$ 时 $C_a$ 恰是 $\binom{k}{d'}$ 个坐标子空间，薄层条件成立 | 805；线性代数内核 Lean：`DiagonalComponents.lean` |
| **商空间最大秩判据（[已证-纸面] + [Lean]）** | $\max_{G\in G_0+S^q}\operatorname{rank}P_G(\lambda)=a+\operatorname{rank}(\pi_S P_0(\lambda))$，故固定 $\lambda$ 整纤维坏 $\iff\operatorname{rank}(\pi_S P_0(\lambda))<d'-a$；只用线性代数 | 806；Lean：`QuotientRank.lean`（抽象形式，矩阵实例化待做） |
| **余维 1（$a=d'-1$）线性化** | 条件于 Theorem 13：$U$ 坏 $\iff\exists\lambda:\pi_S(\lambda H-HZ''-G_0)=0$；故硬度只能来自 $a\le d'-2$ | 808 |

其中 $\rho(\lambda)=\dim\operatorname{span}\bigl(S,\{\lambda H_i-H_iZ''\}\bigr)$，$S=T\cap U$。

> **2026-11-29 注（806）**：表中"幂等情形的充要条件""坐标投影族谓词""$a=2$ 的判据验证""交数形式判据"
> 都依赖谱形式的**必要性**；806 的严格薄层反例表明必要性不成立。它们的数据与充分方向仍有效，
> 但"充要"表述在重审前不可用。

## 三、有强证据但未证

| 观察 | 证据 | 缺口 |
|---|---|---|
| 薄层可以**整层坏**、**整层可行**、**混合** | 20 个 $Z''$ × 36 个相容图卡点 | 只有网格，"整层"未对一般 $Z''$ 符号化 |
| 一般幂等下"可行但交特征空间"大量存在（27/30） | 3 个幂等 × 36 点 | 已由幂等充要条件解释：交只让秩可能掉，掉到 $S$ 才是坏 |

## 四、开放的，以及一条已排除的路

1. **坐标投影族不足以承载硬度（已排除）**：该族的整层谓词只是"两位相等"，常数时间可判。原因具体——
   相容性把自由坐标的隶属位全钉在 $[3\in S]$ 上，只剩一个非自由坐标提供信息。于是 hardness 必须让
   $Z''$ 的特征空间是**一般子空间**。
2. **$a\ge2$ 的充要条件**：**已由 803 的交数形式给出**（谱形式的直接改写，$a=2$ 上 48/48）；
    剩下的是这个"两个交维数"判据在整层判定上的组合复杂度，而不是判据本身。
3. **THIN-FEAS 的复杂度**：可判定（代数闭域的量词消去）；**XP 未证**——803 的一般点论证
   检验的是 $S_a$ 而不是 $C_a$（[805](attempts/805_thin_generic_point_gap.md)）。
   $C_a$ 可约且分支数无常数界（$T=0$ 时 $\binom{k}{d'}$ 个分支），逐分支枚举在 $k$ 上指数。
   NP-hard 与多项式都未定。
4. **位复杂度**：所有判据的位代价未做。

## 五、脚本索引

| 脚本 | 作用 |
|---|---|
| `thin_stratum_probe.py` | 最小薄层实例的判据计算 |
| `thin_realise.py` | 该实例的 $n=8$ 可实现化（$(A,C,L_0)$） |
| `thin_scan_allbad.py` | 20 个 $Z''$ × 36 点的整层坏/可行分类 |
| `thin_perturb3.py` | **修正建模**（$U=\operatorname{row}H$）后的扰动扫描 |
| `thin_clean_bad.py` | 干净判据 $UZ''\subseteq T\cap U$ 的检验 |
| `thin_dim_criterion.py` | $\rho$ 判据的数值检验 |
| `thin_rho_criterion.py` | 有限形式（$[S;\lambda H-HZ'']$ 子式 gcd）的检验 |
| `thin_a2_test.py` | $a=2$ 的检验 |
| `thin_projection.py` / `thin_proj_predicate.py` | 坐标投影族与谱谓词（384/384） |
| `thin_jordan_test.py` | 分块若尔当族的核形式检验 |
| `thin_k5_predicate.py` | 投影族谓词在 $k=5$ 的 32/32 验证 |
| `thin_general_idem.py` | 一般幂等 $Z''$ 的扫描（含左/右零空间修正） |
| `thin_idem_refined.py` | 幂等情形充要条件的 108/108 验证 |
| `thin_generic_gap.py` | 803 一般点论证的证书：$C_a$ 真闭、$S_a$ 的一般点不相容 |

## 六、一处必须记住的建模纪律

**变 $U$ 时必须同时重建 $H$（使 $U=\operatorname{row}H$）**。801 曾因只变 $U$ 而固定 $H$ 得出错误结论，
症状是与定理 2 矛盾的 `EMPTY FIBRE`。已更正（见 801 的"更正"一节）。

## 七、第二条教训：行向量作用的核是**左**零空间

`thin_general_idem.py` 曾用 `P.nullspace()` 当 $\ker P$，那是列作用 $Px=0$ 的核；行向量作用的核是
$P^{\mathsf T}$ 的零空间。这个约定错误一度被误读成"核形式被反例推翻"，改用左零空间后冲突消失
（见 803 的"冲突已查明"一节）。

## 八、阶段结论（2026-11-28）

薄层这条线到此可以**收束**：判据从"扫纤维/采样图卡"压到**有限个特征值上的秩（交维数）条件**，
其中

- **已证**：谱形式（含 Lean 内核）、核形式（必要）、幂等充要（$a=1$）、交数形式（任意 $a$）、
  投影族整层谓词（任意 $k$）、可实现性两条约束；
- **验证充分**：$a=1$ 的 384/384、$k=5$ 的 32/32、一般幂等的 108/108、$a=2$ 的 128/128 与 48/48；
- **已答（否）**：坏集的全局闭性——804 的反例（$a=1$ 层整层坏，极限点 $U=T$ 可行）；
- **已排除**：坐标投影族不能承载硬度（谓词只是"两位相等"）；
- **未完成**：THIN-FEAS 的复杂度、位复杂度。

> **2026-11-28 注**：全局闭性既然为否，原先"补 $a\ge2$ 充要条件再转 Paper V 整体闭性"的两选项
> 只剩前者；Paper V §VI(E) 应改写为"answered negatively"（804 的 tex 片段已备）。
