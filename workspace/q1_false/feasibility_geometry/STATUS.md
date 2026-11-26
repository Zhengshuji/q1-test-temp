# feasibility_geometry · 现状

> 上级：[q1_false](../STATUS.md)。历史方向；attempts 94 篇（001–098）。

- 增广族参数化、$\Omega$-抽样、闭包与 $q_0$ 扫描、$Z$-生成。
- 已撤回：闭包不是精确最小维数；$q_{\min}\in\{\mathrm{cl},\mathrm{cl}+1\}$ 被反例推翻。
- 保留：参数化与抽样脚本，作为压缩链/子空间语言的前身。
- [548](attempts/548_projective_feasibility.md)：从 q1_true 转来——射影化可行集的结构判定
  （固定 $\operatorname{rank}R=r$，问可行性是否可由秩与谱条件多项式判定）。下一步：$q=3,k=2,m=1$ 的秩层枚举。
- [549](attempts/549_min_rank_layer_example.md)：最小秩层例子（$q=3,k=2,n=4$，$L_0=[e_1;e_2]$）——
  $(5a)$ 自动成立、$(5b)\iff r_3\ne0$，可行集是锥减超平面；Lean 核验 `no_common_root`。
- [550](attempts/550_m2_degenerate.md)：$m=2$ 同族数据下 $\gcd\equiv1$，可行集是全空间（退化）；
  需要换 $L_0/A$ 构造非退化例子再判断结构定理。
- [551](attempts/551_enumeration_always_infeasible.md)：$n=4,k=2,m=1$、$L_0=[e_1;e_2]$ 的 25 组枚举——
  gcd 恒非常数（只依赖 $A$ 的列）⇒ 该族恒不可行。小 $k$ 族多为退化。下一步 $k=3$。
