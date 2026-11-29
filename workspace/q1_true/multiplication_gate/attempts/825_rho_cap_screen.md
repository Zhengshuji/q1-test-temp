# 825 $\rho_{\rm cap}$ 对 598/601/613 的筛选：都挡不住

## 目标

用 824 的秩夹逼 $\operatorname{rank}(L_0N)\le r\le\rho_{\rm cap}=\min_\lambda\operatorname{rank}(\lambda N-AN)$
筛 598/601/613，看能否解释它们为何"门侧不可行"。

## 计算

三者的 $N$ 都是 $K_0$ 的嵌入（列满秩），$AN=N Z'$，故 $\lambda N-AN=N(\lambda I-Z')$，
$\operatorname{rank}(\lambda N-AN)=\operatorname{rank}(\lambda I-Z')$。

| 门 | $Z'$ | $\rho_{\rm cap}$ | 门侧所需 $r$ | 夹逼是否排除 |
|---|---|---|---|---|
| 598 | $\operatorname{diag}(0,1,0)$ | $1$（$\lambda=0$）| $1$ | 否 |
| 601 | $J$（幂零） | $2$（$\lambda=0$）| $1$ 或 $2$ | 否 |
| 613 | 三阶循环 $C_3$ | $2$（$\lambda=1,\omega,\omega^2$）| $2$ | 否 |

## 结论

$\rho_{\rm cap}$ 对三者**都不排除**门侧的秩：598 的 $1$、601 的 $1/2$、613 的 $2$ 都在允许范围内。
所以"门侧不可行"不能由秩夹逼解释；真正的原因是 **$(5a)$ 在该 witness 上失败**（820 的引理）。

这也说明秩夹逼只是一个**粗筛**：$\operatorname{rank}(L_0N)>\rho_{\rm cap}$ 时可直接判死；否则必须回到
$(5a)$（820）或联合行空间判据（822）。

## 相关文件

- [820](820_5a_gap_right_pencil.md)、[824](824_rank_ceiling_530.md)；
- 598/601/613 见各自 attempt。
