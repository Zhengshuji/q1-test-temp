# Paper V 阶段（760–799）：留下的经验

> 2026-11-28。Paper V 阶段的 40 个开发日志（760–799）已归档到
> `archive/paperV_attempts_20261128/`；本文件只保存**从中学到的东西**，供后续研究直接使用。
> Paper V 本身（正文、Lean、证书）在 artifact 仓库 `q1-functional-observer`，
> 指针见 `workspace/support/project_management/16_paperV_source_of_truth.md`。

## 一、留下来的结论（现在可放心用）

| 结论 | 出处 | 去向 |
|---|---|---|
| 固定 $U$ 的纤维是 **仿射**的：$\mathcal F_U=\prod_i\bigl(T\cap(U-H_iZ'')\bigr)$，$\dim=q\,a$，$a=\dim(U\cap T)$ | 761、768 | Paper V 定理 2（Lean 覆盖） |
| 固定 $U$ 可行 $\iff\deg_\lambda\gcd_{\mathbb C(t)[\lambda]}(\text{全部 }d'\text{-子式})=0$ | 773 | Paper V 定理 4（充分性已有 Lean） |
| 判据只依赖**可达集** $\mathcal K(H)$，与补空间、$Z'$、$K_0$ 基无关 | 790 | Paper V 定理 6 |
| $q>d'$ + 共同纤维方向时，逐点坏 $\Rightarrow$ 存在**固定谱因子** | 786 | Paper V Theorem 13 |
| $t=1$：可行 $\Rightarrow a\ge1\Rightarrow T\subseteq U\Rightarrow U$ 不变，外层**有限** | 774、776 | Paper V 定理 22（结构步有 Lean） |
| 内层单边随机测试（resultant 恒零 ⟺ 坏） | 793、794 | Paper V Theorem 8 |
| 列掉落 / 列依赖两个充分机制 | 783、784 | Paper V 命题 16、17（Lean 覆盖） |

## 二、被推翻的（别再走回头路）

| 曾经的错误 | 反例/纠正 | 教训 |
|---|---|---|
| 纤维写成 $T^q$（丢基项） | 757 更正为 $H W_{\mathrm{top}}+T^q$；693 撤回 | 基础恒等式必须先在小例上机器验证 |
| "坏集是代数集" | 应为**构造集**（768） | 维数论证给出的是构造集，闭包才代数 |
| "$W$ 满行秩 ⇒ 可行" | 631，727 反例推翻，曾被 15 个文件引用 | 引用了未验证的推论＝扩散错误 |
| "薄可行"存在（765 当作 Q1 实例） | 773 推出 $\deg g\ge1$ 时处处不可行 | 用枚举找稀薄现象，会被判据直接否掉 |
| g1、g2、O 三个外层刻画猜想 | 779、782、799 分别反例 | 外层结构比想象的松，别急着定型 |

## 三、流程上的教训（来自 770 的自评与 771 的复盘）

1. **枚举不是证据**：638/747/751/test-d 一共跑了数万例，真正的定理都是几行恒等式。规则：**50 例无新现象即停，转证明**。
2. **开工三问**（写进每个 attempt 首段）：文献是否已覆盖？最小反例是什么？依赖的恒等式是否已机器验证？
3. **基础事实清单 + 一键回归**：761 起建了 `FOUNDATIONS.md` 与 `foundations_check.py`（fiber 随机 55 例 + 实例校验）；这一步值得在**任何**新方向开场就做。
4. **奖励淘汰而非产出**：每轮都新增 attempt，却很少撤回；撤回台账（`RETRACTIONS.tsv`，7 条）比新增更有价值。
5. **子 agent 的大体量产出必须先过筛**：它给的是候选，不是证据。
6. **不确定就外问**：781（ChatGPT 审计）、758（中心化裁决）、770（阶段自评）都直接改写了结论，比自己反复推便宜。

## 四、对后续研究的直接建议

- **薄层（$d'+t-k<s$ 且 $Z''\ne0$）**是唯一还没有结构性结论的区域：Paper V 把它列为 open (A)。已知 $d'+t-k<s$ 本身不排除可行（例 3），但没有一个"可判定的充要条件"。
- **整体闭性**（Paper V §VI(E)）缺的只是把"逐层闭"拼成"整体闭"，两条路线（层排序、无坐标行刻画）都写在论文里，可直接接着做。
- **外层复杂度**：Paper V 只给 generic 层内的单边接受，没有外层概率/运行时间界；这是 Paper VI 的入口。

## 五、去哪看细节

- 归档日志：`archive/paperV_attempts_20261128/`（760–799，40 篇，含全部失败记录）；
- 基础事实与撤回：原 `workspace/q1_false/feasibility_geometry/FOUNDATIONS.md`、`RETRACTIONS.tsv`（保留在子方向目录）；
- Paper V 正文与 Lean：artifact 仓库 `q1-functional-observer`。
