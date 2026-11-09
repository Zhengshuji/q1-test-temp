# 项目现状（一页纸）

> **更新**：2026-11-10。**定位**：本文件只讲“现在在哪、手里有什么、下一步试什么”。
> 项目怎么走到这里、哪些结论被撤回、论文叙述框架，见 [HISTORY.md](HISTORY.md)。
> 详细尝试记录见 [ATTEMPTS.md](ATTEMPTS.md)；可靠命题见 [docs/02](docs/02_theorems_proven.md)。

---

## 0. 一句话

**$q1$ 仍开放。** 文献（Fernando 2026）已解决存在性、阶谱、逐阶充要、最小阶与构造；
开放的是
$$\exists\Theta\ \text{（图卡}\times\text{半代数）的判定复杂度}.$$

当前没有硬度归约，也没有变参数多项式算法；最成熟的是**固定 $\kappa_{\rm obs}$ 的 FPT 路线**，
最新的正结果是**第一个完整的 $(5b)\iff f\ne0$ 非零 gadget（296）**。

---

## 1. 当前最强结果（可靠/可引用）

| 结果 | 等级 | 位置 |
|---|---|---|
| 两次压缩、块判据（坏 $\iff$ 部分特征向量）| M3 | B.24、B.17、B.8 |
| $\mathrm{DEC}(q)\in\exists\mathbb R$ | M3 | [proof/dec_q_existsR](proof/dec_q_existsR/README.md) |
| 全局刚性：$A(K_0)\subseteq K_0,\omega>0$ ⇒ 不可行 | M3 | [205](workspace/augmentation_family/attempts/205_AinvK0_impossible.md) |
| 低 $c$ 分类与四层求解器 | M2/M3 | 180–185 |
| 提升判据 $\operatorname{rank}[N\ AN]\le n-p$ | M2 | [288](workspace/augmentation_family/attempts/288_lift_rank_bound.md) |
| **$2\times1$ 非零 gadget 完整实现**：$(5b)\iff f\ne0$ | M2 + 精确验证 | [296](workspace/augmentation_family/attempts/296_nonzero_gadget_observer.md) |
| 乘法门：full-observer realization，**非 sound** | M3 + 精确验证（soundness 反例）| [306](workspace/augmentation_family/attempts/306_80_soundness_correction.md) |
| **输入非零门**：$(5b)\iff x\ne0$（sound）| M3 + 精确验证 | [303](workspace/augmentation_family/attempts/303_79_verdict_lifts.md) |
| 非零 gadget 直和：$(5b)\iff f_1\ne0\wedge f_2\ne0$ | M2 + 精确验证 | [297](workspace/augmentation_family/attempts/297_direct_sum_gadgets.md) |
| 共享参数直和：只是复制 | M2 + 精确验证 | [298](workspace/augmentation_family/attempts/298_shared_parameter.md) |
| wiring 判据：$AN_j=N_l$ ⇒ $H_{A,j}=H_l$ | M2 + 精确验证 | [304](workspace/augmentation_family/attempts/304_wiring_column_overlap.md) |
| 串联 wiring 障碍：输出/输入同行 | M2 分析 | [305](workspace/augmentation_family/attempts/305_wiring_obstruction.md) |
| sound gate 三条义务；rank forcing 不足 | M2 分析 | [307](workspace/augmentation_family/attempts/307_soundness_obligations.md) |
| soundness–表达力二分 | M2 分析 | [308](workspace/augmentation_family/attempts/308_soundness_expressiveness.md) |
| port rigidity：固定子空间冻结 W | M2 纸面引理 | [309](workspace/augmentation_family/attempts/309_port_rigidity.md) |
| 移动端口：固定子空间给不出移动交线 | M2 分析 | [310](workspace/augmentation_family/attempts/310_moving_port.md) |
| 混合块：$(5a)$ 强制 $z=xy$，$(5b)$ 自动 | M2 + 精确验证 | [299](workspace/augmentation_family/attempts/299_mixed_gate.md) |
| 共享 $x$ 的两个乘法关系 | M2 + 精确验证 | [300](workspace/augmentation_family/attempts/300_shared_x_two_outputs.md) |
| 固定 $x$：固定行线性/自由行见证 | M2 分析 | [301](workspace/augmentation_family/attempts/301_fixed_x_barrier.md) |
| 固定 $\kappa_{\rm obs}$ 的 Gram FPT | M2（待写细）| [277](workspace/augmentation_family/attempts/277_gram_fpt.md)、[278](workspace/augmentation_family/attempts/278_gram_certificate_instance.md) |
| 固定 $(q,c)$ 的有界维算法 | M2 | 247、261 |
| **固定 $q$ 多项式算法**：$H=XB$ + 秩一致性 | M2 骨架 + 精确验证（82 认可，$G=FX$）| [312](workspace/augmentation_family/attempts/312_fixed_q_proof_sketch.md) |


