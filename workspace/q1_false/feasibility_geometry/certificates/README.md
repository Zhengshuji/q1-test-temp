# certificates/ 索引（2026-11-28）

> 每个脚本是一份**可复现的精确判定**：先断言不变量（秩、维数、成员性），再给结论；尽量带负控制。
> 运行：`python certificates/<name>.py`。全部脚本在 2026-11-28 跑过一次，**12/12 exit=0**。

| 脚本 | 验证什么 | 相关 attempt | 状态 |
|---|---|---|---|
| `foundations_check.py` | 纤维公式回归（随机 55 例 + 764 的 $F_i$） | FOUNDATIONS F1–F6 | PASS |
| `fibre_lib.py` | 可复用工具：完整成员性系统 + 内层 gcd 次数；**校准 733（可行）与 782 的 $U$（$\lambda+3$）** | 797 | PASS（校准） |
| `deg_strata_733.py` | 733 的 (5a)/(5b) 在原矩阵上重验；层表 $(1,2,2)$；$\lambda^2$ 系数 $\theta$-无关；343 点网格 | 772 | PASS |
| `generic_gcd_dichotomy.py` | 733/764 的 $\deg g=0$（$\mathbb Q(\theta)[\lambda]$ 上的 gcd）+ 见证特化 + 首项系数为常数 | 773 | PASS |
| `lemmaE_check.py` | 引理 E：$\Pi G'=\Pi ZXV$、行空间包含、$\operatorname{rank}(BV)=\operatorname{rank}(B)\le a$；负控制 | 776 | PASS |
| `basis_invariance_761.py` | 块三角 $S$ 下的基不变性；负控制（混入钉住行改变 $H_0$） | 778 | PASS |
| `g1_refutation.py` | G1 反例：压缩判据 + 可实现 $(A,C,L)$ 上的 $(5a)/(5b)$ | 779 | PASS |
| `g2_counterexample_782.py` | 782：$U=\{y_3=y_2\}$ 的整条纤维坏（$\gcd=\lambda+3$） | 782 | PASS |
| `probe_a0.py` | $a=0$ 的可行性探针（修正纤维方程后 0/40） | 726 复核 | PASS |
| `probe_a0_realized.py` | $a=0$ 的可实现版（在 $(A,C,L)$ 上验 $(5a)/(5b)$）：0/20 | 726 复核 | PASS |
| `verify_747_identities.py` | 747 的两条恒等式（符号残差 0）与 $B=1$ 的判别 | 747 | PASS |
| `verify_prefilter_733_638.py` | 733/638 的预筛选链（$ZH$ 行在 $U$、$G$ 行在 $T$、gcd 对照） | 754 | PASS |

## 使用纪律

1. **先校准再结论**：新脚本必须先在已知实例上复现已知答案（如 733 可行、782 的 $U$ 坏），否则不许拿它的输出当证据；
2. **断言优先**：每个脚本先打印/断言不变量（秩、维数、成员性），再给结论；坏输入要能把它打挂；
3. **记录 bug**：曾经出现过的 bug（漏乘 $Z''$、只解一个方程、用 $H$ 的前 $d$ 行当基、跨子式相加、写死自由参数名）都写进了对应 attempt，见 787/797。
