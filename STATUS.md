> **项目叙事文档**：[workspace/project_management/10_project_arc.md](workspace/project_management/10_project_arc.md)（定期维护；含论文框架与成果/撤回表）。
>
# 项目现状（一页纸）

> # §0 当前状态（2026-11-09）
>
> **q1 仍开放。** 文献（Fernando 2026）已解决刻画、存在性、阶谱、逐阶充要、最小阶；开放的是 $\exists\Theta$ 的判定复杂度。
> **资产盘点/路线**：[workspace/project_management/11](workspace/project_management/11_usable_and_route.md)（可用/不可用清单、现状、路线选项）；73 号送审件请专家定路线。
>
> **最新进展（路线 C，2026-11-09）**：
> - **255 修正**：$\kappa_{\rm obs}\ge rk$ ⇒ 固定 $\kappa_{\rm obs}$ 控制 $k$；248/250 的“$k$ 无界”错误。
> - **261/262 FPT**：固定 $\kappa_{\rm obs}$ ⇒ Bezout + 实 QE，$f(\kappa)\operatorname{poly}(\mathcal L)$。
> - **274 固定 $q$**：$(5a)\iff H_A=ZH$；固定 $Z,U=\operatorname{im}H$ 后 $L$ 的条件线性/秩；谱条件化为 $U$ 避开 $E_\lambda(Z)$；$Z,U$ 维数只依赖 $q$ ⇒ 固定 $q$ 时 $q1\in\mathrm{P}$（FPT in $q$）。变量 $q$ 仍开放。
> - **路线 A/B 障碍**：268（incidence ≠ 仿射方程）；272（逐行 gadget 被行变换不变性排除）；273（行空间不变量与 $H$ 线性性的张力）。
>
> **本阶段核心成果**：
> - **reduced 行列式恒等式**（234）：只取 $lA$ 的 $M$ 上 $\det M=ad-bc$；但完整 $(5a)$ 需要两行 $L_0A,lA$。
>   补上后该实例 $(5a)\iff b=0,d=0,c\ne0$，而 $(5b)$ 恒失败（$\Delta=c(\lambda^2-\lambda-1)$）⇒ **无可行 $L$**（239/R23）。
>   所以“条件门/边界见证”结论已撤回。
> - **$(5b)$**：reduced 版本有精确参数条件；完整 $(5a)$ 下该实例已不可行（239）。
> - **边界见证**：$(0,0,1,1,0)$ 在 reduced 版本可行，但完整 $(5a)$ 下不可行（239）。
> - **固定枢轴尝试失败**（238）：$L_0=e_1+e_3$ 可让 $\operatorname{rank}M_0$ 恒定，但行列式变不可约二次型；对角 $A$ 给单项式；500 例搜索无 anchored 门。
> - 一致谱引理（215）：过滤链 + 单位子式 $\det=(-1)^\omega$，对所有参数/所有 $\lambda$。
> - 专家 10 维族（228）：$n=10,p=3,q=3$，固定 $A,C,L_0$、变量核、$(5a)(5b)$ 对所有 $t$ 成立；217 的“$\omega=2,q=3$ 不可能”已撤回（R22）。
>
> **最新更正**：191 的“可对角化⇒好”改为特征空间单射；64 的局部泄漏铅笔步骤撤回（seed10 反例）；65/213 的“模板不一致”撤回（模板成立）；234 的门因漏 $L_0A$ 撤回（239/R23）；233 的 no-drop 猜想**未被推翻**，仍待定。
>
> **验证**：`tools/verification/c228_omega2_family.py`、`c237_gate_audit.py` 均 PASS；五道门全绿。
>
> **240 $q=2$ 结构**：$u\ne0$ 时完整 $(5a)$ 线性（234 失败原因）；$u=0$ 时 $(5a)\iff\det[S;l;lA]=0$（二次型）；需 rank4 才能归一化为 $z=xy$。
>
> **73 号裁决**：A（rank-4 门）+ C（固定 $c$）并行，D（结构论文）现在开始，B（ARM(3)）并行；rank-4 需 signature (2,2)+边界+完整 $L_0A$+组合定理；固定 $c$ 为主优先级；最可能“中间/参数化”。详见 [241](workspace/augmentation_family/attempts/241_73_verdict.md)、[workspace/project_management/11](workspace/project_management/11_usable_and_route.md)。
>
> **245 $q=2$ 门不可能（M2）**：$u=0$ 时 $\omega=2$ ⇒ $(5b)$ 必失败；$\omega\le1$ ⇒ $x=0$ 门平凡；$u\ne0$ ⇒ 线性。因此 $q=2$ 不能编码乘法。$q=3$ 能救 $(5b)$，但单行门被自由行吸收（244）。
>
> **74 号裁决（M3）**：$q=2$ 单行门确认关闭（但行列式构造不一般性关闭）；$(5b)\iff\operatorname{im}H\cap E_\lambda(F)=0$，必要 $\omega\le q-1$；$\kappa_{\rm obs}=r\operatorname{rank}[N,AN]$；固定 $c$ 不固定 $\kappa_{\rm obs}$（244:10, 228:14）。
>
> **247 Experiment A**：$\omega\le q-1$ ⇒ $k\le q-1+c$；固定 $(q,c)$ 时压缩尺寸有界、$\kappa_{\rm obs}\le2rk$ 有界 ⇒ 常数维实代数，理论多项式；固定 $c$ 单独不够。
>
> **248 修正**：固定 $\kappa_{\rm obs}$ 不自动 XP（$k$ 无界，子式个数障碍）；安全定理是固定 $(q,c)$；$\kappa_{\rm obs}$ 是冗余维数，不是完整可解性参数。
>
> **249 紧凑证书**：$(5b)\iff\exists Q,R$ 使 $QPR=I_\omega$（Smith 标准形 + Cauchy–Binet，$\omega^2$ 个方程）；固定 $(q,c)$ 的证书更干净；固定 $\kappa_{\rm obs}$ 仍需消去 $R$。
>
> **250 消去 $R$ 的障碍**：$\exists R:(QP)R=I\iff QP$ 的 $\omega$-子式单位理想，仍有 $\binom{k}{\omega}$ 个子式；固定 $(q,c)$ 不受影响。
>
> **251 耦合二平面障碍**：$q=3$ 的 $(5a)$ 在固定诱导作用下是不变性（Plücker 线性）；唯一二次条件 $x_1\wedge x_2=0$ 不是乘法。
>
> **252 证书实例**：244 的铅笔有显式 $Q,R$ 使 $QPR=I_2$（$QP$ 的 0/2 列 det 36；c252 PASS）。
>
> **253 系数编码障碍**：编进 $(5b)$ 与非零冲突；编进 $(5a)$ 仍是行包含。三条门路线整体受阻。
>
> **254 ARM(3) 可行性**：$X=L$ 失败（$q=3$ 秩自动、$q>3$ 无秩约束）；候选接口 $X=[L;L_{\rm fix}]$ 行包含，未构造。
>
> **75 号裁决**：$q=2$ 障碍正确；耦合平面结论过强——$2+2$ 特征空间给 Plücker $2\times2$ 门，但零偏移实现 $(5b)$ 在特征值处掉秩（256），偏移是关键。
> **关键修正**：$\kappa_{\rm obs}\ge rk$ ⇒ 固定 $\kappa_{\rm obs}$ 控制 $k$（255），248/250 的“$k$ 无界”错误。
>
> **257 偏移吸收**：$v_i\in U\iff Mx_i\in U+O$；一般位置 $\dim O\ge2$ 时 $(5a)$ 自动，门消失；非一般位置限制 $U$。偏移不是免费救 $(5b)$。
>
> **258 撤回**：$P$ 为 $3\times5$，极大子式是 $3\times3$；正确 gcd $=\lambda(\lambda-1)(\lambda-2)$，$(5b)$ 失败。258 的“偏移可行”结论撤回；该实例其实是零偏移（$A[5][1..4]=0$）。
>
> **259 真偏移**：$A[5][1]\ne0$，20k 随机 + 3k 结构化，0 个 $(5a)(5b)$ 共存；偏移线仍不救门（未证不可能）。
> **260/261 FPT**：固定 $\kappa_{\rm obs}$ ⇒ Bezout + 实 QE，变量/次数 $f(\kappa)$ ⇒ FPT（模标准界）；261 补 $(5a)\iff\operatorname{rank}[H_A;H]=\operatorname{rank}H$、$\omega$ 分支与次数界。
>
> **下一步**：偏移维数/位置的结构分类；或把 260 写成正式定理（补 QE 常数与实点细节）。
>
> ---
> ## 历史记录（截至 2026-11-08；部分结论已被 210/214/228/237 更正）

