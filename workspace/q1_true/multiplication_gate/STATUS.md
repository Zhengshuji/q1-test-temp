# multiplication_gate · 现状

> 上级：[q1_true](../STATUS.md)。attempts：本目录 `attempts/`（180 个文件，编号至 628）。

> **路线裁决（2026-12-01）**：若 [PINNED 主定理](../../kronecker/PINNED_MAIN_THEOREM.md)（OPT $\in$ P）成立，
> 则 $q_{\min}$ 多项式可算，$q1\in\mathrm P$，**不存在 NP-hardness 归约**——本方向的目标不可达（详见 [845](attempts/845_logic_vs_pinned.md)）。
> 因此**暂停**新的门构造，优先独立复核 PINNED 主定理；若复核发现缺口，再回到本方向。

> **路线判断（2026-11-29，用户指示）**：**停止"参数具体化"的门搜索**（829/833 一类：特定 $L_0$、特定 $(m,t)$、具体矩阵）。
> 只保留**参数无关**的结果：
> - 830：数据分离型 sound 门（单个实例，仅作存在性示例）；
> - 831：饱和门扩展刚性（对任意自由行数成立）；
> - 832：商空间约化 (Q)（对任意 $m,t$ 成立）。
> 下一步只做参数无关的二选一：
> 1. ~~证明"非饱和 ⇒ 存在违反 H-门的可行扩展"~~ **已被 834 反例否定**（非饱和 + 固定门可行，但无任何可行扩展）；
> 2. 改问："若 $H$-门在某个 $q>r_0$ 上可行，其可行 $H$ 集合是否必然绕过任意非平凡门？"——仍需参数无关的充分条件；
> 3. 若 2 也无简洁答案，回到算法侧，不再调门参数。

## 参数无关边界（2026-11-29）

四条参数无关的结论把这条线划成四个区域：

| 区域 | 条件 | 结论 | 依据 |
|---|---|---|---|
| 1 | $A K_0\subseteq K_0$（即 $W=0$）| 无正秩完整解（只有 $r=0$）| 828 |
| 2 | $L_0=0$ 且 $\operatorname{rank}W=1$ | 任意满列秩 $H$ 可行；$H$-门必被绕过 | 829 |
| 3 | 饱和：$\operatorname{rank}P_0(\lambda)=\operatorname{rank}H_0=\rho$ 且 $\operatorname{row}(AN)\subseteq\operatorname{row}(H_0)$ | 可行扩展 $\iff\operatorname{row}(RN)\subseteq\operatorname{row}(H_0)$（冗余）| 831/832 |
| 4 | 其余（$L_0\ne0$、非饱和）| 无一般存在性：834 给"固定门可行但无任何可行扩展"的反例 | 834 |

**结论**：1/2/3 都不能产生"变量进 $R$"的 sound 门；区域 4 说明"非饱和"也不保证扩展存在。
剩下一个可一句话陈述的开放问题：

> **是否存在 $L_0\ne0$、非饱和的门，使某个 $H$-门在 $q>r_0$ 上可行且 sound？**

- 若否：乘法门线可以正式关闭（参数无关的 no-go）。
- 若是：需要一个新的构造原理，而不是再调参数。

**下一步（参数无关）**：先尝试证明"区域 4 的可行扩展集若含开集，则任意非平凡 $H$-门被绕过"；
若这个也失败，转算法侧。

### 几何判据（ChatGPT 建议，2026-11-29）

