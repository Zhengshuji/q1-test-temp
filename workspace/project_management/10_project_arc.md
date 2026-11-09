# 10 · 项目是怎么走到这里的：三次换坐标与一条归约链

> 本文不是日志，而是**结构叙事**：项目如何从"找 $q_{\min}$ 的闭式"走到三次压缩，
> 再到文献解决刻画之后的复杂度/gadget 阶段。
> 关键证明都给了链接；等级沿用项目惯例（M/F 与 `[已证]`/`[Lean]`/`[精确验证]`）。
> 相关入口：[docs/02](../../docs/02_theorems_proven.md)、[docs/05 Q9](../../docs/05_open_questions.md)、[proof/README](../../proof/README.md)。

---

## 0. 一页图

```
q1（∃Θ 的判定复杂度）
 └─ 固定 q/ω：rank H=ω，ker H ⊆ ker H_A
      ├─ (5a)：行空间包含 / 行列式门
      ├─ (5b)：块判据 / 特征空间单射
      ├─ 低 c：c=0, 1, 2 的分类；一般 c 的分量界
      └─ 2026-11 前沿：
           ├─ 一致谱（过滤链 + 单位子式）
           ├─ 条件乘法门 det = ad − bc
           └─ anchored 固定枢轴门（开放）
```


**一句话**：项目的主线不是"算更多的例子"，而是**三次压缩**——把 $R$ 压成 $(H,H_A)$，
把 $(H,H_A)$ 压成 $W$ 上的 $Z$，把 $S$ 压成 incidence 空间。文献解决刻画后，
剩下的不是"再证一遍刻画"，而是 $\exists\Theta$ 的复杂度与可编码性。

---

## 1. 起点：公式时代及其失败

问题本身是（[docs/00](../../docs/00_problem.md)）：

$$(5a)\ \operatorname{rank}[LA;L;CA;C]=\operatorname{rank}[L;CA;C],\qquad
(5b)\ \operatorname{rank}[\lambda L-LA;CA;C]=\operatorname{rank}[L;CA;C]\ \forall\lambda .$$

最早的直觉是 $q_{\min}$ 由少数不变量决定，于是有四个闭式：