> # §0 一页纸现状（2026-11-08 收尾）
>
> **整理（2026-11-08）**：证明 / Lean / 专家审的分工与下一步见 [workspace/ROADMAP.md](workspace/ROADMAP.md)。
>
> > **专家 Step 1–6 完成**（2026-11-08）：1 精确纤维（135）；2 $c=2$ 重写（136）；3 $c=3$ 重写（137）；4 Kronecker 表示（138）；5 型控制猜想（139）；6 Lean 优先级 1–5 全过（122、114、130、BlockKernel/BlockIff/Splitting、RankQKernel/RankQFormula/Psi），优先级 6 纸面（141）+ 常数矩阵内核（CertKernel），多项式 Lean 留作未来。Step 7（论文）按用户要求不写。
> **56 号已复核**（2026-11-08）：纤维商更正为环境 $\mathcal X/V$（135/136/137 已改）；$c=2/c=3$ 降级为结构框架（需精确参数空间）；证书加 Bezout 次数引理；优先谱归约/证书/修正纤维/严格 $c=2$；并行证 **142 的有限 $(t,u)$ 分层 + 相对 Grassmannian**；实点单列；型控制猜想不再作为近期中心。
> **严格 $c=2$ 参数化**（143）：六层精确参数空间（含链提升 $\ell\subseteq(A-\lambda I)(K_0)$、$t=1$ B 的秩 3）、互斥穷尽、可容许非空条件（M2；算法未实现）。
> **$c=2$ 好性**（144→**145 更正**）：正确的块形式 $H=[[H_0,0],[0,0]]$（$(\omega+1)\times k$）、$H_A=[[A_{11},A_{12}],[B_1,B_2]]$；坏 $\iff\exists(x,\alpha)\ne0$ 满足两式——$\alpha=0$ 为特征向量分支，$\alpha\ne0$ 为仿射分支；上一版 144 维度错误且漏分支（已标注）。$(2a)$ 提升判定未做；**固定 $A$ 时的引理**：好提升存在 $\iff$ 公共核 $\bigcap_t\ker B(t)$ 不含 $A$ 的特征向量（有限个真仿射超平面不能覆盖）。
> **$c=3$ 严格参数化**（146）：八子型（$t=3$ 的六种 Jordan 型、$t=2$ 的 $\dim U=2/3$、$t=1$ 的 $AL\subseteq L$ 与否、$t=0$），精确参数空间、互斥穷尽、可容许非空条件（M2；好性/不可约性未做）。
> **$c=2$ 分量上界**（147）：六层逐层不可约，可容许 locus 分量 $\le\binom{s}{2}+3s+2$（$s\le n$ 为不同特征值数）；好 locus 同界（M2）。
> **$c=3$ 分量上界**（148）：八层逐层不可约，分量 $\le\binom{s}{3}+3s^2+6s+1$；好 locus 同界（M2）。
> **一般 $c$ 分量上界**（149，**已按 57 号降级**）：$p(c)n^c$ 只是 Jordan 标签数上界，**不是分量上界**；不变子空间簇可约（Springer 纤维）。
> **57 号已复核**（2026-11-08）：提升完成判据 $q-\omega\le d_C$（$d_C=\operatorname{rank}[C;CA]-\operatorname{rank}C$，需 $\operatorname{rank}[C;L_0]=p+r$）；压缩铅笔对**所有**可容许 $V$ 下降，块判据统一（145 两分支作为谱判据**撤回**）；$c=3$ 是 **11** 层不是 8 层，其分量界**暂停**；$c=2$ 分量界在写出不可约性证明后可接受（147 即该证明，待复核）；保留稳健秩恒等式；下一步先解提升完成，再完成 $c=2$。
> **统一块判据**（150）：$(5a)\Rightarrow\ker H\subseteq\ker H_A$，$P$ 在 $V$ 上为零、下降为 $[\lambda I-A_*;-B_*]$；谱判据就是块判据 (8)。
> **提升完成定理**（151）：$0\to E_C\to\mathcal X^*/\mathrm{row}C\to K_0^*\to0$；秩完成判据 $q-\omega\le d_C$（$q=\omega+1$ 只需 $d_C\ge1$）。
> **151 更正**（数值核实）：看不见方向未必保持 $H_A$——$gAN=b\,CA^2N\ne0$；保持压缩对的自由度是 $d'_C=d_C-\operatorname{rank}(g\mapsto gAN)$（seeds 10/16/21：$d_C=3$、$d'_C=2$）；保持 $H_A$ 的构造应用 $E'_C$ 的基。
> **236 变化锚定 500 例无果**；$n=5$ 的 $p\le2$ 不强迫 $a$、$p=3$ 门消失；$n=6,p=3$ 的补维方案待做。
> **235 锚定失败**：600 个 $A$ 无 $\det=d-bc$；$p=3$ 的秩约定使 $(5a)$ 自动、门消失；分支需 $n\ge6$ 或新锚定。
> **238 固定枢轴尝试**：$L_0=e_1+e_3$ 使 rank $M_0$ 恒定，但行列式变二次型；对角 $A$/500 例搜索均无 anchored 门；需 $n\ge6$ 或 Schur 枢轴。
> **237 71 号裁决**：$(5a)\iff ad=bc$ 需 $(c,d)\ne(0,0)$；$(5b)$ 非自动（(1,0,1,0,0)、(1,-5,1,-5,0) 反例）；(0,1,0,0,0) 不可行，(0,0,1,1,0) 是真边界见证；下一步固定枢轴 + 一致谱守卫。
> **71 号送审件**：显式 (5a) 门 $\det=ad-bc$、$(5b)$ 自动；$a=0$ 分支伪见证；请专家给锚定/去分支方案。
> **234 显式门**：$n=5,p=1,q=2$ 找到 $(5a)\iff ad=bc$（$\det M$），chart 上即 $z=xy$；$(5b)$ 的 gcd $=1$ 自动；但 $a=0$ 分支是伪见证，soundness 未解决；233 的 no-drop 猜想被否证。
> **233 no-drop 障碍**：$(5a)/(5b)$ 是 no-drop（满秩自动、掉秩才可能失败），门是掉秩，方向相反；结构低秩只给线性条件；70 号请专家裁决。
> **232 Schur 枢轴**：直接块在 $(5a)/(5b)$ 都偏向满秩，$z=xy$ 是掉秩条件；须用固定枢轴把总秩钉低，再让 Schur 残差秩一。
> **231 通道更正**：$(5a)$ 无秩增对门块秩单调，不能强制 $z=xy$；$(5b)$ 的 $(\omega-1)$ guard + 2 gate 块给出 $\operatorname{rank}P=(\omega-1)+\operatorname{rank}G$，秩 $\omega$ ⇔ $z=xy$。
> **230 比例型门**：商空间比例给出 $z=xy$ 但带 $y^2=yz=0$（$l$ 的 $R$-分量错配）；比例型不可行，需 Schur 枢轴。
> **229 (5a) 门种子**：找到 $xy-z$ 子式，但 $q=2$ 下无法隔离（另有额外子式）；下一步 Schur 枢轴。
> **228 68/69 裁决**：$n=10$ 族对所有 $t$ 可行（PASS）⇒ 217 撤回（R22）；$\omega\ge4$ 假；224 的 $s=0$ 铅笔坏；227 唯一好平面是实例特有；自由见证非定理；下一里程碑：$(5a)$ 行列式门。
> **227 Gr(2,3) 搜索**：18 平面（10 结构化 + 8 随机）只有 $V_{45}$ 好；好核孤立/非开，支持离散性。
> **226 坐标平面**：$V_{45}$ 好；$V_{46},V_{56}$ 自然提升下坏；好核稀有（未穷尽 $L$）。
> **225 提升参数不能编码**：224 族对 $s\ne0$ 全可行（开条件），$s$ 可吸收任意值；算术必须进核或行列式零分支。
> **224 固定核提升族**：$L_3(s)=s e_2+e_3+e_6$；核固定、$H_A(s)$ 变；$s\ne0$ 全部通过；变量可走提升方向，绕过变量核障碍；下一步强制 $s=xy$。
> **223 枚举约定问题**：sympy 的 $\operatorname{Gr}(2,3)$ 枚举 0 好点与 168 见证矛盾；只取两行子式/约定不同 ⇒ 枚举无效，需用 `check_candidate` 重做。
> **222 168 族符号判据**：$V_t$ 族只有 $t=0$ 可行（$t\ne0$ 时 $\gcd=\lambda-1$）；可行集在该族上孤立。
> **221 变量核族**：168 实例上 $V_t=\operatorname{span}\{e_4,e_5+t e_6\}$ 只有 $t=0$ 可行；猜想“可行核离散”（未证）。
> **220 模板扰动**：第二行 $e_2^*+t e_3^*$；$t=0$ 可行，$t=\pm1,2$ 时 $(5b)$ 失败；变量核在模板附近脆弱。
> **219 零列障碍**：$A(W)\subseteq S$ ⇒ $D$ 的 $v$ 列 0（$\lambda=0$ 掉秩）；$h_A(v)$ 含 $v$ ⇒ 特征值；变量需 2 步链 ⇒ 候选 $\omega\ge4$。
> **218 $\omega=3$ 架构**：$n=7,p=1,k=5,q=4$；移位 $A$ 下 $h_A(v)\in R$ 强制 $v$ 固定 ⇒ 需 $A$ 在变量商空间上非平凡。
> **217 单门下界**：$q=\omega+1$ 不能承载固定 $L_0$ 的变量图卡（$h_{A,0}=\lambda_0h_0$ ⇒ 掉秩）；单门需 $q\ge\omega+2=4$。
> **216 单门正规形**：固定 $L_0$ 时 $H=[I\ -X]$ 不适用；正规形 $H=C_0[h_0;g(X)]$（像固定、首行固定、变量在 $g(X)$）；实现/$z=xy$ 待做。
> **215 67 号裁决**：一致谱 = 过滤链 + 单位子式（$\det=(-1)^\omega$）；图卡 $H=[I\ -X]$；$q=\omega+1$ 尖锐；剩余障碍是实现 $\operatorname{im}\Psi$ 与 $z=xy$。
> **214 66 号裁决**：6 维模板**成立**（此前 $LAN$ 计算混淆列/行作用，已撤回 66 的否定）；七检查全过、$\gcd=1$；$q=3>\omega=2$；下一步 uniformity（67 号）。
> **213 65 号裁决**：210 更正被确认（M3）；全局定理加强到 $\omega>0$；$q>\omega$、$\Delta$ 判据采纳；专家 6 维模板与自身 $A,L$ 不一致（$\gcd=\lambda^2$），待更正。
> **212 信息论文稿评估**：PBH 商空间重述正确但等价于压缩铅笔；信息论部分不严谨；Hankel 分解未证；不采用。
> **211 泄漏 gadget 尝试**：条件自洽但显式构造在 $\lambda=0$ 处谱失败；随机 40 例 0 FOUND；未完成。
> **208–210**：pair-lift 纤维定理；$c=1$ 泄漏分支；**210 更正**：专家 64 号的局部泄漏“铅笔秩降”不成立（seed10 反例），不变子空间 gadget 未死（需 $A(K_0)\not\subseteq K_0$ 且 $A(V)\subseteq K_0$）。$\omega=0$ 分支已进求解器（反例 FOUND）。
> **64 号已复核**（2026-11-09）：刚性定理仅 $0<\omega<k$（$\omega=0$ 有反例）；更强局部泄漏刚性：$A(V)\subseteq K_0$、$\omega>0$ ⇒ 不可行；可行正秩必须 $A(V)\not\subseteq K_0$；不变子空间 gadget 死，改做泄漏 gadget（$c\ge2$）。
> **206 Lean 内核**：`pairLift_annihilator`、`invariant_subspace_has_eigenvector`（L4）；STATEMENT_MAP §B.27；205 整体仍纸面。
> **205 否定定理**：$A(K_0)\subseteq K_0$ 且 $c>0$ ⇒ 恒不可行（$V^\perp$ 的 $A^{\mathsf T}$-特征向量使 $\operatorname{rank}P(\lambda)<\omega$）；Task C 在該 regime 以否定告终；hardness 必须用 $A(K_0)\not\subseteq K_0$。
> **204 谱 gadget 条件**：$\operatorname{rank}((\lambda_0I-A)|_{V^\perp})\ge\omega-\rho_s$；两特征值 gadget 必败；扫描 0 见证。
> **203 不变性定理**：$A(K_0)\subseteq K_0$ ⇒ 可行 $V$ 必 $A$-不变；gadget 的不变性方程被强制；202 的失败是纯谱问题。
> **202 gadget 朴素嵌入**：$q=3,4,5$ 全 none；$\lambda=0$ 处顶部消失、底部 $h_A$ 平行（$B_*=0$）⇒ 不可行；Task C 必需。
> **201 pair-lift 定理**：$\mathcal L_V=(V+AV)^\perp$，$\dim=n-\dim(V+AV)$；每个 $h\in\operatorname{Ann}(V)$ 可提升；观测器条件整理。
> **200 乘法 gadget**：$2\times2$ 不变性 $\iff z=xy$ 精确验证；197 更正：$H$ 行不自由，pair-space $\operatorname{im}\Theta$；专家建议 pair-lift 定理优先、再 gadget 实现。
> **199 incidence 线性化**：$A_{12}=0$ 给 Sylvester 线性条件（逐元 $\mu_j-\lambda_i$ 结构），可固定 entry，但不是任意仿射。
> **198 $V$-chart 表达力**：$A(V)\subseteq V$ 是二次方程；观测器自然约束为行空间/二次/开型，无直接的 $X$ 线性方程；建议 incidence 线性化或 ETR。
> **197 表达力限制**：$H$ 的约束是行空间型（$\operatorname{row}H\subseteq\operatorname{Ann}(V)$），不是任意仿射型；直接 $X=H$ 的 ARM 归约不成立。
> **196 ARM(3) 归约计划**：$\omega=3$、$c=k-3$；六条表达力要求；核心障碍 $H$ 无任意仿射约束、$H/H_A$ 同源；最小 gadget 待做。
> **195 个别/同时提升**：188 逐行独立可同时组装；全局条件 $\ker Z_{\rm pair}\le d'_C$（152）。
> **62 号已复核**（2026-11-09）：O1 可对角化⇒好**错误**，正确判据 $\ker(A_*-\lambda I)\cap\ker B_*=\{0\}$（特征空间单射）；O2 特征线不必有限、188 个别提升、开性不决定空；硬度首选 ARM(3)，两工作流并行。
> **193 O2 归约**：$\mathbb P(W_L)=\mathbb P(U)$（内点，182/183）$\cup$ 开集（外点，开条件）；外点恒坏判据开放。
> **192 O1 小算法**：块量 $A_*,B_*$ + gcd；合成例 $B_*=0$、gcd $-(λ-1)^3$；合成族 $B_*=0$ 结构证明。
> **191 O1 铅笔判据**：$Z=\binom{A_*}{B_*}$；坏 ⟺ $A_*$ 特征向量全在 $\ker B_*$；$B_*=0$ ⇒ 恒坏；$B_*\ne0$ 可对角化 ⇒ 好。
> **190 $c=1$ 判定树**：$\dim W_L=1$ 且 $L\subseteq D$ 的不可行分支闭合；开放 O1（铅笔恒坏）、O2（$\dim W_L>1$）、恒零分支。
> **189 $c=1$ 二分法**：$W_L\subseteq D$ 不可行（182/183）；$W_L\not\subseteq D$ 可容许真空、一般可行（189）。
> **188 $W_L\not\subseteq D$ 边界**：$Av\notin K_0$ 时用 $g_0$ 可把任意 $h$ 调成可容许提升，182 的超平面机制失效；$W_L\subseteq D$ 是本质假设。
> **187 证书包**：16/21 的 $K_0,N$、$W_L$、$W_L\subseteq D$、$c=2$ 的 $\mathrm{Des}/\alpha$、$c=1$ 特征线与 $\varphi$ 已自动生成（精确有理）；证书在 certificates/。
> **61 号已复核**（2026-11-08）：$c=0$/$c=1$ 确认；$c=2$ 在约定下有效；全 $q$ 结论按 $\mathsf P_{\rm ind}/\mathsf P_{\rm full}$ 分层，但压缩论证与约定无关（可能对两者都成立）；$c=1$ 恒零分支 $A|_{W_L}=\lambda I$；求解器需 $r>1$ 商秩、提升层；$\exists\mathbb R$ 确认。
> **185 16/21 全不可行**：项目约定下任意 $q$ 不可行（$c\ge3$ 无候选、$c=2$ 行空间、$c=1$ 182/183、$c=0$ 行列式）；原始约定待确认。
> **184 $q=4$ 全排除**：16/21 的 $q_{\min}\ge5$；$c=0$ 层恒不可行（$\det P$ 非零多项式必有根）。
> **183 特征线**：seed21 两条有理线、seed16 两条复共轭线；**16/21 的 $q=4,\omega=3$ 全部不可行**（特征线秩 1 + 182）；$q=4$ 的 $\omega=1,4$ 层未查。
> **182 $c=1$ 不可行引理**：$W_L\subseteq D$ 时非特征线 $V$ 有 $\operatorname{rank}H\le2<3$（不可行）；16/21 验证 $W_L\subseteq D$、网格无特征线；复特征线待查。
> **181 求解器复杂性定位**：随机性 ≠ P/NP；工具非多项式，不属 RP/BPP；FOUND/infeasible 有证明，none 没有；$\mathrm{DEC}(q)\in\exists\mathbb R$，硬度未定。
> **180 统一层求解器**：`stratum_solver.solve(A,C,L0,q,omega)` 覆盖任意 $(q,\omega,c)$；seed10/168 FOUND，16/21（$q=3,4$）none；搜索非完备。
> **179 $c=2$ 算法范围**：完全=forced-plane（$\dim W_L=c$）；$\dim W_L>c$ 只是搜索；$q=4,\omega=2$ 对 16/21 不可行（行空间判据）；$q=4,\omega=3$（$c=1$）采样未找到（非证明）。
> **178 行空间判据 Lean**：`mem_range_dualMap_iff` 编译通过（axioms 标准三条；L4）；forced 证书有形式化根据。
> **177 chart 次数**：$F_A(X)$ 元素总次数 $\le2$ 符号验证 25/25（Lean chart 未做，分工写明）。
> **175/176 $c=3$ 严格界**：exact 层 $v=t$；$N_3\le s+s^2+s^3+1921$（$k=4$，Bézout 粗糙界）；incidence 纤维论证见 176；159 紧计数降级为期望。
> **174 $B_{u,v}$ Lean 内核**：$\ker\varphi_U=U\cap A^{-1}U$ 与 $\dim\operatorname{range}\varphi=u-\dim$ 已 Lean 化（axioms 仅标准三条；STATEMENT_MAP §B.26；L4）。
> **173 提升层传递**：提升纤维 = 仿射开子集（不可约或空）；每个不可约压缩分量至多一个不可约提升分量；$d'_C$ 判据只影响非空性。
> **171/172 专家建议落实**：$B_{u,v}$ 二次 chart 恒等式精确验证 100/100；forced-plane 证书 3/3（16/21 $\alpha=(-1,0)$ 不可行；10 非强制+见证）。
> **60 号已复核**（2026-11-08）：forced-plane 判据（齐次）确认；循环向量需补 $T^jx\in K_0$（已修 169）；$c=3$ 表需补 nilpotence 与 (2a) 的 $\dim(U\cap A^{-1}U)=2$，(2a)/(1b) **不自动不可约**；$B_{u,v}$ **不总不可约**（反例），但二次 chart + Bézout 界 $b_{u,v}\le\binom{k}{u}(2(u-v+1))^{u(k-u)}$；一般 $c$ 界 = $\sum s^{b(\lambda)}+\sum b_{u,v}$（压缩层）。
> **170 $c=3$ 十一层清单**（Deliverable 3）：表格式定义/$(t,u)$/Jordan/参数/非空/不可约；互斥穷尽；可直接送审。
> **169 不变层不可约性**：循环向量参数化（$T^cx=0,T^{c-1}x\ne0$ 充要），像不可约；$N_{\rm inv}(c)\le\sum_{\lambda\vdash c}s^{b(\lambda)}$ **恢复为分量界**（修复 161；专家 59 号两条反对被绕过）。
> **168 $\dim W_L=3$ 可行实例**：$n=6,p=1,k=4,q=3$，$L$ 通过七条检查（精确验证 1/1）；167 判据可实现，166 枚举分支非空。
> **167 $\dim W_L=3$ 存在性判据**：$L_0N$ 特征向量（$\lambda_0$）；必要 $d_C\ge1$、$W_\Gamma\ne0$、$P_1\notin W_\Gamma$；构造化为线性方程；实例未构造。
> **166 $c=2,q=3$ 一般算法**：$W_L$ 枚举 + $b$-强制判据 + 空空间搜索；工具 `c2_q3_algorithm.py`；seeds 10 可行、16/21 不可行；$\dim W_L>2$ 未测。
> **165 $c=2,q=3$ 被迫平面判据**：$b_i$ 是否被可容许方程强制为 0 的秩判定；**seeds 16/21 的 $q=3$ 不可行**（结构性，非好 locus 稀有），seed10 可行（见证）；一般 $\dim W_L>c$ 待枚举。
> **59 号已复核**（2026-11-08）：$W_L$ 正确、$V$ 被迫；$S_{2,3}$ 在 $c=3,t=2$ 自动满足维度假设（$U\subseteq V$），开/不可约；不变部分分量界**未证**（正确底 $\mathbb P(\ker T\cap T^{c-1}(K_0))$，商映射未控）；$q=3,\omega=2$ 判据 $\det[b;bA_*]\ne0$；$\exists\mathbb R$ 证书 sound；下一步：$W_L$ 引理 → $c=2$ 符号判据 → 提升 → $\exists\mathbb R$。
> **58 号已复核**（2026-11-08）：提升更强形式 $d'_C\ge\dim\ker Z_{\rm pair}$ 确认；$\exists\mathbb R$ 直接原铅笔证书（$\deg Y\le2s-2$）；$c=2$ 架构正确、算法未证；$c=3$ 界暂停；$p(c)n^c$ 非分量界。**两处分歧**：$W_L$ 未答；$S_{2,3}$ 专家称 rank-exact、我们证为开集（158）；待 59 号裁定。
> **161 一般 $c$**：不变部分 $N_{\rm inv}(c)\le\sum_{\lambda\vdash c}s^{b(\lambda)}$（每块不可约）；非不变部分归约到 $B_{u,v}=\{U:\dim(U\cap A^{-1}U)=v\}$ 的分量数（与 $c$ 无关，逐 $(u,v)$ 而非逐 $c$）；$B_{u,v}$ 分量数开放。
> **160 $c=3$ 退化审计**：每块 = 射影线性子空间 × 仿射空间（空或不可约）；链不可提升等退化只让块变空；159 的界无需分段。
> **159 $c=3$ 分量界修正**：开层各 $\le1$；不变层按 Jordan 型计数；$N_3\le\binom{s}{3}+\binom{s}{2}+2s^2+4s+3$（148 旧界作废；链提升退化待核）。
> **158 $c=3$ 的 $S_{2,3}$ 审计**：$S_{2,3}$ 是开集（补为 $A_0(W)\subseteq W$ 闭条件），不可约；真正可疑的是不变层（$t=3$ Jordan 型、$t=2$ 的 $A(W)\subseteq W$、$t=1$ 的 $A(L)\subseteq L$）。
> **157 G.1 $\exists\mathbb R$ 审计**：对专家 00 号 8 项检查，6 项已覆盖、2 项需论文补一句（$\omega$ 分支统一、满行秩由 114 接上）；无数学缺口。
> **155 顶部铅笔约化**：$c=2,r=1,q=\omega+1$ 的可行性化为 $2\times k$ 铅笔的 gcd（变量 $h_1,X$）；seeds 失败因 $2\times2$ 子式有公根且 $\Gamma$ 小；参数 gcd 判定未做。
> **实现发现 $W_L$ 约束**（2026-11-08）：可容许 $V$ 必须落在 $W_L=\ker[L_0N;L_0AN]$，不是 $\operatorname{Gr}(c,K_0)$ 全空间；seeds 10/16/21 的 $\omega=2$、$\dim W_L=2$，$V$ 被唯一确定；六层只是这个 $V$ 的类型；算法在该 $V$ 上：seed 10 卡在 $\operatorname{rank}[C;L]$，16/21 卡在仿射兼容无解（即 $q=3$ 不可行）。
> **154 $c=1/2/3$ 的区别与归纳失败**：$c=1$ 射影特征分类（$\le\delta+1$）；$c=2$ 六层（$\binom{s}{2}+3s+2$ 需不可约性）；$c=3$ 十一层（$S_{2,3}$ 可能可约）；归纳失败五因：漏 $W_L$、$A|_V$ 无定义、扩张连续参数、确定性子层可约、好性开条件。
> **153 $c=2$ 分类定理**：六层互斥且覆盖所有可容许 $V$；参数空间（143）+ 分量界（147）+ 提升（152）合并；给定 $q$ 的判定 = 枚举层 + 解提升仿射方程 + gcd（纸面；算法未实现）。
> **152 提升完成定理（含固定 $L_0$）**：定理 A（保持压缩对）$q-\omega\le d'_C$；定理 B（只在 $V$ 上兼容）$q-\omega\le d'_C(V)$，$d'_C(V)\ge d'_C$；固定 $L_0$ 显式；构造 $L=L^{(0)}+G_b$。
> **00 号（新专家）复核**（2026-11-08）：三次压缩框架成立但须保留仿射提升纤维；$d'_C$ 更正确认，并给出更一般的 $T_V$ 版本 $d'_C(V)=\dim\ker\mathcal T_V\ge d'_C$（只在 $V$ 上兼容，不要求保持整对）；提升定理须显式含固定 $L_0$；$p(c)n^c$ 不是分量界；$c=3$ 分量界暂停（11 层，$S_{2,3}$ 最可疑）；证书正确（补 $\omega=0$ 与逆命题）；$\exists\mathbb R$ 成员可用（需编码细节）；优先级：**提升定理 → $c=2$ 定理 → 合并 $c=1/c=2$ → $\exists\mathbb R$ 证明 → $c=3$ 审计 → 硬度**。