> **可靠性说明**：表中的“精确验证/PASS”只表示脚本对**所示矩阵**做了精确秩/gcd 检查，
> 不是 Lean 证明，也不是一般定理；297/298/299/300 目前是**压缩块**，尚未提升为完整 $A,C,L_0$。
> 只有 296 是完整观测器实现。

### 1.1 两个关键公式

提升判据：
$$N,AN\subseteq\ker C\ \Rightarrow\ \operatorname{rank}[N\ AN]\le n-p,\qquad
(H_i,H_{A,i})\in\operatorname{row}[N\ AN].$$

非零 gadget（296）：
$$H=\begin{bmatrix}1\\0\end{bmatrix},\quad H_A=\begin{bmatrix}0\\f\end{bmatrix},\quad
P(\lambda)=\begin{bmatrix}\lambda\\-f\end{bmatrix},\quad (5b)\iff f\ne0.$$

---

## 2. 当前尝试方向

### 方向 1（主）：完成固定 $\kappa_{\rm obs}$ 的 FPT 证明

- 把 277 写成六条引理：压缩参数化 → Gram $(5a)$ → Bezout 次数 → $B^{\mathsf T}Bx=e_0$ → Cauchy–Binet → 比特复杂度。
- 需修：系数索引 $B_{(i,j),t}=c_{i,t-j}$；$\omega=0$ 分离；实 QE 的单指数界。
- 状态：M2；这是目前最可能写成论文的方向。

### 方向 2（硬度）：把 296 的非零 gadget 组合成算术门

- 296 只给“$f\ne0$”；乘法还需要“$z=xy$”的等式，由 $(5a)$ 提供。
- 下一步：多块 296 + 一个等式约束，看能否得到 $z=xy$ 且保持逐行可提升。
- 已完成直和（297）、混合块（299）、共享 $x$ 双输出（300）；等式关系可共享 $x$，但变量仍是见证变量。
- 306：303 乘法门只是 realization，不是 sound gadget（$R=0$ 反例）；296/303C sound；297/299/300 需 soundness。
- 306–308：303 乘法门缺 soundness；rank forcing 不足；$H_0$ 满秩 sound 但线性，不满秩可升秩 bypass；需 global incidence/局部子空间交。
- 剩余：全局 wiring/equality。304 给出列重合判据；305 发现串联障碍：输出 $z$ 与输入 $y$ 同行，复制整行会破坏乘法；需 copy/format gadget。
- 状态：探索；没有归约，也没有 no-go。

### 方向 3（结构，低优先）：修补或替换 282 的 $\omega\le r$

- 78 号审计指出 $L_0A\in\operatorname{row}[L_0;R;CA;C]$ 含 $R$，所以 $H_{A,0}\ne MH_0$；
  相交情形也错。
- 若原问题有额外假设可推出 $L_0A\in\operatorname{row}[L_0;CA;C]$，才可能修复；
  否则 $q=4$ 重新开放。
- 状态：撤回；仅作为结构问题保留。

### 方向 4（背景）：固定 $q$ 的参数化消去

- $(5a)\iff H_A=ZH$，固定 $Z,U=\operatorname{im}H$ 后 $L$ 的条件线性/秩；
- 缺“参数化线性消去引理”，所以固定 $q$ 仍只是 sketch。

