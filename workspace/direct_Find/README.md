# direct_Find —— 固定压缩矩阵下直接求自由行的研究记录

本目录存放"固定 $H=LN$、直接处理自由行"这条线的分析记录（工作稿，不是正式卷宗）。

- [1.md](1.md)：从 Paper II 之后到固定投影空间、内部消元、PBH 变换、Toeplitz 线性化、
  Gram–Sylvester 判据的整理稿。当前结论：推导链未闭合，不能宣称"固定外层空间后已有
  确定性多项式时间 FIND"。
- [2.md](2.md)：双压缩 resultant 方案（$P(y,D)=\gamma(D)\operatorname{Res}(f_0,f_D)$）的审计稿。
- [AUDIT_2026-11-30.md](AUDIT_2026-11-30.md)：**审读**——两条判据的数学核对、与 Paper V
  Theorem 8 / 正式条目的关系、以及"内层可写、外层未动"的定位。
- [verify_two_compression.py](verify_two_compression.py)：$m=2,q=3$ 可行/坏实例的精确对照。

相关的正式条目见 [workspace/kronecker/archive/FIXED_H_GRAM_SYLVESTER.md](../kronecker/archive/FIXED_H_GRAM_SYLVESTER.md)。
