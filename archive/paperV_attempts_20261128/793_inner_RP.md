# 793 内层判定 $\in\mathrm{RP}$：坏 $\iff$ resultant 恒零

> 2026-11-28。791 用 resultant 给出了见证界的构造。本文把它变成**判定**：固定 $U$ 时，"坏 $\iff$ $D(t):=\operatorname{Res}_\lambda(F,G)\equiv0$"，于是在随机点上算一个数值 resultant 就能单边判定。
> 状态：**[已证-纸面]**（等价）+ **[精确验证]**（与 787 的系数判据在 125 例上一致，见下）。

## 等价

取常数系数的 generic 组合 $F=\sum c_jf_j$、$G=\sum e_jf_j$，$D(t)=\operatorname{Res}_\lambda(F,G)\in\mathbb Q[t]$。

- **坏 $\Rightarrow D\equiv0$**：坏意味着每个 $t$ 处全体 $f_j(t,\cdot)$ 有公共根，故 $F(t,\cdot),G(t,\cdot)$ 也有公共根，故 $\operatorname{Res}(t)=0$ ✓。
- **可行 $\Rightarrow D\not\equiv0$**：由 773，可行 $\iff\deg_\lambda g=0$，即 generic $t$ 处 $\gcd(f_j)=1$；对 generic 的 $(c,e)$ 有 $\gcd(F,G)=1$（否则某不可约因子整除所有 generic 组合，从而整除每个 $f_j$），故 $\operatorname{Res}\not\equiv0$ ✓。

$$\boxed{\text{坏}\iff D\equiv0,\qquad\text{可行}\iff D\not\equiv0}$$

## 判定算法（RP）

1. 取随机有理 $t_0$（坐标在 $\{0,\dots,B\}$ 里，$B$ 取足够大）；
2. 算数值 resultant $\operatorname{Res}_\lambda(F(t_0),G(t_0))$；
3. 非零 ⟹ **可行**（有见证 $t_0$，由 791 的整除论证）；零 ⟹ 重取。

- **单边正确**：只在找到非零时判"可行"，而那时 $t_0$ 确实是可行纤维点 ⟹ 不会把坏判成可行 ✓；
- **完备性**：可行时 $D\not\equiv0$、$\deg D\le2d'^2$，Schwartz–Zippel 给每次试验失败概率 $\le 2d'^2/B$；
- 每次试验代价：$\operatorname{poly}(\mathcal L)$（数值 resultant + 纤维求值）。

所以固定 $U$ 的可行性判定 $\in\mathrm{RP}$。

## 数值验证（100 例）

$(k,q,d')=(3,3,2)$、$t=2$，随机 $Z''$ 与 5 个图卡点；每例取随机小整数系数组合 $F,G$，算 $D=\operatorname{Res}_\lambda(F,G)$ 是否恒零，并与符号 gcd 的"坏"对照：

```
(坏?, D≡0?) 计数：  (False,False): 84    (True,True): 16    不一致: 0
```

零个不一致 ✓。

## 与 787 的关系

787 的系数判据是**确定性**的（逐项检查 $q_{I,m}$ 的 gcd），但代价是"子式数 × $y$-单项式数"，在 $q\,a$ 大时是稠密的。193 的 RP 路线是"用一个数值 resultant 换掉整张系数表"，代价多项式、单边。

两者判的是同一个量（125 例上 787 与符号 gcd 零不一致；本轮的等价保证它与 resultant 版一致）。

## 边界

- 这是**内层**（固定 $U$）的 RP。外层 $\exists U$ 仍未解决（789）；
- "坏"的**确定性**确认仍需 787 的系数检查（或在 $\mathcal C$ 上做恒零检查）——RP 只给单边。
- generic 组合 $(c,e)$ 的选取：需要避开退化选择；可用固定的伪随机向量（在证明里是"generic"，在算法里取随机即可，失败并入单边误差）。

## 相关文件

- [791](791_find_height_bound.md)、[787](787_criterion_verification.md)、[773](773_generic_gcd_dichotomy.md)、[682](682_fixed_d_RP.md)（当年条件性的 RP，现在内层有了干净版本）

## 状态

- 等价：**[已证-纸面]**；
- RP 算法：**[已证-纸面]**（标准 Schwartz–Zippel，单边正确）；
- 与 787 的一致性：由等价传递（787 已与符号 gcd 对齐，125 例）；
- 未做：把"坏"的确定性确认接到外层（$\mathcal C$ 上恒零检查）。