---

## 3. 最近更正/撤回（只列结论，细节见 HISTORY §11）

- **282 $\omega\le r$ 撤回**：$L_0A$ 可用 $R$；相交情形推理错；283/284/292/293 随之降级。
- **270 非零 gadget 撤回**：$H=fH_0$ 使 $\operatorname{rank}H$ 随 $f$ 变，不是固定 $\omega$ 的 $(5b)$ gadget。
- **287 提升满射撤回**：$N,AN\subseteq\ker C$，秩 $\le n-p$。
- **279 固定行不变性撤回**：$H_A=FH$ 是行组合，不推出列空间不变。
- **251 coupled-plane 过强**：$2+2$ 特征空间给 Plücker 门。
- **234/239 条件乘法门撤回**：漏 $L_0A$，补上后无可行 $L$。
- **217 $\omega=2,q=3$ 不可能撤回**：专家 10 维族。

---

## 4. 下一步（按优先级）

0. **82 号送审件**：[workspace/for_expert/archive/82_two_algorithms.md](workspace/for_expert/archive/82_two_algorithms.md)（两条算法，七问）。

> **81 号裁决（路线）**：主线 = 固定 $\kappa_{\rm obs}$ FPT；第二 = 固定 $q$ 的 $H=XB$ + 秩一致性算法；硬度退为次要的全局 $\mathcal T$-约束方向。

0. **81 号送审件**：[workspace/for_expert/archive/81_wiring_and_routes.md](workspace/for_expert/archive/81_wiring_and_routes.md)（wiring 障碍 + 其他路线，七问）。

0. **80 号送审件**：[workspace/for_expert/archive/80_wiring_copy_gadget.md](workspace/for_expert/archive/80_wiring_copy_gadget.md)（wiring/copy gadget，五问）。

0. **79 号已发出/待发**：见 [workspace/for_expert/archive/79_gadget_composition.md](workspace/for_expert/archive/79_gadget_composition.md)。

1. **写 277 的完整引理链**（1–2 轮），目标：固定 $\kappa_{\rm obs}$ 的 FPT 达到 M3。
2. **做 296 的双块/多块组合**，看能否把非零条件与等式约束拼成 $z=xy$；
   先做 $q=3,4$ 的最小组合，不做大搜索。
3. **暂停 $q=5$ rank 门的随机搜索**；若继续，先写完整符号族与消元，而不是再采样。
4. **不重开** 282 的证明，除非找到原问题的额外假设。

---

## 5. 验证状态

- `c278_gram_certificate.py` PASS：244 铅笔的 $B^{\mathsf T}Bx=e_0$、Cauchy–Binet、$e_2(G_H)=55$、$e_3(G_S)=0$。
- `c296_nonzero_gadget_observer.py` PASS：$n=3,p=1,q=2,k=1,\omega=1$，$(5a)$ 对所有 $f$，$(5b)\iff f\ne0$。
- Lean：`KappaObs` 已编译；其余为纸面。
- 四道门：`audit_layout`、`audit_retractions`、`audit_lean_statements`、`audit_lean_coverage`、`audit_proof_map` 全绿。

---

## 6. 资产入口

| 内容 | 位置 |
|---|---|
| 项目脉络/论文框架 | [HISTORY.md](HISTORY.md) |
| 尝试总表 | [ATTEMPTS.md](ATTEMPTS.md) |
| 问题/记号 | [docs/00](docs/00_problem.md)、[docs/01](docs/01_notation.md) |
| 可靠命题 | [docs/02](docs/02_theorems_proven.md) |
| 文献综述 | [docs/07](docs/07_literature_review.md) |
| 开放问题 | [docs/05](docs/05_open_questions.md) |
| 工作清单/路线 | [09](workspace/project_management/09_work_inventory.md)、[11](workspace/project_management/11_usable_and_route.md) |
| 对外送审 | [workspace/for_expert/README.md](workspace/for_expert/README.md) |