令 $\mathcal X_{\rm feas}=\{(U,A',V):H=UV^{\mathsf T},H_A=A'V^{\mathsf T},\text{固定行匹配},\text{自由行}\in\operatorname{row}(M),\operatorname{rank}(\lambda U-A')=r\ \forall\lambda\}$，
$\pi_H$ 投影到 $H$。则对多项式门 $g$：

$$\boxed{\text{sound}(g)\iff \overline{\pi_H(\mathcal X_{\rm feas})}^{\rm Zar}\subseteq V(g).}$$

**饱和情形（区域 3）的推论**：831 给可行 $H$ 的行都在 $S=\operatorname{row}(H_0)$ 中，且反向也对（任意 $RN\subseteq S$ 可行），故
$$\pi_H(\mathcal X_{\rm feas})=\{H:\ \operatorname{rows}(H)\subseteq S\},$$
是线性子空间。于是 sound 的 $g$ 必须在该子空间上恒零，即 $g$ 属于"$H$ 的行在 $S$ 内"这一线性条件的消去理想的根。
而 $S$ 由固定数据 $H_0$ 决定，故**饱和情形的 sound 门不携带任何自由行变量信息**。

**其余情形**：闭包要么是全空间（无 sound 门，$L_0=0$ 为极端），要么是点/低维集（无变量自由度）；
区域 4 是唯一可能"既非全空间、又有足够变化"的窗口，但目前没有一般维数界。

**下一步**：若不能给出 $\pi_H$ 闭包在区域 4 的一般维数界，则停止门线，转算法侧。

### 猜想 R4（2026-11-30，**已被 835 否定**）

R4 断言区域 4 的可行 $H$ 集只有"空"或"Zariski 稠密"两种。**假**：

- 834 是区域 4 的空集；
- 829 是 $L_0=0$（区域 2），不能作为区域 4 的稠密证据；
- [835](attempts/835_R4_counterexample.md) 给出区域 4 的第三型：$n=5,k=3$，$L_0=e_1^{\mathsf T}\ne0$、$H_0\ne0$、非饱和，
  可行集非空但闭包是四维真子簇（$H_{23}=H_{33}=0$），并因此存在非平凡 sound $H$-门 $g=H_{23}$。

**结构教训**：该例的固定铅笔 $P_0(\lambda)=(\lambda-1)e_1$ 在 $\lambda=1$ 掉秩（$\Sigma_0=\{1\}$），
自由行在该点补秩迫使 $c=0$。故闭包形状由**降秩谱点 $\Sigma_0$** 控制，而不是非饱和性。
下一步（参数无关）：研究 $\Sigma_0$ 与闭包类型的对应。

**$\Sigma_0$ 三例（2026-11-30）**：

| 例 | $\Sigma_0$ | 区域 | 可行集 |
|---|---|---|---|
| 830 | $\varnothing$ | 饱和 | proper（$S$-值）|
| 834 | $\varnothing$ | 4 | 空 |
| 835 | $\{1\}$ | 4 | proper（$H_{23}=H_{33}=0$）|

$\Sigma_0$ **不足以**分类：830 与 834 都 $\Sigma_0=\varnothing$，一个是 proper、一个是空。
需要新的不变量（候选：$P_0$ 的秩剖面与 $\operatorname{row}(AN)\bmod S$ 的联合结构）。

**ChatGPT（2026-11-30）的下一步建议**：转向投影的**消去理想** $\mathcal I=\mathcal I(\pi_H(\mathcal X_{\rm feas}))$：

- 投影空 $\iff \mathcal I=(1)$（834）；
- 投影非空非稠密 $\iff \mathcal I\ne(1)$ 且 $\mathcal I\ne(0)$（830 的 $S$-值线性理想、835 的 $(H_{23},H_{33})$）；
- 投影稠密 $\iff \mathcal I=(0)$（829）。

它明确否定了"只靠 $\Sigma_0$ 分类"；下一步应算 $\mathcal I$ 的生成元，而不是继续找具体门。

**已知四例的 $\mathcal I$**：

| 例 | 区域 | $\mathcal I$ | 生成元 |
|---|---|---|---|
| 829 | 2（$L_0=0$）| $0$ | 无（闭包全空间）|
| 830 | 饱和 | 线性 | "行 $\in S$" 的线性形式 |
| 834 | 4 | $(1)$ | $1$ |
| 835 | 4 | $(H_{23},H_{33})$ | 线性 |

四例的消去理想都是**线性（或 $0$、$(1)$）**。若这具有一般性，则 sound $H$-门只能是线性条件的推论，
**乘法门线关闭**；若一般性不成立，则需要一个 $\mathcal I$ 含真非线性生成元的例子——那才是唯一的窗口。

**下一步（参数无关，二选一）**：

1. 证明 $\pi_H(\mathcal X_{\rm feas})$ 的闭包总是仿射子空间（则 $\mathcal I$ 线性，门线关闭）；
2. 构造 $\mathcal I$ 非线性（如二次）的例子（则窗口存在）。

注：832 的 (Q) 含 $\operatorname{row}X=\operatorname{row}Y$（行列式型条件），提示非线性理论上可能出现；
但在 $H$-投影上目前还没有实例。
- [837](attempts/837_rank_budget.md)：**固定行秩预算（参数无关）**——$\max\{s_0,q-(n-k)\}\le r\le\rho_{\rm comp}$，
  $\rho_{\rm comp}=\min_\lambda\min\{\operatorname{rank}P_0+m,\operatorname{rank}(\lambda N-AN)\}$；
  并定义联合关系 $\mathcal E_S$、$X_S,D_S,\eta_S$。三例核对：830 钉死、834 预算空、835 有间隙且 $\eta_S=1$。
- [838](attempts/838_necessary_conditions.md)：**非冗余扩展的两个必要条件（参数无关）**——以 $B=\operatorname{row}H_0+\operatorname{row}H_{A,0}$ 为基准，
  $t=r-s_0>0$ 时 $m\ge t+1$（即 $r\le s_0+m-1$）且 $\eta_B\ge1$。834 的 $s_0=0,m=1$ 直接判死；835 的 $\eta_B=1$。
  835 不满足 $K_S(\lambda N-AN)\subseteq\operatorname{row}P_0(\lambda)$，且 (IC) 在 $\lambda=1$ 失败
  （$[H_0;X]$ 秩 2，$[P_0(1);X-Y]$ 秩 1）；故 $K_S$ 包含只是充分条件，835 需用 $B$ 基准或补谱缺陷。
- [839](attempts/839_spectral_defect.md)：**谱缺陷空间 $S_*=\bigcap_\lambda\operatorname{row}P_0(\lambda)$**——
  有零空间刻画 $S_*^\perp=\sum_\lambda\ker P_0(\lambda)$（可计算）；830/834 满足 $S_*=S$，835 为 $0\subsetneq S$。
  猜想：$S_*=S\Rightarrow\mathcal E_S$ 精确（三例吻合，未证）。
- [840](attempts/840_Sstar_exact.md)：**$S_*=S$ 时商空间改写精确（充分方向已证）**——固定门可行且
  $S\subseteq\operatorname{row}P_0(\lambda)\ \forall\lambda$ 时，$(5a)\wedge(5b)\iff$ (IC)。
  证明只用两个秩不变事实（$RN-X$、$(\lambda RN-RAN)-(\lambda X-Y)$ 的行落在 $S$ 中）。
  835 的 $S_*\subsetneq S$ 且 (IC) 在 $\lambda=1$ 失败（838 已直接核验）；$S_*$ 判据只是充分，不声称必要。
- [841](attempts/841_minimal_quotient.md)：**最小商空间 $S_*$ 上的精确改写 $(\mathrm{IC}_*)$**——商 $S_*$ 总是无损
  （$S_*\subseteq\operatorname{row}P_0(\lambda)\ \forall\lambda$ 且 $S_*\subseteq S$）；840 是 $S_*=S$ 的特例；
  835 的 $S_*=0$ 使商平凡，$(\mathrm{IC}_*)$ 精确。838 的 caveat 由此解决：不是"必须用 $B$"，而是"商 $S_*$"。
- [842](attempts/842_finite_spectrum.md)：**$S_*$ 的有限谱公式**——固定门可行时取 $M_0$ 使 $H_{A,0}=M_0H_0$，
  则 $S_*=\bigcap_{\mu\in\sigma(M_0)}\operatorname{row}((\mu I-M_0)H_0)$；只需至多 $r_0$ 个特征值。
  841 因此把"$\forall\lambda$"化成有限谱点。
- [843](attempts/843_two_quotients.md)：**两个商不能混用**——838 的 $m\ge t+1$ 必须用 $S=\operatorname{row}H_0$ 定义 $t=r-\dim S$；
  改用 $S_*$ 时 835 会误判（$S$ 基准 $t=1,m=2$ 取等；$S_*$ 基准 $t_*=2,m=2<3$）。$S_*$ 只用于无损改写。
- [844](attempts/844_constant_rank_pencil.md)：**常秩铅笔的正确形式**——下块恒等式 $\operatorname{rank}(\lambda X-Y)=\dim F-\dim(F\cap\Gamma_\lambda)$ 成立，
  但 q1 的条件是 $\dim(P_\lambda+D_\lambda(F))=\rho_0$，$P_0$ 不能丢；Segre 交维数只是 $P_0=0$ 的特例（835 会误判）。
  修正判据：一般谱点要求 $\lambda X_S-Y_S$ 常秩（Kronecker：无有限特征值），特殊谱点 $\mu\in\sigma(M_0)$ 做有限检查；
  常秩实现必须有 $\operatorname{rank}X_S<m$。
- [845](attempts/845_logic_vs_pinned.md)：**逻辑裁决**——PINNED 若成立（OPT $\in$ P），则 $q1\in\mathrm P$，乘法门目标不可达；
  两条路线不能同时"只差一点"。故优先独立复核 PINNED，暂停新的门构造。
（该回答在给出细节前生成中断。）

- 已有 sound 组件：非零门（296）、输入非零门（303）、直和合取（297）、提升判据（288）。
- **缺乘法门**：复制整行会强制 $y_1=1$；单坐标复制无机制。
- 最近判断（391–392）：钉住 ⟹ 线性；不钉住 ⟹ 逃逸；可行集是线性空间的 Zariski 开集。
- 下一步：copy/format gadget $(0,y,z)\to(0,1,z)$ 的精确目标，或不可能性引理。

## 2026-11-27：组合接口
- [506](attempts/506_composition_R0_spurious.md)：303 B 的 $R=0$ 伪解写成引理（任意 $x,y,z$ 都满足 $(5a)(5b)$）；
  组合 soundness 需要：强制门自由行非零，并让该非零条件与门的变量共享同一 $R$ 条目/同一 $AN$ 列。
- 下一步：构造全局 $A$，让同一自由行同时充当 296 的 $f$ 与 303 B 的 $\beta$。
- [507](attempts/507_R0_means_zeroing.md)：$R=0$ 的精确含义是“门变量可被置零”，缺 equality/constant gadget；
  固定行 $q=r_0$ 时 $(5a)$ 化为 $l_1AN\parallel l_1N$（可含二次项）。$k=2$ 小枚举 0 命中，下一步 $k=3$。
- [508](attempts/508_fixed_row_linear_term_barrier.md)：$k=2$ 固定行的“一次项障碍”——
  $\det[l_1AN;l_1N]$ 要产生一次项 $z$ 需除法，故 $c(z-xy)$ 不可能；507b 的 0 命中得到解释。
- [509](attempts/509_fixed_row_invariance.md)：固定行 $q=r_0$ 的精确刻画——$(5a)\iff$ 压缩行空间在 $A$ 下不变；
  $H_0$ rank 1 不提供新东西（与 508 同）；rank 2 时次数可达 3，$z-xy$ 原则上可出现。下一步 $k=3,r_0=2$ 小枚举。
- [510](attempts/510_fixed_row_scaling_barrier.md)：$k=3,r_0=2$ 的缩放障碍——单个 $3\times3$ 子式不能等于 $c(z-xy)$
  （叉积常数分量与 $v$ 含 $x$ 因子不可兼得）；下一步搜“联合条件”的公共零集。
- [511](attempts/511_input_controlled_gate.md)：**第一个输入控制的 $(5a)$ 乘法门**（$q=r_0=2,k=3$，无自由行）：
  $L_0=[[z,x,0],[1,0,1]]$、$A=[[1,0,0],[1-y,0,1],[0,-1,1+y]]$ 给出 $(5a)\iff z=xy$（精确）。
  但 $(5b)$ 全门失败：三个子式共享 $q=\lambda^2-\lambda(y+1)+1$（ChatGPT 更正）。下一步打破 gcd。
- [512](attempts/512_row3_cannot_break_gcd.md)：改 $A$ 第三行**不能**打破 gcd——只要 $l_2=(1,0,1)$、$D_2=z-xy$，
  三个子式仍共享 $Q=\lambda^2-\lambda(y+\alpha)+1$（$\alpha$ 任意）。必须改 $l_2$ 或 $l_1$。
- [513](attempts/513_l1_locks_l2.md)：$l_1=(z,x,0)$ 时 $D_1$ 的门上条件强制 $l_2\parallel(1,0,1)$——512 的 gcd 不可避免。
- [514](attempts/514_l1_zx1_locked.md)：ChatGPT 建议的 $l_1=(z,x,1)$ 仍被锁死（$b=0,c=a,q=0,p=r$），
  且 $D_2=a^2x$ 失去 $z$ 项，不可能等于 $c_0(z-xy)$。下一步换 $l_1$ 的形状（$z$ 放第三位等）。
- [515](attempts/515_l1_shapes_symbolic.md)：五种 $l_1$ 形状的符号消元——四种与常数 $l_2$ 不相容，
  $(z,0,x)$ 的两族分别退化或带 $x$ 项，均不可用。
- ChatGPT 建议下一步：允许 $l_2$ 含一次项（9 参数），固定 $r_1,r_2$；判据仍是 $D_1|_{z=xy}\equiv0$ 有非退化解且 $D_2$ 不被迫为零。
- [516](attempts/516_l2_linear_no_gate.md)：$l_2$ 取 9 参数一次式仍无门——非退化形状的 $D_2$ 含 $x^2,xz,x$ 等
  杂项，无法等于 $c_0(z-xy)$；另两形状 $D_2=0$。下一步改 $r_1,r_2$。
- [518](attempts/518_omega_q_obstruction.md)：$q=r_0=2$ 的乘积门**整体不可行**——门上 $\omega=q=2$ 时
  $P=(\lambda I-Z)H_0$ 必有特征值；511–517 的失败都是这个障碍。$(5a)\iff z=xy$ 可由 $E\ne0$ 真实落地（$n=5$）。
- 下一步：$q\ge3$、$\omega<q$ 的固定行门，或回自由行 gadget（296 的 $\omega=1<q=2$）。
- [519](attempts/519_q3_omega2_compressed_gate.md)：$q=3,\omega=2$ 的**压缩门存在**——
  $H_0=[[z,x,0],[y,1,0],[0,0,1]]$（$\det=z-xy$），$H_{A,0}$ 取 $h_2,h_3$ 的组合；
  $(5a)$ 恒成立、门上 $\gcd=1$、$z\ne xy$ 时 $\omega=3$ 由 518 障碍失败 ⇒ 可行 $\iff z=xy$。
  落地受 $n=5$ 的 $E$ 秩 1 限制；下一步在 4 参数 $A_{00}$ 族里让 $(5b)$ 成立。
- [520](attempts/520_sound_multiplication_gadget.md)：**（单向）sound 乘法 gadget**——$n=5,q=3$，$(5a)$ 恒成立、
  $(5b)$ 门上 $\iff x\ne-1/2$，故可行 $\Rightarrow z=xy$。
- [526](attempts/526_lean_correction.md)：**Lean 核验 + 修正**——`det_D1/det_D2/M2_sub/common_root` 编译通过；
  $\operatorname{Res}(M_1,M_2)=64(2x+1)^2$，坏超平面 $x=-1/2$ 上完备性失败（反例 $(-1/2,2,-1)$）。
  归约须避开坏超平面；在找到之前 520/521/522 只标“单向 sound”。
- [521](attempts/521_block_composition.md)：块对角组合 sound——整体可行 $\iff$ 两条乘法都成立；
  变量共享（同一符号出现在多个块）不破坏证明，wiring/equality 自动。下一步：串成算术电路。
- [522](attempts/522_chain_and_scope.md)：链式检查器成立（$x_2:=z_1$）；但 520/521 是**实例检查器**，
  不是变量编码器——q1 的唯一量词是 $\exists L$，而 520 的 $q=r_0$ 没有自由行。归约需要未知量进入 $R$。
- [523](attempts/523_naive_injection_fails.md)：naive 变量注入（$rN=(x,y,z)$）不破坏 $(5a)$，但让 $\ker H=0$、
  门消失；$(5b)$ 要么恒失败、要么循环。下一步：混合行 / 核依赖 $R$ / 非零锚。
- [524](attempts/524_unknown_encoding_constraints.md)：**结构约束**——$(5a)$ 对 $R$ 线性，二次关系只能来自 $(5b)$ 的 gcd；
  最小 setup：$n=3,k=2,q=3$（两固定行 + 一自由行）。下一步在该族做符号搜索。
- [525](attempts/525_n3k2_too_permissive.md)：$n=3,k=2,q=3$ 族太宽松——486 个 $(5a)$ 点中 438 个可行，没有门；
  下一步扩到 $k=3$、$q=4$。
- [528](attempts/528_no_bad_set_gadget.md)：**无坏集的压缩 gadget**——$H_{A,0}=[-2h_2-2h_3;-2h_3;0]$，
  门上三子式 gcd=1 对所有 $x,y$（$d_{23}=\lambda^2$、$d_{12}(0)=4$）。压缩层可行 $\iff z=xy$。
  $p=1$ 落地不可能（秩 1 的 $E$）；下一步 $p=2$。
- [530](attempts/530_p2_realization.md)：**无坏集 sound gadget 落地**（$p=2$、$n=7$、$q=3$）——
  可行 $\iff z=xy$ 对所有 $x,y,z$（含 $x=-1/2$）。原始矩阵 5 点核验；Lean 核验 gcd 核心（529）。
  下一步：块对角组合（521）+ 变量共享。
- [531](attempts/531_block_530.md)：两个 530 gadget 的块对角合取（$p=4,q=6$）——可行 $\iff$ 两条乘法都成立；
  $x=-1/2$ 仍可行（无坏集继承）。Lean 核验 530 实际常系数版（`no_common_root` 等 5 条）。
- [532](attempts/532_chain_square.md)：链式（$z_2=z_1y_2$）与平方（$z_1=x_1^2$）电路成立——
  可行 $\iff$ 电路约束成立；$x=-1/2$ 仍可行。剩余缺口：未知量在 $R$（522）。
- [533](attempts/533_unknown_interface_objection.md)：未知量接口——ChatGPT 的“线性参数化”方案与结构反驳
  （$L_0$ 固定，$R$ 只能进自由行；523 已证 naive 注入使门消失）。下一步：混合行 $h_3=h_{3,0}+rN$。
- [534](attempts/534_degree_count_free_rows.md)：**次数计数**——$(5b)$ 子式关于 $R$ 的次数 $\le$ 含 $R$ 的行数；
  一个自由行只能编码线性条件，$z=xy$ 需要 $m\ge2$（$q\ge r_0+2$）。下一步 $q=5,m=2$。
- [535](attempts/535_q5_redundant_rows.md)：$q=5$ 冗余自由行 ansatz 压缩层成立（gcd=1、门外 $\lambda=0$ 掉秩），
  但门仍在固定数据上；且 $H_{A,0}=0$ 与 $r_iN=r_iAN$ 不能同时落地。
- [536](attempts/536_free_row_gate_obstruction.md)：自由行门的结构障碍——$(5b)$ 在 $\lambda=0$ 要求 $\operatorname{rank}H_A=\omega$；
  $H_0=\operatorname{diag}(1,1,0)$ 迫使 $u_3=v_3=0$。要编码 $u_3=u_1u_2$ 须 $H_0$ 秩 1、$\omega=2$。
- [537](attempts/537_homogeneity_obstruction.md)：**齐次性障碍**——$H_{A,0}=0$ 时所有子式关于 $R$ 齐次，
  编码不了非齐次的 $z-xy$；须 $H_{A,0}\ne0$ 提供常数项（混合结构）。
- [538](attempts/538_graded_minors.md)：精化——$P$ 的条目都齐次，子式按“涉及的自由行数”分次；
  单个子式不能等于 $u_3-u_1u_2$，混合次数只能来自跨子式的 gcd 条件。
- [539](attempts/539_diagonal_ansatz_no_gate.md)：对角 ansatz（$H_0=I_3$、$A_0=\operatorname{diag}(1,0,0)$、$B$ 对角）
  的 3×3 子式 gcd 恒为 1 ⇒ 无门；对角结构只能给线性条件。下一步非对角 $B$。
- [540](attempts/540_nondiag_B_no_factor.md)：非对角 $B$（循环置换）的 10 个子式两两 resultant 均不被
  $u_3-u_1u_2$ 整除；下一步稀疏 $B$ 族搜索。
- [541](attempts/541_freeze_linear_interface.md)：$B_1\ne B_2$ 的最后实验 0 命中；**冻结线性行变换接口**，
  下一阶段转“非线性提升接口”（$R$ 条目进高维辅助子空间）。530/531/532 的结果保留。
- [542](attempts/542_nonlinear_lifting_kernel.md)：**非线性提升接口**——$\operatorname{rank}H=2$ 时核向量是自由行的叉积（二次），
  $(5a)$ 给出三次方程，可绕开“子式齐次”的限制。下一步：$h_1=e_1$ 的最小三次方程组。
- [543](attempts/543_cross_kernel_lean.md)：叉积核向量的 **Lean 核验**（`dot_u_cross`、`dot_v_cross`、`e1_dot_cross`，退出码 0）。
  下一步：$h_1=e_1$ 的三次方程组搜索。
- [544](attempts/544_stage_summary.md)：**阶段总结**——sound gadget（520/528/530）、合取/电路（521/531/532）、
  未知量编码的三重障碍（522/533、534、537/538）、线性接口冻结（539–541）、三次接口进行中（542/543）。
- [546](attempts/546_projective_reduction.md)：**射影化归约**——可行集是锥，只能编码齐次关系；
  目标改为 $zw-xy=0$（$w\ne0$ 时等价于 $z=xy$）。下一步：共享变量匹配（$v=Mu$）。
- [547](attempts/547_shared_variables_not_forced.md)：$v=Mu$（546 方式 1）不能由实例强制——
  $u=r_1N,v=r_2N$ 由求解者选择；要强制就循环。剩：双线性配对/锚点归一化/改量词结构。
- [595](attempts/595_block_conjunction_circuits.md)：**块对角合取 + 算术电路编码**——594 的乘积门可块对角组合，
  同法得线性门（$\ell=0$）；链 $z_2=z_1r_3$ 的精确验证通过；q1_true 路线重新打开（归约未完成）。
- [596](../../q1_false/feasibility_geometry/attempts/596_realizability_correction.md)：**595 的 $H_A=ZH$ 不可实现**，
  门不成立；q1 对应右铅笔 $P=H(λI-Z')$，需重做。
- [602](attempts/602_mixed_conjunction_circuits.md)：**混合合取**（线性门 601 + 乘积门 598）——精确验证通过；
  算术电路（$+,\times$）可在 q1 中编码；归约骨架完成，{\min}$ 的下界未处理。
  **2026-11-29 更正（820）**：598/601 的 $(5a)$ 在门侧失败 ⇒ 602 整体失效，不只是 hardness 解释。
- [603](attempts/603_qmin_monotonicity.md)：**单调性**（570 的零行扩张）⇒ $q=Q$ 可行 $\iff q_{\min}\le Q$；归约剩下的关键是**可靠性**：任意 $H$ 满足 $(5b)$ 是否强制所有门成立（开放）。
  归约剩下的关键是**可靠性**：任意 $ 满足 $ 是否强制所有门成立（开放）。
- [605](attempts/605_reliability_counterexample_rank1.md)：**可靠性反例**——$H=uv^{\mathsf T}$（秩 1），
  只要 $v$ 不是 $Z'$ 的左特征向量，$(5b)$ 就成立、绕过所有门；电路编码**不健全**，需重设计。
- [606](attempts/606_min_rank_trivial_5a.md)：最小秩计算——$H_A=HZ'$（$AN=NZ'$）下 $\min\operatorname{rank}H=1$，
  $(5a)$ 自动、无下界作用；块对角框架先天不健全，需 $AN\ne NZ'$ 使 $(5a)$ 非平凡。
- [607](attempts/607_nontrivial_5a_rank1_blocked.md)：一般分解 $H_A=HZ'+G$（$G=LW$）；$W\ne0$ 时秩 1 逃逸
  只在 $v_1=0$ 且 $v$ 为 $Z'$ 左特征向量时存活——一般被阻断。下一步两块最小秩。
- [608](attempts/608_stage_summary_right_pencil.md)：**阶段总结**——有效（598/601/602/603/604/607）与已撤回（594/595、599/600、605/606）；
  缺口：可靠性（$W\ne0$ 能否排除低秩逃逸）、两块最小秩、归约。
- [609](attempts/609_rank1_classification.md)：秩 1 逃逸的完整分类——情形 B（$v$ 为 $Z'$ 的、第一坐标为 0 的左特征向量）
  仍存活；选 $Z'$ 使所有左特征向量第一坐标非零可消除它。
- [610](attempts/610_rank1_J_vs_two_blocks.md)：情形 A 的秩 1 必在 $\lambda=\mu$ 掉秩；单块 $J$ 阻断秩 1；
  两块 $Z'=\operatorname{diag}(J,J)$ 仍可经 $e_4$ 逃逸——需跨块混合的 $Z'$。
- [611](attempts/611_block_diagonal_obstruction.md)：**结构障碍**——块对角 $Z'$（$\ge2$ 块）必有第一坐标为 0 的左特征向量，
  秩 1 逃逸必然存在；要阻断需不可约 $Z'$，但这与块对角门不相容。
- [612](attempts/612_irreducible_Z_stopped.md)：不可约 $Z'$（循环移位）——秩 1 被阻断，但秩条件化为“核与零和超平面
  相交维数”，**未恢复乘积门**；按判据停止该路线。
- [613](attempts/613_irreducible_gate.md)：**不可约 $Z'$（循环）的乘积门**——$H=[[r_1,z,0],[1,r_2,0],[0,0,1]]$，
  可行 $\iff r_1r_2=z\wedge r_2\notin\{1,\omega,\omega^2\}$；秩 1 逃逸被阻断；sympy 四点验证。
  **2026-11-29 更正（820）**：门侧 $(5a)$ 不成立，q1 不可行；"可行 $\iff$" 只对 $(5b)$ 成立。
- [614](attempts/614_irreducible_multi_gate_count.md)：不可约 $Z'$ 多门——$\lambda=1$ 处需“恰好一个核向量落在
  $\operatorname{im}M$”，给出 6 个“二选一”条件；具体等价性待算。
- [615](attempts/615_six_cycle_no_gate.md)：六阶循环 + 块对角 $H$——秩在所有 6 次单位根处恒等于 $\omega$，
  **无门**（精确验证）；不可约多门未成功。
- [616](attempts/616_coupled_H_no_gate.md)：跨块耦合的 $H$（加 $H_{0,4}=1$）仍无门（秩恒等于 $\omega$）；
  按判据**停止组合路线**，转向全局多项式约束归约。
- [617](../../q1_false/feasibility_geometry/attempts/617_evidence_polynomial.md)：结构证据汇总（M2）——多门组合路线停止；
  q1_true 仅剩“全局多项式编码”值得一试。
- [628](attempts/628_free_satisfiable_audit.md)：**M2 审计**——598/601/613 全是“自由可满足型”（自由行可取任意 $H$，
  门条件有解 ⇒ 求解者可满足），不能承载 hardness；q1_true 自由行 gadget 路线关闭；仅数据层（530）是数据分离型。
- [819](attempts/819_diagnosis_and_next.md)：**复盘与新计划**——乘法门只能以三种形态存在（数据分离 / 自由可满足 / 秩 1 逃逸）；
  sound 清单（296/303C/520/528/530/531/532；598/601/602/613 经 820 更正为无效）；后续 A（530–628 统一可靠性定理）、
  B（换变量入口到固定数据）、C（受限 pencil 中间问题）三条路线。
- [820](attempts/820_5a_gap_right_pencil.md)：**$(5a)$ 缺口**——$H_A=HZ'$ 不蕴含 $(5a)$；正确形式是
  $HZ'(\ker H)=0$。598/601/613 的门侧都不满足（证书 `verify_5a_right_pencil.py`，三例），
  故"可行 $\iff$ 门"只对 $(5b)$ 成立；602 整体失效。819 的 sound 清单与"三种形态"据此更正。
- [821](attempts/821_reliability_framework_v0.md)：**统一可靠性框架 v0**——D1 数据分离、D2 门可靠性、D3 sound/complete；
  **L1-full**：秩一 $H$ 的 $(5a)\wedge(5b)\iff H_A=av^{\mathsf T},a\notin\operatorname{span}\{u\}$；
  推论 L1-W0：$W=0$ 时无秩一完整解（更正 605）；609 情形 B 有误（已加横幅）；
  实例分类：530 数据分离，598/601/602/613 无效门。
- [822](attempts/822_rank1_realization.md)：**L1-realization 的判据与一个实例**——原 $n=4$ 实例经核验**无效**
  （$K_0=0\ne\operatorname{im}N$），已换成修正的 $n=6$ 实例（[初步验证]），$H=uv^{\mathsf T}$、$H_A=av^{\mathsf T}$、$a\notin\operatorname{span}\{u\}$；
  判据与 rank-floor 原则不受影响。
- [823](attempts/823_rank_r_escape.md)：**rank-$r$ 逃逸引理**——$(5a)\iff H_A=A'V^{\mathsf T}$、$(5b)\iff\operatorname{rank}(\lambda U-A')=r\ \forall\lambda$；
  取 $A'=UC+W$（$\operatorname{col}W\cap\operatorname{col}U=0$）即得秩 $r$ 逃逸。
  故 rank floor 只挡 $r=1$，不挡 $r\ge2$ [已证-纸面]；实现约束开放。
- [824](attempts/824_rank_ceiling_530.md)：**秩夹逼与 530 no-go**——$P(\lambda)=L(\lambda N-AN)$ 给出
  $\operatorname{rank}(L_0N)\le r\le\rho_{\rm cap}=\min_\lambda\operatorname{rank}(\lambda N-AN)$；
  530 的 $\rho_{\rm cap}=2$，门外结构性不可行、门上秩钉为 2；与 575 合并得自由行扩展 no-go。
  更正 822 的 $\rho_0$（530 门上 2、门外 3）。
- [825](attempts/825_rho_cap_screen.md)：**$\rho_{\rm cap}$ 粗筛**——598/601/613 的 $\rho_{\rm cap}$ 为 $1/2/2$，
  均不排除门侧秩，故"门侧不可行"只能由 $(5a)$（820）解释，不是秩夹逼。
- [826](attempts/826_screening_table.md)：**三门筛选表**——$\rho_{\rm cap}$ 排除 598/613 的**门外**（$2>1$、$3>2$），
  601 不排除；门上三者仍由 $(5a)$ 排除。结论：秩上界是粗筛，不能把"允许"当成"可实现"。
- [827](attempts/827_joint_rowspace_criterion.md)：**一般 rank-$r$ 联合行空间判据**——$LM=[H|H_A]$；
  固定行匹配 + 自由行 $y_i\in\operatorname{row}(M)$；判死 K1（$s_0>r$）、K2（线性不相容）。
  推论：$AN=NZ'$ 时**不存在任何 $r>0$ 完整解**（一般 rank 的 L1-W0）；单行泄漏族说明 $\operatorname{rank}W=1$ 已足够。
- [828](attempts/828_W0_unified_nogo.md)：**$W=0$ 统一 no-go**——$A K_0\subseteq K_0$ 时可行 $\iff L_0N=0\iff\operatorname{rank}H=0$；
  598/601/613 都 $AN=NZ'$，故无正秩解（比 820 的指定 witness 更强）；边界：只有 $W\ne0$ 可能有正秩解。
- [829](attempts/829_single_leak_H_universal.md)：**单行泄漏族 $H$-通用**——$L_0=0$、$\operatorname{rank}W=1$ 时，
  任意满列秩 $U$ 都可实现为 $H$（$H_A=UJ_r+te_1^{\mathsf T}$，$t\notin\operatorname{col}U$）；
  故**任何只约束 $H$ 的门都可被绕过**。下一步：$L_0\ne0$ 且 $s_0<\rho_{\rm cap}$ 的族。
- [830](attempts/830_rank1_W_gate.md)：**rank-one $W$ 的 sound 乘法门**（数据分离型，$q=r_0=3$）——
  $s_0=2/3$、$\rho_{\rm cap}=2$，故门外不可行、门上 $\operatorname{rank}P(\lambda)=2\ \forall\lambda$，
  q1 可行 $\iff z=xy$（无坏参数）。另收两条引理：图型 $\Gamma_V$ no-go、秩一泄漏可观测性判据。
  **仍未解决变量编码**（无自由行）。
- [831](attempts/831_saturated_extension_rigidity.md)：**饱和门扩展刚性**——门上若 $\operatorname{rank}P_0(\lambda)=\operatorname{rank}H_0=\rho$
  且 $\operatorname{row}(AN)\subseteq\operatorname{row}(H_0)$，则扩展可行 $\iff\operatorname{row}(RN)\subseteq\operatorname{row}(H_0)$；
  830 满足此条件，故**不能加自由行变成变量编码器**。变量编码的必要条件：$\operatorname{row}(AN)\not\subseteq\operatorname{row}(H_0)$。
- [832](attempts/832_quotient_extension.md)：**商空间扩展定理**——$Q=\mathbb C^{1\times k}/S$，$X=\pi(RN)$、$Y=\pi(RAN)$；
  完整可行 $\iff\operatorname{row}X=\operatorname{row}Y$ 且 $\operatorname{rank}(\lambda X-Y)=t\ \forall\lambda$（(Q)）。
  推论：一条自由行不可能非冗余；$m\ge t+1$。830 的 $Y=0$ 重证 831。
- [833](attempts/833_minimal_extension_criterion.md)：**（示例性判据，不作路线目标）**——$m=2,t=1$ 的精确判据：
  需同一方向 $v$ 上的两对系数 $(\alpha_i,\beta_i)$ 使 $2\times2$ 行列式非零；充分条件 $(v,0),(0,v)\in\mathcal E$。
- [834](attempts/834_non_saturated_counterexample.md)：**反例（修正版）**——$n=3,C=e_3^{\mathsf T},A=\operatorname{diag}(1,1,0),L_0=e_3^{\mathsf T}$：
  非饱和（$\operatorname{row}(AN)=\mathbb C^2\not\subseteq S=0$）、固定门 $q=1$ 可行（$H_0=H_{A,0}=0$），
  但任何行满秩 $q\ge2$ 扩展有 $H_A=H\ne0$、$P(1)=0$，$(5b)$ 在 $\lambda=1$ 失败 ⇒ 无可行扩展。
  故"非饱和 ⇒ 存在违反门的可行扩展"为假。（早先 $L_0=e_1^{\mathsf T}$ 版本错误：$P_0(1)=0$，固定门不可行。）
- [835](attempts/835_R4_counterexample.md)：**R4 反例**——$n=5,k=3,q=3,r_0=1$，$L_0=e_1^{\mathsf T}$、$H_0=(1,0,0)$、非饱和；
  可行集 $\iff c=0,\det[b,s]\ne0$，闭包是四维真子簇 $H_{23}=H_{33}=0$；存在非平凡 sound 门 $H_{23}$。
  结构教训：固定铅笔在 $\lambda=1$ 掉秩，$\Sigma_0$ 控制闭包。
