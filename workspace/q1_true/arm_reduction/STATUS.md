# arm_reduction · 现状

> 上级：[q1_true](../STATUS.md)。**做过可行性分析，未构造翻译**；attempts 8 篇（196–199、254、390 等）。

## 已知（[PLAN.md](PLAN.md)）

- 载体界 $d_0\le n-p$：已证 + 精确验证（七模式取等）；
- 仿射控制只有“钉住前 $r_0$ 行”；
- q1 的条件（秩等式、$(5a)$ 包含、谱 $\forall\lambda$）都不给 $\operatorname{rank}\Phi\le3$；
- 乘法 gadget unsound ⟹ 门关系不能用秩 gadget 表达。

## 当前里程碑（2026-11-27）

按 ChatGPT 评估只做**短程检验**：候选接口 $X=[L;L_{\rm fix}]$ 的行包含。
**结果：失败**（[488](attempts/488_arm_interface_rowcount_nogo.md)）——$\operatorname{rank}X=\operatorname{rank}L$，
q1 不约束 $\operatorname{rank}L$（$L=I_n$ 反例）；接口 no-go 已写。

剩余唯一未排除的方向：把秩约束编码进 $(5b)$ 谱条件的**新机制**。若没有新想法，本子方向停在此处。