## 主线问题
> **$q1$**：给定 $(A,C,L_0)$，求最小 $q$ 使存在 $R$（$\mathcal L=[L_0;R]$，$q$ 行）满足 $(5a),(5b)$；问其判定复杂度是否 NP-hard。
> 三种表述已分清（`docs/00 §0.1.2`）：$\mathrm{DEC}(q)$ / $\mathrm{OPT}$（算 $q_{\min}$）/ $\mathrm{FIND}$（输出 $R$）；
> $\mathrm{FIND}\ge\mathrm{OPT}\equiv\mathrm{DEC}$（**逐项扫描**，不用二分——单调性未证）；$\mathrm{FIND}$ 多"输出域与位长"负担。
>
> ## 本轮（第三段）新增并已证的结果
>
> | # | 结果 | 位置 |
> |---|---|---|
> | 1 | **定理 A（逐分量二分）**：每不可约分量要么全坏、要么可行点 Zariski 开稠密；由闭性定理 + 不可约性 | `proof/B.24` 定理 A |
> | 2 | **$k=\omega$ 定理**：可行 $\iff$ 非空 + $\mathbb C(V)$ 上 generic gcd 为常数（精确归约；**固定 $(q,\omega)$** 有多项式实现；"变动 $(q,\omega)$ 仍 $\in\mathbf P$"**未证**——专家 48 号答复 §8.4）| `proof/B.24` |
> | 3 | **块判据**：坏 $\iff\exists y\in\ker B$ 使 $Ay\parallel y$（$Z=\binom{A}{B}$ 分块）| `proof/B.24` |
> | 4 | **推论**：$q=\omega$ 不可行（新证明）· $q\ge2\omega$ 且 $\ker B=0$ ⟹ 可行 · $\omega=1$ 一致性 | `proof/B.24` |
> | 5 | **$q=\omega+1$ 显式判据**：坏 $\iff$ 特征线 $\subseteq\ker B$；$\omega=2,q=3$ 时好 $\iff\det[w,Aw]\ne0$ | `proof/B.24` |
> | 6 | **$q_{\min}=+\infty$ 实例**（$n=4$，不可见特征向量障碍）| `proof/B.24`（专家完整证明）|
> | 7 | **Grassmann 非空判据**实现（纯 Fraction，无 CAS）| `tools/verification/grassmann_*.py` |
> | 8 | 单位缩放论证（整族全坏）| `proof/B.24` |
>
> **2026-11-08 追加（实验 B / $q=\omega+1,\omega=2$）**：自由区 $n=9$ 上构造出**同一个 $S$、同一个 $H$** 的一好一坏两见证
> （两条 $L$ 均过七条一致性检查；bad 在 $\lambda=0$ 失败）；约束区 $n=5$ 的 200 个测试点全坏。
> 专家 49 号答复确认同 $S$ 例子为**决定性**，并指出：II.3 只是**结构归约 + 判定策略**（"逐分量取一点"不是算法），
> 约束例的"整族全坏"是**猜想**。详见 [attempts/100](workspace/augmentation_family/attempts/100_q_omega_plus_1_w2.md)。
> **Priority A（RP）**：$k=\omega$ 的 $\mathbf{RP}$ 上界已写出（**M2**；Smith 位复杂度为引用），
> 见 [attempts/101](workspace/augmentation_family/attempts/101_rp_k_omega.md)。
> **Priority B（自由区判据）**：$q=3,\omega=2$ 的充要判据已给出（**M2**；1200 例核验），
> 只依赖 $(U_0,V_0,m)$ 与固定铅笔法秩 $\rho$，见 [attempts/102](workspace/augmentation_family/attempts/102_free_fibre_criterion.md)。
> **Priority C（约束例）**：$n=5$ 实例的 $q=3,\omega=2$ 层**全坏已证**（公共 $\lambda_0$ 掉秩；790 点核验）；
> 但"$q_{\min}=4$"**已撤回**——数据允许 $q=2$ 的增广 $L=[e_4;e_5]$（过七条检查），故 $q_{\min}=2$；
> 且 $(C,A)$ 不可观测（$U=\langle e_1,e_4,e_5\rangle$ 是 $A$-不变），B.32(c) 不适用。
> 见 [attempts/103](workspace/augmentation_family/attempts/103_constrained_all_bad_proof.md)。
> **51 号已答复**：专家建议优先 **$k=\omega+1$ 的投影约束定理**（$k-\omega=1$ 起），硬度推迟；
> 自由区可能可用 two-compression 结式检验；矩形行列式因子引理需精确文献（KKS 的显式定理是方阵）。
> 见 [ROADMAP](workspace/ROADMAP.md)。
> **$\mathbb P^2$ 首例**（2026-11-08）：$k=3,\omega=2,q=3$ 的新实例有**正维（$\mathbb P^1$）可容许轨迹**；
> 开层符号 gcd $=\lambda t$（$t\ne0$ 即 $\lambda$）全坏；例外点 $\sigma=(1,0,0)$ 有显式好 $R$（七条检查全过）⟹ **混合**（纤维维数跳变）。
> 见 [attempts/104](workspace/augmentation_family/attempts/104_p2_constrained_locus.md)。
> **投影约束定理草稿**（attempts/105）：incidence 分层 + 逐层二分 + generic gcd；算法部分未完成。
> **写实版**（attempts/107）+ **常值性**（attempts/108）+ **族定理**（attempts/109）+ **$d=2$ 首例**（attempts/110）+ **$q_{\min}$ 检查**（attempts/111）：
> $d=1$ 族（$V_0\ne0$，含 $ab=0$）混合；$d=2$ 首例两点全坏；
> $q_{\min}=2$ **对所有四个实例**（179/589/794/138）；**层 $\ne$ 阶**（混合/全坏都 $q_{\min}=2$）。
> **专家 52 号**：$d=1$ 在压缩层面正确（补 full-row-rank lifting）；$d=2,U_0=0$ 有一般全坏命题；
> $q=2$ 判据更正为 $Z(W)\not\subseteq W$（$U_0=0$ 时 $\alpha\ne0$）；投影定理的 admissibility 改为
> $e+\dim X_S-\dim(E\cap X_S)=\omega$（$X_S\not\subseteq E$ 不够）；矩形有确定性路线（方阵嵌入 + Kannan 1985）。
> **分层表**（attempts/112）：$d=1$ 例外层好 + lift、开层全坏；$d=2$ 可容许层全坏，$\dim X_S=1$ 层被 (4.2) 排除。
> **投影定理修正版**（attempts/113）：$\widetilde E_S$、lifted incidence space（含 $R$）、determinantal 分层；
> **$k=3$ 一般线性性已撤回**（attempts/115，专家 53 号反例）；112 表是逐实例数据。
> **lifting 引理**（attempts/114）：$\operatorname{rank}[L_0;R]=q\iff\operatorname{rank}(\pi R)=m$；存在 $\iff$ 符号秩 $m$；开稠密。
> **$e>0$ 首例**（attempts/116）：$d=1$ 混合稳健；$d=2$ 全坏仅 $U_0=0$；$U_0\ne0$ 时可好 + lift。
> **$d=2,e=1$ 判据**（attempts/117，**更正**）：$V_0Z_2$ 充分方向**撤回**（$y_iZ_2=-x_iZ_1\ne0$）；
> 正确充分条件是 $\operatorname{row}Z_1\cap\operatorname{row}Z_2=0$（已证）；不必要（138）。
> **$k>3$ 第一步**（attempts/118）：$\operatorname{row}Z_1\cap\operatorname{row}Z_2=0\Rightarrow$ 全坏（任意 $k=\omega+1,d=2$）。
> **一般情形**（attempts/119）：113 的定理 $k$-无关；逐 $k$ 只是例子；开放是分量/gcd 的复杂度（$q1$）。
> **Q9 已立**（[docs/05](docs/05_open_questions.md)）：投影约束定理的分量分解复杂度——
> 分量个数/次数界、族上 gcd、实点；这是 $q1$ 的当前具体内容，不再逐 $k$ 枚举。
> **Q9 第一步**（attempts/120）：$k=\omega+1,d=2$ 的底空间分量 $\le16$（与 $k$ 无关）；难点在纤维的 $\operatorname{rank}H$。
> **超平面情形已解**（attempts/121，专家 54 号）：$k=\omega+1$ 时分量 $\le\delta+1$（$\delta=2$ 时 $\le3$），
> 每分量是向量丛；一般余维 $c>1$ 的新几何是 $\{V\in\operatorname{Gr}(c,K_0):\dim(V+AV)\le s\}$，$c=2$ 下一步。
> **不变障碍**（attempts/122）：$\dim(K\cap\ker A)>k-\omega\Rightarrow$ 全坏；
> 必要 $\dim(K\cap\ker(A-\lambda I))\le k-\omega$ 对所有 $\lambda$。
> **超平面判定算法**（attempts/123）：分量 $\le\delta+1$，每分量随机点 + gcd；一侧算法，假阴性 $\le2^{-T}$；
> 完整 DEC 对 $\omega$ 取并。
> **$c=2$ 首层**（attempts/124）：$\mathcal D_2$（谱）/$\mathcal D_3$（特征线）/$\mathcal D_4$（开）；
> 分量界只依赖谱；Jordan 多块/实例/gcd 未做。
> **$c=2$ 结构补完**（attempts/125）：$\mathcal D_2$ 的 Jordan 丛 $J_\lambda$、$\mathcal D_3$ 的投影丛；
> 分量 $\le\binom{s}{2}+3s+1$；更正 124 的两处过度简化。
> **$c=2$ 非空**（attempts/126）：$\mathcal D_2$ 点 $e_\lambda,e_\mu\ge1$、$\operatorname{Gr}(2,E_\lambda)$ $e_\lambda\ge2$、
> $J_\lambda$ $\operatorname{im}T_\lambda\cap\ker T_\lambda\ne0$、$\mathcal D_3$ $m_0\ge3$（或 $m_0=2$ 特例）、
> $\mathcal D_4$ 维数充分条件；全部线性代数。
> **$c=2$ 算法**（attempts/127）：分量表 + 非空 + 每分量随机点 + gcd；一侧，假阴性 $\le2^{-T}$。
> **$c=3$ 结构**（attempts/128）：$\mathcal D_3/\mathcal D_4/\mathcal D_5/\mathcal D_6$ 递归到 $c=2$；
> 分量由模结构控制，与 $k$ 无关。
> **$c=3$ Jordan/截断**（attempts/129）：$\mathcal D_3$ 的 $1+1+1$/$2+1$/$3$、$K_0$ 条件（含 3-链迭代原像）；
> **模型控制命题**（草稿）：固定 $c$ 分量由 $A$ 的模型控制，与 $k$ 无关。
> **一般归纳**（attempts/130）：反例纠正“不变子空间”说法（$J_4(0)$、$V=\langle e_2,e_3\rangle$）；
> 正确对象是 $W=V\cap A^{-1}V$ 与 $A|_V$ 的**线性映射型**；固定 $c$ 型有限，分量 $k$-无关。
> **$c=2$ 修正**（attempts/131）：$\mathcal D_3$ 分 (a) 不变线 / (b) 幂零 2-步（$V=L+AL$）；
> (b) 非空 $\iff D=K_0\cap A^{-1}K_0\ne0$ 且 $A|_D$ 非标量；分量界 $\binom{s}{2}+3s+2$。
> **$c=3$ 修正**（attempts/132）：$\mathcal D_4/\mathcal D_5$ 分不变/非不变两子型；
> 非不变型由 $W,A(W)$（或 $L,A(L)$）决定；分量界谱+秩型，$k$-无关。
> **型控制定理**（attempts/133，草稿）：$\mathcal D_s$ 分量 $=$ $W$-型层 $X_\tau$ 上的 Grassmannian 丛；
> $N(c)\le\sum_\tau N(t(\tau))$，有限、$k$-无关。
> **Lean 内核**（attempts/122）：`rank_lt_of_large_kernel` 独立编译 exit 0，axioms 干净；未入 build graph。
> **55 号已送审并归档**（答复在 `workspace/for_expert/archive/`；`55_type_control_and_status`）。
> **55 裁决**（attempts/134）：精确纤维是 $\operatorname{rank}(V\to K/V)=c-t$（不是 $A(V)\cap V=B$）；
> 型改用 Kronecker（Jordan 型无定义）；$c=2$ 的 $\mathbb P\times\mathbb P$、链纤维、$\operatorname{rank}[v,Av,A^2v]=3$；
> $c=3$ 的秩条件；**型控制降为猜想**。下一步：精确纤维 → $c=2$ 重写 → $c=3$ → Kronecker → 论文（型控制标猜想）。
> **55 Step 1–5 已做**（attempts/135–139）：精确纤维、$c=2$ 重写、$c=3$ 重写、Kronecker 表示、型控制猜想。
> **Lean**：内核 1（rank inequality）已过；**内核 2（lifting 秩公式）已过**；**内核 3（显式反例 $J_3(0)$）已过**；
> **内核 4（块判据核形式 + 秩形式）已过**；**内核 5a（$\operatorname{rank}Q$ 的 span∩range 维数）已过**；
> **内核 5b（$\operatorname{rank}Q$ 公式）已过**；**内核 4b（铅笔秩因子化 $\operatorname{rank}(fg)=\operatorname{rank}f$）已过**；
> **内核 4c（分裂引理 $\operatorname{rank}(\lambda U-G)=\operatorname{rank}(\lambda I-A_W,-B)$）已过**；
> **内核 4d（块判据完整秩形式）已过**（axioms 干净，未入 build graph）。
> **内核 5c（$\ker[P;Q]\cong\ker[v,Av]$）纸面完成**；Lean 5c-1–5c-5 全部已过：$\psi$ 的线性/单射/满射/范围相等/维数相等，以及秩恒等式（稳健形式 + $\delta\ge2$ 的论文形式）。
> **优先级 6**（attempts/141）：多项式证书 $PYP=P$、$\deg Y\le2\omega-2$ 纸面完成（Smith 形 + 子式 Bezout）；**Lean 6a（常数矩阵证书恒等式）已过**（[CertKernel](workspace/augmentation_family/lean/CertKernel.md)）。
> **矩形行列式因子**：桥接引理已证（attempts/106）$\Delta_k(P)=\det D$（$UP=[D;0]$，$U$ 幺模）；
> SL95 矩形 Hermite 已核对（Las Vegas，RP 吸收）；剩位长细节。
>
> ## 已判定容易 / 已解决的区域
> * 固定 $R$：一元 gcd；
> * $\omega=0$：平凡；
> * $\omega=1$：$(5b)\iff\operatorname{rank}[H\ H_A]=2$（专家定理）；
> * **$k=\omega$：结构完全解决（定理 + 精确归约）；复杂度只到"固定 $(q,\omega)$ 多项式"**（专家 48 号答复 §8.4 要求降级）；
> * $q=\omega$：不可行（专家定理 + 块判据新证明）。
>
> ## 仍开放
> * $k>\omega$ 的一般判定：自由区 $q=3,\omega=2$ 已有**充要判据**（`attempts/102`），约束区只有机制 + 单例证明（`attempts/103`）；
>   "公共 $\lambda_0$ 的存在性"判据**未给**；
> * 可容许轨迹的**不可约分量描述**（这是定理 A 落实为算法的唯一缺口）；
> * $q1$ 的最终结论：**未定**（无硬度归约、无完全算法）。
>
> ## 纪律账（本会话）
> * **10 次自我更正**全部留档（含 2 次"横向/纵向秩混淆"、1 次"跨空间谱直觉"、3 次"薄集采样"）；
> * 采样只证存在、不证不存在；目标层常用"构造"或 Grassmann 侧求解；
> * 四道门全绿；Lean 295 声明 / 98 文件 / 218 条目。
>
> ## 下一步（按专家优先级）
> 0. **专家 48 号答复指定的下一交付物**：$q=\omega+1,\ \omega=2$ 的完全分类 —— **已做**（结构归约 + 同 $S$ 一好一坏，见 `attempts/100`；专家 49 号确认同 $S$ 例为决定性）。下一步按专家 49 号 §7：**A** $k=\omega$ 的 RP 定理 —— **已写出（M2，Smith 步引用；`attempts/101`）** · **B** 自由区 $q=3,\omega=2$ 的充要判据 —— **已写出（M2；`attempts/102`）** · **C** 约束例：**层全坏已证**（M2；`attempts/103`），但"$q_{\min}=4$"**已撤回**（数据允许 $q=2$，故 $q_{\min}=2$）。50 号已寄、已答复；下一步：按 50 号答复修完 A/B/C（已做），再做约束区一般判据或寄修正说明。
> 1. 修 $q=\omega+1$ 的探针（**按构造**压秩到 2，不采样）；
> 2. 描述可容许轨迹的不可约分量（$k>\omega$）；
> 3. 只有在找到"同一分量既好又坏"的反例后，才考虑硬度归约。
>
> ---
>
> ## 历史段落（保留）
>

