# Algorithm implementation status —— DEC / OPT / FIND

三种阶数约定必须分开（[PINNED_ORIGINAL_DEC](../../PINNED_ORIGINAL_DEC.md) §阶数）：

1. **行槽模型**（Paper II）：恰 $q$ 个槽位，允许固定行相关、补零；
2. **行满秩**：$\operatorname{rank}\mathcal L=q$，固定行独立；
3. **输出独立**：进一步 $\operatorname{rank}[C;\mathcal L]=p+q$。

| 算法 | 数学依据 | 程序 | Lean 核心覆盖 |
|---|---|---|---|
| **DEC**（给定总阶） | 先查固定行独立；对 DP 全部可达 $w$ 查 $r_0+w-s_0\le q\le w+\kappa$（输出独立版 $\kappa-p$） | `verify_pinned_pipeline.py`、`general_solver` | `PinnedOrder`（区间两端与逐 $q$ 可达）、`PinnedDP` |
| **OPT**（最小阶） | $q_{\min}=r_0+w_{\min}-s_0$；$w_{\min}$ 由 DP 最小可达维数 | 同上 | `PinnedDP`、`PinnedOrder` |
| **FIND**（有理见证） | 回溯最小状态 → 分裂型 → 拟阵交 + gcd 分支 + 模 Schur + 超平面限缩 → 提升 $W/W_0$ | `verify_pinned_pipeline.py`（通用原型）、`general_solver`（JSON/三种模式）、`kronecker_paper_ii_example.py`（单实例） | 单步限缩 `PinnedHyperplane*`；循环与提升为纸面 |

## 位复杂度

| 部分 | 状态 |
|---|---|
| DEC/OPT | 多项式（DP 状态 $O(n^2)$、转移 $O(n^3)$；见 [END_TO_END](../../PINNED_END_TO_END_COMPLEXITY.md)） |
| FIND 预备/判定 | 多项式；分支计数与跨轮高度见 [BIT_CLOSURE](../../PINNED_BIT_CLOSURE.md) §FIND 的复算 |
| 已统一 | 每实例 $O(n^4)$（增广 $\le n$ 轮 × 每轮 $O(n^3)$ 交换测试）；FIND $O(N^{12})$ 候选子式、插值 $O(N^{13})$；显式常数 Level 1：$T\le C\,n^{17}H_0^2$（$C$ 为原始常数之积，未代入数字） |
| 精确验证 | 脚本可复现附录例与 31 个分裂型；**不**验证普遍位界 |

## 运行

```bash
python workspace/kronecker/verification/verify_pinned_pipeline.py
python workspace/kronecker/verification/general_solver/q1_paper2_general.py --self-test
python workspace/kronecker/verification/general_solver/q1_paper2_general.py --example
```

通用求解器支持 `paper-ii` / `row-full-rank` / `output-independent` 三种模式，JSON 输入/输出，
Smith 形验证 $(5b)$；细节见 `verification/general_solver/README.md`。
