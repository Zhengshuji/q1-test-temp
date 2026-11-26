# arm_reduction · 现状

> 上级：[q1_true](../STATUS.md)。**做过可行性分析，未构造翻译**；attempts 8 篇（196–199、254、390 等）。

## 已知（[PLAN.md](PLAN.md)）

- 载体界 $d_0\le n-p$：已证 + 精确验证（七模式取等）；
- 仿射控制只有“钉住前 $r_0$ 行”；
- q1 的条件（秩等式、$(5a)$ 包含、谱 $\forall\lambda$）都不给 $\operatorname{rank}\Phi\le3$；
- 乘法 gadget unsound ⟹ 门关系不能用秩 gadget 表达。

## 当前里程碑（2026-11-27）

按 ChatGPT 评估只做**短程检验**：候选接口 $X=[L;L_{\rm fix}]$ 的行包含。

1. 形式化接口（$L_{\rm fix}$ 与 $L_0$ 的关系、$q$ 与 $m$ 的对应）；
2. 检验 q1 条件能否推出 $\operatorname{rank}X\le3$（失败判据：系统性反例）；
3. 若前两步通过，做双向翻译定理。

**若第 2 步失败**：写“该接口的 no-go”陈述（见 PLAN 末尾），不再泛化乘法门。

## 下一步

最小实例：$m=4$、$\operatorname{rank}X\le3$，看 q1 的哪条条件能充当“第 4 行落在前三行张成里”；
用精确算术验证候选构造，记录失败在哪一条。