> ## 2026-11-07 第三段：Grassmann 判据落地 + 一次重要降级
>
> ### 新工具（专家第二十轮定理，已实现）
> **Grassmann 非空判据**：$\exists R$ 在秩 $\omega$ 上可容许 $\iff\exists S\in\operatorname{Gr}(\omega,k)$ 使
> $$E+F_0\subseteq S,\quad E+X_S=S,\quad \omega-\dim E\le m$$
> （$E=\operatorname{row}(L_0N_K)$、$F_0=\operatorname{row}(L_0AN_K)$、$X_S=\{x\in S:\exists y\in S,\ xZ_1+yZ_2=0\}$）。
> 两条廉价必要条件 $(N1)\ \dim(E+F_0)\le\omega$、$(N2)\ \omega-\dim E\le m$。
> **已实现**（纯 Fraction、无 CAS）：`tools/verification/grassmann_criterion_l0e4.py`、`grassmann_recover_and_test.py`。
>
> ### 具体结果（$n=5,p=1,q=3,r=1$、$L_0=e_4^{\mathsf T}$）
> * Grassmann 判据：秩-2 层**非空**，但只对应 $\mathbb P^1$ 中 **2 个** $S$（$\sigma=(1,\pm1,0)$）；
> * 由这两个 $S$ **回代出精确 $R$ 成功**（修了三处约定 bug：$N_K$ 的列才是基、$H_A$ 的顶零行、子式须遍历全部列对）；
> * 谱判定：两个 $S$ 都**坏**；**单位缩放论证**（$R(t)=tR(1)$，$t$ 在函数域中是单位）证明**整族全坏**。
>
> ### **重要降级**（第 7 次自我更正）
> $$\boxed{\text{"某层可容许但全坏"}\ \textbf{不}\text{推出"实例不可行"——可行性可由更低层提供}}$$
> 该实例 $\omega=2$ 全坏，但 $\omega=1$ **可行**（构造：$B$ 的行都在 $\operatorname{span}\{(0,0,1)\}$ 上）⟹ **实例 $q_{\min}=2$**。
> 故"坏的可容许分量"**不是**硬度靶子；硬度需要**所有层**都不可行。
>
> ### 本段的教训补充（并入实验纪律）
> 4. **"薄集不采样"的延伸**：目标层即使非空，也可能只对应 Grassmann 侧**离散有限个点** ⟹ 必须先在 Grassmann 侧求解；
> 5. **约定三连**：$B$/$Z$/$N_K$ 都涉及"行/列 + K-坐标 vs 环境坐标"，历史上已多次出错（本次又三处）——解系统前逐项 assert 形状。


