# descriptor_reduction —— 左指标 = 约化 descriptor 铅笔的右指标

## 陈述

设 $(A,C,L)$ 满足 $(5a)$，$H=[L;CA;C]$，$h=\operatorname{rank}H$，$LA=XL+Y_1CA+Y_2C$，
$D(\lambda)=\operatorname{diag}(\lambda I_q-X,I_p,I_p)$，$J$ 满行秩且 $\ker J=\ker H^{\mathsf T}$。则

$$R(\lambda):=J D(\lambda)^{\mathsf T}=[\lambda E-E X^{\mathsf T}\ \ B],\qquad E=J_1,\ B=[J_2\ J_3]$$

满足

1. $\operatorname{rank}E=\operatorname{rank}L$、$[E\ B]$ 满行秩 $h$；
2. **$R$ 的右最小指标 $=$ $Q_L$ 的左最小指标**。

## 状态

**[已证-纸面]**（[theorem.md](theorem.md)）+ **[精确验证 66/66]**（[verify.py](verify.py)，$n=6,7,8$）。

## 文件

| 文件 | 内容 |
|---|---|
| [theorem.md](theorem.md) | 构造 + 等价链证明 + $\operatorname{rank}E=\operatorname{rank}L$ |
| [verify.py](verify.py) | 66 个铅笔上逐个核对 $\eta(R)=\varepsilon(Q_L)$（**验证不是证明**）|

## 复现

```bash
python proof/descriptor_reduction/verify.py
```

## 意义

把"$Q_L$ 的左指标划分"问题化为"descriptor 铅笔 $[\lambda E-F\ B]$ 的右指标划分"问题
（$[E\ B]$ 满行秩、$\operatorname{rank}E=\operatorname{rank}L$ ⟹ 可接可控性指标理论）。
这是专家 2026-11-02 §4 建议的下一阶段主攻方向。

## 相关

- [proof/t4b_infinite_divisors](../t4b_infinite_divisors/README.md)（B.7：$d_\infty=h-\operatorname{rank}L$）
- [proof/kron_null_module](../kron_null_module/README.md)（B.6）
- [tools/verification/descriptor_pencil.py](../../tools/verification/descriptor_pencil.py)
- [workspace/expert_review_2026-11-02/README.md](../../workspace/expert_review_2026-11-02/README.md)（D.4）