| 闭式 | 结果 |
|---|---|
| $q_{\min}=\dim V+1$（$V=\langle S\rangle_{A'}$）| 被 $n=5$ 反例推翻 |
| $q_{\min}=d+\max(c_0,1)$ | 被三份证书推翻 |
| $q_{\min}=\max(r+\varepsilon,\rho^*+1)$ | 被一族反例推翻 |
| $F_3:\max(r+\varepsilon,\rho^*+\max(c_0,1))$ | 被 $n=4$ 反例推翻 |

全部收在 [proof/refuted/README.md](../../proof/refuted/README.md)。**这一步的收获不是公式，而是结构判断**：
$q_{\min}$ 不是少数不变量的函数；可行集是**按 $\omega=\operatorname{rank}H$ 分层的并**。
于是策略从"求闭式"变成"固定一层，研究这一层"。

---

## 2. 第一次压缩：$R\mapsto(H,H_A)$

固定 $\omega$ 后，令

$$K=\ker[C;CA],\qquad k=\dim K,\qquad N_K\ \text{为基},$$

$$H=LN_K,\qquad H_A=LAN_K .$$

这一步把 $R$ 的 $m=q-r$ 行压进两个 $q\times k$ 矩阵。两个条件变成：

- $(5a)$：存在 $\Lambda,G_0,G_1$ 使 $LA=\Lambda L+G_0C+G_1CA$，等价于
  $\ker(L,C,CA)\subseteq\ker(LA)$（[B.17](../../proof/B.17/README.md) 的分解形式）；
- $(5b)$：$\lambda H-H_A$ 的 $\omega$-子式没有公根（[B.8](../../proof/B.8/README.md)、
  [B.24](../../proof/B.24/README.md)）。

关键是 $H$ 与 $H_A$ 的**核包含**：

$$\ker H\subseteq\ker H_A .$$

它保证诱导映射

$$Z:W=\operatorname{im}H\longrightarrow\mathbb C^q,\qquad Z(Hx)=H_Ax$$

是良定义的。选 $\mathbb C^q=W\oplus W'$，写
$$Z=(A_W;B_\perp),\qquad A_W\in\mathbb C^{\omega\times\omega},\quad B_\perp\in\mathbb C^{(q-\omega)\times\omega},$$
得到**块判据**（[B.24](../../proof/B.24/README.md)）：

$$\boxed{\text{bad}\iff\exists\,0\ne y\in\ker B_\perp,\ A_Wy\in\mathbb C y .}$$

用一句话说：**$(5a)$ 是"定义域"条件，$(5b)$ 是"$Z$ 在 $W$ 上没有部分特征向量"**。
这一步把秩条件、特征值、行列式串成了一条线。

---

## 3. 第二次压缩：$(H,H_A)\mapsto Z$，坏 = 闭集 + gcd

在固定秩层（$\operatorname{rank}H=\omega$、$\ker H\subseteq\ker H_A$）上，坏集

$$\mathcal B=\{(\sigma,R):\exists\lambda,\ \operatorname{rank}(\lambda H-H_A)<\omega\}$$

是**闭**的：把 $\lambda$ 齐次化到 $\mathbb P^1$，无穷远处矩阵为 $H$、秩恰为 $\omega$，
投影 $\mathbb P^1$ 紧合（[B.24](../../proof/B.24/README.md) 的闭性定理）。于是：

> 每个不可约分量上，要么全坏，要么好点 Zariski 开稠密；由 $\mathbb C(X)$ 上 $\omega$-子式的
> **generic determinant divisor** 判定（[B.24](../../proof/B.24/README.md) 定理 A）。

这一步把"逐点找 $R$"变成了"在函数域上算一个 gcd"。B.8 的 gcd 判据、B.24 的闭性/定理 A，
都在这里接上。

---

## 4. 复杂度地图（2026-11-09 更新）

### 4.1 文献已经解决的部分

2026-09 的两篇论文（Fernando）给出了**逐阶完整刻画**：存在性、阶谱、每阶充要条件、
最小阶 = 最小谱可行阶，以及构造。项目不再重证这些；见 [docs/07](../../docs/07_literature_review.md)。
唯一还开放的是
$$\exists\Theta\ \text{（图卡}\times\text{半代数）的判定复杂度},$$
即 $q1$。

### 4.2 项目保留的复杂度结果

| 结果 | 状态 | 位置 |
|---|---|---|
| $\mathrm{DEC}(q)\in\exists\mathbb R$（原铅笔证书）| M3 | [proof/dec_q_existsR](../../proof/dec_q_existsR/README.md) |
| $k=\omega$ 的 RP 上界（条件性）| M2 | [attempts/101](../../workspace/augmentation_family/attempts/101_rp_k_omega.md) |
| 块判据（坏 $\iff$ 部分特征向量）| M3 | [B.24](../../proof/B.24/README.md)、[attempts/191](../../workspace/augmentation_family/attempts/191_c1_pencil_criterion.md) |

旧的“三个角”（$k=\omega$ 的 RP、$q=\omega+1$ 的行列式、自由区/约束区）仍是工具，
但已不是当前前沿：$q=\omega+1$ 的行列式判据被 191 的**特征空间单射**判据统一，
自由区/约束区的结论见 [attempts/102](../../workspace/augmentation_family/attempts/102_free_fibre_criterion.md)、
[attempts/103](../../workspace/augmentation_family/attempts/103_constrained_all_bad_proof.md)（历史）。

---

## 5. 低 $c$ 分类：结构基础

固定 $\omega$ 后的第一层结构是 $c=k-\omega=\dim\ker H$：

- **$c=0$ 不可能**：$H$ 方阵可逆时 $\det P$ 是非常数多项式，必有根（[attempts/186](../../workspace/augmentation_family/attempts/186_61_verdict_implementation.md)）。
- **$c=1$ 二分**：$W_L\subseteq D$ 时超平面引理 + 特征线给出不可行（[182](../../workspace/augmentation_family/attempts/182_c1_infeasibility_lemma.md)/[183](../../workspace/augmentation_family/attempts/183_c1_eigenlines.md)）；
  $W_L\not\subseteq D$ 时可容许真空（[188](../../workspace/augmentation_family/attempts/188_c1_outside_D.md)），
  但铅笔可结构性地坏；外点的空/非空仍开放（[193](../../workspace/augmentation_family/attempts/193_c1_O2_reduction.md)）。
- **$c=2$ 的 forced-plane 判据**：逐行 $b_i$ 被 forced 0 $\iff$ $e_b\in\operatorname{rowspace}(\mathrm{Des}_i)$；
  两个测试实例 16/21 在 $\mathsf P_{\mathrm{ind}}$ 下**全 $q$ 不可行**（[184](../../workspace/augmentation_family/attempts/184_q4_excluded.md)、
  [185](../../workspace/augmentation_family/attempts/185_seeds_infeasible_all_q.md)）。
- **求解器**：四层（几何 / 压缩行 / 提升 / 谱），精确证书，三态输出（[180](../../workspace/augmentation_family/attempts/180_uniform_stratum_solver.md)）。
- **一般 $c$ 的分量界**：不变部分用循环向量（[149](../../workspace/augmentation_family/attempts/149_general_c_component_bound.md)），
  非不变部分归到 $B_{u,v}$ 的 Bézout 界（[171](../../workspace/augmentation_family/attempts/171_Buv_rank_strata.md)）；
  $c=3$ 的严格化见 [157](../../workspace/augmentation_family/attempts/157_existsR_checklist_audit.md)–[159](../../workspace/augmentation_family/attempts/159_c3_component_bound_corrected.md)。

这一层的结论是**可计算的/结构性的**：低 $c$ 的几何可以精确描述；它不直接给 $q1$ 的复杂度，
但为 gadget 设计提供了“哪些核/提升可行”的约束。

---

## 6. 刚性与 gadget 阶段（2026-11）

文献解决刻画之后，项目的主线转向**硬度/表达力**：

### 6.1 铅笔判据与小算法

- O1 块判据：坏 $\iff$ $A_*$ 的某个特征向量被 $B_*$ 吞掉；正确表述是
  $\ker(A_*-\lambda I)\cap\ker B_*=\{0\}\ \forall\lambda$（[191](../../workspace/augmentation_family/attempts/191_c1_pencil_criterion.md)，
  专家 62 号更正了“可对角化 $\Rightarrow$ 好”的错误）；
- 固定候选上的 gcd/块算法（[192](../../workspace/augmentation_family/attempts/192_c1_pencil_block_algorithm.md)）。

### 6.2 刚性

- **全局刚性**：$A(K_0)\subseteq K_0$ 且 $\omega>0$ $\Rightarrow$ 不可行
  （[203](../../workspace/augmentation_family/attempts/203_invariance_theorem.md)、[205](../../workspace/augmentation_family/attempts/205_AinvK0_impossible.md)）；
- **局部泄漏**：$A(V)\subseteq K_0$ 只迫使 $A(V)\subseteq V$，**不**导致铅笔坏；
  seed 10 是反例（[210](../../workspace/augmentation_family/attempts/210_local_leakage_correction.md)）；
- 217 的“$\omega=2,q=3$ 不可能”已被专家 10 维族推翻（[228](../../workspace/augmentation_family/attempts/228_68_69_verdict.md)、
  [R22](../../proof/refuted/README.md)）：固定 $L_0$ 的变量核可以存在。

### 6.3 一致谱与提升

- 过滤链 + **单位子式**：$\operatorname{rank}P_X(\lambda)=\omega$ 对所有 $X,\lambda$
  （[215](../../workspace/augmentation_family/attempts/215_67_verdict_uniform_spectral.md)）；
- 固定核 + 提升方向的可行族（[224](../../workspace/augmentation_family/attempts/224_fixed_kernel_lift_family.md)），
  但提升参数是开条件，不能编码算术（[225](../../workspace/augmentation_family/attempts/225_lift_params_cannot_encode.md)）。

### 6.4 乘法门的尝试与撤回

- **reduced 行列式恒等式**：只取 $lA$ 的矩阵 $M=[lA;L_0;l;CA;C]$ 上 $\det M=ad-bc$
  （[234](../../workspace/augmentation_family/attempts/234_explicit_gate.md)）。
- **但完整 $(5a)$ 需要两行** $L_0A$ 与 $lA$；补上 $L_0A$ 后，该实例
  $(5a)\iff b=0,\ d=0,\ c\ne0$，而 $(5b)$ 的极大子式
  $\Delta=c(\lambda^2-\lambda-1)$ 恒有复根 ⇒ **该实例没有可行 $L$**
  （[239](../../workspace/augmentation_family/attempts/239_72_missing_L0A.md)、[R23](../../proof/refuted/README.md)）。
- 所以“条件门/边界见证”结论作废；正确的目标是：从**完整 6 行** $(5a)$ 出发，
  做恒定 $\operatorname{rank}M_0$ + 两行包含 + Schur 残差。

---

## 7. 当前前沿（2026-11-09）

1. **anchored 固定枢轴门**：需要 $\det\begin{bmatrix}1&x\\y&z\end{bmatrix}=z-xy$，
   且两行 $L_0A,lA$ 都在 $\operatorname{row}M_0$ 中；其中 $1$ 由输入固定、$\operatorname{rank}M_0$ 恒定、$(5b)$ 用单位子式守卫；
   本地尝试（$L_0=e_1+e_3$ 恒定秩、对角 $A$、500 例搜索）都失败
   （[238](../../workspace/augmentation_family/attempts/238_anchored_pivot_attempts.md)），已向专家发 72 号请求。
2. **soundness/completeness**：所有可行 $L$ 都要解码；$(0,0,1,1,0)$ 边界见证说明
   “强迫 $\operatorname{rank}H=2$”不够。
3. **谱守卫与门的组合**：guard 不能把 $(5a)$ 的行空间饱和。
4. **$q1$ 仍开放**：没有硬度归约，也没有多项式算法；$\exists\mathbb R$ 上界是目前的“位置”结果。

---

## 8. 更正表（更新到 2026-11-09）

| 旧说法 | 更正 | 影响 |
|---|---|---|
| $q_{\min}=4$（$n=5$ 约束例）| $q_{\min}=2$ | 层 $\ne$ 阶；$q_{\min}$ 要对 $\omega$ 取并 |
| “可对角化 $\Rightarrow$ 铅笔好” | 特征空间单射判据 | 191 的错误；非对角化分支删除 |
| 局部泄漏 $\Rightarrow$ 不可行 | 只给 $A(V)\subseteq V$；seed 10 反例 | 210；不变子空间 gadget 未死 |
| 65/213 的“模板不一致” | 模板成立（$LAN$ 行列作用混淆） | 214 |
| $\omega=2,q=3$ 不可能 | 专家 10 维族，所有 $t$ 可行 | 217 撤回（R22） |
| no-drop 不能编码秩一 | 234 的否证无效（漏 $L_0A$，239）| 233 恢复为未决猜想 |
| 234 的 $(5b)$ 自动 | 两个反例 + 精确参数条件 | 237 |
| reduced $\det M=ad-bc$ 是观测器门 | 漏 $L_0A$；补上后实例无可行 $L$ | 239、R23 |

---

## 9. 状态与阅读顺序

| 层 | 状态 | 位置 |
|---|---|---|
| 刻画（存在性、阶谱）| 文献已解决 | [docs/07](../../docs/07_literature_review.md) |
| 块判据/闭性/定理 A | M3 | [B.24](../../proof/B.24/README.md) |
| $\exists\mathbb R$ 上界 | M3 | [proof/dec_q_existsR](../../proof/dec_q_existsR/README.md) |
| 低 $c$ 分类 | M2 | [182](../../workspace/augmentation_family/attempts/182_c1_infeasibility_lemma.md)–[185](../../workspace/augmentation_family/attempts/185_seeds_infeasible_all_q.md) |
| 全局/局部刚性 | M2/M3 | [205](../../workspace/augmentation_family/attempts/205_AinvK0_impossible.md)、[210](../../workspace/augmentation_family/attempts/210_local_leakage_correction.md) |
| 一致谱引理 | M2 | [215](../../workspace/augmentation_family/attempts/215_67_verdict_uniform_spectral.md) |
| 条件乘法门 | M2（条件）| [234](../../workspace/augmentation_family/attempts/234_explicit_gate.md)、[237](../../workspace/augmentation_family/attempts/237_71_verdict.md) |
| anchored 门 | 开放 | [72](../../workspace/for_expert/archive/72_conditional_gate_anchored_request.md) |
| $q1$ | 开放 | [docs/05](../../docs/05_open_questions.md) |

**建议阅读顺序**：先读 §0–§3（三次压缩），再读 B.24 与 $\exists\mathbb R$ 证书；
然后读 §5（低 $c$ 结构）与 §6（刚性/gadget）；最后读 §7 与 72 号（当前前沿）。
旧的 §4 三角、§5 incidence 细节、§6 一般分层、§6.5 向量丛是历史工具，
需要时再按 [attempts/](../../workspace/augmentation_family/attempts/) 目录检索。