> ## $q1$ 攻坚现状（2026-11-07，二十轮专家往返）
>
> **一句话**：$q1$ 已被**精确表述**为一个标准的复杂度问题，且**战场缩到一格**：
> $$\boxed{\omega\ge2\ \text{且}\ k=\dim\ker[C;CA]>\omega}$$
> 除此以外（固定 $R$、$\omega\le1$、$k=\omega$ 的仿射族）都已判定为**容易**。
>
> ### 已固化并经专家核验的结构（8 项）
> 1. **降阶判据**：$(5b)\iff\gcd\{\omega\text{ 阶子式 of }\lambda H-H_A\}\in\mathbb C^\times$；
> 2. **闭性定理**：坏集在可容许轨迹内是 Zariski 闭 ⟹ 每不可约分量"全坏或可行开稠密"；
> 3. **Bézout 系统**（$2\omega$ 条方程，秩分层刻画）；
> 4. **降阶 Bézout 定理**（$N=\binom{q}{\omega}$，$\deg_R\le2\omega^2$）；
> 5. **含固定行的精确像**：$\operatorname{im}\Theta=\{(B_1,B_2):\ker T\subseteq\ker B\}$，
>    $T(v,w)=v+Aw$，$\ker T\cong K\cap A^{-1}K$；满射 $\iff\ker(A|_K)=0\wedge K\cap AK=0$；
> 6. **DEC $\iff$ 秩分层目标 RAZE**（含 $\omega=0$）；
> 7. **左逆证书** $XP=I_\omega$（$\deg X\le2\omega-2$）与**广义逆证书** $PYP=P$（图卡-free）；
> 8. **中心定理**：实 $R$ 存在 $\iff$ (A)+(B') 有实解（多项规模、次数 $\le2$、纯实系数）。
>
> ### 已判定为**容易**的区域
> * 固定 $R$：一元 gcd；
> * $\omega=0$：平凡可行；
> * $\omega=1$：$(5b)\iff\operatorname{rank}[H\ H_A]=2$（专家定理，**秩判定**）；
> * $k=\omega$ 的仿射族：生成性定理给有限精确计算（专家"倾向可解"）。
>
> ### 实验账（`tools/verification/`）
> * ✅ $k=2,\omega=1$：坏的可容许分量**确实存在**（12 全坏 / 2 全好 / 2 混合）；
> * ✅ $k=3,\omega=2$ 自由区：**存在可行点**（125 好 / 75 坏，坏集为真闭子集 ⟹ 印证闭性定理）；
> * ⬜ 约束区：6 次尝试未完成（采样打不中 / 区域不对 / **$L_0$ 使层为空** / sympy 崩溃 ×2）。
>
> ### 三条已固化的实验教训
> 1. **薄集不采样**（余维 $\ge1$ 的层随机命不中；只能构造或精确枚举）；
> 2. **区域要对**：自由区需 $n-p\ge2k$；
> 3. **顶部块要相容**（否则该 $\omega$ 层为空）。
>
> ### 二十轮的账
> * 经专家核验**通过**的结构结果 **8 项**；
> * **撤回/更正 6 次**（$\omega=\min(q,k)$ 推广、Bézout 方程数、极大子式刻画、RP 论证、
>   固定行判据、仿射子空间族），全部留档；
> * Lean：**293 声明 / 97 文件 / 216 条目 / 0 问题**；四道门全绿；
> * **$q1$ 本身仍未决**：硬度归约未成、算法未成。
>
> ### 下一步（专家五阶段计划的落点）
> 1. 修好实验脚本（**彻底去 sympy**：gcd 用自写 Euclid 或 `poly_smith`/`spectral_gcd`）；
> 2. 跑完约束区（$L_0=e_4^{\mathsf T}$，按 Prop 2 参数化，按构造保 $\operatorname{rank}H=\omega$）；
> 3. 逐分量算 $\Delta_i$（专家清单第 2 项）；
> 4. 视结果决定：硬度归约（若出现坏分量）或算法（若全 generically good）。

> ## 文档/证明收口（2026-11-07，作为上一阶段的收尾）
>
> * **docs/02**：76 条碎片 → **29 条主条目 + 分部**（`B.18（b）〔原 B.18b〕` 形式，§0.1 别名表）；
>   非命题内容（经验结论、判据矩阵、复核记录）移出到 `workspace/`。
> * **proof/**：29 份**命题卷宗**，每份含陈述 / 纸面证明 / Lean / 实验（不计入证明）/ 验证状态 / 专家意见；
>   另有 71 个支撑目录（工具、历史、实例、反例库）。
> * **验收规则**：能用 Lean 就用 Lean；不能或不方便的接受可信纸面（专家/文献）；实验不计入证明。
> * **状态双维**：每份卷宗记 (M, F)——M3 = 独立复核，F3 = 字面已形式化。
> * **结果**：**29/29 完成**（22 条有 Lean：8 字面 + 14 内核；7 条可接受纸面）；未完成 0。
> * 专家复核：25–28 号四轮裁决全部落实；B.4（对偶/右特征向量之辨）、D.1（$\sigma$ 六项检查）、
>   B.13（B.13a/b/c 三段）三处缺口全部闭合或定性。
>
> ## 当前状态（2026-11-05，等号边界关闭 / Class I $d\le1$ 完成）
>
> **本轮核心（全部已证，闸门全绿）**
>
> $$\boxed{h\ge q+r_1\ \Longrightarrow\ (5b)\ \text{失败}}$$
>
> * **B.22（等号障碍）**：$h=q+r_1$、$q\ge1$、$(5a)$ ⟹ $(5b)$ 必失败；更强 $d_{\rm fin}=q$、$d_\infty=r_1$。
>   证明不依赖 Kronecker 形：取 $B$ 使 $\operatorname{row}B=\operatorname{row}[CA;C]$、$H_0=[\mathcal L;B]$ 满行秩，
>   $(5a)\Rightarrow\mathcal LA=KH_0$，得块因子化
>   $\begin{bmatrix}\lambda\mathcal L-\mathcal LA\\B\end{bmatrix}=\begin{bmatrix}\lambda I_q-K_1&-K_2\\0&I\end{bmatrix}H_0$，
>   方块行列式 $=\det(\lambda I_q-K_1)$ 是 $q$ 次首一 ⟹ 有根 ⟹ 秩跌。
>   （$h>q+r_1$ 由行数界直接排除，两者合起来就是上面的框。）
> * **B.11d（CSS 归约）现在无条件**：只需 CSS 假设本身。
> * **B.8b 更正**：观测器铅笔的正确恒等式是 $h=\sum\varepsilon_i+d_{\rm fin}+d_\infty$（右指标全零次，$\sum\eta=0$）；
>   原版漏 $d_\infty$。记账引理 $\nu_\infty=h-\operatorname{rank}A_1$ 数的是**个数**。
> * **B.19 短证明**：$s=n-h$ ⟹ $V\subseteq\mathcal Z\Rightarrow h=r_1<q+r_1$（顶层自动可行严格在等号之下）。
> * **B.21**：$s=n-h$（650/650）、右零空间 $=S[\lambda]$、$\sum_j\eta_j=0$。
> * **Class I（$p=r=1$）**：结构（B.18）→ 终阶可行（B.18b）→ $d=1$ 的像判据（B.18c）→ 循环坐标刻画（B.18d，300/300）
>   → **$d=1$ 的每个可容许候选都违反 $(5b)$**（B.18e，三分解全证）。
>   ⟹ **$q_{\min}=n-1$（定理，B.27；并已推广到 $p=1$、任意 $r$，见 B.29）**：$1\le q\le n-2$ 时由 $\mathcal V=\operatorname{row}[\mathcal L;c]$ 与 $h=\dim(\mathcal V+\langle cA\rangle)$ 把问题二分——情形 A（$cA\notin\mathcal V$，$h=q+2$）由 B.22 杀掉；情形 B（$cA\in\mathcal V$）迫使 $\mathcal V$ $A$-不变，于是 $\mathbb C^n=\operatorname{span}\{cA^k\}\subseteq\mathcal V$，与 $q\le n-2$ 矛盾。精确验证 2454/2454（全部可容许样本都是情形 A 且全部失败）。
>
> **数字（2026-11-07 收口）**：`docs/02` **29 条主条目**（由 76 条旧编号归并，§0.1 有完整对照）；`proof/` **29 份卷宗**（陈述/纸面证明/Lean/实验/状态）+ 71 个支撑目录；
> **完成 29/29**（数学全部 M3）；其中 **22 条有 Lean 覆盖**（8 条字面 + 14 条内核）、**7 条为可接受纸面**；
> Lean：**219 声明 / 78 文件 / 207 条目 / 0 问题**；`audit_layout` / `audit_lean_statements` / `audit_lean_coverage` / `audit_proof_map` 全 0 issue；未完成登记为 0（`proof/UNFINISHED.md`）。
> 覆盖表 62 行中 **35 行有 Lean**（18 完整 `[Lean-verified]` + 17 `[Lean-conditional]`）、27 行仅纸面；
> `attempts` 160 篇；`claims.tsv` 288 条；`audit_layout` / `audit_retractions` / `audit_lean_{statements,coverage}` 全 0 issue。
> 五个本方 Lean 文件（`PsiImage`、`Criterion`、`Dims`、`Logic`、`B22`）逐个编译 **exit=0、0 error 0 warning**。
>
> **$q1$ 定位（未变）**：上界 $\mathrm{DEC}(q)\in\exists\mathbb R$（两套多项式规模编码）；计数侧已完全算术化；
> 谱侧固定候选是一个 $q$ 维秩计算；**真瓶颈 = 带约束的 regular subpencil（AVOID）**。
> 对 $p=r=1$ 的研究表明 Class I 的阶差 $\approx n-1-q_0$（随 $n$ 线性），来源是**可容许性缺失**而非谱障碍。
>
> **$(p,r)=(2,2)$ 的新数据（B.30）**：按 $\delta$ 分层——$\delta=0$ 不可行（1801/1801）、
> $\delta=1$（中间层）**全部可行**（2248/2248）；600 个实例上 $q_{\min}-q_0\in\{0,1\}$ 且 $q_{\min}<n-1$。
> 这解释了 Class I 为何极端：$p=1\Rightarrow r_1\le2p=2\Rightarrow$ 无中间层。
>
> **B.31（可行性的必要条件，对任意 $(p,r)$）**：若 $(5b)$ 成立且 $q+p<n$，则
> $1\le\delta(\mathcal V)<r_1-p$。两条边界层绝不可行分别由 B.22（等号）与 B.28(3)（不变性）给出；
> 中间层非空且可行有显式证书（$n=6,p=r=2,q=3,\delta=1$）⟹ **可行性恰好住在中间层**。
>
> **$
ho$ 二分（B.32 + B.34）**：$\rho=r_1-p\le1$ ⟹ $q_{\min}=n-p$（终端唯一，385/385 核验）；
> $\rho=2$ ⟹ 次终端可行（745/745 的 $q_{\min}<n-p$），阶差 $\in\{0,1,2\}$。
>
> **文档结构（2026-11-06 归并）**：`docs/02` 从 **76 条碎片** 合并为 **30 条主条目 + 分部**
> （`B.18（b）〔原 B.18b〕` 形式，旧编号仍可检索，§0.1 有完整对照表）。
> 纯经验/参考表内容（原 B.30/B.34/B.35/B.36、判据矩阵 I、复核记录、第二处 C）已移出到
> `workspace/augmentation_family/notes/99_criteria_and_empirical.md`。
> 覆盖表按别名对账（`audit_lean_coverage.py` 已支持 §0.1 归并表）。
>
> **仍开放的三处**：
> 1. **B.8b 的 $d_\infty$ 记账**——不影响计数/谱二分（B.22 已给出等号时的精确值）；
> 2. **Class I 的 $d\ge2$**——从"单向量隶属"变成"子空间关联"，需要 Grassmann 几何 + 商铅笔；
> 3. **$q1$ 的复杂度**——无归约、无多项式算法。
>
> 对外文档：`for_expert/` 顶层只剩 `README.md`（18 号简报及其答复已归档；下一份待写）。

---

# 历史状态

> ## 2026-11-04，Type I/III 结构收尾
>
> **本轮新增（全部已证 + 精确验证，闸门全绿）**：
