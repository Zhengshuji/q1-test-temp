# 负结果：S1 的可行性**不由** (rho, c, mu, nu) 决定

> 2026-10-29。脚本：[probe_s1_invariants.py](../../proof/rho1_layer/probe_s1_invariants.py)（精确算术，4000 次采样）。

## 结果

对满足 $(5a)$ 的随机 $L$（$n=5,6$），按 $(*)$ 辨识层号后统计：

$$(\rho,c,\mu,\nu)\ \longmapsto\ [\#\text{可行},\ \#\text{不可行}]$$

| $(\rho,c,\mu,\nu)$ | 可行 | 不可行 |
|---|---|---|
| $(3,1,0,0)$ | 0 | 3 |
| **$(3,1,1,0)$** | **354** | **160** |
| **$(3,1,1,1)$** | **58** | **15** |

其中 $(*)$：$\rho=\operatorname{rank}[\mathcal L;CA;C]-j$、$c=\dim(\mathcal L\cap\mathcal J)$、
$\mu=\dim(B\cap U)=\dim((\mathcal J A+\mathcal J)\cap(\mathcal V+\mathcal J))-j$、
$\nu=\dim\beta(H)=\dim(((\mathcal V\cap\mathcal J)A)+\mathcal J)-j$。

## 结论

$$\boxed{\ \text{同一组 } (\rho,c,\mu,\nu)\ \text{下既有可行又有不可行} \Longrightarrow \text{可行性不由这四个维数决定}\ }$$

- 这把 §22–§26 的错误（想用维数比较判定 S1）**从一条判据扩展到整类思路** ✗；
- 于是 S1 的判定**必须**保留 $\lambda$ 的量词结构（$=$ §17 的"某极大子式在 $\mathcal A$ 上不恒为零"，其中 $\mathcal A$ 与子式都依赖 $(\mathcal U,\mathcal H)$）；
- **路线重排**：S1 不再有"维数比较"捷径 ⟹ 要么攻 Q-C1（Grassmannian 上的 $\exists$ + 代数条件），要么走硬度（Löfberg gadget）。

## 教训

- 先用**同一不变量组合**分组再看是否两种结论都有（本脚本做法），能在写证明前否掉一整类判据 ✓；
- 与 2026-10-28 的 S1 反例同源：维数计数只给单向信息 ✗。